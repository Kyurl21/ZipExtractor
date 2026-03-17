from zipfile import ZipFile
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


def selectZipFolder() -> None:
    folder = filedialog.askdirectory(title="Select ZIP folder")
    if folder:
        inputPath.set(folder)
        

def selectOutputFolder()->None:
    folder = filedialog.askdirectory(title="Select Ouput folder")
    if folder:
        outputPath.set(folder)

def runExtraction()->None:
    zipFolder = inputPath.get().strip()
    outputFolder = outputPath.get().strip()
    
    if not zipFolder or not outputFolder:
        messagebox.showerror("Error","Select an Input and an Output Folder")
        return

    zipFolder = Path(zipFolder)
    outputFolder = Path(outputFolder)

    # disabled Extraction button while extracting
    startButton.config(state="disabled")
    progressBar["value"] = 0
    statusText.set("Starting extraction...")
    root.update_idletasks()

    try: 
        extracted_count, skipepd_count = processingZIP(zip_dir=zipFolder, extracting_dir=outputFolder)

        statusText.set("Finished")
        messagebox.showinfo(
            "Finish",
            "Extraction Complet.\n\n"
            f"Extracted: {extracted_count}\n"
            f"Skipped: {skipepd_count}"
        )
    except Exception as e:
        messagebox.showerror("Error",str(e))
    finally:
        startButton.config(state="normal")

def processingZIP(zip_dir: Path, extracting_dir:Path):
    extracted_count = 0
    skipped_count = 0 

    zipFiles = list(zip_dir.glob("*.zip"))
    
    if not zipFiles:
        messagebox.showerror("Error","No Zip Files found in the Folder")
        return
    
    progressBar["maximum"] = len(zipFiles)

    for index, zip in enumerate(zipFiles,start=1):
        targetDir = extracting_dir / zip.stem
        
        statusText.set(f"Processing: {zip.name}")

        if not targetDir.exists():
            extractingZip(zip=zip, targetDir=targetDir)
            extracted_count += 1
        else:
            skipped_count += 1
        
        progressBar["value"] = index
        root.update_idletasks()


    return extracted_count, skipped_count


def extractingZip(zip: Path, targetDir: Path)-> None:
    with ZipFile(zip) as zipObj:
        zipObj.extractall(targetDir)


root = tk.Tk()

# mainwindow attribut
root.title("ZIP Extractor")
root.geometry("570x440")
root.resizable(False,False)
root.configure(bg="#f4f6f8")

# Style
root.option_add("*Font", ("Segoe UI", 10))
root.option_add("*Entry.Relief", "flat")
root.option_add("*Button.Relief", "flat")

# Style progressbar
style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Modern.Horizontal.TProgressbar",
    troughcolor="#dfe6ee",
    background="#4a90e2",
    bordercolor="#dfe6ee",
    lightcolor="#4a90e2",
    darkcolor="#4a90e2"
)

# path variables
inputPath = tk.StringVar()
outputPath = tk.StringVar()
statusText = tk.StringVar(value="Ready")

# Titel
tk.Label(
    root,
    text="ZIP Extractor",
    font=("Segoe UI", 16, "bold"),
    bg="#f4f6f8",
    fg="#1f2933"
).pack(anchor="w", padx=16, pady=(16, 8))
tk.Label(
    root,
    text="Select an input folder with ZIP files and an output folder for extraction.",
    bg="#f4f6f8",
    fg="#354657"
).pack(anchor="w", padx=16, pady=(0, 12))

# input fields
tk.Label(root, text="ZIP folder", bg="#f4f6f8", fg="#1f2933").pack(anchor="w", padx=16)
tk.Entry(
    root,
    textvariable=inputPath,
    width=65,
    bg="white",
    fg="#1f2933",
    insertbackground="#1f2933"
).pack(padx=16, pady=6, anchor="w")
tk.Button(
    root,
    text="Select folder",
    command=selectZipFolder,
    bg="#e5e7eb",
    fg="#111827",
    activebackground="#d1d5db",
    activeforeground="#111827",
    padx=10,
    pady=4
).pack(padx=16, anchor="w")

# output fields
tk.Label(root, text="Output folder", bg="#f4f6f8", fg="#1f2933").pack(anchor="w", padx=16, pady=(14, 0))
tk.Entry(
    root,
    textvariable=outputPath,
    width=65,
    bg="white",
    fg="#1f2933",
    insertbackground="#1f2933"
).pack(padx=16, pady=6, anchor="w")

tk.Button(
    root,
    text="Select folder",
    command=selectOutputFolder,
    bg="#e5e7eb",
    fg="#111827",
    activebackground="#d1d5db",
    activeforeground="#111827",
    padx=10,
    pady=4
).pack(padx=16, anchor="w")

# progressbar
progressBar = ttk.Progressbar(
    root,
    orient="horizontal",
    length=520,
    mode="determinate",
    style="Modern.Horizontal.TProgressbar"
)
progressBar.pack(padx=16, pady=(18, 6), anchor="w")

# status label
tk.Label(
    root,
    textvariable=statusText,
    bg="#f4f6f8",
    fg="#52606d"
).pack(anchor="w", padx=16)

# start extraction button
startButton = tk.Button(
    root,
    text="Extract ZIP files",
    command=runExtraction,
    bg="#4a90e2",
    fg="white",
    activebackground="#357abd",
    activeforeground="white",
    padx=12,
    pady=6
)
startButton.pack(pady=18, anchor="center")



root.mainloop()