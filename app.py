"""Check proposed browser actions against HTTPS origin allowlist and approval requirements."""
from urllib.parse import urlsplit

def run(data):
    hosts={h.casefold() for h in data.get('allowed_hosts',[])}; allowed={'navigate','read','click','type','submit','download'}; gated={'click','type','submit','download'}
    out=[]
    for a in data['actions']:
        u=urlsplit(a['url']); action=a['action']; ok=u.scheme=='https' and u.hostname in hosts and not u.username and not u.password and action in allowed
        out.append({'id':a['id'],'status':'denied' if not ok else 'approval_required' if action in gated and a.get('approved',False) is not True else 'allowed'})
    return out

if __name__ == '__main__':
    import argparse, json
    from pathlib import Path
    parser=argparse.ArgumentParser(description=__doc__ or 'JSON command line tool')
    parser.add_argument('input',nargs='?',default=str(Path(__file__).with_name('example.json')))
    args=parser.parse_args()
    print(json.dumps(run(json.loads(Path(args.input).read_text(encoding='utf-8'))),indent=2,ensure_ascii=False))
