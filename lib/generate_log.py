# lib/generate_log.py

from datetime import datetime
import os


def generate_log(data):
    """
    Generates a timestamped log file from a list of log entries.

    Args:
        data (list): A list of log entry strings.

    Returns:
        str: The name of the generated log file.

    Raises:
        ValueError: If data is not a list.
    """

    # STEP 1: Validate input
    if not isinstance(data, list):
        raise ValueError("Input data must be a list")

    # STEP 2: Generate filename with today's date
    today = datetime.now().strftime("%Y%m%d")
    filename = f"log_{today}.txt"

    # STEP 3: Write log entries to file
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # STEP 4: Print confirmation message
    print(f"Log written to {filename}")

    # IMPORTANT: Return filename for testing
    return filename
