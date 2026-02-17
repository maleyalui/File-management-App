from user_folder import get_user_folder
from file_sys import listFolderFiles
from file_sys import move_files
import os


IMAGES=[".jpg",".jpeg",".png"]
MUSIC=[".mp3", ".wav"]
PDF=[".pdf"]
ZIP=[".rar",".tar",".zip"]


def main():
    print("Welcome to folder managing app")
    print("______________________________")
    working_folder=get_user_folder()
    items = listFolderFiles(working_folder)

    for item in items:
        ## print("single item is",item)
         splitFiles= os.path.splitext(item)
        ## print("file name is",splitFiles[0])
         ##print("extension is",splitFiles[1])
         extension = splitFiles[1]

         folder_name = "Other"

         if extension in MUSIC:
             # print(f"for file {item} is MUSIC")
              folder_name = "Music"
         elif extension in IMAGES:
            #print(f"for file {item} is IMAGE")
            folder_name = "Image"
         elif extension in PDF:
           # print(f"for file {item} is PDF")
            folder_name = "Pdf"
         elif extension in ZIP:
           # print(f"for file {item} is ZIP")
            folder_name = "Zip"
         else:
            # print(f"for file {item} is OTHERS")
             folder_name = "Other"
        
        # print("The folder type is",folder_name)
         move_files(filename=item,working_dir=working_folder,folder_name=folder_name)
                


main()