"""
32 - WebPage Schema
"""

def run(site_data):
    result = {
        "factor": "32 - WebPage Schema",
        "score": 0,
        "status": "Failed",
        "details": {
            "webpage_schema_found": False,
            "page_name": None
        },
        "recommendations": []
    }
    
    for data in site_data.json_ld:
        items = data if isinstance(data, list) else [data]
        for item in items:
            if isinstance(item, dict) and item.get("@type") == "WebPage":
                result["details"]["webpage_schema_found"] = True
                result["details"]["page_name"] = item.get("name")
                result["status"] = "Success"
                result["score"] = 100
                return result
                
    result["recommendations"].append("Consider adding WebPage schema to provide more context about the specific page's purpose and contents.")
    return result
