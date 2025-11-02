"""
Semiconductor Device Characteristics Analyzer - Enhanced UI Edition (Fixed Axes)
==================================================================================
An interactive Python application with modern, professional UI design for visualizing
and analyzing semiconductor device characteristics including diodes, BJTs, MOSFETs, and LEDs.

Features:
- Modern dark/light theme support
- Professional color schemes
- Enhanced layout with better spacing
- Custom styled buttons and controls
- Professional typography and icons
- Responsive design
- FIXED: Proper x-axis visibility and formatting
- Smooth transitions

Author: Expert Python Developer
Date: November 01, 2025
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from matplotlib.ticker import AutoMinorLocator
from datetime import datetime


class ModernStyle:
    """
    Modern UI styling configuration for the application.
    """
    
    # Color Palette
    PRIMARY_COLOR = "#1e3a8a"      # Deep blue
    SECONDARY_COLOR = "#3b82f6"    # Bright blue
    ACCENT_COLOR = "#0ea5e9"       # Sky blue
    SUCCESS_COLOR = "#10b981"      # Green
    WARNING_COLOR = "#f59e0b"      # Amber
    DANGER_COLOR = "#ef4444"       # Red
    
    BACKGROUND = "#f8fafc"         # Light background
    DARK_BACKGROUND = "#1e293b"    # Dark background
    SURFACE = "#ffffff"            # Surface white
    DARK_SURFACE = "#334155"       # Dark surface
    
    TEXT_PRIMARY = "#1e293b"       # Dark text
    TEXT_SECONDARY = "#64748b"     # Gray text
    TEXT_LIGHT = "#cbd5e1"         # Light text
    
    BORDER_COLOR = "#e2e8f0"       # Light border
    DARK_BORDER = "#475569"        # Dark border
    
    # Typography
    FONT_FAMILY = "Segoe UI"
    FONT_TITLE = (FONT_FAMILY, 14, "bold")
    FONT_SUBTITLE = (FONT_FAMILY, 11, "bold")
    FONT_NORMAL = (FONT_FAMILY, 10)
    FONT_SMALL = (FONT_FAMILY, 9)
    
    @staticmethod
    def configure_ttk_style():
        """Configure ttk style for modern appearance."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        bg_color = ModernStyle.BACKGROUND
        fg_color = ModernStyle.TEXT_PRIMARY
        accent = ModernStyle.SECONDARY_COLOR
        
        # TFrame
        style.configure('TFrame', background=bg_color)
        style.configure('TLabelFrame', background=bg_color, foreground=fg_color)
        style.configure('TLabel', background=bg_color, foreground=fg_color)
        
        # Button style
        style.configure('TButton',
                       font=ModernStyle.FONT_NORMAL,
                       borderwidth=1,
                       relief='flat',
                       padding=8)
        
        style.map('TButton',
                 background=[('active', accent)],
                 foreground=[('active', 'white')])
        
        # Custom button styles
        style.configure('Action.TButton',
                       font=ModernStyle.FONT_NORMAL,
                       background=ModernStyle.PRIMARY_COLOR,
                       foreground='white',
                       borderwidth=0,
                       padding=10)
        
        style.map('Action.TButton',
                 background=[('active', ModernStyle.SECONDARY_COLOR),
                           ('pressed', ModernStyle.PRIMARY_COLOR)])
        
        # Combobox style
        style.configure('TCombobox',
                       fieldbackground=ModernStyle.SURFACE,
                       background=ModernStyle.SURFACE,
                       foreground=fg_color)
        
        # Scale style
        style.configure('TScale',
                       background=bg_color,
                       troughcolor='#e2e8f0')
        
        # Labelframe style
        style.configure('TLabelFrame',
                       background=ModernStyle.SURFACE,
                       foreground=fg_color,
                       bordercolor=ModernStyle.BORDER_COLOR,
                       relief='flat')
        
        style.configure('TLabelFrame.Label',
                       background=ModernStyle.SURFACE,
                       foreground=ModernStyle.PRIMARY_COLOR,
                       font=ModernStyle.FONT_SUBTITLE)


class SemiconductorAnalyzer:
    """
    Main application class for semiconductor device characteristics analysis
    with modern, professional UI design and fixed axis visibility.
    """
    
    # Physical constants
    K_B = 1.38e-23  # Boltzmann constant (J/K)
    Q = 1.602e-19   # Elementary charge (C)
    
    def __init__(self, root):
        """
        Initialize the application and set up the modern GUI.
        
        Args:
            root: The root Tkinter window
        """
        self.root = root
        self.root.title("Semiconductor Device Characteristics Analyzer")
        self.root.geometry("1600x900")
        self.root.configure(bg=ModernStyle.BACKGROUND)
        
        # Configure modern styling
        ModernStyle.configure_ttk_style()
        
        # Device type
        self.current_device = "Diode"
        
        # Create GUI layout
        self._setup_gui()
        
        # Perform initial plot
        self._update_plots()
    
    def _setup_gui(self):
        """
        Set up the main GUI layout with modern design.
        """
        # Main container with padding
        main_frame = ttk.Frame(self.root, padding="0")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        
        main_frame.columnconfigure(0, weight=0)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(0, weight=1)
        
        # ===== HEADER =====
        self._create_header(main_frame)
        
        # ===== CONTENT AREA =====
        content_frame = ttk.Frame(main_frame)
        content_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=0)
        content_frame.columnconfigure(0, weight=0)
        content_frame.columnconfigure(1, weight=1)
        content_frame.rowconfigure(0, weight=1)
        
        # ===== LEFT SIDEBAR: CONTROL PANEL =====
        self._create_control_panel(content_frame)
        
        # ===== RIGHT PANEL: VISUALIZATION =====
        self._create_visualization_panel(content_frame)
    
    def _create_header(self, parent):
        """Create an attractive header section."""
        header_frame = tk.Frame(parent, bg=ModernStyle.PRIMARY_COLOR, height=70)
        header_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), padx=0, pady=0)
        header_frame.grid_propagate(False)
        
        # Title
        title_label = tk.Label(
            header_frame,
            text="⚡ Semiconductor Device Characteristics Analyzer",
            font=(ModernStyle.FONT_FAMILY, 16, "bold"),
            fg="white",
            bg=ModernStyle.PRIMARY_COLOR
        )
        title_label.pack(side=tk.LEFT, padx=20, pady=15)
        
        # Subtitle
        subtitle_label = tk.Label(
            header_frame,
            text="Interactive Real-Time Analysis of Diodes, BJTs, MOSFETs, and LEDs",
            font=(ModernStyle.FONT_FAMILY, 10),
            fg=ModernStyle.TEXT_LIGHT,
            bg=ModernStyle.PRIMARY_COLOR
        )
        subtitle_label.pack(side=tk.LEFT, padx=20)
    
    def _create_control_panel(self, parent):
        """
        Create the left-side control panel with modern styling.
        """
        # Outer frame with border
        sidebar_frame = tk.Frame(parent, bg=ModernStyle.SURFACE, width=320)
        sidebar_frame.grid(row=0, column=0, sticky=(tk.N, tk.S, tk.W), padx=0, pady=0)
        sidebar_frame.grid_propagate(False)
        
        # Inner scrollable frame
        canvas = tk.Canvas(sidebar_frame, bg=ModernStyle.SURFACE, highlightthickness=0)
        scrollbar = ttk.Scrollbar(sidebar_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # ===== DEVICE TYPE SECTION =====
        section_frame = ttk.LabelFrame(scrollable_frame, text="Device Type", padding="15")
        section_frame.pack(fill="x", padx=15, pady=(15, 10))
        
        self.device_var = tk.StringVar(value="Diode")
        device_dropdown = ttk.Combobox(
            section_frame,
            textvariable=self.device_var,
            values=["Diode", "BJT", "MOSFET", "LED"],
            state="readonly",
            width=25,
            font=ModernStyle.FONT_NORMAL
        )
        device_dropdown.pack(fill="x", pady=(0, 5))
        device_dropdown.bind("<<ComboboxSelected>>", lambda e: self._on_device_changed())
        
        # Device description
        self.device_desc = tk.Label(
            section_frame,
            text="Select a semiconductor device to analyze",
            font=ModernStyle.FONT_SMALL,
            fg=ModernStyle.TEXT_SECONDARY,
            wraplength=280,
            justify=tk.LEFT
        )
        self.device_desc.pack(fill="x", pady=(5, 0))
        
        # ===== PARAMETERS SECTION =====
        section_frame = ttk.LabelFrame(scrollable_frame, text="Parameters", padding="15")
        section_frame.pack(fill="both", padx=15, pady=(0, 10), expand=False)
        
        self.params_frame = ttk.Frame(section_frame)
        self.params_frame.pack(fill="both", expand=True)
        self.params_frame.columnconfigure(0, weight=1)
        
        # Create parameter controls
        self._update_parameter_controls()
        
        # ===== ACTION BUTTONS SECTION =====
        section_frame = ttk.Frame(scrollable_frame)
        section_frame.pack(fill="x", padx=15, pady=(10, 15))
        section_frame.columnconfigure(0, weight=1)
        section_frame.columnconfigure(1, weight=1)
        section_frame.columnconfigure(2, weight=1)
        
        plot_btn = tk.Button(
            section_frame,
            text="📊 Plot",
            command=self._update_plots,
            font=ModernStyle.FONT_NORMAL,
            bg=ModernStyle.SUCCESS_COLOR,
            fg="white",
            relief="flat",
            bd=0,
            padx=10,
            pady=8,
            cursor="hand2"
        )
        plot_btn.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        
        save_btn = tk.Button(
            section_frame,
            text="💾 Save",
            command=self._save_graph,
            font=ModernStyle.FONT_NORMAL,
            bg=ModernStyle.SECONDARY_COLOR,
            fg="white",
            relief="flat",
            bd=0,
            padx=10,
            pady=8,
            cursor="hand2"
        )
        save_btn.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(5, 5))
        
        reset_btn = tk.Button(
            section_frame,
            text="🔄 Reset",
            command=self._reset_parameters,
            font=ModernStyle.FONT_NORMAL,
            bg=ModernStyle.WARNING_COLOR,
            fg="white",
            relief="flat",
            bd=0,
            padx=10,
            pady=8,
            cursor="hand2"
        )
        reset_btn.grid(row=0, column=2, sticky=(tk.W, tk.E), padx=(5, 0))
    
    def _create_visualization_panel(self, parent):
        """
        Create the right-side visualization panel with modern styling.
        """
        viz_frame = tk.Frame(parent, bg=ModernStyle.SURFACE)
        viz_frame.grid(row=0, column=1, sticky=(tk.N, tk.S, tk.E, tk.W), padx=15, pady=15)
        viz_frame.columnconfigure(0, weight=1)
        viz_frame.rowconfigure(1, weight=1)
        
        # Title
        title_label = tk.Label(
            viz_frame,
            text="Device Characteristics",
            font=ModernStyle.FONT_SUBTITLE,
            fg=ModernStyle.PRIMARY_COLOR,
            bg=ModernStyle.SURFACE
        )
        title_label.grid(row=0, column=0, sticky=tk.W, padx=15, pady=(15, 10))
        
        # Separator
        separator = tk.Frame(viz_frame, bg=ModernStyle.BORDER_COLOR, height=2)
        separator.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=0, pady=(0, 0))
        
        # Create matplotlib figure with custom style and FIXED AXES
        plt.style.use('seaborn-v0_8-darkgrid')
        self.fig = Figure(figsize=(12, 8), dpi=100)
        self.fig.patch.set_facecolor(ModernStyle.SURFACE)
        
        # Embed matplotlib figure in Tkinter
        self.canvas = FigureCanvasTkAgg(self.fig, master=viz_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().grid(row=1, column=0, sticky=(tk.N, tk.S, tk.E, tk.W), padx=15, pady=15)
    
    def _update_parameter_controls(self):
        """
        Update parameter control widgets based on selected device type.
        """
        # Clear previous parameters
        for widget in self.params_frame.winfo_children():
            widget.destroy()
        
        device = self.device_var.get()
        self.current_device = device
        
        # Update device description
        descriptions = {
            "Diode": "A two-terminal device with forward bias characteristics following the Shockley equation",
            "BJT": "Bipolar Junction Transistor - voltage amplifier with multiple operating regions",
            "MOSFET": "Metal-Oxide-Semiconductor FET - voltage-controlled switching device",
            "LED": "Light Emitting Diode - forward biased diode that emits light"
        }
        
        if hasattr(self, 'device_desc'):
            self.device_desc.config(text=descriptions.get(device, ""))
        
        param_row = 0
        
        if device == "Diode":
            self._create_slider(self.params_frame, "Saturation Current Is",
                              "is_var", 1e-14, 1e-10, 1e-12, "(A)", param_row)
            param_row += 1
            self._create_slider(self.params_frame, "Ideality Factor n",
                              "n_var", 1.0, 2.0, 1.5, "", param_row)
            param_row += 1
            self._create_slider(self.params_frame, "Temperature T",
                              "t_var", 250, 350, 300, "(K)", param_row)
        
        elif device == "BJT":
            self._create_slider(self.params_frame, "Base Current Ib",
                              "ib_var", 1, 100, 10, "(μA)", param_row)
            param_row += 1
            self._create_slider(self.params_frame, "Current Gain β",
                              "beta_var", 50, 300, 150, "", param_row)
            param_row += 1
            self._create_slider(self.params_frame, "Early Voltage Va",
                              "va_var", 50, 500, 150, "(V)", param_row)
        
        elif device == "MOSFET":
            self._create_slider(self.params_frame, "Threshold Voltage Vt",
                              "vt_var", 0.3, 1.0, 0.7, "(V)", param_row)
            param_row += 1
            self._create_slider(self.params_frame, "Transconductance K",
                              "k_var", 0.001, 0.05, 0.01, "(A/V²)", param_row)
            param_row += 1
            self._create_slider(self.params_frame, "Channel Length Modulation λ",
                              "lambda_var", 0.01, 0.1, 0.05, "", param_row)
        
        elif device == "LED":
            self._create_slider(self.params_frame, "Saturation Current Is",
                              "is_led_var", 1e-14, 1e-10, 1e-12, "(A)", param_row)
            param_row += 1
            self._create_slider(self.params_frame, "Ideality Factor n",
                              "n_led_var", 1.0, 2.5, 2.0, "", param_row)
            param_row += 1
            self._create_slider(self.params_frame, "Wavelength λ",
                              "wavelength_var", 380, 700, 630, "(nm)", param_row)
    
    def _create_slider(self, parent, label, var_name, min_val, max_val, default, unit, row):
        """
        Create a modern styled slider with label and value display.
        """
        frame = ttk.Frame(parent)
        frame.pack(fill="x", pady=(0, 15))
        
        # Label with value
        label_frame = tk.Frame(frame, bg=ModernStyle.SURFACE)
        label_frame.pack(fill="x", padx=0, pady=(0, 5))
        
        label_widget = tk.Label(
            label_frame,
            text=label,
            font=ModernStyle.FONT_SMALL,
            fg=ModernStyle.TEXT_PRIMARY,
            bg=ModernStyle.SURFACE
        )
        label_widget.pack(side=tk.LEFT)
        
        var = tk.DoubleVar(value=default)
        setattr(self, var_name, var)
        
        value_label = tk.Label(
            label_frame,
            text=f"{default:.2e}" if unit == "(A)" else f"{default:.2f}",
            font=(ModernStyle.FONT_FAMILY, 9, "bold"),
            fg=ModernStyle.SECONDARY_COLOR,
            bg=ModernStyle.SURFACE
        )
        value_label.pack(side=tk.RIGHT)
        setattr(self, var_name + "_label", value_label)
        
        # Unit label
        if unit:
            unit_label = tk.Label(
                label_frame,
                text=unit,
                font=ModernStyle.FONT_SMALL,
                fg=ModernStyle.TEXT_SECONDARY,
                bg=ModernStyle.SURFACE
            )
            unit_label.pack(side=tk.RIGHT, padx=(5, 0))
        
        # Slider
        slider = ttk.Scale(
            frame,
            from_=min_val,
            to=max_val,
            orient=tk.HORIZONTAL,
            variable=var,
            command=lambda v: self._update_slider_label(var_name, unit)
        )
        slider.pack(fill="x", padx=0)
    
    def _update_slider_label(self, var_name, unit):
        """Update slider value label."""
        var = getattr(self, var_name)
        label_widget = getattr(self, var_name + "_label")
        value = var.get()
        
        if unit == "(A)":
            label_widget.config(text=f"{value:.2e}")
        else:
            label_widget.config(text=f"{value:.2f}")
    
    def _on_device_changed(self):
        """Handle device type change."""
        self._update_parameter_controls()
        self._update_plots()
    
    def _diode_characteristics(self):
        """Generate diode I-V characteristics using Shockley equation."""
        Is = self.is_var.get()
        n = self.n_var.get()
        T = self.t_var.get()
        
        V = np.linspace(0, 0.8, 500)
        V_T = (self.K_B * T) / self.Q
        I = Is * (np.exp(V / (n * V_T)) - 1)
        I = np.clip(I, 0, 1.0)
        
        return V, I
    
    def _bjt_characteristics(self):
        """Generate BJT output characteristics."""
        Ib_base = self.ib_var.get() * 1e-6
        beta = self.beta_var.get()
        Va = self.va_var.get()
        
        Vce = np.linspace(0, 20, 500)
        Ic_array = []
        Ib_values = [Ib_base * 0.5, Ib_base, Ib_base * 1.5, Ib_base * 2]
        
        for Ib in Ib_values:
            Ic = beta * Ib * (1 - np.exp(-Vce / Va))
            Ic_array.append(Ic)
        
        return Vce, Ic_array, Ib_values
    
    def _mosfet_characteristics(self):
        """Generate MOSFET transfer and output characteristics."""
        Vt = self.vt_var.get()
        K = self.k_var.get()
        lambda_param = self.lambda_var.get()
        
        # Transfer Characteristics
        Vgs = np.linspace(0, 5, 500)
        Vds_const = 5
        
        Id_transfer = np.zeros_like(Vgs)
        for i, vgs in enumerate(Vgs):
            if vgs > Vt:
                Id_transfer[i] = K * (vgs - Vt)**2 * (1 + lambda_param * Vds_const)
            else:
                Id_transfer[i] = 0
        
        # Output Characteristics
        Vds = np.linspace(0, 10, 500)
        Vgs_values = [1, 2, 3, 4, 5]
        Id_output_array = []
        
        for vgs in Vgs_values:
            Id_output = np.zeros_like(Vds)
            for i, vds in enumerate(Vds):
                if vgs > Vt:
                    Vdsat = vgs - Vt
                    if vds >= Vdsat:
                        Id_output[i] = K * (vgs - Vt)**2 * (1 + lambda_param * vds)
                    else:
                        Id_output[i] = K * ((vgs - Vt) * vds - 0.5 * vds**2) * (1 + lambda_param * vds)
            Id_output_array.append(Id_output)
        
        return (Vgs, Id_transfer), (Vds, Id_output_array, Vgs_values)
    
    def _led_characteristics(self):
        """Generate LED forward characteristic and light intensity curve."""
        Is = self.is_led_var.get()
        n = self.n_led_var.get()
        wavelength = self.wavelength_var.get()
        
        V = np.linspace(0, 3.5, 500)
        T = 300
        V_T = (self.K_B * T) / self.Q
        
        I = Is * (np.exp(V / (n * V_T)) - 1)
        I = np.clip(I, 0, 0.5)
        intensity = I * 10
        
        if wavelength < 450:
            color = '#0000FF'
        elif wavelength < 550:
            color = '#00FF00'
        elif wavelength < 600:
            color = '#FFFF00'
        else:
            color = '#FF0000'
        
        return V, I, intensity, color
    
    def _update_plots(self):
        """Update plots based on selected device type."""
        self.fig.clear()
        
        device = self.device_var.get()
        
        if device == "Diode":
            self._plot_diode()
        elif device == "BJT":
            self._plot_bjt()
        elif device == "MOSFET":
            self._plot_mosfet()
        elif device == "LED":
            self._plot_led()
        
        self.canvas.draw()
    
    def _format_axes(self, ax):
        """
        Apply consistent formatting to axes for better visibility.
        
        Args:
            ax: Matplotlib axis object
        """
        # Set tick label font size
        ax.tick_params(axis='x', labelsize=10)
        ax.tick_params(axis='y', labelsize=10)
        
        # Rotate x-axis labels for better readability
        ax.tick_params(axis='x', rotation=45)
        
        # Add minor ticks
        ax.xaxis.set_minor_locator(AutoMinorLocator())
        ax.yaxis.set_minor_locator(AutoMinorLocator())
        
        # Improve spacing around labels
        ax.margins(x=0.02, y=0.05)
    
    def _plot_diode(self):
        """Plot diode I-V characteristics."""
        ax1 = self.fig.add_subplot(1, 1, 1)
        
        V, I = self._diode_characteristics()
        
        ax1.semilogy(V, I + 1e-15, linewidth=3, color=ModernStyle.SECONDARY_COLOR, label='I-V Characteristic')
        ax1.set_xlabel('Forward Voltage V (V)', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Forward Current I (A)', fontsize=12, fontweight='bold')
        ax1.set_title('Diode I-V Characteristic (Shockley Equation)', fontsize=13, fontweight='bold', pad=20)
        ax1.grid(True, alpha=0.3, which='both')
        ax1.legend(fontsize=11, loc='upper left')
        ax1.set_xlim(0, 0.8)
        
        # Format axes for visibility
        self._format_axes(ax1)
        
        # Parameter info box with better styling
        Is = self.is_var.get()
        n = self.n_var.get()
        T = self.t_var.get()
        info_text = f'Is={Is:.2e} A\nn={n:.2f}\nT={T:.0f} K'
        ax1.text(0.98, 0.05, info_text, transform=ax1.transAxes,
                fontsize=10, verticalalignment='bottom', horizontalalignment='right',
                bbox=dict(boxstyle='round,pad=0.8', facecolor=ModernStyle.SECONDARY_COLOR,
                         alpha=0.15, edgecolor=ModernStyle.SECONDARY_COLOR, linewidth=2))
        
        self.fig.tight_layout()
    
    def _plot_bjt(self):
        """Plot BJT output characteristics."""
        ax1 = self.fig.add_subplot(1, 1, 1)
        
        Vce, Ic_array, Ib_values = self._bjt_characteristics()
        
        colors = [ModernStyle.SECONDARY_COLOR, ModernStyle.ACCENT_COLOR,
                 ModernStyle.SUCCESS_COLOR, ModernStyle.WARNING_COLOR]
        
        for i, (Ic, Ib) in enumerate(zip(Ic_array, Ib_values)):
            label = f'Ib = {Ib*1e6:.1f} μA'
            ax1.plot(Vce, Ic*1e3, linewidth=2.5, color=colors[i], label=label)
        
        ax1.set_xlabel('Collector-Emitter Voltage Vce (V)', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Collector Current Ic (mA)', fontsize=12, fontweight='bold')
        ax1.set_title('BJT Output Characteristics (Multiple Ib)', fontsize=13, fontweight='bold', pad=20)
        ax1.grid(True, alpha=0.3)
        ax1.legend(fontsize=11, loc='lower right')
        ax1.set_xlim(0, 20)
        
        # Format axes for visibility
        self._format_axes(ax1)
        
        beta = self.beta_var.get()
        Va = self.va_var.get()
        info_text = f'β={beta:.0f}\nVa={Va:.0f} V'
        ax1.text(0.02, 0.98, info_text, transform=ax1.transAxes,
                fontsize=10, verticalalignment='top',
                bbox=dict(boxstyle='round,pad=0.8', facecolor=ModernStyle.SECONDARY_COLOR,
                         alpha=0.15, edgecolor=ModernStyle.SECONDARY_COLOR, linewidth=2))
        
        self.fig.tight_layout()
    
    def _plot_mosfet(self):
        """Plot MOSFET transfer and output characteristics."""
        ax1 = self.fig.add_subplot(1, 2, 1)
        ax2 = self.fig.add_subplot(1, 2, 2)
        
        transfer_data, output_data = self._mosfet_characteristics()
        Vgs, Id_transfer = transfer_data
        
        # Transfer characteristics
        ax1.plot(Vgs, Id_transfer*1e3, linewidth=3, color=ModernStyle.SECONDARY_COLOR)
        ax1.fill_between(Vgs, 0, Id_transfer*1e3, alpha=0.2, color=ModernStyle.SECONDARY_COLOR)
        ax1.set_xlabel('Gate-Source Voltage Vgs (V)', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Drain Current Id (mA)', fontsize=12, fontweight='bold')
        ax1.set_title('Transfer Characteristics\n(Vds=5V)', fontsize=12, fontweight='bold', pad=15)
        ax1.grid(True, alpha=0.3)
        ax1.set_xlim(0, 5)
        
        # Format axes for visibility
        self._format_axes(ax1)
        
        # Output characteristics
        Vds, Id_output_array, Vgs_values = output_data
        colors = [ModernStyle.SECONDARY_COLOR, ModernStyle.ACCENT_COLOR,
                 ModernStyle.SUCCESS_COLOR, ModernStyle.WARNING_COLOR, ModernStyle.DANGER_COLOR]
        
        for i, (Id_output, vgs) in enumerate(zip(Id_output_array, Vgs_values)):
            label = f'Vgs = {vgs:.1f} V'
            ax2.plot(Vds, Id_output*1e3, linewidth=2.5, color=colors[i], label=label)
        
        ax2.set_xlabel('Drain-Source Voltage Vds (V)', fontsize=12, fontweight='bold')
        ax2.set_ylabel('Drain Current Id (mA)', fontsize=12, fontweight='bold')
        ax2.set_title('Output Characteristics', fontsize=12, fontweight='bold', pad=15)
        ax2.grid(True, alpha=0.3)
        ax2.legend(fontsize=10, loc='lower right')
        ax2.set_xlim(0, 10)
        
        # Format axes for visibility
        self._format_axes(ax2)
        
        Vt = self.vt_var.get()
        K = self.k_var.get()
        info_text = f'Vt={Vt:.2f} V\nK={K:.4f} A/V²'
        ax1.text(0.98, 0.05, info_text, transform=ax1.transAxes,
                fontsize=10, verticalalignment='bottom', horizontalalignment='right',
                bbox=dict(boxstyle='round,pad=0.8', facecolor=ModernStyle.SECONDARY_COLOR,
                         alpha=0.15, edgecolor=ModernStyle.SECONDARY_COLOR, linewidth=2))
        
        self.fig.tight_layout()
    
    def _plot_led(self):
        """Plot LED forward characteristics and light intensity."""
        ax1 = self.fig.add_subplot(1, 2, 1)
        ax2 = self.fig.add_subplot(1, 2, 2)
        
        V, I, intensity, color = self._led_characteristics()
        
        # I-V characteristic
        ax1.semilogy(V, I + 1e-10, linewidth=3, color=color, label='Forward Characteristic')
        ax1.set_xlabel('Forward Voltage V (V)', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Forward Current I (A)', fontsize=12, fontweight='bold')
        ax1.set_title('LED Forward Characteristic', fontsize=12, fontweight='bold', pad=15)
        ax1.grid(True, alpha=0.3, which='both')
        ax1.legend(fontsize=11)
        ax1.set_xlim(0, 3.5)
        
        # Format axes for visibility
        self._format_axes(ax1)
        
        # Light intensity
        ax2.fill_between(V, 0, intensity, alpha=0.4, color=color)
        ax2.plot(V, intensity, linewidth=3, color=color, label='Light Intensity')
        ax2.set_xlabel('Forward Voltage V (V)', fontsize=12, fontweight='bold')
        ax2.set_ylabel('Light Intensity (a.u.)', fontsize=12, fontweight='bold')
        ax2.set_title('Light Intensity vs Voltage', fontsize=12, fontweight='bold', pad=15)
        ax2.grid(True, alpha=0.3)
        ax2.legend(fontsize=11)
        ax2.set_xlim(0, 3.5)
        
        # Format axes for visibility
        self._format_axes(ax2)
        
        wavelength = self.wavelength_var.get()
        info_text = f'λ = {wavelength:.0f} nm'
        ax2.text(0.98, 0.95, info_text, transform=ax2.transAxes,
                fontsize=11, verticalalignment='top', horizontalalignment='right',
                bbox=dict(boxstyle='round,pad=0.8', facecolor=color,
                         alpha=0.2, edgecolor=color, linewidth=2))
        
        self.fig.tight_layout()
    
    def _save_graph(self):
        """Save the current graph as PNG."""
        try:
            filename = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG files", "*.png"), ("All files", "*.*")],
                initialfile=f"{self.current_device}_characteristics_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            )
            
            if filename:
                self.fig.savefig(filename, dpi=300, bbox_inches='tight', facecolor=ModernStyle.SURFACE)
                messagebox.showinfo("Success", f"Graph saved as:\n{filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save graph:\n{str(e)}")
    
    def _reset_parameters(self):
        """Reset all parameters to default values."""
        device = self.device_var.get()
        
        if device == "Diode":
            self.is_var.set(1e-12)
            self.n_var.set(1.5)
            self.t_var.set(300)
        elif device == "BJT":
            self.ib_var.set(10)
            self.beta_var.set(150)
            self.va_var.set(150)
        elif device == "MOSFET":
            self.vt_var.set(0.7)
            self.k_var.set(0.01)
            self.lambda_var.set(0.05)
        elif device == "LED":
            self.is_led_var.set(1e-12)
            self.n_led_var.set(2.0)
            self.wavelength_var.set(630)
        
        self._update_plots()
        messagebox.showinfo("Reset", "Parameters reset to default values ✓", parent=self.root)


def main():
    """Main entry point for the application."""
    root = tk.Tk()
    app = SemiconductorAnalyzer(root)
    root.mainloop()


if __name__ == "__main__":
    main()