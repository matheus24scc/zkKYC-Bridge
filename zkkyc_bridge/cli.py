import argparse, json, sys
from zkkyc_bridge import core

def main(argv=None):
    p = argparse.ArgumentParser(prog="zkKYC-Bridge", description="Commitment/verify conceitual de KYC.")
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("commit"); c.add_argument("json", help="JSON de atributos (ou '-' p/ stdin)")
    v = sub.add_parser("verify"); v.add_argument("proof", help="arquivo JSON do proof")
    args = p.parse_args(argv)
    if args.cmd == "commit":
        raw = args.json if args.json != "-" else sys.stdin.read()
        attrs = json.loads(raw)
        commitment, proof = core.commit(attrs)
        print("commitment:", commitment)
        print("proof:", json.dumps(proof))
    else:
        proof = json.load(open(args.proof))
        print("VERIFY", "PASS" if core.verify(proof) else "FAIL")
    return 0
