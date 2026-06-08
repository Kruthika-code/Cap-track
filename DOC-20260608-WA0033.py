import json
import os
import datetime

DB_FILE = "shield_audit_log.json"

# Threat Intelligence Logic (AI/ML Simulation)
def assess_threat(threat_type, severity):
    if severity > 7:
        return "CRITICAL: Immediate Protocol Override Required"
    return "MONITOR: Logged for standard security review"

def load_audit():
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r") as f: return json.load(f)
        except: return {"security_logs": []}
    return {"security_logs": []}

def main():
    print("--- Shield: Cybersecurity & Entrepreneurial Threat Monitor ---")
    
    # 1. Strict Input Sequence
    name = input("Lead Analyst Name: ")
    org = input("Startup/Organization: ")
    threat_area = input("Threat Vector/Area (e.g., Phishing, Malware): ")
    severity = int(input("Severity Level (1-10): "))
    
    # 2. AI Assessment
    status = assess_threat(threat_area, severity)
    print(f"\n--- AI Security Assessment ---")
    print(f"Outcome: {status}")

    # 3. Database Update
    data = load_audit()
    log = {
        "timestamp": str(datetime.datetime.now()),
        "analyst": name,
        "org": org,
        "threat": threat_area,
        "severity": severity,
        "status": status
    }
    data["security_logs"].append(log)
    
    with open(DB_FILE, "w") as f: 
        json.dump(data, f, indent=4)
    print("\n✅ Security log saved to Shield database.")

    # 4. Fetch History
    if input("Fetch complete security audit log? (Yes/No): ").strip().lower() == 'yes':
        print("\n--- Audit History ---")
        for entry in data["security_logs"]:
            print(f"[{entry['timestamp']}] {entry['threat']} (Severity: {entry['severity']}) -> {entry['status']}")

if __name__ == "__main__":
    main()
