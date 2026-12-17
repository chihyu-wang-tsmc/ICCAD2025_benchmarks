set testcase testcase2
set outputDefFile cadb_0000_beta_${testcase}.def
set outputVFile cadb_0000_beta_${testcase}.v 
# revise the following costs constants with ${testcase}_weight
set alpha 17
set beta 0.000001
set gamma 1
set_host_options -max_cores 16

open_lib ./SNPSDesign.nlib
read_verilog -library SNPSDesign.nlib -top top $outputVFile
read_def $outputDefFile

### Remove default corner/modes/scenarios Begin ###
remove_corner -all
remove_modes -all
remove_scenarios -all
### Remove default corner/modes/scenarios End ###

### MCMM setup Begin ###
set cornerNames [list cold.BC.corner cold.WC.corner norm.BC.corner]
foreach cornerName $cornerNames {
  create_corner $cornerName
}

set modeNames [list cold.BC.mode norm.BC.mode]
foreach modeName $modeNames {
  create_mode $modeName
}

create_scenario -name cold.BC -mode cold.BC.mode -corner cold.BC.corner
set_scenario_status cold.BC -setup false -hold false -leakage_power true -dynamic_power true -max_transition true -max_capacitance true -min_capacitance false -cell_em false -signal_em false -glitch_power false -ir_drop false -si_noise false -thermal false -active true
set_process_number 1
set_voltage 0.85
set_temperature -40
set_parasitic_parameters -early_spec cold.BC -late_spec cold.BC
current_scenario cold.BC
read_sdc ${testcase}.sdc

create_scenario -name cold.WC -mode cold.BC.mode -corner cold.WC.corner
set_scenario_status cold.WC -setup true -hold false -leakage_power true -dynamic_power true -max_transition true -max_capacitance true -min_capacitance false -cell_em false -signal_em false -glitch_power false -ir_drop false -si_noise false -thermal false -active true
set_process_number 1
set_voltage 0.85
set_temperature -40
set_parasitic_parameters -early_spec cold.WC -late_spec cold.WC
current_scenario cold.WC
read_sdc ${testcase}.sdc

create_scenario -name norm.BC -mode norm.BC.mode -corner norm.BC.corner
set_scenario_status norm.BC -setup true -hold false -leakage_power true -dynamic_power true -max_transition true -max_capacitance true -min_capacitance false -cell_em false -signal_em false -glitch_power false -ir_drop false -si_noise false -thermal false -active true
set_process_number 1
set_voltage 0.85
set_temperature 25
set_parasitic_parameters -early_spec norm.BC -late_spec norm.BC
current_scenario norm.BC
read_sdc ${testcase}.sdc

current_scenario cold.WC
### MCMM setup End ###

### Routing direction setup Begin ###
set_attribute -objects [get_layers M1] -name routing_direction -value vertical
set_attribute -objects [get_layers M2] -name routing_direction -value horizontal
set_attribute -objects [get_layers M3] -name routing_direction -value vertical
set_attribute -objects [get_layers M4] -name routing_direction -value horizontal
set_attribute -objects [get_layers M5] -name routing_direction -value vertical
set_attribute -objects [get_layers M6] -name routing_direction -value horizontal
set_attribute -objects [get_layers M7] -name routing_direction -value vertical
set_attribute -objects [get_layers M8] -name routing_direction -value horizontal
set_attribute -objects [get_layers M9] -name routing_direction -value vertical
set_attribute -objects [get_layers MRDL] -name routing_direction -value horizontal
### Routing direction setup End ### 

create_rde
update_timing -full

### Ready ###


# Sanity check
## Check legality -overlap, on_site
## Check legality on usequential cell overlap and on_site violations
## Check comb cells
## Check comb cell number and connections are not changed
## Check logic
## Check functional equivalence between testcase input and contestants' output
## Get timing violation
redirect -file report_qor_summary.rpt { report_qor -summary -significant_digits 10 -nosplit }
## Parse TNS from report_qor -summary
set tns [py_eval -file parse_report_qor_summary.py]



## Get area of each ff
foreach_in_collection ff [get_cells -hierarchical -physical_context -f is_sequential] {
  set name [get_attribute $ff full_name]
  set area [get_attribute $ff area]
  dict set ffAreaDict $name $area
}

## Get cell power of each ff
redirect -file report_power.rpt { report_power -cell_power [get_cells -hierarchical -physical_context -f is_sequential] -nosplit -significant_digits 10 }
## Parse power from report_power
set ffPowerDictList [py_eval -file parse_report_power.py]

if {[llength $ffPowerDictList] == [dict size $ffAreaDict] } {
  puts "equal"
} else {
  puts "not equal"
  puts "Length of ffPowerDictList: [llength $ffPowerDictList]"
  puts "Length of ffAreaDict: [dict size $ffAreaDict]"
  set success 0
}

# Initial Score
set tnsScore 0
set powerScore 0
set areaScore 0
set tnsScore [expr $alpha * abs($tns)]

for {set i 0} {$i < [llength $ffPowerDictList]} {incr i} {
  set ffPowerDict [lindex $ffPowerDictList $i]
  set ffName [dict get $ffPowerDict "Cell Name"]
  set ffPower [dict get $ffPowerDict "Total Power"]
  set ffArea [dict get $ffAreaDict $ffName]
  set powerScore [expr $powerScore + $beta * $ffPower]
  set areaScore [expr $areaScore + $gamma * $ffArea]
  #puts "name: $ffName\npower: $ffPower\narea: $ffArea\n"
  #
}

set score [expr $tnsScore + $powerScore + $areaScore]

puts "Weighted TNS Score: $tnsScore"
puts "Weighted Power Score: $powerScore"
puts "Weighted Area Score: $areaScore"
puts "Weighted Initial Score: $score"


exit
