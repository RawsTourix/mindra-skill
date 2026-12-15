"""JSON CLI; caller owns state persistence. No implicit state writes."""
import argparse
import json
import sys
from pathlib import Path
from stimulus_engine import evaluate, load_json, Invalid

def read(path):
    if path == '-':
        return load_json(sys.stdin.read())
    return load_json(Path(path).read_text(encoding='utf-8'))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='command',required=True)
    cmd=sub.add_parser('evaluate'); cmd.add_argument('--input',required=True); cmd.add_argument('--config'); cmd.add_argument('--state')
    args=p.parse_args()
    try:
        config=read(args.config) if args.config else read(Path(__file__).resolve().parent.parent/'assets'/'default-config.json')
        result=evaluate(read(args.input),read(args.state) if args.state else None,config)
        print(json.dumps(result,ensure_ascii=True,allow_nan=False,sort_keys=True)); return 0
    except (Invalid,ValueError,TypeError,RecursionError) as exc:
        print(json.dumps({'status':'invalid','error':str(exc)},ensure_ascii=True),file=sys.stderr); return 2
    except OSError as exc:
        print(json.dumps({'status':'io_error','error':str(exc)},ensure_ascii=True),file=sys.stderr); return 3

if __name__=='__main__':
    sys.exit(main())
