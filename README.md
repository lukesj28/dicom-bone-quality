# Patient-Specific Bone Quality Assessment

A desktop application that evaluates bone quality from CT scans to support fracture risk assessment and surgical planning. The tool addresses limitations of traditional DEXA scans by providing 3D volumetric analysis that distinguishes between trabecular and cortical bone and derives patient-specific mechanical properties.

## Overview

The application loads DICOM files from a CT scan, segments the vertebral bone from surrounding soft tissue, and computes the following mechanical properties:

| Property | Unit |
|---|---|
| Volumetric Bone Mineral Density (vBMD) | mg/mm³ |
| Compressive Modulus | MPa |
| Ultimate Compressive Strength | MPa |
| Compressive Yield Strength | MPa |
| Tensile Yield Strength | MPa |
| Yield Strain | % |

Results are displayed alongside three orthogonal views of the segmented bone (Axial, Coronal, Sagittal), each with an interactive slice slider.

## Setup

**Requirements:** Python 3.x

```bash
pip install -r requirements.txt
```

> `tkinter` is included with Python and does not need to be installed separately.

## Usage

1. Launch the application:
   ```bash
   python main.py
   ```

2. Click **Upload File** in the top menu bar.

3. Select the folder containing the DICOM files (`.dcm`) from your CT scan.

4. The application will automatically segment the bone and display:
   - **Center** — Axial (XY) view
   - **Left top** — Coronal (XZ) view
   - **Left bottom** — Sagittal (YZ) view
   - **Right panel** — Calculated mechanical properties

5. Use the slider below each view to scroll through slices. The crosshair lines in each view update to reflect the current position in the other two planes.

## Project Structure

```
├── main.py                          # Entry point
├── requirements.txt
├── data/                            # DICOM data (not tracked in git)
└── src/
    ├── analysis/
    │   ├── bone_analysis.py         # DICOM loading and bone segmentation
    │   └── property_extraction.py   # Mechanical property calculations
    └── gui/
        ├── app.py                   # Main window and workflow
        └── visualization.py         # Orthogonal slice viewers
```

## Tests

```bash
python -m pytest tests/
```
