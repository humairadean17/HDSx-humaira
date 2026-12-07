# AI prompt: Translate the grouped R summary into a reusable pandas function.
def summarize_bmi(data):
    """Count participants and calculate mean BMI in each income and gender group."""
    summary = (
        data.groupby(["IncomeGroup", "Gender"], as_index=False)
        .agg(n=("BMI", "size"), mean_bmi=("BMI", "mean"))
    )
    summary["mean_bmi"] = summary["mean_bmi"].round(2)
    return summary
