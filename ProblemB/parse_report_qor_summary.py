import re
from collections import defaultdict

'''
data = """
Timing
---------------------------------------------------------------------------
Context                                 WNS            TNS            NVE
---------------------------------------------------------------------------
Design             (Setup)            -0.41       -1026.84           6103

Design             (Hold)             -0.08        -438.33           6400
---------------------------------------------------------------------------
"""
'''
with open("report_qor_summary.rpt", "r") as f:
  lines = f.readlines()

data = "".join(lines)

# Initialize nested dictionary
timing_dict = defaultdict(dict)

# Extract lines with Setup and Hold
lines = data.splitlines()
for line in lines:
    if "(Setup)" in line or "(Hold)" in line:
        parts = line.split()
        mode = parts[1].strip("()")  # Setup or Hold
        wns, tns, nve = parts[2:]
        timing_dict[mode]["WNS"] = float(wns)
        timing_dict[mode]["TNS"] = float(tns)
        timing_dict[mode]["NVE"] = int(nve)

# Convert defaultdict to regular dict if needed
timing_dict = dict(timing_dict)

# print(timing_dict)
cmd.result = timing_dict["Setup"]["TNS"]

