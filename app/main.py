import os
import time

LOG_DIR = "/logs"
OUTPUT_FILE = "/logs/summary.log"

def process_logs():
    error_count = 0
    warning_count = 0
    for filename in os.listdir(LOG_DIR):
        if filename.endswith(".log"):
            with open(os.path.join(LOG_DIR, filename), "r") as f:
                for line in f:
                    if "ERROR" in line:
                        error_count += 1
                    elif "WARNING" in line:
                        warning_count += 1
    return error_count, warning_count

if __name__ == "__main__":
    print("Log monitoring service started...")
    while True:
        errors, warnings = process_logs()
        summary = f"Errors: {errors}, Warnings: {warnings}\n"
        print(summary, end="")
        with open(OUTPUT_FILE, "w") as f:
            f.write(summary)
        time.sleep(5)  # Check logs every 5 seconds

