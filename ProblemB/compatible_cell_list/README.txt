# Compatible Cell Library Reference

## Overview

This directory contains reference documentation for flip-flop cell compatibility matrices used in the ICCAD'25 CAD Contest: "Power and Timing Optimization Using Multibit Flip-Flop". These files provide contestants with validated compatibility relationships between single-bit and multibit flip-flop cells available in the contest technology library.

## File Descriptions

### banking_compatible.rpt.txt
Contains a comprehensive mapping of single-bit flip-flop cells and their corresponding **COMPATIBLE** multibit flip-flop counterparts. This file serves as a reference for contestants implementing banking operations (combining multiple single-bit flip-flops into multibit flip-flops).

**Format:**
```
Single bit Lib cell               Compatibility       Multi bit Lib cell                                     Details
----------------------------------------------------------------------------------------------------------------------
<single_bit_cell_name>            COMPATIBLE          <multibit_cell_name_1>
                                                      <multibit_cell_name_2>
                                                      ...
```

### debanking_compatible.rpt.txt
Provides the inverse relationship, documenting multibit flip-flop cells and their corresponding **COMPATIBLE** single-bit flip-flop alternatives. This file assists contestants in implementing debanking operations (splitting multibit flip-flops into individual single-bit flip-flops).

**Format:**
```
Multi bit Lib cell                Compatibility       Single bit Lib cell                                    Details
----------------------------------------------------------------------------------------------------------------------
<multibit_cell_name>              COMPATIBLE          <single_bit_cell_name_1>
                                                      <single_bit_cell_name_2>
                                                      ...
```

## Usage Guidelines

### For Banking Operations
When performing `create_multibit` operations, contestants may reference `banking_compatible.rpt.txt` to identify validated multibit flip-flop targets that are functionally equivalent to their single-bit sources. The compatibility ensures proper electrical characteristics, timing behavior, and pin functionality.

### For Debanking Operations  
When performing `split_multibit` operations, contestants may consult `debanking_compatible.rpt.txt` to select appropriate single-bit flip-flop cells that maintain functional equivalence with the source multibit flip-flop.

### Timing and Power Considerations
All listed compatibility relationships have been validated for functional correctness. However, contestants should consider that different cell choices within the compatible set may yield varying timing, power, and area characteristics. Strategic selection of compatible cells can significantly impact optimization results.

## Important Notes and Disclaimers

### Reference Nature of Compatibility Lists
These compatibility files are provided as **reference materials** to assist contestants in their optimization efforts. The listed relationships represent a subset of validated compatibility mappings that have been extensively characterized and verified for the contest technology library.

### Scope of Compatibility
**Important:** These compatibility lists should be understood as **representative examples** rather than exhaustive constraints. The contest evaluation framework is designed to validate functional equivalence through comprehensive analysis of cell characteristics, pin functionality, and electrical behavior. Contestants are not limited to perform optimizations only based on the combinations explicitly enumerated in these reference files.

### Advanced Optimization Strategies
Experienced contestants may identify additional valid banking and debanking opportunities through careful analysis of the provided technology libraries (LEF/DEF files) given different condition. The contest evaluation system will validate the correctness of any functionally equivalent transformations, regardless of whether they appear in these reference lists.

### Validation Framework
All submitted solutions undergo rigorous validation using Synopsys Fusion Compiler and Formality to ensure:
- Functional equivalence of all flip-flop transformations
- Preservation of clock domain integrity  
- Maintenance of scan chain connectivity (where applicable)
- Compliance with placement and timing constraints

The evaluation framework is comprehensive enough to assess the validity of optimization decisions beyond those explicitly documented in these compatibility references.
---
**ICCAD'25 CAD Contest Committee**  
*Power and Timing Optimization Using Multibit Flip-Flop*