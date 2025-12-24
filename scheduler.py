from apscheduler.schedulers.background import BackgroundScheduler
from fetch_ai_events import fetch_events_from_ai
import time

scheduler = BackgroundScheduler()
scheduler.add_job(fetch_events_from_ai, 'interval', hours=24)  # update daily
scheduler.start()

print("Scheduler running... Press Ctrl+C to stop.")

try:
    while True:
        time.sleep(60)
except (KeyboardInterrupt, SystemExit):
    scheduler.shutdown()
