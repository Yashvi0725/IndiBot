from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    user_input = request.json.get("msg", "").lower()

    if user_input in ['bye', 'exit', 'quit']:
        return jsonify({"reply": "Bye! Have a great day 👋"})
    elif "capital" in user_input and "india" in user_input:
        return jsonify({"reply": "The capital of India is New Delhi."})
    elif "prime minister" in user_input or "pm of india" in user_input:
        return jsonify({"reply": "The current Prime Minister of India is Narendra Modi."})
    elif "currency" in user_input and "india" in user_input:
        return jsonify({"reply": "The currency of India is the Indian Rupee (₹)."})
    elif "national animal" in user_input:
        return jsonify({"reply": "The national animal of India is the Bengal Tiger."})
    elif "national bird" in user_input:
        return jsonify({"reply": "The national bird of India is the Indian Peacock."})
    elif "national flower" in user_input:
        return jsonify({"reply": "The national flower of India is the Lotus."})
    elif any(op in user_input for op in ['+', '-', '*', '/']):
        try:
            result = eval(user_input)
            return jsonify({"reply": f"The answer is {result}"})
        except:
            return jsonify({"reply": "Sorry, I could not calculate that. Try something like 2+2."})
    elif "largest planet" in user_input:
        return jsonify({"reply": "The largest planet in our solar system is Jupiter."})
    elif "fastest land animal" in user_input:
        return jsonify({"reply": "The fastest land animal is the cheetah."})
    elif "who invented light bulb" in user_input:
        return jsonify({"reply": "Thomas Edison invented the practical light bulb."})
    elif "who discovered gravity" in user_input:
        return jsonify({"reply": "Sir Isaac Newton discovered gravity."})
    else:
        return jsonify({"reply": "Sorry, I don't know that yet. You can teach me by adding more if-else statements!"})

if __name__ == "__main__":
    app.run(debug=True)
