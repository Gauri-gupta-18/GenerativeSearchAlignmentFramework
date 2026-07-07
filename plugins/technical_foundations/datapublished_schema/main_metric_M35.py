"""
35 - Date Published & Modified
"""

def run(site_data):
    result = {
        "factor": "35 - Date Published & Modified",
        "score": 0,
        "status": "Failed",
        "details": {
            "date_published": None,
            "date_modified": None
        },
        "recommendations": []
    }
    
    for data in site_data.json_ld:
        items = data if isinstance(data, list) else [data]
        for item in items:
            if isinstance(item, dict):
                pub_date = item.get("datePublished")
                mod_date = item.get("dateModified")
                
                if pub_date:
                    result["details"]["date_published"] = pub_date
                if mod_date:
                    result["details"]["date_modified"] = mod_date
                    
                if pub_date or mod_date:
                    result["status"] = "Success"
                    result["score"] = 100
                    return result
                
    result["recommendations"].append("Include 'datePublished' and 'dateModified' in your schema to help search engines understand content freshness.")
    return result
