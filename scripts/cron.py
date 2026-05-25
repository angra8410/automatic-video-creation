import time
import subprocess
import os
from datetime import datetime

# --- CONFIGURATION ---
INTERVAL_HOURS = 4
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def run_job():
    """
    Triggers the autonomous ship.py script.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n[{timestamp}] ⏰ TRIGGERING AUTOMATED VIDEO PRODUCTION SEQUENCE...")
    
    # Use the absolute path to ensure it runs correctly regardless of working directory
    ship_script = os.path.join(PROJECT_ROOT, "scripts", "ship.py")
    
    try:
        # Running as a subprocess ensures a clean memory environment for each build
        # and prevents any internal script failures from killing this scheduler.
        subprocess.run(f"python \"{ship_script}\"", shell=True, check=True)
        
        finish_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{finish_time}] ✅ PRODUCTION COMPLETE. Next run in {INTERVAL_HOURS} hours.")
        
    except subprocess.CalledProcessError as e:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ❌ PRODUCTION FAILED: {e}")
        print(f"Waiting {INTERVAL_HOURS} hours to retry...")
    except Exception as e:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ⚠️ UNEXPECTED ERROR: {e}")

if __name__ == "__main__":
    print("--------------------------------------------------")
    print("🚀 AGENTIC.ARCH - AUTONOMOUS SCHEDULER ACTIVE")
    print(f"Target: 6 videos per day (Every {INTERVAL_HOURS} hours)")
    print("Status: Monitoring for trends...")
    print("--------------------------------------------------\n")

    # 1. First run immediately
    run_job()

    # 2. Infinite loop
    while True:
        # Calculate wait time in seconds
        wait_seconds = INTERVAL_HOURS * 60 * 60
        
        # Sleep until the next cycle
        time.sleep(wait_seconds)
        
        # Run the job again
        run_job()
