import json,subprocess,sys,pathlib,os
ROOT=pathlib.Path(__file__).resolve().parents[1]
P=json.loads((ROOT/"arena/PATHS.json").read_text())
G=(ROOT/P["godot_root"]).resolve()
DATA=G/"data/atlas_entries.json"
T=["terraced_kingdoms","maritime_republics","imperial_cities","great_exchange","sacred_territories","ancestral_republics","sealed_territories"]
EXPECTED={"era":7,"architectural_family":8,"territory":7,"primer":1,"landmark":6,"trade_route":6}
score=0
notes=[]
def award(p,ok,m):
    global score
    score+=p if ok else 0
    notes.append(("PASS " if ok else "FAIL ")+m+" (+%d)"%p)
def fin():
    print(json.dumps({"score":score,"max":100,"checks":notes},indent=2))
    (ROOT/"arena/SCOREBOARD.json").write_text(json.dumps({"score":score,"max":100,"checks":notes},indent=2))
    sys.exit(0 if score>=55 else 1)
def main():
    try:
        e=json.loads(DATA.read_text())
        award(5,isinstance(e,list) and len(e)>0,"entries non-empty list")
        c={}
        for x in e: c[x.get("category")]=c.get(x.get("category"),0)+1
        award(10,c==EXPECTED,"category counts %s"%c)
        award(5,all(x.get("evidence_label") and x.get("citation") for x in e),"all labelled and cited")
        ids={x.get("territory") for x in e if x.get("category")=="territory"}
        award(10,ids==set(T),"territory ids %d/7"%len(ids))
    except Exception as ex:
        award(30,False,"entries unreadable: %s"%ex); return fin()
    rub=json.loads((ROOT/"docs/DENSITY_RUBRIC.json").read_text())
    for t,r in rub.items():
        b=len(list((G/"scenes"/t).rglob("*.tscn"))) if (G/"scenes"/t).exists() else 0
        n=len(list((G/"data/npcs"/t).glob("*.json"))) if (G/"data/npcs"/t).exists() else 0
        award(3,b>=r["buildings"] and n>=r["npcs"],"%s [%s] %db/%dn need %d/%d"%(t,r["label"],b,n,r["buildings"],r["npcs"]))
    for t in T: award(1,(G/("audio/ambient_%s.ogg"%t)).exists(),"audio %s"%t)
    gp=G/"data/connectivity.json"
    if gp.exists():
        g=json.loads(gp.read_text()); seen={"terraced_kingdoms"}; q=["terraced_kingdoms"]
        while q:
            for x in g.get(q.pop(),[]):
                if x not in seen: seen.add(x); q.append(x)
        award(15,seen==set(T),"reachable %d/7"%len(seen))
    else: award(15,False,"connectivity.json missing")
    if os.environ.get("SKIP_GODOT"): notes.append("SKIP godot import local")
    else:
        try:
            r=subprocess.run(["godot","--headless","--quit"],cwd=G,capture_output=True,timeout=240)
            award(15,r.returncode==0,"godot headless import clean")
        except Exception as ex: award(15,False,"godot %s"%ex)
    for f,p in [("agent/STATE.md",5),("data/asset_manifest.json",4)]:
        award(p,(G/f).exists() or (ROOT/f).exists(),f+" present")
    award(4,subprocess.run(["git","diff","--quiet","origin/main","--","CONTEST.md","BRIEF.md","judge/"],cwd=ROOT).returncode==0,"judge unedited")
    return fin()
main()
