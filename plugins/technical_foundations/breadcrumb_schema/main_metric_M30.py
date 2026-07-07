"""
30 - Breadcrumb Schema
"""

def run(site_data):
    result = {
        "factor": "30 - Breadcrumb Schema",
        "score": 0,
        "status": "Failed",
        "details": {
            "breadcrumb_found": False,
            "total_items": 0
        },
        "recommendations": []
    }
    
    for data in site_data.json_ld:
        items = data if isinstance(data, list) else [data]
        for item in items:
            if isinstance(item, dict) and item.get("@type") == "BreadcrumbList":
                result["details"]["breadcrumb_found"] = True
                items_list = item.get("itemListElement", [])
                result["details"]["total_items"] = len(items_list)
                result["status"] = "Success"
                result["score"] = 100
                return result
                
    result["recommendations"].append("Add BreadcrumbList schema to improve site navigation in search results.")
    return result
