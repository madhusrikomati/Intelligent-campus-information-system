from flask import Flask, render_template, request, jsonify
import traceback

app = Flask(_name_)

# Basic code explanation dictionary
explanations = {
    "print": "The print() function is used to display output.",
    "for": "A for loop is used to iterate over a sequence.",
    "if": "An if statement is used for decision-making.",
    "def": "The def keyword is used to define a function."
}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    code = request.json.get("code")
    response = {"analysis": "", "errors": "", "suggestion": ""}

    try:
        # Try executing the code safely
        exec(code, {})
        response["analysis"] = "Code executed successfully!"
    except Exception as e:
        response["errors"] = str(e)
        response["suggestion"] = debug_suggestions(str(e))

    # Provide explanations if keywords found
    for key in explanations:
        if key in code:
            response["analysis"] += f"\nHint: {explanations[key]}"

    return jsonify(response)

def debug_suggestions(error_msg):
    if "SyntaxError" in error_msg:
        return "Check for missing colons, brackets, or indentation."
    elif "NameError" in error_msg:
        return "You may be using a variable that hasn’t been defined."
    elif "TypeError" in error_msg:
        return "Check data types of variables and function arguments."
    else:
        return "Review your code for logical errors."

if_name_=="_main_":
app.run(debug=True)