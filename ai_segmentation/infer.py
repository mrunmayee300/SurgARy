import torch
import monai
from monai.transforms import (
    Compose, LoadImaged, EnsureChannelFirstd,
    ScaleIntensityd, ToTensord
)
from monai.networks.nets import UNet
import nibabel as nib
import numpy as np

device = "cuda" if torch.cuda.is_available() else "cpu"

# Load MRI
data_dict = {"image": "BraTS20_Training_001_flair.nii.gz"}

transforms = Compose([
    LoadImaged(keys=["image"]),
    EnsureChannelFirstd(keys=["image"]),
    ScaleIntensityd(keys=["image"]),
    ToTensord(keys=["image"]),
])

data = transforms(data_dict)
image = data["image"].unsqueeze(0).to(device)

# Define UNet
model = UNet(
    spatial_dims=3,
    in_channels=1,
    out_channels=2,
    channels=(16, 32, 64, 128),
    strides=(2, 2, 2),
).to(device)

model.eval()

with torch.no_grad():
    output = model(image)
    pred = torch.argmax(output, dim=1).cpu().numpy()[0]

# Save segmentation
seg_img = nib.Nifti1Image(pred.astype(np.uint8), affine=np.eye(4))
nib.save(seg_img, "tumor_segmentation.nii.gz")

print("Segmentation saved.")
