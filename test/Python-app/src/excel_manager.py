import pandas as pd
import openpyxl
from datetime import datetime
import os
import shutil
from config import EXCEL_PATH, EXCEL_SHEETS
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A6
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

class ExcelManager:
    def __init__(self):
        self.file_path = EXCEL_PATH
        print(f"🔧 EXCEL MANAGER INIT: Path = {self.file_path}")
        print(f"🔧 EXCEL MANAGER INIT: File exists = {os.path.exists(self.file_path)}")
        self._ensure_excel_exists()

    def print_ticket_pdf(self, nomor_antrian, output_path=None):
        """Generate PDF ticket untuk print"""
        try:
            if output_path is None:
                # Buat folder tickets jika belum ada
                tickets_dir = os.path.join(os.path.dirname(self.file_path), "tickets")
                os.makedirs(tickets_dir, exist_ok=True)
                output_path = os.path.join(tickets_dir, f"ticket_{nomor_antrian}.pdf")
            
            # Create PDF dengan ukuran ticket (A6 - setengah A4)
            c = canvas.Canvas(output_path, pagesize=A6)
            width, height = A6
            
            # Set colors
            c.setFillColorRGB(0, 0.2, 0.4)  # Dark blue
            c.setStrokeColorRGB(0, 0.2, 0.4)
            
            # Header dengan background
            c.setFillColorRGB(0, 0.3, 0.6)
            c.rect(0, height - 40, width, 40, fill=1)
            c.setFillColorRGB(1, 1, 1)  # White text
            
            # Header text
            c.setFont("Helvetica-Bold", 14)
            c.drawString(20, height - 25, "UNIT LAYANAN TERPADU")
            c.setFont("Helvetica", 10)
            c.drawString(20, height - 40, "Balai Penjaminan Mutu Pendidikan")
            
            # Reset color untuk content
            c.setFillColorRGB(0, 0, 0)  # Black
            
            # ⬇️⬇️⬇️ UBAH BAGIAN INI - TAMBAH JARAK ⬇️⬇️⬇️
            
            # Text "NOMOR ANTRIAN ANDA" di ATAS (position lebih tinggi)
            c.setFont("Helvetica-Bold", 16)
            c.drawCentredString(width/2, height/2 + 70, "NOMOR ANTRIAN ANDA")  # ⬅️ DARI +60 KE +70
            
            # Nomor antrian BESAR di BAWAHnya (position lebih rendah)
            c.setFont("Helvetica-Bold", 58)
            c.drawCentredString(width/2, height/2 + 20, nomor_antrian)  # ⬅️ DARI +20 TETAP (atau bisa +10 untuk jarak lebih)
            
            # Separator line - turunkan sedikit
            c.setStrokeColorRGB(0.8, 0.8, 0.8)
            c.line(30, height/2 - 15, width - 30, height/2 - 15)  # ⬅️ DARI -10 KE -15
            
            # Info section - turunkan juga
            c.setFont("Helvetica", 10)
            c.drawString(30, height/2 - 40, f"Tanggal: {datetime.now().strftime('%d/%m/%Y')}")  # ⬅️ DARI -35 KE -40
            c.drawString(30, height/2 - 55, f"Waktu: {datetime.now().strftime('%H:%M')}")       # ⬅️ DARI -50 KE -55
            c.drawString(30, height/2 - 70, "Status: MENUNGGU")                                # ⬅️ DARI -65 KE -70
            
            # Footer dengan border
            c.setStrokeColorRGB(0, 0.3, 0.6)
            c.rect(10, 10, width - 20, 30, fill=0)
            c.setFont("Helvetica-Oblique", 9)
            c.drawCentredString(width/2, 25, "Terima kasih atas kunjungan Anda")
            
            c.save()
            print(f"✅ PDF ticket created: {output_path}")
            return output_path
            
        except Exception as e:
            print(f"❌ PDF creation failed: {e}")
            return None

    def auto_print_ticket(self, nomor_antrian):
        """Auto print ticket ke printer default (Windows)"""
        try:
            # Generate PDF dulu
            pdf_path = self.print_ticket_pdf(nomor_antrian)
            
            if pdf_path and os.path.exists(pdf_path):
                # Print PDF ke printer default
                import win32api
                win32api.ShellExecute(0, "print", pdf_path, None, ".", 0)
                print(f"🖨️  Sent to printer: {nomor_antrian}")
                return True
                
        except Exception as e:
            print(f"❌ Auto print failed: {e}")
            # Fallback: buka PDF untuk manual print
            try:
                os.startfile(pdf_path)
                print(f"📄 Opened PDF for manual printing: {nomor_antrian}")
                return True
            except:
                pass
        
        return False
    
    def _ensure_excel_exists(self):
        """Pastikan file Excel ada, buat template jika tidak ada"""
        if not os.path.exists(self.file_path):
            print("📊 Creating new Excel file for user...")
            # Buat folder jika tidak ada
            os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
            self._create_excel_template()
        else:
            print(f"📊 Using existing Excel: {self.file_path}")

    def _create_excel_template(self):
        """Buat template Excel baru untuk user"""
        try:
            print("🔧 Creating Excel template...")
            with pd.ExcelWriter(self.file_path, engine='openpyxl') as writer:
                # Sheet DATA_ANTRIAN
                df_data = pd.DataFrame(columns=['Timestamp', 'Nomor', 'Loket', 'Status', 'Operator'])
                df_data.to_excel(writer, sheet_name='DATA_ANTRIAN', index=False)
                
                # Sheet COUNTERS
                df_counters = pd.DataFrame({
                    'COUNTER_NAME': ['NOMOR_PANGGIL', 'NOMOR_CETAK', 'LAST_RESET'],
                    'VALUE': [1, 1, pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')]
                })
                df_counters.to_excel(writer, sheet_name='COUNTERS', index=False)
                
                # Sheet SETTINGS
                df_settings = pd.DataFrame({
                    'SETTING_NAME': ['SOUND_ENABLED', 'AUTO_BACKUP', 'LOKET_ACTIVE', 'THEME'],
                    'VALUE': [True, True, 4, 'DARK']
                })
                df_settings.to_excel(writer, sheet_name='SETTINGS', index=False)
            
            print("✅ Excel template created successfully!")
            
        except Exception as e:
            print(f"❌ Error creating Excel template: {e}")

    def _safe_excel_operation(self, operation, *args, **kwargs):
        """Safe operation dengan handling file locks"""
        max_retries = 3
        for attempt in range(max_retries):
            try:
                return operation(*args, **kwargs)
            except (PermissionError, IOError) as e:
                if attempt == max_retries - 1:
                    raise e
                print(f"⚠️  File locked, retrying... ({attempt + 1}/{max_retries})")
                import time
                time.sleep(0.5)
    
    def get_counter_value(self, counter_name):
        """Ambil nilai dari sheet COUNTERS"""
        try:
            df = pd.read_excel(self.file_path, sheet_name='COUNTERS')
            value = df[df['COUNTER_NAME'] == counter_name]['VALUE'].values[0]
            print(f"🔧 GET COUNTER: {counter_name} = {value}")
            return value
        except Exception as e:
            print(f"❌ GET COUNTER ERROR: {counter_name} - {e}")
            return 1  # Default value
    
    def update_counter(self, counter_name, new_value):
        """Update nilai di sheet COUNTERS - dengan debug"""
        def _update_operation():
            print(f"🔄 UPDATE COUNTER: {counter_name} -> {new_value}")
            
            # Baca seluruh file
            print("🔧 Reading Excel file...")
            with pd.ExcelFile(self.file_path) as xls:
                df_counters = pd.read_excel(xls, 'COUNTERS')
                df_data = pd.read_excel(xls, 'DATA_ANTRIAN')
                df_settings = pd.read_excel(xls, 'SETTINGS')
            
            print(f"🔧 Before update - {counter_name}: {df_counters[df_counters['COUNTER_NAME'] == counter_name]['VALUE'].values[0]}")
            
            # Update counter
            df_counters.loc[df_counters['COUNTER_NAME'] == counter_name, 'VALUE'] = new_value
            
            print(f"🔧 After update - {counter_name}: {df_counters[df_counters['COUNTER_NAME'] == counter_name]['VALUE'].values[0]}")
            
            # Tulis ulang seluruh file
            print("🔧 Writing updated data to Excel...")
            with pd.ExcelWriter(self.file_path, engine='openpyxl') as writer:
                df_data.to_excel(writer, sheet_name='DATA_ANTRIAN', index=False)
                df_counters.to_excel(writer, sheet_name='COUNTERS', index=False)
                df_settings.to_excel(writer, sheet_name='SETTINGS', index=False)
            
            print(f"✅ UPDATE SUCCESS: {counter_name} = {new_value}")
        
        self._safe_excel_operation(_update_operation)
    
    def add_antrian_record(self, nomor, loket, status='DIPANGGIL', operator='System'):
        """Tambah record baru ke DATA_ANTRIAN"""
        def _add_operation():
            print(f"📝 ADD RECORD: {nomor} -> Loket {loket}")
            
            # Baca seluruh file
            with pd.ExcelFile(self.file_path) as xls:
                df_counters = pd.read_excel(xls, 'COUNTERS')
                df_data = pd.read_excel(xls, 'DATA_ANTRIAN')
                df_settings = pd.read_excel(xls, 'SETTINGS')
            
            # Tambah record baru
            new_record = {
                'Timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'Nomor': nomor,
                'Loket': loket,
                'Status': status,
                'Operator': operator
            }
            df_data = pd.concat([df_data, pd.DataFrame([new_record])], ignore_index=True)
            
            # Tulis ulang seluruh file
            with pd.ExcelWriter(self.file_path, engine='openpyxl') as writer:
                df_data.to_excel(writer, sheet_name='DATA_ANTRIAN', index=False)
                df_counters.to_excel(writer, sheet_name='COUNTERS', index=False)
                df_settings.to_excel(writer, sheet_name='SETTINGS', index=False)
            
            print(f"✅ RECORD ADDED: {nomor} -> Loket {loket}")
        
        self._safe_excel_operation(_add_operation)
    
    def get_setting(self, setting_name):
        """Ambil setting dari sheet SETTINGS"""
        try:
            df = pd.read_excel(self.file_path, sheet_name='SETTINGS')
            value = df[df['SETTING_NAME'] == setting_name]['VALUE'].values[0]
            
            # Convert to proper types
            if setting_name == 'SOUND_ENABLED':
                return bool(value)
            elif setting_name == 'LOKET_ACTIVE':
                return int(value)
            elif setting_name == 'AUTO_BACKUP':
                return bool(value)
            else:
                return value
                
        except Exception as e:
            print(f"❌ GET SETTING ERROR: {setting_name} - {e}")
            # Return default values jika error
            defaults = {
                'SOUND_ENABLED': True,
                'AUTO_BACKUP': True, 
                'LOKET_ACTIVE': 4,
                'THEME': 'DARK'
            }
            return defaults.get(setting_name)
    
    def update_setting(self, setting_name, new_value):
        """Update setting di sheet SETTINGS"""
        def _update_operation():
            print(f"⚙️ UPDATE SETTING: {setting_name} -> {new_value}")
            
            # Baca seluruh file
            with pd.ExcelFile(self.file_path) as xls:
                df_counters = pd.read_excel(xls, 'COUNTERS')
                df_data = pd.read_excel(xls, 'DATA_ANTRIAN')
                df_settings = pd.read_excel(xls, 'SETTINGS')
            
            # Update setting
            df_settings.loc[df_settings['SETTING_NAME'] == setting_name, 'VALUE'] = new_value
            
            # Tulis ulang seluruh file
            with pd.ExcelWriter(self.file_path, engine='openpyxl') as writer:
                df_data.to_excel(writer, sheet_name='DATA_ANTRIAN', index=False)
                df_counters.to_excel(writer, sheet_name='COUNTERS', index=False)
                df_settings.to_excel(writer, sheet_name='SETTINGS', index=False)
            
            print(f"✅ SETTING UPDATED: {setting_name} = {new_value}")
        
        self._safe_excel_operation(_update_operation)

    def force_reset(self):
        """Force reset dengan create file baru"""
        try:
            print("💥 FORCE RESET: Creating new Excel file...")
            
            # Backup file lama
            if os.path.exists(self.file_path):
                backup_path = self.file_path + ".backup"
                os.rename(self.file_path, backup_path)
                print(f"🔧 Backup created: {backup_path}")
            
            # Buat file baru
            self._create_excel_template()
            
            print("✅ FORCE RESET COMPLETED!")
            return True
            
        except Exception as e:
            print(f"❌ FORCE RESET FAILED: {e}")
            return False

# Test the class
if __name__ == "__main__":
    em = ExcelManager()
    print("NOMOR_PANGGIL:", em.get_counter_value("NOMOR_PANGGIL"))
    print("SOUND_ENABLED:", em.get_setting("SOUND_ENABLED"))