import customtkinter as ctk
from config import DEFAULT_SETTINGS
import os

class UIManager:
    def __init__(self, excel_manager, audio_manager):
        self.excel_mgr = excel_manager
        self.audio_mgr = audio_manager
        self.root = None
        self.panels = []
        
        # Load settings
        self.sound_enabled = self.excel_mgr.get_setting('SOUND_ENABLED')
        self.theme = self.excel_mgr.get_setting('THEME')
        self.loket_active = self.excel_mgr.get_setting('LOKET_ACTIVE')
        
        print(f"🔧 UI MANAGER INIT: Sound={self.sound_enabled}, Theme={self.theme}")
    
    def setup_ui(self):
        """Setup main application window"""
        # Set appearance
        ctk.set_appearance_mode(self.theme)
        ctk.set_default_color_theme("blue")
        
        # Create main window
        self.root = ctk.CTk()
        self.root.title("Sistem Antrian ULT BPMP")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 700)
        
        # Setup UI components
        self._create_header()
        self._create_panels()
        self._create_control_panel()
        self._create_status_bar()
        
        return self.root
    
    def _create_header(self):
        """Create application header"""
        header_frame = ctk.CTkFrame(self.root, fg_color="transparent")
        header_frame.pack(pady=20, padx=20, fill="x")
        
        title_label = ctk.CTkLabel(
            header_frame,
            text="SISTEM ANTRIAN UNIT LAYANAN TERPADU",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack()
        
        subtitle_label = ctk.CTkLabel(
            header_frame,
            text="Balai Penjaminan Mutu Pendidikan",
            font=ctk.CTkFont(size=16)
        )
        subtitle_label.pack(pady=(5, 0))
    
    def _create_panels(self):
        """Create loket panels"""
        panels_frame = ctk.CTkFrame(self.root, fg_color="transparent")
        panels_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # Configure grid untuk responsive layout
        panels_frame.grid_columnconfigure((0, 1, 2, 3), weight=1, uniform="columns")
        panels_frame.grid_rowconfigure(0, weight=1)
        
        self.panels = []
        for i in range(4):
            panel = self._create_single_panel(panels_frame, i + 1)
            panel.grid(row=0, column=i, padx=15, pady=10, sticky="nsew")
            self.panels.append(panel)
    
    def _create_single_panel(self, parent, loket_number):
        """Create single loket panel"""
        panel = ctk.CTkFrame(parent, corner_radius=15)
        
        # Loket header
        header = ctk.CTkLabel(
            panel,
            text=f"LOKET {loket_number}",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        header.pack(pady=20)
        
        # Separator
        separator = ctk.CTkFrame(panel, height=2, fg_color="gray")
        separator.pack(fill="x", padx=20, pady=5)
        
        # Nomor display
        nomor_label = ctk.CTkLabel(
            panel,
            text="-",
            font=ctk.CTkFont(size=48, weight="bold"),
            text_color="#E74C3C"
        )
        nomor_label.pack(pady=30)
        
        # Panggil button
        panggil_btn = ctk.CTkButton(
            panel,
            text="📢 PANGGIL ANTRIAN",
            font=ctk.CTkFont(size=14, weight="bold"),
            command=lambda: self._handle_panggil(loket_number),
            height=40
        )
        panggil_btn.pack(pady=20, padx=20, fill="x")
        
        # Store references
        panel.nomor_label = nomor_label
        panel.loket_number = loket_number
        
        return panel
    
    def _create_control_panel(self):
        """Create control panel dengan tombol-tombol aksi"""
        control_frame = ctk.CTkFrame(self.root, height=80)
        control_frame.pack(pady=10, padx=20, fill="x")
        control_frame.pack_propagate(False)
        
        # Left side - System controls
        left_frame = ctk.CTkFrame(control_frame, fg_color="transparent")
        left_frame.pack(side="left", padx=20)
        
        # Tombol cetak PDF
        cetak_btn = ctk.CTkButton(
            left_frame,
            text="🎫 CETAK PDF",
            command=self._handle_cetak_pdf,
            font=ctk.CTkFont(size=14, weight="bold"),
            width=120,
            fg_color="#27AE60",
            hover_color="#219955"
        )
        cetak_btn.pack(side="left", padx=5)
        
        # Tombol cetak + auto print
        cetak_print_btn = ctk.CTkButton(
            left_frame,
            text="🖨️ CETAK & PRINT",
            command=self._handle_cetak_print,
            font=ctk.CTkFont(size=12, weight="bold"),
            width=130,
            fg_color="#2980B9",
            hover_color="#21618C"
        )
        cetak_print_btn.pack(side="left", padx=5)
        
        reset_btn = ctk.CTkButton(
            left_frame,
            text="🔄 RESET",
            command=self._handle_reset,
            font=ctk.CTkFont(size=14, weight="bold"),
            width=100,
            fg_color="#E74C3C",
            hover_color="#C0392B"
        )
        reset_btn.pack(side="left", padx=5)
        
        # Force reset button untuk debug
        force_reset_btn = ctk.CTkButton(
            left_frame,
            text="💥 FORCE RESET",
            command=self._handle_force_reset,
            font=ctk.CTkFont(size=12, weight="bold"),
            width=120,
            fg_color="#E67E22",
            hover_color="#D35400"
        )
        force_reset_btn.pack(side="left", padx=5)
        
        # Right side - Settings
        right_frame = ctk.CTkFrame(control_frame, fg_color="transparent")
        right_frame.pack(side="right", padx=20)
        
        self.sound_var = ctk.BooleanVar(value=self.sound_enabled)
        sound_switch = ctk.CTkSwitch(
            right_frame,
            text="🔊 Sound",
            variable=self.sound_var,
            command=self._toggle_sound
        )
        sound_switch.pack(side="left", padx=5)
    
    def _create_status_bar(self):
        """Create status bar di bottom"""
        status_frame = ctk.CTkFrame(self.root, height=30)
        status_frame.pack(fill="x", side="bottom")
        status_frame.pack_propagate(False)
        
        # Status info
        self.status_label = ctk.CTkLabel(
            status_frame,
            text="Sistem Ready • Total Dipanggil: 0 • Total Dicetak: 0",
            font=ctk.CTkFont(size=12)
        )
        self.status_label.pack(side="left", padx=20)
    
    def _handle_panggil(self, loket_number):
        """Handle panggil antrian"""
        try:
            print(f"🔧 PANGGIL: Loket {loket_number}")
            
            # Get next number dari Excel
            next_nomor = self.excel_mgr.get_counter_value("NOMOR_PANGGIL")
            nomor_str = f"A{next_nomor}"
            
            print(f"🔧 PANGGIL: Nomor {nomor_str}")
            
            # Update display
            panel = self.panels[loket_number - 1]
            panel.nomor_label.configure(text=nomor_str)
            
            # Update Excel
            self.excel_mgr.update_counter("NOMOR_PANGGIL", next_nomor + 1)
            self.excel_mgr.add_antrian_record(nomor_str, loket_number)
            
            # Play sound
            if self.sound_enabled:
                self.audio_mgr.play_antrian_sequence(next_nomor, loket_number)
            
            # Update status
            self._update_status()
            
            # Show confirmation
            self._show_message("Panggil Antrian", f"Memanggil {nomor_str} ke Loket {loket_number}")
            
        except Exception as e:
            self._show_message("Error", f"Gagal memanggil antrian: {str(e)}", error=True)
    
    def _handle_cetak_pdf(self):
        """Handle cetak nomor dengan generate PDF ticket"""
        try:
            print("🔧 CETAK PDF: Button clicked")
            
            next_nomor = self.excel_mgr.get_counter_value("NOMOR_CETAK")
            nomor_str = f"A{next_nomor}"
            
            print(f"🔧 CETAK PDF: Nomor {nomor_str}")
            
            # Update Excel
            self.excel_mgr.update_counter("NOMOR_CETAK", next_nomor + 1)
            
            # Generate ticket PDF
            ticket_path = self.excel_mgr.print_ticket_pdf(nomor_str)
            
            if ticket_path:
                # Buka PDF otomatis
                try:
                    os.startfile(ticket_path)
                    self._show_message("Cetak PDF", 
                                     f"Nomor {nomor_str} telah dicetak\nPDF terbuka otomatis!")
                except:
                    self._show_message("Cetak PDF", 
                                     f"Nomor {nomor_str} telah dicetak\nFile: {os.path.basename(ticket_path)}")
            else:
                self._show_message("Cetak PDF", f"Nomor {nomor_str} telah dicetak (PDF gagal)")
            
            self._update_status()
            
        except Exception as e:
            self._show_message("Error", f"Gagal mencetak PDF: {str(e)}", error=True)
    
    def _handle_cetak_print(self):
        """Handle cetak nomor + auto print ke printer"""
        try:
            print("🔧 CETAK & PRINT: Button clicked")
            
            next_nomor = self.excel_mgr.get_counter_value("NOMOR_CETAK")
            nomor_str = f"A{next_nomor}"
            
            print(f"🔧 CETAK & PRINT: Nomor {nomor_str}")
            
            # Update Excel
            self.excel_mgr.update_counter("NOMOR_CETAK", next_nomor + 1)
            
            # Auto print ke printer
            if self.excel_mgr.auto_print_ticket(nomor_str):
                self._show_message("Cetak & Print", 
                                 f"Nomor {nomor_str} sedang dicetak ke printer...")
            else:
                # Fallback: generate PDF biasa
                ticket_path = self.excel_mgr.print_ticket_pdf(nomor_str)
                if ticket_path:
                    os.startfile(ticket_path)
                    self._show_message("Cetak PDF", 
                                     f"Nomor {nomor_str} - Buka PDF untuk print manual")
                else:
                    self._show_message("Cetak Nomor", f"Nomor {nomor_str} telah dicetak")
            
            self._update_status()
            
        except Exception as e:
            self._show_message("Error", f"Gagal mencetak: {str(e)}", error=True)
    
    def _handle_reset(self):
        """Handle reset semua nomor dengan debug"""
        try:
            print("🔄 ===== DEBUG RESET START =====")
            
            # Get current values SEBELUM reset
            current_panggil = self.excel_mgr.get_counter_value("NOMOR_PANGGIL")
            current_cetak = self.excel_mgr.get_counter_value("NOMOR_CETAK")
            print(f"🔧 DEBUG: Before reset - Panggil: {current_panggil}, Cetak: {current_cetak}")
            
            # Konfirmasi reset
            if not self._confirm_action("Reset Semua Nomor", 
                                      "Yakin reset semua nomor antrian?\nSemua counter akan kembali ke 1."):
                print("🔧 DEBUG: Reset cancelled by user")
                return
            
            # Reset counters
            print("🔧 DEBUG: Resetting NOMOR_PANGGIL to 1")
            self.excel_mgr.update_counter("NOMOR_PANGGIL", 1)
            
            print("🔧 DEBUG: Resetting NOMOR_CETAK to 1")
            self.excel_mgr.update_counter("NOMOR_CETAK", 1)
            
            # Verify reset - baca ULANG dari Excel
            new_panggil = self.excel_mgr.get_counter_value("NOMOR_PANGGIL")
            new_cetak = self.excel_mgr.get_counter_value("NOMOR_CETAK")
            print(f"🔧 DEBUG: After reset - Panggil: {new_panggil}, Cetak: {new_cetak}")
            
            # Clear panel displays
            for i, panel in enumerate(self.panels):
                panel.nomor_label.configure(text="-")
                print(f"🔧 DEBUG: Cleared panel {i+1}")
            
            self._show_message("Reset Berhasil", "Semua nomor telah direset ke 1")
            self._update_status()
            
            print("✅ ===== DEBUG RESET COMPLETE =====")
            
        except Exception as e:
            error_msg = f"Gagal reset: {str(e)}"
            print(f"❌ DEBUG RESET ERROR: {error_msg}")
            import traceback
            traceback.print_exc()
            self._show_message("Error", error_msg, error=True)
    
    def _handle_force_reset(self):
        """Force reset untuk handle Windows permission issues"""
        try:
            print("💥 ===== FORCE RESET START =====")
            
            if self.excel_mgr.force_reset():
                for i, panel in enumerate(self.panels):
                    panel.nomor_label.configure(text="-")
                    print(f"🔧 FORCE RESET: Cleared panel {i+1}")
                
                self._update_status()
                self._show_message("Force Reset", "Reset completed dengan force method")
                print("✅ ===== FORCE RESET COMPLETE =====")
            else:
                self._show_message("Error", "Force reset failed", error=True)
                
        except Exception as e:
            self._show_message("Error", f"Force reset failed: {str(e)}", error=True)
    
    def _toggle_sound(self):
        """Toggle sound on/off"""
        self.sound_enabled = self.sound_var.get()
        self.audio_mgr.set_sound_enabled(self.sound_enabled)
        self.excel_mgr.update_setting("SOUND_ENABLED", self.sound_enabled)
        print(f"🔊 Sound {'enabled' if self.sound_enabled else 'disabled'}")
    
    def _update_status(self):
        """Update status bar information"""
        total_panggil = self.excel_mgr.get_counter_value("NOMOR_PANGGIL") - 1
        total_cetak = self.excel_mgr.get_counter_value("NOMOR_CETAK") - 1
        
        status_text = f"Sistem Ready • Total Dipanggil: {total_panggil} • Total Dicetak: {total_cetak}"
        self.status_label.configure(text=status_text)
        print(f"🔧 STATUS UPDATE: {status_text}")
    
    def _show_message(self, title, message, error=False):
        """Show message dialog"""
        if error:
            print(f"❌ {title}: {message}")
        else:
            print(f"💡 {title}: {message}")
    
    def _confirm_action(self, title, message):
        """Show confirmation dialog"""
        print(f"❓ {title}: {message}")
        # Untuk sekarang return True dulu
        return True
    
    def run(self):
        """Start the application"""
        if self.root:
            self._update_status()  # Initial status update
            print("🚀 UI Manager running...")
            self.root.mainloop()

# Test function
if __name__ == "__main__":
    from excel_manager import ExcelManager
    from audio_manager import AudioManager
    
    excel_mgr = ExcelManager()
    audio_mgr = AudioManager()
    
    ui_mgr = UIManager(excel_mgr, audio_mgr)
    ui_mgr.setup_ui()
    ui_mgr.run()