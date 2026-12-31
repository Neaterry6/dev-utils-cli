
import argparse, sys
from .core import *
def main(argv=None):
    ap=argparse.ArgumentParser(prog="dev-utils-cli",description="Everyday dev utilities: JSON/YAML, hash, UUID, passwords, encode/decode, cron")
    sub=ap.add_subparsers(dest="cmd",required=True)
    for name in ("json","json-min","yaml"):
        p=sub.add_parser(name); p.add_argument("text",nargs="?",help="Text or omit to read stdin")
    h=sub.add_parser("hash"); h.add_argument("text"); h.add_argument("--algo",default="sha256")
    sub.add_parser("uuid")
    pw=sub.add_parser("password"); pw.add_argument("--length",type=int,default=20)
    for name in ("encode","decode"):
        p=sub.add_parser(name); p.add_argument("text"); p.add_argument("--kind",choices=["base64","url","hex"],default="base64")
    c=sub.add_parser("cron"); c.add_argument("expr",help='e.g. "0 9 * * 1"')
    a=ap.parse_args(argv)
    try:
        if a.cmd in ("json","json-min","yaml"):
            text=a.text if a.text is not None else sys.stdin.read()
            print({"json":format_json,"json-min":minify_json,"yaml":format_yaml}[a.cmd](text))
        elif a.cmd=="hash": print(hash_text(a.text,a.algo))
        elif a.cmd=="uuid": print(gen_uuid())
        elif a.cmd=="password": print(gen_password(a.length))
        elif a.cmd=="encode": print(encode(a.text,a.kind))
        elif a.cmd=="decode": print(decode(a.text,a.kind))
        elif a.cmd=="cron": print(explain_cron(a.expr))
    except Exception as e:
        print(f"error: {e}",file=sys.stderr); return 1
    return 0
if __name__=="__main__": raise SystemExit(main())
