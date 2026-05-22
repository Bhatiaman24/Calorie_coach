from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def welcome():
    return render_template('welcome.html')

@app.route('/calorie', methods=['POST', 'GET'])
def calorie():
    if request.method == 'POST':
        # Process the form data and calculate the calories
        age = request.form['age']
        height = request.form['height']
        weight = request.form['weight']
        gender = request.form['gender']

        # Calculate the base calorie intake (simple example formula)
        if gender == 'male':
            calorie_intake = 10 * float(weight) + 6.25 * float(height) - 5 * float(age) + 5
        else:
            calorie_intake = 10 * float(weight) + 6.25 * float(height) - 5 * float(age) - 161
        
        return render_template('exercise.html', calories=round(calorie_intake, 2))
    
    return render_template('calorie.html')


@app.route('/exercise', methods=['GET', 'POST'])
def exercise():
    if request.method == 'POST':
        # Receive calories from the previous step
        calories = float(request.form['calories'])
        return render_template('exercise.html', calories=calories)
    else:
        # If accessed directly via GET, return exercise page with dummy calories
        return render_template('exercise.html', calories=2000.0)

@app.route('/result', methods=['POST'])
def result():
    # Retrieve exercise level and calories from exercise.html form
    exercise = request.form['exercise']
    calories = float(request.form.get('calories'))  # Original calorie intake

    # Adjust calorie intake based on exercise level
    if exercise == 'none':
        adjusted_calories = calories
    elif exercise == 'light':
        adjusted_calories = calories * 1.2
    elif exercise == 'moderate':
        adjusted_calories = calories * 1.5
    elif exercise == 'intense':
        adjusted_calories = calories * 1.8
    else:
        adjusted_calories = calories  # Default case if no valid exercise type

    # Pass the adjusted calorie intake to result.html
    return render_template('result.html', adjusted_calories=round(adjusted_calories, 2))

# New route for the Thank You page
@app.route('/thank_you')
def thank_you():
    return render_template('thank_you.html')

if __name__ == '_main_':
    app.run(debug=True)