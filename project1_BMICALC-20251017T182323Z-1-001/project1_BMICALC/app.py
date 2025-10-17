from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def calculate_bmi(height_cm, weight_kg):
    """Calculate BMI and return category"""
    if height_cm <= 0 or weight_kg <= 0:
        return None, None
    
    # Convert height to meters
    height_m = height_cm / 100
    # Calculate BMI
    bmi = weight_kg / (height_m ** 2)
    bmi = round(bmi, 1)
    
    # Determine category
    if bmi < 18.5:
        category = "Underweight"
        color = "#3498db"  # Blue
    elif 18.5 <= bmi < 25:
        category = "Normal"
        color = "#2ecc71"  # Green
    elif 25 <= bmi < 30:
        category = "Overweight"
        color = "#f39c12"  # Orange
    else:
        category = "Obese"
        color = "#e74c3c"  # Red
    
    return bmi, category, color

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        height = float(request.form['height'])
        weight = float(request.form['weight'])
        
        bmi, category, color = calculate_bmi(height, weight)
        
        if bmi is None:
            return jsonify({'error': 'Please enter valid positive numbers for height and weight'})
        
        return jsonify({
            'bmi': bmi,
            'category': category,
            'color': color
        })
    
    except ValueError:
        return jsonify({'error': 'Please enter valid numbers for height and weight'})
    except Exception as e:
        return jsonify({'error': 'An error occurred while calculating BMI'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)