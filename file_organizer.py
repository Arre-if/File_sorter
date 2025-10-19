import os
import shutil

source_folder = r"C:/Users/arifa/OneDrive/Рабочий стол/Learning"

extensions_dic = {
    "PDF's": [".pdf"],
    " WORD ": [".docx", ".txt"],
    "IMAGES": [".jpg", ".jpeg", ".png", ".gif"],
    "PRESENTATIONS": [".pptx"]
}


for i in os.listdir(source_folder):
    full_path = os.path.join(source_folder, i)
    if os.path.isfile(full_path):
        ext = os.path.splitext(i)[1].lower()
        print(i, ext)

        for folder, extensions in extensions_dic.items():
            if ext in extensions:
                # Создаём папку внутри исходной
                # убираем лишние пробелы
                folder_path = os.path.join(source_folder, folder.strip())
                os.makedirs(folder_path, exist_ok=True)
                shutil.move(full_path, os.path.join(folder_path, i))
                break
