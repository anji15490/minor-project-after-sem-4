import os


def ensure_output_directories(root_path=".."): 
    paths = [
        os.path.join(root_path, "Output", "Graphs"),
        os.path.join(root_path, "Output", "Reports"),
        os.path.join(root_path, "Output", "Predictions"),
    ]
    for path in paths:
        os.makedirs(path, exist_ok=True)


def format_currency(value):
    return f"${value:,.2f}"
