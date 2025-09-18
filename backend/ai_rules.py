# ai_rules.py

def analyze_water(data):
    """
    Simple rules-based water analysis.
    data = {
        "turbidity": float,
        "chlorine": float,
        "coliform": bool,
        "pH": float
    }
    """
    turbidity = data.get("turbidity", 0)
    chlorine = data.get("chlorine", 0)
    coliform = data.get("coliform", False)
    pH = data.get("pH", 7)

    result = {"lab_test_needed": False, "message": "Water is okay."}

    # Simple rules
    if turbidity > 5 or chlorine < 0.2 or coliform:
        result["lab_test_needed"] = True
        result["message"] = "Lab test recommended! Water may be contaminated."

    if pH < 6.5 or pH > 8.5:
        result["lab_test_needed"] = True
        result["message"] += " pH out of safe range."

    return result
