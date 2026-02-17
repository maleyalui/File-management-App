import os
import sys
##These are taken from in bulit python libraries to
#manipulate the operating system

def get_user_folder():
## This is like the folder_path= propmt("Enter folder path")
    folder_path= input("Enter folder path:")
    print(folder_path)
    isdir = os.path.isdir(folder_path)
    
    ### USE EITHER WHILE LOOP, FOR LOOP OR RECURCIVE FUNC TO GIVE 
    ##MULTIPLE TRIALS
    

    if not isdir:
        print("Invalid path entered")
        sys.exit()
    
    return folder_path