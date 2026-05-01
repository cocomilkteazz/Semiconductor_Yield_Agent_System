from datetime import datetime

class ReasoningAgent:
    def __init__(self, yield_threshold=0.98):
        self.yield_threshold = yield_threshold

    def analyze_yield_drop(self, equipment_id, current_yield, sensor_data):
        print(f"[{datetime.now()}] ReasoningAgent: Analyzing Equipment {equipment_id}...")
        
        if current_yield < self.yield_threshold:
            # Simple inference logic: Correlate yield drop with sensor variance
            reason = "Unknown"
            if sensor_data.get('temp', 0) > 65:
                reason = "Thermal instability in Bonding Head"
            elif sensor_data.get('pressure', 0) < 1.2:
                reason = "Insufficient vacuum pressure in Pick-and-Place"
            
            return {
                "status": "CRITICAL",
                "root_cause": reason,
                "action": "Immediate inspection required"
            }
        return {"status": "NORMAL", "root_cause": None}

# Example usage logic inside the system loop
