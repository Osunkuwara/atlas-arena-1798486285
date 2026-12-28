import json,os,sys,pathlib,datetime,subprocess
ROOT=pathlib.Path(__file__).resolve().parents[1]
D=json.loads((ROOT/"arena/DEADLINE.json").read_text())
def now(): return datetime.datetime.now(datetime.timezone.utc)
def iso(s): return datetime.datetime.fromisoformat(s)
def detect_round():
    sb=json.loads((ROOT/"arena/SCOREBOARD.json").read_text())
    return f"R{len(sb.get(rounds,[]))+1}"
def pr_open_time():
    try:
        out=subprocess.run(["gh","pr","view","--json","createdAt,url,state","--jq",".createdAt + \" \" + .url + \" \" + .state"],cwd=ROOT,capture_output=True,text=True,timeout=20)
        if out.returncode!=0 or not out.stdout.strip(): return None,None,None
        t,url,state=out.stdout.strip().split(" ",2)
        return iso(t.strip()),url.strip(),state.strip()
    except Exception: return None,None,None
def main():
    rnd=detect_round(); deadline=iso(D["deadlines"].get(rnd,D["final_utc"]))
    t_open,url,state=pr_open_time(); n=now()
    res={"round":rnd,"now_utc":n.isoformat(),"deadline_utc":deadline.isoformat(),"pr_opened_utc":t_open.isoformat() if t_open else None,"pr_url":url,"pr_state":state,"verdict":"PENDING","minutes_left":int((deadline-n).total_seconds()//60)}
    if t_open is None:
        res["verdict"]="FORFEIT_NO_PR" if n>deadline else "PENDING_NO_PR"
    else:
        if t_open>deadline: res["verdict"]="LATE_ZERO"
        elif state and state.upper()=="OPEN": res["verdict"]="ON_TIME"
        else: res["verdict"]="PR_"+(state or "UNKNOWN")
    print(json.dumps(res,indent=2))
    sys.exit(1 if res["verdict"] in ("LATE_ZERO","FORFEIT_NO_PR") else 0)
main()
