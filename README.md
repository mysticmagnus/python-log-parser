# Python Log Parser

A Python utility to parse log files and extract lines matching a specified regular expression pattern.

## Features

* Reads a source log file (`sample_test_run.log`).
* Uses a compiled regular expression (`re`) for efficient, case-insensitive searching.
* Searches for lines containing "ERROR" or "FAIL".
* Saves all matching lines to an `error_summary.txt`.

## How to Use

1.  Place your log file in the root directory and update the `LOG_FILE` variable in `parser.py`.
2.  Customize the `ERROR_PATTERN` in `parser.py` to search for different keywords.
3.  Run the script:

    ```bash
    python parser.py
    ```

4.  Check the `error_summary.txt` for your results.