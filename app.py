import flask as ft
from flask import *
import  os

com=ft.Flask(__name__)
folders=os.path.join(os.getcwd(),"uploads")
print(folders)
if not os.path.exists(folders):
     os.makedirs(folders)
com.config["folders"]=folders
def list_folders():
    list=os.listdir(com.config["folders"])
    kl=[name for name in list if os.path.isdir(os.path.join(com.config["folders"], name))]
    return kl

def count_files():
    fie=com.config["folders"]
    files = []
    for root, dirs, filenames in os.walk(fie):
        for f in filenames:
            files.append(f)
    filshy=len(files)
    return filshy



# app.py
@com.route("/", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        uploded = request.files["fileupload"]
        filepath = os.path.join(com.config["folders"], uploded.filename)
        uploded.save(filepath)
        print(uploded.filename)
        return "success"

    cf = count_files()
    lf = list_folders()
    return render_template("browser.html", folders=lf, filecount=cf)
@com.route("/create_folder",methods=["POST"])
def folders():
    createfolder = None
    lf = list_folders()
    if request.method=="POST":
        createfolder = request.form.get("folder_name")
    if createfolder:
        folder_path=os.path.join(com.config["folders"],createfolder)
        if not os.path.exists(folder_path):
              os.makedirs(folder_path)

    return redirect(url_for("upload"))
@com.route('/list_files')
def list_files():
    folder = request.args.get('folder')
    folder_path = os.path.join("uploads", folder)
    if not os.path.isdir(folder_path):
        return jsonify([])
    files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
    return jsonify(files)

if __name__=="__main__":
    com.run(host="0.0.0.0",port=5000,debug=True)
