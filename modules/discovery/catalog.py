import json
from pathlib import Path
def discover(d):
    q=d.get("query","")
    if not isinstance(q,str) or len(q)>200: raise ValueError("invalid query")
    rows=json.loads(Path(__file__).with_name("catalog.json").read_text())
    return {"services":[r for r in rows if q.casefold() in json.dumps(r).casefold()],"mode":"planned capabilities; no live services"}
