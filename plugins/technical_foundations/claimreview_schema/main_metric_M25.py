"""
25 - ClaimReview Schema
"""

def run(site_data):
    result = {
        "factor": "25 - ClaimReview Schema",
        "score": 0,
        "status": "Failed",
        "details": {
            "claimreview_found": False,
            "reviewed_claim": None
        },
        "recommendations": []
    }
    
    for data in site_data.json_ld:
        items = data if isinstance(data, list) else [data]
        for item in items:
            if isinstance(item, dict) and item.get("@type") == "ClaimReview":
                result["details"]["claimreview_found"] = True
                result["details"]["reviewed_claim"] = item.get("claimReviewed")
                result["status"] = "Success"
                result["score"] = 100
                return result
                
    result["recommendations"].append("Consider adding ClaimReview schema if your content fact-checks claims.")
    return result
