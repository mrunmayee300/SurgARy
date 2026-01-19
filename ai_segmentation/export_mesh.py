import nibabel as nib
import numpy as np
from skimage import measure
import trimesh

seg = nib.load("tumor_segmentation.nii.gz").get_fdata()

verts, faces, _, _ = measure.marching_cubes(seg, level=0.5)

mesh = trimesh.Trimesh(vertices=verts, faces=faces)
mesh.export("tumor_mesh.obj")

print("3D tumor mesh exported.")
