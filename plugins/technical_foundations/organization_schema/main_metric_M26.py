"""
26 - Organization Schema
"""

def run(site_data):
    result = {
        "factor": "26 - Organization Schema",
        "score": 0,
        "status": "Failed",
        "details": {
            "organization_found": False,
            "organization_name": None,
            "logo": None,
            "sameAs_links": []
        },
        "recommendations": []
    }
    
    for data in site_data.json_ld:
        items = data if isinstance(data, list) else [data]
        for item in items:
            if not isinstance(item, dict):
                continue
            schema_type = item.get("@type")
            is_organization = False
            if isinstance(schema_type, list):
                is_organization = "Organization" in schema_type
            else:
                is_organization = schema_type == "Organization"
                
            if is_organization:
                result["details"]["organization_found"] = True
                result["details"]["organization_name"] = item.get("name")
                result["details"]["logo"] = item.get("logo")
                result["details"]["sameAs_links"] = item.get("sameAs", [])
                
                result["status"] = "Success"
                result["score"] = 100
                return result
                
    result["recommendations"].append("Add Organization schema to help search engines understand your brand.")
    return result
