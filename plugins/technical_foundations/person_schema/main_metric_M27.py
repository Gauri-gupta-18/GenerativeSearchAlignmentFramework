"""
27 - Person Schema
"""

def run(site_data):
    result = {
        "factor": "27 - Person Schema",
        "score": 0,
        "status": "Failed",
        "details": {
            "person_schema_found": False,
            "person_name": None
        },
        "recommendations": []
    }
    
    for data in site_data.json_ld:
        items = data if isinstance(data, list) else [data]
        for item in items:
            if isinstance(item, dict) and item.get("@type") == "Person":
                result["details"]["person_schema_found"] = True
                result["details"]["person_name"] = item.get("name")
                result["status"] = "Success"
                result["score"] = 100
                return result
                
    result["recommendations"].append("Consider adding Person schema if the page is about a specific individual or author.")
    return result
