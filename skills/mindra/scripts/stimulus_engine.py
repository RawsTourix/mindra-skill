"""Pure deterministic MINDRA evaluator. No I/O, network or model calls."""
import hashlib
import json
import math

FIELDS = ('novelty','utility','uncertainty','agency','progress','risk','cost','failure')
DRIVES = ('exploration','achievement','persistence','caution','avoidance')
EVENTS = {'task_start','observation','method_failure','milestone','replan','task_end'}
DEFAULT = dict(config_version='0.1.0', alpha=.35, confidence_min=.6, risk_threshold=.7,
               failure_threshold=.7, avoidance_threshold=.5, exploration_threshold=.45,
               achievement_threshold=.5, persistence_threshold=.55, utility_min=.5,
               max_extra_hypotheses=2)

class Invalid(ValueError):
    pass

def require(condition, message):
    if not condition:
        raise Invalid(message)

def unit(x):
    return type(x) in (int,float) and 0 <= x <= 1 and math.isfinite(x)

def ident(x):
    return isinstance(x,str) and bool(x.strip()) and len(x)<=256

def keys(obj, required, optional=()):
    require(isinstance(obj,dict), 'expected object')
    require(set(required)<=set(obj)<=set(required)|set(optional), 'unexpected or missing fields')

def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(',',':'), ensure_ascii=True, allow_nan=False).encode()).hexdigest()

def hex_digest(x):
    return isinstance(x,str) and len(x)==64 and all(c in '0123456789abcdef' for c in x)

def load_json(text):
    def pairs(items):
        out={}
        for k,v in items:
            require(k not in out, 'duplicate JSON key')
            out[k]=v
        return out
    def invalid_constant(_):
        raise Invalid('nonfinite JSON constant')
    return json.loads(text, object_pairs_hook=pairs, parse_constant=invalid_constant)

def validate_config(c):
    keys(c, DEFAULT)
    require(c['config_version']==DEFAULT['config_version'], 'unsupported config version')
    for k in DEFAULT:
        if k not in ('config_version','max_extra_hypotheses'):
            require(unit(c[k]), 'invalid config '+k)
    require(type(c['max_extra_hypotheses']) is int and 0<=c['max_extra_hypotheses']<=2, 'invalid hypothesis limit')

def validate_appraisal(a):
    keys(a, ('schema_version','task_id','checkpoint_id','event_id','event_type','appraisals','evidence'), ('method_id',))
    require(a['schema_version']=='0.1', 'unsupported schema')
    for k in ('task_id','checkpoint_id','event_id'):
        require(ident(a[k]), 'invalid '+k)
    require('method_id' not in a or ident(a['method_id']), 'invalid method_id')
    require(isinstance(a['event_type'],str) and a['event_type'] in EVENTS, 'invalid event type')
    require(isinstance(a['evidence'],list), 'invalid evidence')
    ids=set()
    for e in a['evidence']:
        keys(e, ('id','summary','kind'))
        require(ident(e['id']) and e['id'] not in ids, 'invalid/duplicate evidence ID')
        require(isinstance(e['summary'],str) and bool(e['summary'].strip()), 'invalid evidence summary')
        require(isinstance(e['kind'],str) and e['kind'] in ('observed','user_goal','estimate'), 'invalid evidence kind')
        ids.add(e['id'])
    keys(a['appraisals'],FIELDS)
    for k,v in a['appraisals'].items():
        keys(v, ('value','confidence','evidence_ids'))
        require(unit(v['confidence']), 'invalid confidence '+k)
        refs=v['evidence_ids']
        require(isinstance(refs,list) and all(isinstance(r,str) and r in ids for r in refs) and len(refs)==len(set(refs)), 'invalid evidence references '+k)
        if v['value'] is None:
            require(v['confidence']==0, 'unknown must have zero confidence')
        else:
            require(unit(v['value']) and bool(refs), 'invalid or ungrounded value '+k)

def validate_state(s):
    keys(s, ('schema_version','config_version','config_hash','task_id','method_id','last_checkpoint_id','processed_events','step','drives','last_observed_progress','closed'))
    require(s['schema_version']=='0.1' and s['config_version']==DEFAULT['config_version'] and hex_digest(s['config_hash']), 'invalid state version/config')
    require(ident(s['task_id']) and ident(s['last_checkpoint_id']) and (s['method_id'] is None or ident(s['method_id'])), 'invalid state IDs')
    require(type(s['step']) is int and s['step']>=1 and type(s['closed']) is bool, 'invalid state step/status')
    require(isinstance(s['processed_events'],dict) and len(s['processed_events'])==s['step'] and all(ident(k) and hex_digest(v) for k,v in s['processed_events'].items()), 'invalid event history')
    keys(s['drives'],DRIVES)
    require(all(unit(v) for v in s['drives'].values()), 'invalid state drive')
    require(s['last_observed_progress'] is None or unit(s['last_observed_progress']), 'invalid state progress')

def policy(raw, effective, values, c, closed):
    e,g,t,q,v=(effective[k] for k in DRIVES)
    if closed:
        strategy='COMPLETE'; guidance=['End the MINDRA loop; report the actual task outcome.']
    elif raw['caution']>=c['risk_threshold'] or q>=c['risk_threshold']:
        strategy='VERIFY'; guidance=['Prefer authorized reversible checks; verify assumptions before consequential actions.']
    elif values['failure']>=c['failure_threshold'] or v>=c['avoidance_threshold']:
        strategy='REPLAN'; guidance=['Stop equivalent low-yield attempts; consider a different authorized method or report blockers.']
    elif e>=c['exploration_threshold'] and values['utility']>=c['utility_min']:
        strategy='EXPLORE'; guidance=['Compare plausible hypotheses using evidence-producing checks within the existing budget.']
    elif g>=c['achievement_threshold']:
        strategy='FOCUS'; guidance=['Choose the shortest adequate path to the requested deliverable.']
    else:
        strategy='STANDARD'; guidance=['Follow normal task strategy.']
    return dict(strategy=strategy, guidance=guidance, advisory_only=True,
                limits=dict(max_extra_hypotheses=c['max_extra_hypotheses'] if strategy=='EXPLORE' else 0,
                            allow_extra_attempt=False,
                            consider_another_attempt=(strategy in ('EXPLORE','FOCUS','STANDARD') and t>=c['persistence_threshold']),
                            budget_rule='Only within already authorized remaining budget; unknown means no extra work.'))

def neutral(status, state, reason):
    return dict(status=status, strategy='NEUTRAL', guidance=['Use normal authorized task strategy; do not infer a new motivational state.'],
                advisory_only=True, limits=dict(max_extra_hypotheses=0,allow_extra_attempt=False,consider_another_attempt=False), state=state, diagnostics=[reason])

def evaluate(a, previous=None, config=None):
    c=DEFAULT.copy() if config is None else config
    validate_config(c); validate_appraisal(a)
    if previous is not None:
        validate_state(previous)
    same=previous is not None and previous['task_id']==a['task_id']
    if same:
        require(previous['config_hash']==digest(c), 'config changed: explicit reset or migration required')
        old=previous['processed_events'].get(a['event_id'])
        if old is not None:
            require(old==digest(a), 'conflicting event replay')
            return neutral('duplicate', previous, 'event already processed; no state mutation')
        require(not previous['closed'], 'task closed; use new task ID')
    p=a['appraisals']
    if any(p[k]['value'] is None or p[k]['confidence']<c['confidence_min'] for k in FIELDS if k!='progress'):
        return neutral('neutral', previous if same else None, 'insufficient grounded appraisal')
    x={k:p[k]['value'] for k in FIELDS}
    N,U,K,A,P,R,C,F=(x[k] for k in FIELDS)
    if p['progress']['confidence']<c['confidence_min']:
        P=None
    raw=dict(exploration=N*K*A*U, achievement=U*A, persistence=U*A*(1-F)*(1-C), caution=R,
             avoidance=max(R*(1-A),F*(1-A),C*(1-U)))
    if P is not None:
        raw['persistence']*=.5+.5*P
    method=a.get('method_id')
    if same and method is None:
        method=previous['method_id']
    if same:
        alpha=c['alpha']; smoothed={k:min(1.,max(0.,(1-alpha)*previous['drives'][k]+alpha*raw[k])) for k in DRIVES}
        if method!=previous['method_id']:
            smoothed.update(persistence=raw['persistence'], avoidance=raw['avoidance'])
        history=dict(previous['processed_events']); step=previous['step']+1
    else:
        smoothed=raw.copy(); history={}; step=1
    history[a['event_id']]=digest(a)
    closed=a['event_type']=='task_end'
    state=dict(schema_version='0.1', config_version=c['config_version'], config_hash=digest(c),task_id=a['task_id'],method_id=method,
               last_checkpoint_id=a['checkpoint_id'],processed_events=history,step=step,drives=smoothed,
               last_observed_progress=P if P is not None else previous['last_observed_progress'] if same else None,closed=closed)
    effective=smoothed.copy(); effective['caution']=max(raw['caution'],smoothed['caution'])
    return dict(status='ok',raw_drives=raw,effective_drives=effective,state=state,diagnostics=[],**policy(raw,effective,x,c,closed))
