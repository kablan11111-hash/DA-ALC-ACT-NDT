# Doppler-Aware Adaptive Link Control (DA-ALC)

Emaddin A. Kablan — EE 5282, University of Texas at San Antonio.

This course project extends ACT-NDT Scenario 4 with a single-offset analytical Doppler SINR model and a constrained MCS/power optimizer. It is not waveform-level validation.

## Attribution and distribution
Upstream: Tonmoy Chakraborty and Brian Kelley, ACT-NDT, https://github.com/Tonmoy-C/ACT-NDT. The supplied archive identifies commit b58e9538993de7eea593472e6502a739fe6e06b6. Original attribution and README are preserved. The upstream archive contains no license file; do not publish or redistribute its code publicly without permission. Confirm permission for instructor sharing and repository access. No new license is asserted over upstream code.

## Setup (Windows PowerShell)
Extract the ZIP, open this folder in PyCharm, and select Python 3.11.9 or create a virtual environment:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```
The minimal dependency list is unpinned for installation compatibility; `requirements-upstream.txt` preserves the supplied upstream pins. Exact local installed versions were not independently captured. PyTorch CPU is sufficient. Scenario 4 uses rule-based ReAct/Reflexion proxies, not live LLM calls.

## Reproduce experiments (optional)
Run from this folder with the selected interpreter:

```powershell
.\.venv\Scripts\python.exe scenario4_mobility_blockage.py --episodes 150 --steps 100
.\.venv\Scripts\python.exe scenario4_doppler.py --episodes 150 --steps 100
.\.venv\Scripts\python.exe scenario4_doppler_adaptive.py --episodes 150 --steps 100
```
The original runner uses the modified PHY module with the original mobility penalty enabled by default; the pristine PHY is retained in `baseline_original/`. Outputs go to `results/`; supplied historical CSVs in `data/` are not overwritten. DQN pretraining occurs separately. Exact numerical reproduction is not guaranteed across dependency versions or hardware.

## Reproduce paper plots without new simulations
```powershell
.\.venv\Scripts\python.exe make_figures.py
```
This reads the archived adaptive CSV in `data/`, prints summary statistics and writes three PDFs to `figures/`. To plot a fresh run, explicitly replace the input CSV with the new results after backing up the archived file.

## Files and results
- `phy_models.py`: original kernels plus Doppler functions and optional fixed mobility penalty.
- `scenario4_mobility_blockage.py`: upstream baseline runner.
- `scenario4_doppler.py`: four-controller Doppler experiment.
- `scenario4_doppler_adaptive.py`: five-controller experiment including DA-ALC.
- `config.yaml`: supplied configuration, seed 42, nominal SNR 18 dB.
- `data/`: 600 original, 600 Doppler, 750 adaptive evaluation rows.
- `paper/`: final compiled paper supplied by the student.

Final archived DA-ALC averages: reward 53.20, throughput 54.32 Mbps, modeled BLER 12.85%. The 10% target remains unmet. Single configured seed, simplified channel and no matched ablation limit conclusions.

Packaging validation: Python syntax and archived CSV counts checked; no new simulation runs or fresh environment installation performed.
