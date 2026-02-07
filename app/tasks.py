import time
from .celery_app import celery_app

# Registers background job.
# converts function into background job. => @celery_app.task(bind=True, name="app.tasks.fetch_cloud_vms")
# • bind=True = allows progress / retries
# • name= = unique global identifier
@celery_app.task(bind=True, name="app.tasks.fetch_cloud_vms")
def fetch_cloud_vms(self):
    print("Fetching cloud VMs...")
    time.sleep(10)
    return {
        "status": "done",
        "total": 120,
        "running": 80,
        "stopped": 40,
    }

