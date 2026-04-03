from flask import Flask,request,render_template,redirect,url_for
import zipfile
import json
import os
import requests

def send_text(message):
    response = requests.post(
        "https://textbelt.com/text",
        data={
            "phone":"+15855209798",  # ✅ fixed (string)
            "message":message,
            "key":'b1c0cc90a35f15f6bd1bc202479b5ce213c52a22KIqnBwl1tL00WFPkHv3XMJv9v'
        }
    )
contactMessageSent = False

app = Flask(__name__,template_folder=".")

@app.route("/")
def homePage():
    return render_template("index.html")

@app.route("/uploadFolder",methods=["post"])
def uploadFolder():
    filePaths = request.files.getlist("userFiles")

    followings = set()
    followers = set()

    followersFile = False
    followingFile = False

    for file in filePaths:
        fileName = file.filename.lower()
        fileContent = json.loads(file.read().decode("utf-8"))

        if "following.json" in fileName:
            followingFile = True
            for user in fileContent.get("relationships_following", []):
                followings.add(user["title"])

        if "followers_1.json" in fileName:
            followersFile = True

            if isinstance(fileContent, dict):
                fileContent = [fileContent]

            for user in fileContent:
                followers.add(user["string_list_data"][0]["value"])
        else:
            continue

    if followersFile and followingFile:
        final = followings-followers
        final = list(final)[:3]
        return render_template("results.html",users=final)
    else:
        return redirect(url_for("homePage"))

@app.route("/contactForm",methods=["post"])
def contactForm():
    username = request.form.get("username")
    userMessage = request.form.get("userMessage")
    send_text(f"User: {username} - {userMessage}")
    return render_template("index.html",contactMessageSent=True)

port = int(os.environ.get("PORT", 10000))  # ✅ added

if __name__ == "__main__":  # ✅ added
    app.run(host="0.0.0.0", port=port)
