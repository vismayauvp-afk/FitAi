from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "fitai_secret_key"

# ----------------- HOME -----------------
@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

# ----------------- PLAN -----------------
@app.route("/plan", methods=["GET", "POST"])
def plan():
    if "progress" not in session:
        session["progress"] = 0

    if request.method == "POST":
        age = request.form.get("age")
        weight = request.form.get("weight")
        height = request.form.get("height")
        goal = request.form.get("goal")

        session["user"] = {
            "age": age,
            "weight": weight,
            "height": height,
            "goal": goal
        }

    return render_template(
        "plan.html",
        user=session.get("user"),
        progress=session["progress"]
    )

# ----------------- COMPLETE DAY -----------------
@app.route("/complete", methods=["POST"])
def complete():
    if "progress" not in session:
        session["progress"] = 0

    if session["progress"] < 100:
        session["progress"] += 10

    return redirect(url_for("plan"))

# ----------------- DAILY PLAN -----------------

# ----------------- WEEKLY PLAN -----------------
@app.route("/weekly", methods=["GET"])
def weekly():
    week_plan = {
        "Monday": {
            "workout": "Full Body Workout",
            "diet": "Oats, Rice + Dal, Fruits"
        },
        "Tuesday": {
            "workout": "Cardio + Abs",
            "diet": "Eggs / Paneer, Roti, Veggies"
        },
        "Wednesday": {
            "workout": "Upper Body",
            "diet": "Smoothie, Rice + Veg"
        },
        "Thursday": {
            "workout": "Lower Body",
            "diet": "Curd, Roti, Salad"
        },
        "Friday": {
            "workout": "HIIT",
            "diet": "Light meals + Fruits"
        },
        "Saturday": {
            "workout": "Yoga & Stretching",
            "diet": "Balanced meals"
        },
        "Sunday": {
            "workout": "Rest Day",
            "diet": "Cheat meal (controlled)"
        }
    }

    return render_template("weekly.html", week_plan=week_plan)

# ----------------- RUN -----------------
@app.route("/tips", methods=["GET"])
def tips():
    tips_list = [
        "💧 Drink at least 2 liters of water daily.",
        "🥗 Include a variety of vegetables in your diet.",
        "🏋️‍♂️ Always warm-up before starting your workout.",
        "🛌 Ensure 7-8 hours of sleep for better recovery.",
        "📏 Track your progress weekly to stay motivated.",
        "🥑 Include healthy fats like nuts, seeds, and avocado.",
        "🧘 Take short breaks during work to stretch your body."
    ]
    return render_template("tips.html", tips=tips_list)
@app.route("/bmi", methods=["GET", "POST"])
def bmi():
    bmi_value = None
    category = None

    if request.method == "POST":
        weight = float(request.form.get("weight"))
        height = float(request.form.get("height")) / 100  # convert cm to meters

        bmi_value = round(weight / (height ** 2), 1)

        if bmi_value < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi_value < 24.9:
            category = "Normal weight"
        elif 25 <= bmi_value < 29.9:
            category = "Overweight"
        else:
            category = "Obese"

    return render_template("bmi.html", bmi=bmi_value, category=category)
@app.route("/daily", methods=["GET", "POST"])
def daily():
    workout = [
        "5 min Warm-up",
        "20 Push-ups",
        "30 Squats",
        "15 Sit-ups",
        "5 min Stretching"
    ]

    diet = [
        "Breakfast: Oats + Fruit",
        "Lunch: Rice + Dal + Veggies",
        "Snack: Nuts or Fruit",
        "Dinner: Light meal"
    ]

    # Initialize progress if not in session
    if "daily_progress" not in session:
        session["daily_progress"] = 0

    if request.method == "POST":
        # Count checked items
        completed = request.form.getlist("completed")
        total = len(workout) + len(diet)
        session["daily_progress"] = int(len(completed) / total * 100)

    return render_template(
        "daily.html",
        workout=workout,
        diet=diet,
        progress=session["daily_progress"]
    )
@app.route("/profile", methods=["GET", "POST"])
def profile():
    if "user" not in session:
        # Redirect to plan if no user data
        return redirect(url_for("plan"))

    user = session["user"]

    if request.method == "POST":
        # Update user info
        user["age"] = request.form.get("age")
        user["weight"] = request.form.get("weight")
        user["height"] = request.form.get("height")
        user["goal"] = request.form.get("goal")
        session["user"] = user

    # Calculate overall progress (example: just daily_progress for now)
    overall_progress = session.get("daily_progress", 0)

    return render_template(
        "profile.html",
        user=user,
        overall_progress=overall_progress
    )
@app.route("/analytics")
def analytics():
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    workouts_completed = [3, 4, 2, 5, 4, 3, 4]
    calories_burned = [200, 300, 150, 400, 350, 250, 300]

    return render_template(
        "analytics.html",
        days=days,
        workouts=workouts_completed,
        calories=calories_burned
    )



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
