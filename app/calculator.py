def calculate_solar(monthly_bill):
    cost_per_unit = 8  # ₹ per unit
    monthly_units = monthly_bill / cost_per_unit

    system_size_kw = monthly_units / 120

    cost_per_kw = 50000
    total_cost = system_size_kw * cost_per_kw

    yearly_savings = monthly_bill * 12

    roi_years = total_cost / yearly_savings if yearly_savings else 0

    return {
        "system_size_kw": round(system_size_kw, 2),
        "estimated_cost": round(total_cost, 2),
        "yearly_savings": yearly_savings,
        "roi_years": round(roi_years, 2)
    }