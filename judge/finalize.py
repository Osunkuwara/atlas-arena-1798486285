import json,pathlib,subprocess,sys,datetime
ROOT=pathlib.Path(__file__).resolve().parents[1]
D=json.loads((ROOT/"arena/DEADLINE.json").read_text())
final=datetime.datetime.fromisoformat(D["final_utc"])
now=datetime.datetime.now(datetime.timezone.utc)
if now<final:
    print(json.dumps({"status":"NOT_READY","final_utc":D["final_utc"],"now":now.isoformat()})); sys.exit(0)
sb=json.loads((ROOT/"arena/SCOREBOARD.json").read_text())
tot=sb.get("totals",{}); winner=max(tot,key=tot.get) if tot else None
print(json.dumps({"status":"FINALIZE","totals":tot,"winner":winner,"final_utc":D["final_utc"],"now":now.isoformat()},indent=2))
