#import subproces
import sys
import tkinter as tk
from tkinter import scrolledtext, filedialog, ttk, messagebox, font
import os
import datetime
import winreg
import sqlite3
import shutil
import hashlib
import ctypes
import psutil
import time
#import socket 
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def check_admin():
    if not ctypes.windll.shell32.IsUserAnAdmin():
        root = tk.Tk()
        root.withdraw()  
        messagebox.showerror("Erreur", " Vous devez exécuter ce programme en tant qu'administrateur.")
        sys.exit()

check_admin()  

class ForensicScanner:
    def __init__(self, root):
        self.root = root
        self.root.title("PyForensic")
        self.root.configure(bg="#003366")  
        self.root.geometry("950x650") 

       # Style de la fenetre
        self.style = ttk.Style()
        self.style.configure('Blue.TFrame', background="#f0f0f0")
        self.style.configure('Blue.TLabel', background="#003366", foreground="white", font=('Helvetica', 10))
        self.style.configure('Blue.TButton', font=('Helvetica', 10, 'bold'), padding=5,background="#003366", foreground="white")
        self.style.map('Blue.TButton',foreground=[('active', 'white')],background=[('active', '#005588')])
        self.style.configure('Blue.TCheckbutton', background="#003366", foreground="white",font=('Helvetica', 10))
        self.style.configure('Blue.TLabelframe', background="#003366", foreground="white")
        self.style.configure('Blue.TLabelframe.Label', background="#003366", foreground="white")
        # Cadre principal
        main_frame = ttk.Frame(root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=35, pady=25)
        
        # En-tête 
        header_frame = ttk.Frame(main_frame, style='Blue.TFrame')
        header_frame.pack(fill=tk.X, pady=(0, 10))
        title_label = tk.Label(header_frame, text="🛡️ ForensicScanner",font=("Verdana", 14,"bold"),fg="#003366")
        title_label.pack(side=tk.LEFT)

        options_frame = ttk.LabelFrame(main_frame, text="Options d'analyse", padding=10)
        options_frame.pack(fill=tk.X, pady=(0, 10))
        
        top_row = ttk.Frame(options_frame)
        top_row.pack(fill=tk.X, pady=(0, 5))
        self.toggle_btn = ttk.Button(top_row,text="Tout cocher", command=self.toggle_all,style='TButton')
        self.toggle_btn.pack(side=tk.LEFT, padx=5)       
       
        row1 = ttk.Frame(options_frame)
        row1.pack(fill=tk.X)
        row2 = ttk.Frame(options_frame)
        row2.pack(fill=tk.X)
        row3 = ttk.Frame(options_frame)
        row3.pack(fill=tk.X)

        self.chk_vars = {
            "Processus": tk.IntVar(),
            "Registre": tk.IntVar(),
            "Utilisateurs": tk.IntVar(),
            "Shellbags": tk.IntVar(),
            "Prefetch": tk.IntVar(),
            "Logs": tk.IntVar(),
            "Historique de navigation": tk.IntVar(),
            "Jumplist": tk.IntVar(),
            "Fichiers Récents": tk.IntVar(),  
            "Analyse Réseau": tk.IntVar() 
        }    

        options = list(self.chk_vars.items())
        for i, (label, var) in enumerate(options):
            frame = row1 if i < 4 else (row2 if i < 8 else row3)
            chk = ttk.Checkbutton(frame, text=label, variable=var, style='TCheckbutton',
                                command=self.update_status)
            chk.pack(side=tk.LEFT, padx=10, pady=2, anchor='w')
        
        # Zone de contrôle
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(fill=tk.X, pady=(0, 5))
        
        self.status_check = tk.IntVar()
        self.status_chk = ttk.Checkbutton(control_frame,variable=self.status_check,state='disabled',style='TCheckbutton')
        self.status_chk.pack(side=tk.LEFT, padx=(0, 5))
        
        self.status_label = ttk.Label(control_frame,text="Prêt à analyser",font=("Verdana", 10, 'bold'),foreground="#004E64",anchor=tk.W)
        self.status_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
 
        btn_frame = ttk.Frame(control_frame)
        btn_frame.pack(side=tk.RIGHT)
        self.btn_scan = tk.Button(btn_frame, text="Lancer l'Analyse", command=self.generate_report, font=("Verdana", 11),fg="white", bg="blue")
        self.btn_scan.grid(row=0, column=0, padx=10)

        self.btn_export = tk.Button(btn_frame, text="Exporter en PDF", command=self.export_to_pdf, font=("Verdana", 11), fg="white", bg="green")
        self.btn_export.grid(row=0, column=1, padx=10)

        self.btn_reset = tk.Button(btn_frame, text="🔄 Nouvelle Analyse", command=self.reset_interface, font=("Verdana", 11))
        self.btn_reset.grid(row=0, column=2, padx=10)

        self.progress_bar = ttk.Progressbar(root, orient="horizontal", length=500, mode="determinate")
        self.progress_bar.pack(pady=10)
                
        # Zone de visualisation
        visualization_frame = ttk.Frame(main_frame)
        visualization_frame.pack(fill=tk.BOTH, expand=True)
        
        self.text_area = scrolledtext.ScrolledText(visualization_frame,width=105,height=15,font=('Consolas', 9),wrap=tk.WORD,bg="white",fg="black",
        insertbackground='black',selectbackground='#004E64',selectforeground='white')
        self.text_area.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Barre de progression 
        progress_frame = ttk.Frame(main_frame)
        progress_frame.pack(fill=tk.X, pady=(5, 0))
        
        self.progress_bar = ttk.Progressbar(progress_frame,orient="horizontal",mode="determinate")
        self.progress_bar.pack(fill=tk.X)
        
        footer_frame = ttk.Frame(main_frame)
        footer_frame.pack(fill=tk.X, pady=(5, 0))
        
        # Copyright
        copyright_label = ttk.Label(footer_frame, text="© 2025 - Tous droits réservés",font=("Verdana", 8),foreground="#666666")
        copyright_label.pack(side=tk.LEFT)
        
        # Bouton À propos 
        about_btn = ttk.Button(footer_frame,text="À propos",command=self.show_about,style='TButton')
        about_btn.pack(side=tk.RIGHT)

    def show_about(self):
        """Affiche la boîte de dialogue À propos"""
        about_text = """PyForensic

Développeurs:
- OUEDRAOGO Barbara
- OUEDRAOGO Dorcas
- OUEDRAOGO Steve

Version: 1.1
Date: Juin 2025

Outil d'analyse forensic
Développé en Python avec Tkinter"""
        messagebox.showinfo("À propos", about_text)

    def toggle_all(self):
        """Bascule entre tout cocher et tout décocher"""
        current_state = any(var.get() for var in self.chk_vars.values())
        new_state = 0 if current_state else 1
        
        for var in self.chk_vars.values():
            var.set(new_state)
        
        self.update_toggle_btn_text()
        self.update_status()

    def update_toggle_btn_text(self):
        """Met à jour le texte du bouton Tout cocher/décocher"""
        if any(var.get() for var in self.chk_vars.values()):
            self.toggle_btn.config(text="Tout décocher")
        else:
            self.toggle_btn.config(text="Tout cocher")

    def update_status(self):
        """Met à jour le statut en fonction des cases cochées"""
        self.update_toggle_btn_text()
        
        if any(var.get() for var in self.chk_vars.values()):
            self.status_check.set(1)
            self.status_label.config(text="Éléments sélectionnés prêts à analyser")
        else:
            self.status_check.set(0)
            self.status_label.config(text="Prêt à analyser")

    def reset_interface(self):
        """Réinitialise l'interface"""
        for var in self.chk_vars.values():
            var.set(0)
        self.text_area.delete("1.0", tk.END)
        self.progress_bar["value"] = 0
        self.status_check.set(0)
        self.status_label.config(text="Prêt à analyser")
        self.toggle_btn.config(text="Tout cocher")

    def analyze_fichiers_recents(self):
        """Analyse les fichiers récemment ouverts"""
        try:
            recent_path = os.path.expanduser("~\\AppData\\Roaming\\Microsoft\\Windows\\Recent")
            result = ["Fichiers récemment ouverts:"]
            
            if os.path.exists(recent_path):
                for item in os.listdir(recent_path):
                    if item.endswith(".lnk"):  
                        full_path = os.path.join(recent_path, item)
                        mtime = datetime.datetime.fromtimestamp(os.path.getmtime(full_path))
                        result.append(f"- {item} (Dernier accès: {mtime})")
            else:
                return "Dossier des fichiers récents introuvable."
            
            return "\n".join(result) if len(result) > 1 else "Aucun fichier récent trouvé"
        except Exception as e:
            return f"Erreur analyse fichiers récents : {e}"

    def analyze_reseau(self):
        """Analyse les connexions réseau actives"""
        try:
            result = ["Connexions réseau actives:"]
            connections = psutil.net_connections()
            
            for conn in connections:
                if conn.status == 'ESTABLISHED':
                    local_addr = f"{conn.laddr.ip}:{conn.laddr.port}" if conn.laddr else "N/A"
                    remote_addr = f"{conn.raddr.ip}:{conn.raddr.port}" if conn.raddr else "N/A"
                    pid = conn.pid
                    try:
                        process = psutil.Process(pid)
                        pname = process.name()
                    except:
                        pname = "N/A"
                    
                    result.append(f"- {pname} (PID: {pid}) | Local: {local_addr} → Remote: {remote_addr}")
            
            return "\n".join(result) if len(result) > 1 else "Aucune connexion réseau active"
        except Exception as e:
            return f"Erreur analyse réseau : {e}"

    def analyze_jumplists(self):
        jumplist_path = os.path.expanduser("~\\AppData\\Roaming\\Microsoft\\Windows\\Recent")
        jumplist_files = [file for file in os.listdir(jumplist_path) if file.endswith(".lnk")]
        if jumplist_files:
            return "\n".join(jumplist_files)
        else:
            return "Aucun fichier JumpList trouvé."

    def scan_processes(self):
        self.progress_bar.step(10)
        self.root.update_idletasks()
        processes = [f"PID: {proc.info['pid']} - Nom: {proc.info['name']}" for proc in psutil.process_iter(attrs=['pid', 'name'])]
        return "\n".join(processes)

    def scan_registry(self):
        self.progress_bar.step(10)
        self.root.update_idletasks()
        suspicious_keys = []
        reg_paths = [r"Software\Microsoft\Windows\CurrentVersion\Run", r"Software\Microsoft\Windows\CurrentVersion\RunOnce"]
        try:
            for path in reg_paths:
                with winreg.OpenKey(winreg.HKEY_CURRENT_USER, path) as key:
                    i = 0
                    while True:
                        try:
                            name, value, _ = winreg.EnumValue(key, i)
                            suspicious_keys.append(f"{name}: {value}")
                            i += 1
                        except OSError:
                            break
        except Exception as e:
            suspicious_keys.append(f"Erreur d'analyse du registre : {e}")
        return "\n".join(suspicious_keys)

    def analyze_users(self):
        self.progress_bar.step(10)
        self.root.update_idletasks()
        users = [user for user in os.listdir("C:\\Users") if os.path.isdir(f"C:\\Users\\{user}")]
        return "\n".join(users)

    def analyze_shellbags(self):
        self.progress_bar.step(10)
        self.root.update_idletasks()
        shellbags = []
        try:
            user_sids = []
            with winreg.OpenKey(winreg.HKEY_USERS, "") as hku:
                i = 0
                while True:
                    try:
                        sid = winreg.EnumKey(hku, i)
                        if sid.endswith("_Classes"):
                            i += 1
                            continue
                        user_sids.append(sid)
                        i += 1
                    except OSError:
                        break
            paths = [
                "Software\\Microsoft\\Windows\\Shell\\BagMRU",
                "Software\\Microsoft\\Windows\\Shell\\Bags",
                "Software\\Microsoft\\Windows\\ShellNoRoam\\BagMRU",
                "Software\\Microsoft\\Windows\\ShellNoRoam\\Bags"
            ]
            for sid in user_sids:
                for path in paths:
                    full_path = sid + r"\\" + path
                    try:
                        with winreg.OpenKey(winreg.HKEY_USERS, full_path) as key:
                            i = 0
                            while True:
                                try:
                                    name, _, _ = winreg.EnumValue(key, i)
                                    shellbags.append(f"[{sid}] {path} -> Entrée : {name}")
                                    i += 1
                                except OSError:
                                    break
                    except FileNotFoundError:
                        continue
        except Exception as e:
            shellbags.append(f"Erreur Shellbags : {e}")
        return "\n".join(shellbags)

    def analyze_prefetch(self):
        prefetch_path = "C:\\Windows\\Prefetch"
        self.progress_bar.step(10)
        self.root.update_idletasks()
        if not os.path.exists(prefetch_path):
            return "Dossier Prefetch introuvable."
        prefetch_files = [file for file in os.listdir(prefetch_path)]
        return "\n".join(prefetch_files)

    def analyze_logs(self):
        logs_path = "C:\\Windows\\System32\\winevt\\Logs"
        self.progress_bar.step(10)
        self.root.update_idletasks()
        if os.path.exists(logs_path):
            logs_files = [file for file in os.listdir(logs_path) if file.endswith(".evtx")]
        else:
            logs_files = ["Dossier des logs introuvable"]
        return "\n".join(logs_files)

    def analyze_browser_history(self):
        self.progress_bar.step(10)
        self.root.update()  # 

        browser_paths = {
            "Chrome": os.path.expanduser("~\\AppData\\Local\\Google\\Chrome\\User Data\\Default\\History"),
            "Edge": os.path.expanduser("~\\AppData\\Local\\Microsoft\\Edge\\User Data\\Default\\History"),
        }

        history_entries = []
        epoch_offset = 11644473600000000
        two_days_ago = int((time.time() - (2 * 86400)) * 1000000) + 116444736000000000  

        for browser, path in browser_paths.items():
            if os.path.exists(path):
                temp_copy = f"{path}_copy"
                try:
                    shutil.copy2(path, temp_copy)
                    conn = sqlite3.connect(temp_copy)
                    cursor = conn.cursor()
                    cursor.execute("SELECT url, title FROM urls ORDER BY last_visit_time DESC LIMIT 50")
                    for row in cursor.fetchall():
                        history_entries.append(f"[{browser}] {row[1]} - {row[0]}")
                    conn.close()
                except Exception as e:
                    history_entries.append(f"Erreur historique {browser}: {e}")
                finally:
                    if os.path.exists(temp_copy):
                        os.remove(temp_copy)
        return "\n".join(history_entries) if history_entries else "Aucun historique détecté."

    def generate_report(self):
        if not any(var.get() for var in self.chk_vars.values()):
            messagebox.showwarning(
            "Aucune sélection",
            "Veuillez sélectionner au moins un élément à analyser avant de lancer l'analyse.",
                parent=self.root
            )
            return
        self.progress_bar["value"] = 0
        self.status_label.config(text="🔎 Analyse en cours...")
        self.root.update_idletasks()

        report = f"--- Rapport Forensic ---\nDate: {datetime.datetime.now()}\n\n"

    
        selected_options = sum(var.get() for var in self.chk_vars.values())
        step = 100 / selected_options if selected_options > 0 else 0

        if self.chk_vars["Processus"].get():
            report += f"🔍 Processus:\n{self.scan_processes()}\n\n"
            self.progress_bar.step(step)
            self.root.update_idletasks()
            
        if self.chk_vars["Registre"].get():
            report += f"🏛️ Registre:\n{self.scan_registry()}\n\n"
            self.progress_bar.step(step)
            self.root.update_idletasks()
            
        if self.chk_vars["Utilisateurs"].get():
            report += f"👥 Utilisateurs:\n{self.analyze_users()}\n\n"
            self.progress_bar.step(step)
            self.root.update_idletasks()
            
        if self.chk_vars["Shellbags"].get():
            report += f"📂 Shellbags:\n{self.analyze_shellbags()}\n\n"
            self.progress_bar.step(step)
            self.root.update_idletasks()
            
        if self.chk_vars["Prefetch"].get():
            report += f"⚡ Prefetch:\n{self.analyze_prefetch()}\n\n"
            self.progress_bar.step(step)
            self.root.update_idletasks()
            
        if self.chk_vars["Logs"].get():
            report += f"📜 Logs:\n{self.analyze_logs()}\n\n"
            self.progress_bar.step(step)
            self.root.update_idletasks()
            
        if self.chk_vars["Historique de navigation"].get():
            report += f"🌐 Historique de navigation:\n{self.analyze_browser_history()}\n\n"
            self.progress_bar.step(step)
            self.root.update_idletasks()
            
        if self.chk_vars["Jumplist"].get():
            report += f"📑 JumpLists:\n{self.analyze_jumplists()}\n\n"
            self.progress_bar.step(step)
            self.root.update_idletasks()
            
        if self.chk_vars["Fichiers Récents"].get():
            report += f"📝 Fichiers récemment ouverts:\n{self.analyze_fichiers_recents()}\n\n"
            self.progress_bar.step(step)
            self.root.update_idletasks()
            
        if self.chk_vars["Analyse Réseau"].get():
            report += f"🌐 Analyse réseau:\n{self.analyze_reseau()}\n\n"
            self.progress_bar.step(step)
            self.root.update_idletasks()

        hashval = hashlib.sha256(report.encode()).hexdigest()
        report += f"🔐 SHA256 du rapport : {hashval}\n"

        self.text_area.delete("1.0", tk.END)
        self.text_area.insert(tk.END, report)
        self.progress_bar["value"] = 100
        self.status_label.config(text="✅ Analyse terminée")
        return report

    def export_to_pdf(self):
        content = self.text_area.get("1.0", tk.END).strip()
        if not content:
            messagebox.showwarning("Avertissement", "Aucun contenu à exporter.")
            return

        save_path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("Fichier PDF", "*.pdf")])
        if not save_path:
            return

        try:
            lines = content.splitlines()
            pdf = canvas.Canvas(save_path, pagesize=A4)
            width, height = A4
            x_margin = 50
            y_position = height - 50
            line_height = 15
            page_number = 1

            title_keywords = [
                "🔍 Processus", "🏛️ Registre", "👥 Utilisateurs", "📂 Shellbags",
                "⚡ Prefetch", "📜 Logs", "🌐 Historique de navigation", "📑 JumpLists",
                "📝 Fichiers récemment ouverts", "🌐 Analyse réseau", "🔐 SHA256 du rapport"
            ]

            def footer(page_num):
                pdf.setFont("Helvetica", 9)
                pdf.drawCentredString(width / 2, 20, f"Page {page_num}")

            pdf.setFont("Helvetica-Bold", 14)
            pdf.drawString(x_margin, y_position, "Rapport d'analyse Forensic")
            y_position -= 30
            pdf.setFont("Helvetica", 11)

            for line in lines:
                if y_position < 50:
                    footer(page_number)
                    pdf.showPage()
                    page_number += 1
                    y_position = height - 50
                    pdf.setFont("Helvetica", 11)

                if line.strip() in title_keywords:
                    pdf.setFont("Helvetica-Bold", 12)
                    pdf.drawString(x_margin, y_position, line.strip())
                    pdf.setFont("Helvetica", 11)
                else:
                    pdf.drawString(x_margin, y_position, line.strip())

                y_position -= line_height

            footer(page_number)
            pdf.save()
            messagebox.showinfo("Succès", f"Rapport Enregistré!!!")

        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'exportation PDF : {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ForensicScanner(root)
    root.mainloop() 