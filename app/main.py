from fastapi import FastAPI
from app.redis_cache import  get_cache,set_cache
from app.tasks import fetch_cloud_vms
from app.celery_app import celery_app
from celery.result import AsyncResult

app=FastAPI()


CACHE_KEY = "dashboard:overview"
# -------------------------------
# ❌ SLOW VERSION (no cache)
# -------------------------------

@app.get("/slow-dashboard")
def slow_dashboard():
    import time
    time.sleep(8)   # pretend DB query
    return {"source": "db", "total_vms": 100}


# -------------------------------
# ✅ REDIS CACHED VERSION
# -------------------------------
# see for 1st time it will be from db because cache key is not
# registered after this onwards will get data from cache so the
# application will be speed
@app.get("/cached-dashboard")
def cached_dashboard():
    cached = get_cache(CACHE_KEY)
    if cached:
        return {"source": "redis", "data": cached}

    # slow DB
    import time
    time.sleep(8)

    data = {"total_vms": 100, "active": 30}
    set_cache(CACHE_KEY, data, ttl=60)
    return {"source": "db", "data": data}


# -------------------------------
# 🚀 CELERY BACKGROUND VERSION
# -------------------------------

@app.post("/refresh-dashboard")
def refresh_dashboard():

    task = fetch_cloud_vms.delay()

    return {
        "message": "Dashboard refresh started",
        "task_id": task.id,
    }



@app.get("/dashboard-status/{task_id}")
def dashboard_status(task_id: str):
    # Ask->Celery:
    # is task => finished?  (AsyncResult(task_id))
    result = celery_app.AsyncResult(task_id)

    return {
        "status": result.status,
        "result": result.result if result.ready() else None,
    }
@app.post("/fetch-vms")
def trigger():
    task = fetch_cloud_vms.delay()
    return {"task_id": task.id}