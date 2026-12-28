def main():
    filename=extensions(input("File name:"))
    if filename[-4:]==".jpg" or filename[-4:]==".jpeg":
        print("image/jpeg")
    elif filename[-4:]==".gif":
        print("image/gif")
    elif filename[-4:]==".png":
        print("image/png")
    elif filename[-4:]==".pdf":
        print("application/pdf")
    elif filename[-4:]==".txt":
        print("text/plain")
    elif filename[-4:]==".zip":
        print("application/zip")
    else:
        print("application/octet-stream")


def extensions(ext):
    return ext.lower().strip()

main()