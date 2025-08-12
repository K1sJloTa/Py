import os
import shutil

FILE_TYPES = {
    "fotografie": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"],
    "Документи": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx"],
    "videa": [".mp4", ".avi", ".mov", ".mkv"],
    "audio": [".mp3", ".wav", ".aac"],
    "archivy": [".zip", ".rar", ".7z", ".tar", ".gz"],
}

def sort_files_in_folder(folder_path):
    if not os.path.exists(folder_path):
        print(f"Složka '{folder_path}' neexistuje.")
        return

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if os.path.isdir(file_path):
            continue

        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        moved = False

        for folder, extensions in FILE_TYPES.items():
            if ext in extensions:
                target_folder = os.path.join(folder_path, folder)

                if not os.path.exists(target_folder):
                    os.mkdir(target_folder)

                shutil.move(file_path, os.path.join(target_folder, filename))
                print(f"Přesunuto '{filename}' do '{folder}'")
                moved = True
                break

        if not moved:
            target_folder = os.path.join(folder_path, "Ostatní")
            if not os.path.exists(target_folder):
                os.mkdir(target_folder)
            shutil.move(file_path, os.path.join(target_folder, filename))
            print(f"Přesunuto '{filename}' do 'Ostatní'")

if __name__ == "__main__":
    print("Zadejte cestu ke složce, kterou chcete seřadit:")
    folder = input("> ").strip()
    sort_files_in_folder(folder)
    print("Řazení je dokončeno!")
