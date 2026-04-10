from flask import Flask, render_template, request

app = Flask(__name__)

# Home page
@app.route('/')
def home():
    return render_template('index.html')

# Courses page
@app.route('/courses')
def courses():
    course_list = ["Python", "Java", "Web Development", "Data Science"]
    return render_template('courses.html', courses=course_list)

# Registration form submit
@app.route('/register', methods=['POST'])
def register():
    name = request.form['name']
    course = request.form['course']
    return render_template('success.html', name=name, course=course)

if __name__ == '__main__':
    app.run(debug=True)