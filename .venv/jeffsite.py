from flask import Flask, url_for, redirect, request, render_template

app = Flask(__name__)

MAX = 10
counter = 0


@app.route('/')
def home():
    return render_template('home.html', counterh=counter, MAXH=MAX)

@app.route('/pressed', methods = ['post', 'get'])
def count():
    global counter
    if counter < MAX:
        counter = counter +1
    return redirect("https://discord.com/oauth2/authorize?client_id=1403391763510464663&permissions=534723749952&integration_type=0&scope=bot")

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True)