"""Check proposed browser actions against HTTPS origin allowlist and approval requirements."""
from urllib.parse import urlsplit

def run(data):
    hosts={h.casefold() for h in data.get('allowed_hosts',[])}; allowed={'navigate','read','click','type','submit','download'}; gated={'click','type','submit','download'}
    out=[]
    for a in data['actions']:
        action=a['action']; raw=a['url']; ok=False
        if isinstance(raw,str) and not any(ord(c)<=32 or ord(c)==127 or c=='\\' for c in raw):
            try:
                u=urlsplit(raw)
                port=u.port  # Validate explicit port syntax and range.
                ok=(u.scheme=='https' and u.hostname in hosts and u.username is None
                    and u.password is None and not u.netloc.endswith(':') and action in allowed)
            except ValueError:
                pass
        out.append({'id':a['id'],'status':'denied' if not ok else 'approval_required' if action in gated and a.get('approved',False) is not True else 'allowed'})
    return out

if __name__ == '__main__':
    import argparse, json
    from pathlib import Path
    parser=argparse.ArgumentParser(description=__doc__ or 'JSON command line tool')
    parser.add_argument('input',nargs='?',default=str(Path(__file__).with_name('example.json')))
    args=parser.parse_args()
    print(json.dumps(run(json.loads(Path(args.input).read_text(encoding='utf-8'))),indent=2,ensure_ascii=False))
