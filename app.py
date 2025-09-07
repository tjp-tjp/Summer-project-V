from flask import Flask, render_template

#Create Flask application
app = Flask(__name__, template_folder='templates')

#create a route (URL endpoint)
#create a homepage route
@app.route('/')
def homepage():
    return render_template('index.html')

#create a login route
@app.route('/login')
def login():
    return render_template('login.html')

#create a register route
@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/timetable')
def timetable():
    return render_template('timetable.html')

@app.route('/timetable-coach')
def timetable_coach():
    return render_template('timetable-coach.html')

@app.route('/timetable-day')
def timetable_day():
    return render_template('/timetable-day.html')

@app.route('/timetable-grade')
def timetable_grade():
    return render_template('/timetable-grade.html')



if __name__ == '__main__':
    app.run(debug=True)