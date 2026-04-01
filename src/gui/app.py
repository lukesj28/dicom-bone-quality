import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from src.gui.visualization import get_axial_fig, get_coronal_fig, get_sagittal_fig, draw_plot
from src.analysis.bone_analysis import load_dicom, segment_hard_tissue, segment_bone, get_avg_trbclr_bmd
from src.analysis.property_extraction import get_pash, get_pwet, get_compMod, get_ultiCompStr, get_compYieldSTR, get_tensYieldStr, get_yieldStrain

axial_frame = None
coronal_frame = None
sagittal_frame = None

lbl_vBMD = None
lbl_compMod = None
lbl_ult_Comp_str = None
lbl_comp_yld_str = None
lbl_tens_yld_str = None
lbl_yield_strain = None


"""
Allows user to navigate and upload a folder containing DICOM files.
If the folder contains the required files, it processes the dicom
and displays the bone structure in 3 planar views(Axial, Coronal, and Sagittal)
including an analysis result showing the measured properties(i.e average bone mineral density).

Param:
    None

Return:
    None
"""
def select_folder_and_load():
    """
    Opens a dialog to select a folder and loads DICOM files from it.
    """
    path = filedialog.askdirectory(title="Select Folder Containing DICOM Files")

    if path:
        try:
            # Load the slices into a 3D array (volume)
            dicom_HU_slices = load_dicom(path)

            if dicom_HU_slices is not None:

                # Define ROI and isolate vertebrae
                segmented_slices = segment_hard_tissue(dicom_HU_slices)
                refined = segment_bone(segmented_slices)

                # Apply mask to isolate vertebrae
                masked_volume = dicom_HU_slices * refined

                # Display each of the views(axial, coronal, sagittal) into the view frames
                draw_plot(axial_frame, get_axial_fig(masked_volume))
                draw_plot(coronal_frame, get_coronal_fig(masked_volume))
                draw_plot(sagittal_frame, get_sagittal_fig(masked_volume))

                # Extract Bone Properties
                vBMD = get_avg_trbclr_bmd(dicom_HU_slices, refined)
                pash = get_pash(vBMD)
                pwet = get_pwet(pash)
                comp_modulus = get_compMod(pwet)
                ult_comp_str = get_ultiCompStr(vBMD)
                comp_yield_str = get_compYieldSTR(vBMD)
                tens_yield_str = get_tensYieldStr(pwet)
                yield_strain = get_yieldStrain(vBMD)

                # Display measurements in the analysis frame
                show_analysis(vBMD, comp_modulus, ult_comp_str, comp_yield_str, tens_yield_str, yield_strain)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to load or process DICOM files:\n{e}")

"""
Displays the different mechanical properties(calculated) of the bone including
average Bone Mineral Density, Compressive Modulus, Ultimate Compressive Strength
and Tensile Strength.

Param:
    vBMD(float): average bone mineral density
    comp_modulus(float): Cmpressive Modulus
    ult_comp_str(float): Ultimate Compressive Strength
    comp_yield_str(float): Compressive Yield Strength
    tens_yield_str(float): Tensile Yield Strength
    yield_strain(float): Yield Strain

Return:
    None
"""
def show_analysis(vBMD, comp_modulus, ult_comp_str, comp_yield_str, tens_yield_str, yield_strain):
    lbl_vBMD.config(text = f"Average BMD - {vBMD:.2f} mg/mm^3")

    lbl_compMod.config(text = f"Compressive Modulus - {comp_modulus:.2f} MPa")

    lbl_ult_Comp_str.config(text = f"Ultimate Compressive Strength - {ult_comp_str:.2f} MPa")

    lbl_comp_yld_str.config(text = f"Compressive Yield Strength - {comp_yield_str:.2f} MPa")

    lbl_tens_yld_str.config(text = f"Tensile Yield Strength - {tens_yield_str:.2f} MPa")

    lbl_yield_strain.config(text = f"Yield Strain - {yield_strain:.2f}%")


def launch():
    global axial_frame, coronal_frame, sagittal_frame
    global lbl_vBMD, lbl_compMod, lbl_ult_Comp_str, lbl_comp_yld_str, lbl_tens_yld_str, lbl_yield_strain

    window = tk.Tk()
    window.title("Patient-Specific Bone Quality Assessment")
    window.minsize(width = 1200, height = 800)

    menu_frame = tk.Frame(window, height = 20, borderwidth = 1, relief = tk.RAISED, bg = "lightgray")
    menu_frame.pack(anchor = "n", expand = False, fill = "x", side = "top")

    # Upload button
    upload_button = ttk.Button(menu_frame, text="Upload File", command = select_folder_and_load)
    upload_button.pack(side = "left", anchor="nw", padx = 5)

    # Main frame
    main_frame = tk.Frame(window)
    main_frame.pack(expand = True, fill = "both", padx = 20, pady = 20)

    # Three-columnn Lay-out
    main_frame.grid_columnconfigure(0, weight=1)  # Left frame will take up less space (small width)
    main_frame.grid_columnconfigure(1, weight=3)  # Mid frame will take up more space (larger width)
    main_frame.grid_columnconfigure(2, weight=1)  # Right frame will take up less space (small width)
    main_frame.grid_rowconfigure(0, weight=1)

    left_frame = tk.Frame(main_frame)
    left_frame.grid(row=0, column=0, padx=10, pady=10, sticky="nswe")

    mid_frame = tk.Frame(main_frame)
    mid_frame.grid(row=0, column=1, padx=10, pady=10, sticky="nswe")

    right_frame = tk.Frame(main_frame)
    right_frame.grid(row=0, column=2, padx=10, pady=10, sticky="nswe")

    # Mid Frame - Axial View
    axial_frame = tk.Frame(mid_frame, borderwidth = 2, relief = tk.RIDGE, width = 300, height = 600)
    axial_frame.pack(expand = True, fill = "both", padx = 5, pady = 5)

    # Left Frame - Sagittal and Coronal View
    coronal_frame = tk.Frame(left_frame, borderwidth = 2, relief = tk.RIDGE, width = 300, height = 200)
    coronal_frame.pack(expand = True, fill = "both", padx = 5, pady = 5)

    sagittal_frame = tk.Frame(left_frame, borderwidth=2, relief = tk.RIDGE, width = 300, height = 200)
    sagittal_frame.pack(expand = True, fill = "both", padx = 5, pady = 5)

    # Right Frame - Contains the results from the bone analysis
    feedback_frame = tk.Frame(right_frame, borderwidth = 2, relief = "raised", width = 100, height = 600)
    feedback_frame.pack(expand = True, fill = "both", padx = 5, pady = 5)
    analysis_lbl = tk.Label(feedback_frame, text = "Analysis Results", font = ("Playfair Display", 20))
    analysis_lbl.pack(anchor = 'nw', padx = 10, pady = 10)
    lbl_vBMD = tk.Label(feedback_frame, text = "Average BMD -", font = ("Playfair Display", 12))
    lbl_vBMD.pack(anchor = 'w', padx = 20, pady = 20)
    lbl_compMod = tk.Label(feedback_frame, text = "Compressive Modulus -", font = ("Playfair Display", 12))
    lbl_compMod.pack(anchor = 'w', padx = 20, pady = 20)
    lbl_ult_Comp_str = tk.Label(feedback_frame, text = "Ultimate Compressive Strength -", font = ("Playfair Display", 12))
    lbl_ult_Comp_str.pack(anchor = 'w', padx = 20, pady = 20)
    lbl_comp_yld_str = tk.Label(feedback_frame, text = "Compressive Yield Strength -", font = ("Playfair Display", 12))
    lbl_comp_yld_str.pack(anchor = 'w', padx = 20, pady = 20)
    lbl_tens_yld_str = tk.Label(feedback_frame, text = "Tensile Yield Strength -", font = ("Playfair Display", 12))
    lbl_tens_yld_str.pack(anchor = 'w', padx = 20, pady = 20)
    lbl_yield_strain = tk.Label(feedback_frame, text = "Yield Strain -", font = ("Playfair Display", 12))
    lbl_yield_strain.pack(anchor = 'w', padx = 20, pady = 20)

    window.mainloop()
