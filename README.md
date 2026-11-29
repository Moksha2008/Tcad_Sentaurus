# ec2l104-tcad

A collection of Sentaurus TCAD files relating to my work on the **EC2L104 – Introduction to EDA Tools** course at IIT Bhubaneswar.

The experiments involve building a 65 nm node STI n-MOSFET, studying its electrical behaviour, and post-processing the exported TCAD data using Python.

## Experiments

### E1: Structure

Opened the SDE description of the 65 nm STI n-MOSFET and ran the structure node. The `.cmd` file was saved, and the doping concentration was visualised with region boundaries shown. The vertex count was noted from the log.

### E2: Specification Check

Horizontal (8 nm below the surface) and vertical (mid-channel) cutlines were exported. Channel length and peak channel doping were extracted and compared against the specification figure.

### E3: Equilibrium Analysis

Along the horizontal cutline, electron and hole densities, potential, space charge, electric field, and electron/hole mobility were examined at equilibrium.

### E4: Mesh Study

The `IdVg` node was run without interface refinement, and with interface refinement at 1 nm and 0.3 nm. The three transfer curves were overlaid, the change in `I_D` at `V_GS` = 3 V was calculated, and the converged mesh was identified.

### E5: Transfer Characteristics

`I_D` against `V_G` was simulated at `V_DS` = 0.05 V and 0.4 V. The data was exported and plotted using Python in linear and logarithmic form. Threshold voltage (by linear extrapolation) and subthreshold slope were extracted.

### E6: Output Characteristics

`V_GS` was added as a Workbench parameter to simulate `I_D` against `V_DS` at gate voltages of 0.3, 0.6, 0.9 and 1.5 V. Python and `np.gradient` were used to determine output conductance, and output resistance in saturation was also found out.

### E7: Physics Check

The transfer characteristic was re-run with `Enormal` removed, and again with `HighFieldSaturation` removed. The three curves were overlaid, and the role of each mobility model was analysed.

### E8: Breakdown

The breakdown node was run to find the drain voltage at which `I_D` reaches 10⁻⁶ A/µm. Impact ionization was plotted at the last converged bias to locate where the device breaks down.

### E9: Bulk Terminal

A bulk contact was added along the bottom of the substrate in SDE, with a matching electrode at 0 V. The breakdown simulation was repeated and the new breakdown voltage was compared with E8.

### E10: Parameter Variation

Gate oxide thickness and fixed oxide charge at the SiO₂/Si interface were varied using values derived from the roll number. `I_D,ON`, `I_D,OFF`, `V_TH` and breakdown voltage were tabulated, and the trends were explained using device physics. `I_D`–`V_DS` and `I_D`–`V_GS` curves were plotted using Python with the variations superimposed.

## Software

- Synopsys Sentaurus TCAD (SDE, SDevice, Workbench, Visual)
- Python
- NumPy
- Matplotlib
- Pandas
- Git / GitHub
