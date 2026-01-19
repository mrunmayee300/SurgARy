# SurgARy Lite – AI + XR Neurosurgery Companion (MVP)

SurgARy Lite is a research-grade AI + XR prototype that converts brain MRI scans into patient-specific 3D tumor models for immersive VR-based surgical rehearsal with risk-aware visualization.

## Key Features
- AI-based 3D brain tumor segmentation using MONAI (PyTorch)
- Conversion of MRI volumes into Unity-ready 3D meshes
- Immersive VR rehearsal environment built in Unity (OpenXR)
- Risk-aware visualization based on spatial proximity to critical regions
- Edge-ready, privacy-preserving design

## Architecture
MRI (BraTS) → AI Segmentation → 3D Mesh → Unity VR → Risk Visualization

## Dataset
This project uses the publicly available **BraTS (Brain Tumor Segmentation)** dataset via Kaggle mirror.
All data is anonymized and used strictly for research and non-clinical purposes.
Raw medical data is not included in this repository.

## Tech Stack
- Python, PyTorch, MONAI
- Unity 2022 LTS, XR Interaction Toolkit, OpenXR
- 3D mesh processing (marching cubes)

