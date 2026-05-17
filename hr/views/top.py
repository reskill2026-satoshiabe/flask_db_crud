from flask import render_template, request
from hr import app

@app.route('/')
def top():
    return render_template('top.html')
