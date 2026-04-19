def generate_proposal(data):
    size = data["system_size_kw"]
    cost = data["estimated_cost"]
    savings = data["yearly_savings"]
    roi = data["roi_years"]

    return f"""
🌞 Solar Installation Proposal

System Size: {size} kW
Estimated Cost: ₹{cost}
Yearly Savings: ₹{savings}
ROI: {roi} years

Benefits:
- Reduce electricity bills significantly
- Clean and renewable energy source
- Low maintenance cost

Environmental Impact:
- Reduces carbon footprint
- Promotes sustainable energy

Recommendation:
This solar system is suitable based on your usage and ensures long-term savings.
"""