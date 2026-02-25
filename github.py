from flask import Flask, request, jsonify, render_template
import requests

app = Flask(__name__)
base_url = "https://api.github.com/users/"

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        githubname = request.form.get("githubname")
        response_user = requests.get(base_url + githubname)
        response_repos = requests.get(base_url + githubname + "/repos")
        repos = response_repos.json()
        user_info = response_user.json()
        
        
        if "message" in user_info and user_info["message"] == "Not Found":
            return render_template("index.html", error="Kullanıcı bulunamadı.")
        
        else:
            return render_template("index.html", user_info=user_info, repos=repos)
    
    else:
        return render_template("index.html")

    

if __name__ == '__main__':
    app.run(debug=True)
    