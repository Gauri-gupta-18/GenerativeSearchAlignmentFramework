"""
24 - Dataset Schema
"""

def run(site_data):
    result = {
        "factor": "24 - Dataset Schema",
        "score": 0,
        "status": "Failed",
        "details": {
            "dataset_found": False,
            "dataset_name": None,
            "description": None,
            "creator": None,
            "license": None
        },
        "recommendations": []
    }
    
    for data in site_data.json_ld:
        items = data if isinstance(data, list) else [data]
        for item in items:
            if not isinstance(item, dict):
                continue
            schema_type = item.get("@type")
            is_dataset = False
            if isinstance(schema_type, list):
                is_dataset = "Dataset" in schema_type
            else:
                is_dataset = schema_type == "Dataset"
                
            if is_dataset:
                result["details"]["dataset_found"] = True
                result["details"]["dataset_name"] = item.get("name")
                result["details"]["description"] = item.get("description")
                
                creator = item.get("creator")
                if isinstance(creator, dict):
                    result["details"]["creator"] = creator.get("name")
                else:
                    result["details"]["creator"] = creator
                    
                result["details"]["license"] = item.get("license")
                
                result["status"] = "Success"
                result["score"] = 100
                return result
                
    result["recommendations"].append("Consider adding Dataset schema if your page provides tabular data or datasets.")
    return result
