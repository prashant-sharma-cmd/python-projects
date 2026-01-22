import glob

myfiles = glob.glob(r"test_files\*.txt")

for files in myfiles:
    with open(files, "r") as file:
        print(file.read())