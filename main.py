import argparse, json
from pathlib import Path
FILE=Path(__file__).with_name("gradebook.json")
def load():
    if not FILE.exists(): return []
    try: return json.loads(FILE.read_text(encoding="utf-8"))
    except (OSError,json.JSONDecodeError): raise SystemExit("Could not read gradebook.json.")
def save(rows): FILE.write_text(json.dumps(rows,indent=2),encoding="utf-8")
def main():
    p=argparse.ArgumentParser(description="Local sample gradebook")
    s=p.add_subparsers(dest="cmd",required=True)
    a=s.add_parser("add");a.add_argument("name");a.add_argument("mark",type=float)
    s.add_parser("list");s.add_parser("average")
    r=s.add_parser("remove");r.add_argument("number",type=int)
    x=p.parse_args();rows=load()
    if x.cmd=="add":
        if not 0<=x.mark<=100: print("Mark must be between 0 and 100.");return
        rows.append({"name":x.name,"mark":x.mark});save(rows);print("Saved mark for",x.name)
    elif x.cmd=="list":
        if not rows: print("No records yet.")
        for i,row in enumerate(rows,1): print(f"{i}. {row['name']} — {row['mark']}/100")
    elif x.cmd=="average":
        if rows: print(f"Class average: {sum(r['mark'] for r in rows)/len(rows):.2f}/100")
        else: print("No marks available.")
    else:
        if not 1<=x.number<=len(rows): print("Record number not found.");return
        removed=rows.pop(x.number-1);save(rows);print("Removed",removed["name"])
if __name__=="__main__": main()
