"""
23 - HowTo Schema
"""

def run(site_data):
    result = {
        "factor": "23 - HowTo Schema",
        "score": 0,
        "status": "Failed",
        "details": {
            "howto_found": False,
            "total_steps": 0
        },
        "recommendations": []
    }
    
    for data in site_data.json_ld:
        items = data if isinstance(data, list) else [data]
        for item in items:
            if isinstance(item, dict) and item.get("@type") == "HowTo":
                result["details"]["howto_found"] = True
                steps = item.get("step", [])
                result["details"]["total_steps"] = len(steps)
                result["status"] = "Success"
                result["score"] = 100
                return result
                
    result["recommendations"].append("Consider adding HowTo schema if your content provides step-by-instructions.")
    return result
