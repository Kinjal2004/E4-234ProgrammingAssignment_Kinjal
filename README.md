# PSA Project – Setup and Execution

## 1. Project and Environment Structure

Keep the virtual environment and project directory as siblings:

```text
PSA_project/
│
├── venv/
│
├── NR_Solver/
│   ├── data/
│   ├── loadflow/
│   ├── reference_results/
│   ├── validate.py
│   ├── requirements.txt
│   └── generate_reference.m
│
├── GUI/
│   ├── main.py
│   └── ...
│
└── ...
```

Open a terminal in `PSA_project/`.

## 2. Set Up the Python Environment

Python 3.12 is required.

### macOS

Create and activate the environment:

```bash
python3.12 -m venv venv
source venv/bin/activate
```

### Windows (PowerShell)

Create and activate the environment:

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
```

If script execution is blocked:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## 3. Install Dependencies

With the environment activated, navigate to the solver directory:

```bash
python -m pip install -r requirements.txt
```

## 4. Run the GUI Application

From the `E4:243_project_Kinjal/` root directory, execute:

```bash
python3.12 GUI/main.py
```

On Windows, if `python3.12` is not recognised, use:

```powershell
py -3.12 GUI/main.py
```

### Loading MATPOWER Example Cases

1. Launch the GUI application.
2. Open the **File** menu.
3. Select the option to open/import a MATPOWER case.
4. Browse to the `NR_Solver/data/` directory.
5. Select an example MATPOWER `.m` file, such as:
   - `case14.m`
   - `case30.m`
   - `case57.m`
   - `case118.m`
6. Open the selected file to load the network into the application.

The single-line diagram and corresponding network data will be populated from the imported MATPOWER case.

## 5. Run Validation and Benchmarking

Execute the following command from inside `NR_Solver/`:

```bash
python validate.py data/case14.m data/case30.m data/case57.m data/case118.m --reference-dir reference_results --tol 1e-8 --max-iter 20 --runs 10
```

Arguments:

- `--reference-dir`: Directory containing MATPOWER reference results.
- `--tol`: Newton–Raphson convergence tolerance.
- `--max-iter`: Maximum number of iterations.
- `--runs`: Number of benchmark repetitions per test case.

Generate the MATPOWER reference JSON files using `generate_reference.m` before running validation.

## 6. Output Files

Both files are generated inside `NR_Solver/`.

| File | Contents |
|---|---|
| `validation_report.txt` | Numerical validation, MATPOWER comparison, performance benchmarks and acceptance status. |
| `nrlf_results.txt` | Bus voltages, angles, power injections, generator input data, branch power flows, system losses and mismatch history. |

The validation summary is also displayed in the terminal.