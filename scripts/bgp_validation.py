"""
=====================================================
Project : Healthcare Network Automation
Client  : UnitedHealth Group
Module  : BGP Neighbor Validation
Author  : Bajjuri Madhuri
=====================================================
"""

bgp_neighbors = [
    {"neighbor": "10.1.1.1", "status": "Established"},
    {"neighbor": "10.1.1.2", "status": "Established"},
    {"neighbor": "10.1.1.3", "status": "Idle"},
    {"neighbor": "10.1.1.4", "status": "Active"}
]

healthy = 0
failed = 0

print("=" * 60)
print("BGP Neighbor Health Report")
print("=" * 60)

for neighbor in bgp_neighbors:

    if neighbor["status"] == "Established":

        print(f"✅ {neighbor['neighbor']} : UP")
        healthy += 1

    else:

        print(f"❌ {neighbor['neighbor']} : {neighbor['status']}")
        failed += 1

print("\nSummary")
print("-" * 60)
print(f"Healthy Neighbors : {healthy}")
print(f"Failed Neighbors  : {failed}")