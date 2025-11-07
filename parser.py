import os
import re

# --- CONFIGURATION ---
LOG_FILE = 'sample_test_run.log'
OUTPUT_FILE = 'error_summary.txt'

# Best practice: Compile your regex pattern once.
# This pattern says "find lines that contain 'ERROR' OR 'FAIL'"
# The re.IGNORECASE flag makes the search case-insensitive.
# This is more robust and faster than calling .lower() on every line.
ERROR_PATTERN = re.compile(r'ERROR|FAIL', re.IGNORECASE)

# ---------------------

def read_log_file(filepath):
    """
    Safely opens and reads a file, returning a list of its line.
    """
    # Check if the file exists first.
    if not os.path.exists(filepath):
        print(f"Error: File not found at {filepath}")
        return [] # Return an empty list to prevent crashes

    # 'with' block is the standard for file handling.
    # 'r' stands for 'read' mode.
    try:
        with open(filepath, 'r') as f:
            # Using readlines() for simplicity. For multi-GB files,
            # preference reading line-by-line in the parse function.
            return f.readlines()
    except Exception as e:
        print(f"Error reading file: {e}")
        return []

def parse_log_with_regex(lines_to_parse, pattern):
    """
    Parses a list of log lines using a compiled regex pattern.
    """
    found_lines = []

    for line in lines_to_parse:
        # re.search() scans the string for a match to the pattern.
        if pattern.search(line):
            found_lines.append(line.strip()) # .strip() cleans up whitespace.

    return found_lines

def write_summary_file(filepath, lines_to_write):
    """
    Writes a lisit of lines to a new text file.
    'w' mode means 'write' (it will overwrite the file if it exists).
    """
    try:
        with open(filepath, 'w') as f:
            for line in lines_to_write:
                f.write(line + '\n') # Write the line plus a newline
        print(f"Successfully saved summary to {filepath}")
    except Exception as e:
        print(f"Error writing summary file: {e}")

# --- Main execution block ---
if __name__ == '__main__':
    print(f"Opening log file: {LOG_FILE}")
    log_lines = read_log_file(LOG_FILE)

    if log_lines:
        print("Parsing for errors with regex...")
        errors = parse_log_with_regex(log_lines, ERROR_PATTERN)

        if errors:
            print(f"\nFound {len(errors)} matching lines.")
            write_summary_file(OUTPUT_FILE, errors)

            print("\n--- Error Summary ---")
            for error_line in errors:
                print(error_line)
        else:
                print("No matching lines found.")