import os
import numpy as np
import pydicom as dicom
from skimage.filters import gaussian
from skimage.segmentation import clear_border
from skimage.morphology import remove_small_objects, remove_small_holes, binary_closing, disk
from skimage.measure import label

'''
Reads and processes DICOM slices

Param:
    string - path to CT folder

Returns:
    3D array of the slices with pixels converted to Hounsfield Units(HU) values
'''
def load_dicom(dicom_path):

    dicom_files = [os.path.join(dicom_path, f) for f in os.listdir(dicom_path) if f.endswith('.dcm')]
    slices = [dicom.dcmread(file) for file in dicom_files]
    slices = sorted(slices, key=lambda x: int(x.InstanceNumber))

    # Convert to a 3D numpy array
    if slices:

        # Gets dimensions from the slices
        rows, cols = slices[0].pixel_array.shape
        num_slices = len(slices)

        # Retrieves and stores the pixel data of each slice in a 3D array
        # and converts them to its Hounsfield Units(HU)
        sorted_slices = np.zeros((rows, cols, num_slices), dtype=slices[0].pixel_array.dtype)
        HU_slices = np.zeros_like(sorted_slices, dtype=np.float32)

        for i, slice in enumerate(slices):
            sorted_slices[:, :, i] = slice.pixel_array

            rescale_slope = slice.RescaleSlope
            rescale_intercept = slice.RescaleIntercept

            HU_slices[:, :, i] = sorted_slices[:, :, i] * rescale_slope + rescale_intercept

        return HU_slices

    else:
        print("No DICOM files found in the directory.")
        return None

'''
Segments the hard tissue from the surrounding soft tissues

Param:
    3D array of the slices - pixels converted to HU values

Returns:
    3D array of the segmented slices
'''
def segment_hard_tissue(HU_slices):
    # Lower threshold value of the bone (Manually determined and optimized)
    threshold = 150
    segmented_slices = []

    for i in range(HU_slices.shape[2]):

        # Reduces noise through smoothing
        smoothed = gaussian(HU_slices[:, :, i], sigma=1)

        # Segments the hard tissue through binary imaging
        binary_image = smoothed > threshold

        # Closes any small gaps between pixels for refining
        closed = binary_closing(binary_image, footprint=disk(2))

        # Fills any existing holes within the trabecular area
        filled = remove_small_holes(binary_image, area_threshold = 1000)

        # Clears any objects around the border
        cleared = clear_border(filled)

        segmented_slices.append(cleared)

    return np.stack(segmented_slices, axis=2)

'''
Isolates the vertebrae from undesired bone tissues

Param:
    3D array of the segmented slices

Returns:
    3D array of the isolated and refined vertebrae
'''
def segment_bone(segmented_slices):

    # Clusters and groups the slices in a 3D space
    labeled_slices, num_features = label(segmented_slices, return_num=True, connectivity=3)

    # Remove small objects based on volume size
    c6_c7_segment = remove_small_objects(labeled_slices, min_size = 50000)

    # Fill existing holes within the vertebrae
    filled = remove_small_holes(c6_c7_segment.astype(bool), area_threshold = 20000)

    return filled

'''
Converts the HU array to its volumetric BMD and calculates the overall average

Param:
    3D array of the HU values

Returns:
    average vBMD
'''
def get_avg_trbclr_bmd(HU_slices, segmented_slices, cal_slope = 0.8, cal_intercept = 50, threshold = 400):

    # Apply mask
    masked_HU = HU_slices * segmented_slices

    # Calculate vBMD of pixels of the masked slices
    BMD_arr = masked_HU[segmented_slices > 0]*cal_slope + cal_intercept

    trabecular_bmd = BMD_arr[BMD_arr < threshold]

    #  Calculate average
    avg_trabecular_bmd = np.mean(trabecular_bmd)

    return avg_trabecular_bmd / 1000


def get_average_cortical_bmd(HU_slices, segmented_slices, cal_slope=0.8, cal_intercept=50, threshold=400):
    # Apply mask
    masked_HU = HU_slices * segmented_slices

    # Calculate vBMD of pixels of the masked slices
    BMD_arr = masked_HU[segmented_slices > 0] * cal_slope + cal_intercept

    cortical_bmd = BMD_arr[BMD_arr >= threshold]

    #  Calculate average
    avg_cortical_bmd = np.mean(cortical_bmd)

    return avg_cortical_bmd / 1000
