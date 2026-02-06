from flask import Flask, render_template, request
from google import genai
from google.genai import types

# Initialize Client
# WARN: Please use an Environment Variable for your key in production!
client = genai.Client(api_key="AIzaSyBkJYU0szwPmr8BNERkUh_5Vn4-sY9BCXA") 

app = Flask(__name__)

@app.route('/')
def hello_world():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        user_message = request.json.get('message')

        response = client.models.generate_content(
            # CHANGE THIS LINE BELOW: Use 'gemini-1.5-flash' or 'gemini-2.0-flash'
            model='gemini-1.5-flash', 
            contents=types.Part.from_text(text=user_message),
            config=types.GenerateContentConfig(
                temperature=0,
                top_p=0.95,
                top_k=20,
            ),
        )
        return response.text
        
    except Exception as e:
        # Print the error to your VS Code/Terminal so you can see it
        print(f"Server Error: {e}")
        # Send the error text to the frontend so you know why it failed
        return f"Error: {str(e)}", 500

if __name__ == '__main__':
    app.run(debug=True)