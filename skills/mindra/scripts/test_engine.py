import copy
import json
import subprocess
import sys
import unittest
from pathlib import Path
from stimulus_engine import evaluate, load_json, Invalid, DEFAULT, FIELDS

VALUES=[.9,.95,.85,.85,None,.15,.2,.1]
def fixture(**overrides):
    vals=dict(zip(FIELDS,VALUES)); vals.update(overrides)
    return dict(schema_version='0.1',task_id='task',checkpoint_id='cp1',event_id='e1',event_type='task_start',method_id='m1',
        appraisals={k:dict(value=v,confidence=.9 if v is not None else 0,evidence_ids=['e'] if v is not None else []) for k,v in vals.items()},
        evidence=[dict(id='e',summary='Synthetic evidence for unit test',kind='observed')])
def next_event(a, **kwargs):
    b=copy.deepcopy(a); b.update(checkpoint_id='cp2',event_id='e2',event_type='observation'); b.update(kwargs); return b

class Tests(unittest.TestCase):
    def test_example(self):
        r=evaluate(fixture()); self.assertEqual(r['strategy'],'EXPLORE')
        for k,v in dict(exploration=.6177375,achievement=.8075,persistence=.5814,caution=.15,avoidance=.0225).items(): self.assertAlmostEqual(r['raw_drives'][k],v)
    def test_config_matches(self):
        self.assertEqual(load_json((Path(__file__).resolve().parent.parent/'assets'/'default-config.json').read_text()),DEFAULT)
    def test_deterministic(self): self.assertEqual(evaluate(fixture()),evaluate(fixture()))
    def test_bounds_and_zero(self):
        for v in [0,.25,.5,.75,1]:
            r=evaluate(fixture(**{k:v for k in FIELDS})); self.assertTrue(all(0<=x<=1 for x in r['raw_drives'].values()))
        self.assertEqual(evaluate(fixture(utility=0))['raw_drives']['exploration'],0)
    def test_monotonicity(self):
        for field in ('cost','failure'):
            self.assertGreaterEqual(evaluate(fixture(**{field:0}))['raw_drives']['persistence'],evaluate(fixture(**{field:1}))['raw_drives']['persistence'])
    def test_neutral_unknown(self): self.assertEqual(evaluate(fixture(cost=None))['status'],'neutral')
    def test_confidence(self):
        a=fixture(); a['appraisals']['utility']['confidence']=.59; self.assertEqual(evaluate(a)['status'],'neutral')
    def test_bad_numbers(self):
        for val in (True,-1,1.1,float('nan'),float('inf'),'0.5'):
            with self.subTest(val=val),self.assertRaises(Invalid): evaluate(fixture(novelty=val))
    def test_duplicate_json(self):
        for s in ('{"a":1,"a":2}','{"a":NaN}','{"a":Infinity}'):
            with self.assertRaises(Invalid): load_json(s)
    def test_evidence(self):
        a=fixture(); a['appraisals']['novelty']['evidence_ids']=['missing']
        with self.assertRaises(Invalid): evaluate(a)
    def test_state_ema(self):
        a=fixture(); s=evaluate(a)['state']; b=next_event(fixture(novelty=0)); r=evaluate(b,s)
        self.assertAlmostEqual(r['state']['drives']['exploration'],s['drives']['exploration']*.65); self.assertEqual(s['step'],1); self.assertEqual(r['state']['step'],2)
    def test_replay(self):
        a=fixture(); s=evaluate(a)['state']; r=evaluate(a,s); self.assertEqual(r['status'],'duplicate'); self.assertEqual(r['state'],s)
        with self.assertRaises(Invalid): evaluate(fixture(novelty=.2),s)
    def test_risk_override(self):
        s=evaluate(fixture())['state']; r=evaluate(next_event(fixture(risk=.95,agency=1)),s); self.assertEqual(r['strategy'],'VERIFY'); self.assertEqual(r['effective_drives']['caution'],.95)
    def test_failure_replan(self): self.assertEqual(evaluate(fixture(failure=.9))['strategy'],'REPLAN')
    def test_method_reset(self):
        s=evaluate(fixture(failure=.9))['state']; r=evaluate(next_event(fixture(failure=0),method_id='m2'),s); self.assertEqual(r['state']['drives']['persistence'],r['raw_drives']['persistence'])
    def test_task_reset(self):
        s=evaluate(fixture())['state']; r=evaluate(next_event(fixture(novelty=.1),task_id='new'),s); self.assertEqual(r['state']['step'],1)
    def test_config_change(self):
        s=evaluate(fixture())['state']; c=dict(DEFAULT,alpha=.8)
        with self.assertRaises(Invalid): evaluate(next_event(fixture()),s,c)
    def test_progress(self): self.assertAlmostEqual(evaluate(fixture(progress=0))['raw_drives']['persistence'],evaluate(fixture())['raw_drives']['persistence']*.5)
    def test_closed(self):
        s=evaluate(fixture())['state']; r=evaluate(next_event(fixture(),event_type='task_end'),s); self.assertEqual(r['strategy'],'COMPLETE')
        with self.assertRaises(Invalid): evaluate(next_event(fixture(),event_id='e3'),r['state'])
    def test_neutral_preserves_state(self):
        s=evaluate(fixture())['state']; self.assertEqual(evaluate(next_event(fixture(risk=None)),s)['state'],s)
    def test_bad_state(self):
        s=evaluate(fixture())['state']; s['drives']['exploration']=2
        with self.assertRaises(Invalid): evaluate(next_event(fixture()),s)
    def test_cli(self):
        path=Path(__file__).with_name('run.py'); p=subprocess.run([sys.executable,str(path),'evaluate','--input','-'],input=json.dumps(fixture()),text=True,capture_output=True); self.assertEqual(p.returncode,0,p.stderr); self.assertEqual(json.loads(p.stdout)['strategy'],'EXPLORE')
        p=subprocess.run([sys.executable,str(path),'evaluate','--input','-'],input='{"a":NaN}',text=True,capture_output=True); self.assertEqual(p.returncode,2)

if __name__=='__main__': unittest.main()
