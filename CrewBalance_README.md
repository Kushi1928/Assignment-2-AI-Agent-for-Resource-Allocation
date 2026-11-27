# CrewBalance: Engineer Allocation Assistant

A fictional-data prototype that checks weekly assignments across projects, flags over-capacity engineers, and suggests a possible work transfer for a manager to review. It never changes the plan automatically.

## Files

- `CrewBalance_20_Sample_Inputs.xlsx`: 20 allocation rows, engineer capacity and skill details, and a Read Me sheet.
- `CrewBalance_Allocations.csv`: the allocation sheet in runnable CSV format.
- `CrewBalance_Capacity.csv`: capacity and skill data used by the prototype.
- `allocation_agent_sample.py`: Python prototype using only the standard library.
- `CrewBalance_Sample_Output.txt`: example report produced from the sample input.
- `Assignment_2_Allocation_Workflow.svg`: workflow diagram.

## Run it

1. Install Python 3.9 or newer.
2. Keep the Python file and both CSV files together in one folder.
3. Open a terminal in that folder and run:

   ```bash
   python allocation_agent_sample.py
   ```

   On Windows, `py allocation_agent_sample.py` also works if the Python launcher is installed.
4. Review any suggested adjustments with the manager. The prototype does not edit assignments.

## Edit the sample

Edit the `Allocation Inputs` or `Engineer Capacity` sheet in Excel. To use edited inputs with the Python example, export those two sheets as CSV using the names `CrewBalance_Allocations.csv` and `CrewBalance_Capacity.csv`, replacing the sample CSV files. Keep the column headings unchanged.

## What the sample demonstrates

There are 20 fictional assignment records across five engineers and several projects for week 2026-W49. ENG-01 has 46 assigned hours against a 40-hour capacity, so the program flags the 6-hour overage. It proposes moving 6 lower-priority DRONE hours to ENG-04, who has the matching systems skill and 22 hours of spare capacity. The manager can approve, edit, or reject this suggestion.

Priority 1 means highest priority; larger numbers are lower priority. The prototype checks weekly totals, skills, and remaining capacity. It does not account for leave, dependencies, labor rules, or employee preferences.
