"""
====================================================
Project : Healthcare Network Automation
Module  : BGP Neighbor Validation
Client  : UnitedHealth Group
Author  : Bajjuri Madhuri
====================================================
"""

bgp_neighbors = [
    {"neighbor": "10.10.10.1", "state": "Established"},
    {"neighbor": "10.10.10.2", "state": "Established"},
    {"neighbor": "10.10.10.3", "state": "Idle"},
]

print("=" * 50)
print("BGP Neighbor Validation Report")
print("=" * 50)

healthy = 0
failed = 0

for neighbor in bgp_neighbors:

    if neighbor["state"] == "Established":

        print(f"✅ {neighbor['neighbor']} --> UP")
        healthy += 1

    else:

        print(f"❌ {neighbor['neighbor']} --> DOWN")
        failed += 1

print("\nSummary")
print("-" * 50)
print(f"Healthy Neighbors : {healthy}")
print(f"Failed Neighbors  : {failed}")