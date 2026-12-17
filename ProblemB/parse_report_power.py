'''
with open("report_power.rpt", "r") as f:
    lines = f.readlines()

# print("".join(lines))

import re

#data = """
#bar3__18_bar3__107_bar3__123_bar3__264                 1.74e+07               2.69e+05               1.77e+07 ( 98.5%)               3.98e+06               2.16e+07
#bar3__19_bar3__108_bar3__124_bar3__265                 2.10e+07               3.10e+05               2.13e+07 ( 98.6%)               4.10e+06               2.54e+07
#"""

data = "".join(lines)

pattern = re.compile(
    r"(?P<Cell_Name>\S+)\s+"
    r"(?P<Cell_Internal_Power>\d+\.\d+e[+-]?\d+)\s+"
    r"(?P<Driven_Net_Switching_Power>\d+\.\d+e[+-]?\d+)\s+"
    r"(?P<Total_Dynamic_Power>\d+\.\d+e[+-]?\d+)\s+\(\s*(?P<Internal_Dynamic_Ratio>\d+\.\d+)%\)\s+"
    r"(?P<Cell_Leakage_Power>\d+\.\d+e[+-]?\d+)\s+"
    r"(?P<Total_Power>\d+\.\d+e[+-]?\d+)"
)

results = []
for match in pattern.finditer(data):
    results.append({
        "Cell Name": match.group("Cell_Name"),
        "Cell Internal Power": float(match.group("Cell_Internal_Power")),
        "Driven Net Switching Power": float(match.group("Driven_Net_Switching_Power")),
        "Total Dynamic Power": float(match.group("Total_Dynamic_Power")),
        "Internal/Dynamic Ratio (%)": float(match.group("Internal_Dynamic_Ratio")),
        "Cell Leakage Power": float(match.group("Cell_Leakage_Power")),
        "Total Power": float(match.group("Total_Power")),
    })

# Example: print the parsed results
#for entry in results:
#    print(entry)
cmd.result = results
'''

import re
"""Parse power report to extract cell power data"""
results = []

try:
    with open("report_power.rpt", "r") as f:
        lines = f.readlines()
    
    # Flag to track when we're in the data section
    in_data_section = False
    
    for line in lines:
        line = line.strip()
        
        # Skip empty lines and header information
        if (not line or 
            line.startswith('*') or
            line.startswith('Report :') or
            line.startswith('Design :') or
            line.startswith('Version:') or
            line.startswith('Date   :') or
            line.startswith('Information:') or
            line.startswith('Infomation:') or  # Note: typo in original report
            line.startswith('Warning:') or
            line.startswith('Note -') or
            line.startswith('Mode:') or
            line.startswith('Corner:') or
            line.startswith('Scenario:') or
            line.startswith('Voltage') or
            line.startswith('Temperature') or
            line.startswith('Capacitance') or
            line.startswith('Time Unit') or
            line.startswith('Dynamic Power') or
            line.startswith('Leakage Power') or
            line.startswith('Switched supply') or
            line.startswith('scaling for') or
            line.startswith('Supply nets:') or
            line.startswith('VDD') or
            line.startswith('VSS') or
            'probability' in line):
            continue
        
        # Check if we've reached the data section header
        if line.startswith('Cell Name') and 'Internal Power' in line:
            in_data_section = True
            continue
        
        # Check if we've reached the separator line
        if line.startswith('-') and len(line) > 50:
            continue
        
        # Only process lines in the data section
        if not in_data_section:
            continue
        
        # Skip lines that are clearly not cell data
        if ('limit' in line and 'exceeded' in line) or line.startswith('Note -'):
            continue
        
        # More flexible regex pattern to handle various line formats
        # This pattern looks for: cell_name + 6 or 7 numeric values in scientific notation
        pattern = r'^(\S+(?:/\S+)*)\s+(\d+\.\d+e[+-]?\d+)\s+(\d+\.\d+e[+-]?\d+)\s+(\d+\.\d+e[+-]?\d+)\s+\(\s*(\d+\.\d+)%\)\s+(\d+\.\d+e[+-]?\d+)\s+(\d+\.\d+e[+-]?\d+)(?:\s+.*)?$'
        
        match = re.match(pattern, line)
        if match:
            try:
                cell_name = match.group(1)
                internal_power = float(match.group(2))
                switching_power = float(match.group(3))
                total_dynamic_power = float(match.group(4))
                internal_dynamic_ratio = float(match.group(5))
                leakage_power = float(match.group(6))
                total_power = float(match.group(7))
                
                results.append({
                    "Cell Name": cell_name,
                    "Cell Internal Power": internal_power,
                    "Driven Net Switching Power": switching_power,
                    "Total Dynamic Power": total_dynamic_power,
                    "Internal/Dynamic Ratio (%)": internal_dynamic_ratio,
                    "Cell Leakage Power": leakage_power,
                    "Total Power": total_power,
                })
            except (ValueError, IndexError) as e:
                print(f"Error parsing line: {line[:50]}... - {e}")
                continue
        else:
            # Debug: print lines that don't match for investigation
            if len(line) > 10 and not line.startswith('Warning') and not line.startswith('Information'):
                print(f"Unmatched line: {line[:100]}...")
    
    print(f"Successfully parsed {len(results)} cell entries from power report")
    cmd.result = results
    
except Exception as e:
    print(f"Error parsing power report: {e}")
    cmd.result = []

