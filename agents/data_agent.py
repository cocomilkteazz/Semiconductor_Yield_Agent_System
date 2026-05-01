import os
import time
import pandas as pd
from datetime import datetime

class DataPerceptionAgent:
    def __init__(self, log_dir, db_connection=None):
        self.log_dir = log_dir
        self.processed_files = set()

    def fetch_logs(self):
        # Simulated FTP Download logic
        print(f"[{datetime.now()}] DataAgent: Scanning for new equipment logs...")
        files = [f for f in os.listdir(self.log_dir) if f.endswith('.csv')]
        return files

    def parse_log(self, filename):
        filepath = os.path.join(self.log_dir, filename)
        df = pd.read_csv(filepath)
        print(f"DataAgent: Parsed {len(df)} records from {filename}")
        # In a real scenario, this would save to the DB (YieldRecord model)
        return df

    def run(self):
        while True:
            new_files = self.fetch_logs()
            for f in new_files:
                if f not in self.processed_files:
                    self.parse_log(f)
                    self.processed_files.add(f)
            time.sleep(10)

if __name__ == "__main__":
    agent = DataPerceptionAgent(log_dir="../logs_mock")
    agent.run()
