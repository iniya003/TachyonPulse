import os, time, json, asyncio
from fastapi import FastAPI
app = FastAPI()
leak = []

@app.get("/health")
async def health(): return {"pid": os.getpid()}

@app.get("/blocker")
async def blocker():
    time.sleep(0.05)  # blocks event loop
    return {"blocked_ms": 50}

@app.get("/cpu")
async def cpu():
    sum(i*i for i in range(2_000_000)); return {"ok": 1}

@app.get("/json")
async def big_json():
    json.loads(json.dumps(list(range(300000)))); return {"ok": 1}

@app.get("/leak")
async def leak_ep():
    leak.append(bytearray(1_000_000)); return {"leaked_mb": len(leak)}

@app.get("/slow")
async def slow():
    await asyncio.sleep(0.2); return {"ok": 1}
