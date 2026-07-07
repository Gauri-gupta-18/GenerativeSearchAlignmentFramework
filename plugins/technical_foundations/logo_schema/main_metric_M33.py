"""
33 - Logo Schema
"""

def run(site_data):
    result = {
        "factor": "33 - Logo Schema",
        "score": 0,
        "status": "Failed",
        "details": {
            "logo_found": False,
            "logo_url": None
        },
        "recommendations": []
    }
    
    for data in site_data.json_ld:
        items = data if isinstance(data, list) else [data]
        for item in items:
            if isinstance(item, dict) and item.get("@type") == "Organization":
                logo = item.get("logo")
                if logo:
                    result["details"]["logo_found"] = True
                    if isinstance(logo, dict):
                        result["details"]["logo_url"] = logo.get("url")
                    else:
                        result["details"]["logo_url"] = logo
                    result["status"] = "Success"
                    result["score"] = 100
                    return result
                
    result["recommendations"].append("Ensure your Organization schema includes a 'logo' property so search engines can display it in the Knowledge Panel.")
    return result
