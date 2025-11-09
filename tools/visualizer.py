import pandas as pd
import plotly.express as px
import plotly.io as pio
import base64
import os
from datetime import datetime

UPLOADS_DIR = os.path.join("uploads", "plots")
os.makedirs(UPLOADS_DIR, exist_ok=True)

def generate_chart_from_result(result: list, question: str):
    if not result or not isinstance(result, list) or not isinstance(result[0], dict):
        return {"error": "No valid data to visualize."}

    df = pd.DataFrame(result)
    if df.shape[1] < 2:
        return {"error": "Need at least two columns for chart visualization."}

    x_col = df.columns[0]
    y_cols = df.columns[1:]

    # Choose chart type
    if "date" in x_col.lower():
        fig = px.line(df, x=x_col, y=y_cols, title=question)
    elif len(y_cols) == 1:
        fig = px.bar(df, x=x_col, y=y_cols[0], title=question, text=y_cols[0])
    else:
        fig = px.bar(df, x=x_col, y=y_cols, title=question, barmode="group")

    fig.update_layout(
        xaxis_title=x_col,
        yaxis_title=", ".join(y_cols),
        template="plotly_white",
        height=500,
        width=800
    )

    # Save as PNG
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = os.path.join(UPLOADS_DIR, f"chart_{timestamp}.png")
    pio.write_image(fig, file_path, format="png", scale=2)

    # Convert to base64
    with open(file_path, "rb") as f:
        img_base64 = base64.b64encode(f.read()).decode("utf-8")

    return {"file_path": file_path, "base64": img_base64, "message": f"✅ Chart generated: {os.path.basename(file_path)}"}
