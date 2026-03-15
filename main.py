import os
import shutil
try:
    Username = input("Enter your name: ")
    path=fr"C:\Users\{Username}\Downloads"
    files=os.listdir(path)
    types={"Images": [".jpg", ".jpeg", ".png", ".gif"],
        "Documents": [".pdf", ".doc", ".docx", ".txt"]}
    for i in files:
        full_path = os.path.join(path, i)
        if(os.path.isfile(full_path)):
            ext = os.path.splitext(i)[1] #Gets the Extension
            for category, extensions in types.items():
                if ext.lower() in extensions:
                    folder = os.path.join(path, category)
                    
                    # create folder if it doesn't exist
                    if not os.path.exists(folder):
                        os.mkdir(folder)
                        
                    #Moving to folder
                    shutil.move(full_path, os.path.join(folder, i))
                    break
    print("Successfully Completed!")
except KeyboardInterrupt:
    print("\nInput cancelled by user. Closing gracefully...")

