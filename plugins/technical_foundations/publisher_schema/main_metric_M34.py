"""
34 - Publisher Schema
"""

def run(site_data):
    result = {
        "factor": "34 - Publisher Schema",
        "score": 0,
        "status": "Failed",
        "details": {
            "publisher_found": False,
            "publisher_name": None
        },
        "recommendations": []
    }
    
    for data in site_data.json_ld:
        items = data if isinstance(data, list) else [data]
        for item in items:
            if isinstance(item, dict):
                publisher = item.get("publisher")
                if publisher:
                    result["details"]["publisher_found"] = True
                    if isinstance(publisher, dict):
                        result["details"]["publisher_name"] = publisher.get("name")
                    result["status"] = "Success"
                    result["score"] = 100
                    return result
                
    result["recommendations"].append("Include the 'publisher' property in your Article or NewsArticle schema to establish authoritativeness.")
    return result
