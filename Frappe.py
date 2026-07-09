from redis import Redis
from rq import Queue
import time

redis_conn = Redis(host="localhost", port=6379)
queue = Queue(connection=redis_conn)

def generate_report(report_name):
    print(f"Generating report: {report_name}")
    time.sleep(10)   # Simulate heavy processing
    print("Report generated successfully.")

job = queue.enqueue(generate_report, "Monthly Sales Report")

print(f"Job ID: {job.id}")
print("Report generation has been queued.")