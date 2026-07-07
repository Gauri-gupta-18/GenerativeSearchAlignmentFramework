"""
28 - Speakable Schema
"""

def run(site_data):
    result = {
        "factor": "28 - Speakable Schema",
        "score": 0,
        "status": "Failed",
        "details": {
            "speakable_found": False,
            "css_selectors": []
        },
        "recommendations": []
    }
    
    for data in site_data.json_ld:
        items = data if isinstance(data, list) else [data]
        for item in items:
            if isinstance(item, dict) and item.get("@type") == "SpeakableSpecification":
                result["details"]["speakable_found"] = True
                selectors = item.get("cssSelector", [])
                if isinstance(selectors, str):
                    selectors = [selectors]
                result["details"]["css_selectors"] = selectors
                result["status"] = "Success"
                result["score"] = 100
                return result
                
    result["recommendations"].append("Consider adding Speakable schema for sections of the page that are suitable for TTS playback.")
    return result
