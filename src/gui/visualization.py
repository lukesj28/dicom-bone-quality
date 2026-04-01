import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

ax_fig = None
ax_slider = None
ax_sagittal_line = None
ax_coronal_line = None

cor_fig = None
cor_slider = None
cor_axial_line = None
cor_sagittal_line = None

sag_fig = None
sag_slider = None
sag_axial_line = None
sag_coronal_line = None


"""
Displays the Axial, Coronal, and Sagittal views of the vertebrae.

Param:
    3D Array - One containing the original pixel data
               and the other containing the defined ROI

Return:
    None
"""
def get_axial_fig(masked_volume):
    global ax_fig
    global ax_slider
    global ax_sagittal_line
    global ax_coronal_line

    ax_fig, ax = plt.subplots(figsize = (2, 2))
    plt.subplots_adjust(bottom = 0.25)
    axial_index = 0

    # Display initial slice
    axial_plot = ax.imshow(masked_volume[:, :, axial_index] , cmap = 'gray')
    ax.set_title('Axial(XY) View')

    # Display slider with the value corresponding to the slice number
    ax_slider_plt = plt.axes([0.2, 0.1, 0.6, 0.03], facecolor = 'lightgoldenrodyellow')
    ax_slider = Slider(ax_slider_plt, 'Slice', 0, masked_volume.shape[2] - 1, valinit = axial_index, valstep = 1)

    # Add crosshair lines to indicate the current element of the other views
    ax_coronal_line = ax.axhline(y = masked_volume.shape[1] // 2, color = 'r', linestyle = '-', linewidth = 1)
    ax_sagittal_line = ax.axvline(x = masked_volume.shape[0] // 2, color = 'g', linestyle = '-', linewidth = 1)

    # Update the figures accordingly when the slider is updated
    def update(val):
        # Update index value and plot data
        idx = int(ax_slider.val)
        axial_plot.set_data(masked_volume[:, :, idx])

        # Update crosshair line for sagittal and coronal figures
        sag_axial_line.set_ydata([ax_slider.val])
        sag_fig.canvas.draw_idle()

        cor_axial_line.set_ydata([ax_slider.val])
        cor_fig.canvas.draw_idle()

        # Update figure
        ax_fig.canvas.draw_idle()

    ax_slider.on_changed(update)

    ax_fig.slider = ax_slider

    return ax_fig

def get_coronal_fig(masked_volume):
    global cor_fig
    global cor_slider
    global cor_axial_line
    global cor_sagittal_line

    cor_fig, ax = plt.subplots(figsize = (2, 2))
    plt.subplots_adjust(bottom = 0.25)
    coronal_index = masked_volume.shape[1] // 2

    # Display initial slice
    coronal_plot = ax.imshow(masked_volume[coronal_index, :, :].T, cmap = 'gray')
    ax.set_title('Coronal(XZ) View')

    # Display slider with the value corresponding to the slice number
    cor_slider_plt = plt.axes([0.2, 0.1, 0.6, 0.03], facecolor = 'lightgoldenrodyellow')
    cor_slider = Slider(cor_slider_plt, 'Slice', 0, masked_volume.shape[1] - 1, valinit = coronal_index, valstep = 1)

    # Add crosshair lines to indicate the current element of the other views
    cor_axial_line = ax.axhline(y = 0, color = 'b', linestyle = '-', linewidth = 1)
    cor_sagittal_line = ax.axvline(x = masked_volume.shape[0] // 2, color = 'g', linestyle='-', linewidth = 1)

    # Update the figures accordingly when the slider is updated
    def update(val):
        # Update index value and plot data
        idx = int(cor_slider.val)
        coronal_plot.set_data(masked_volume[idx, :, :].T)

        # Update crosshair line for sagittal and axial figures
        sag_coronal_line.set_xdata([cor_slider.val])
        sag_fig.canvas.draw_idle()

        ax_coronal_line.set_ydata([cor_slider.val])
        ax_fig.canvas.draw_idle()

        # Update figure
        cor_fig.canvas.draw_idle()

    cor_slider.on_changed(update)

    cor_fig.slider = cor_slider

    return cor_fig

def get_sagittal_fig(masked_volume):
    global sag_fig
    global sag_slider
    global sag_axial_line
    global sag_coronal_line

    sag_fig, ax = plt.subplots(figsize = (2, 2))
    plt.subplots_adjust(bottom=0.25)
    sagittal_index = masked_volume.shape[0] // 2

    # Display initial slice
    sagittal_plot = ax.imshow(masked_volume[:, sagittal_index, :].T, cmap = 'gray')
    ax.set_title('Sagittal(YZ) View')

    # Display slider with the value corresponding to the slice number
    sag_slider_plt = plt.axes([0.2, 0.1, 0.6, 0.03], facecolor = 'lightgoldenrodyellow')
    sag_slider = Slider(sag_slider_plt, 'Slice', 0, masked_volume.shape[0] - 1, valinit = sagittal_index, valstep = 1)

    # Add crosshair lines
    sag_axial_line = ax.axhline(y = 0, color = 'b', linestyle = '-', linewidth = 1)
    sag_coronal_line = ax.axvline(x = masked_volume.shape[1] // 2, color='r', linestyle = '-', linewidth = 1)

    # Update the figures accordingly when the slider is updated
    def update(val):
        # Update index value and plot data
        idx = int(sag_slider.val)
        sagittal_plot.set_data(masked_volume[:, idx, :].T)

        # Update crosshair line for axial and coronal figures
        ax_sagittal_line.set_xdata([sag_slider.val])
        ax_fig.canvas.draw_idle()

        cor_sagittal_line.set_xdata([sag_slider.val])
        cor_fig.canvas.draw_idle()

        # Update figure
        sag_fig.canvas.draw_idle()

    sag_slider.on_changed(update)

    sag_fig.slider = sag_slider

    return sag_fig


def draw_plot(frame, fig):

    # Clear previous widgets to display a new one
    for widget in frame.winfo_children():
        widget.destroy()

    # Display/draw plot
    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(anchor = 'center', fill = 'both', expand = True)
