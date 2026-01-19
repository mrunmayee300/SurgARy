import nibabel as nib
import matplotlib.pyplot as plt
import numpy as np

img = nib.load("BraTS20_Training_001_flair.nii.gz")
data = img.get_fdata()

slice_idx = data.shape[2] // 2

plt.imshow(data[:, :, slice_idx], cmap="gray")
plt.title("MRI Slice")
plt.axis("off")
plt.show()
