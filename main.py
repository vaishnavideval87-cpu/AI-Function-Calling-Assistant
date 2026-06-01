import requests

# ---------------- MEMORY ---------------- #
memory = []

# ---------------- WEATHER TOOL ---------------- #
def get_weather(city):
    if not city or city.strip() == "":
        return "❌ Please write: weather in Delhi"

    try:
        api_key = "To run this project, add your own API key in the code"

        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        res = requests.get(url, timeout=10)
        data = res.json()

        if res.status_code != 200:
            return f"❌ City not found: {data.get('message')}"

        temp = data["main"]["temp"]
        return f"🌦️ {city.title()} temperature: {temp}°C"

    except Exception as e:
        return f"❌ Weather error: {str(e)}"


# ---------------- CALCULATOR TOOL ---------------- #
def calculator(expr):
    try:
        result = eval(expr, {"__builtins__": None}, {})
        return f"➗ Result: {result}"
    except:
        return "❌ Calculation error"


# ---------------- SEARCH TOOL ---------------- #
def web_search(query):
    try:
        url = f"https://api.duckduckgo.com/?q={query}&format=json"

        res = requests.get(url, timeout=10)
        data = res.json()

        answer = data.get("AbstractText")

        if not answer:
            return "🔎 No direct answer found. Try another query."

        return f"🔎 {answer}"

    except Exception as e:
        return f"❌ Search failed: {str(e)}"


# ---------------- AI ROUTER ---------------- #
def ai_assistant(user_input):
    text = user_input.lower().strip()

    # WEATHER
    if "weather" in text:
        city = text.replace("weather", "").replace("in", "").strip()
        return get_weather(city)

    # CALCULATE
    elif "calculate" in text or any(op in text for op in "+-*/"):
        expr = text.replace("calculate", "").strip()
        return calculator(expr)

    # SEARCH
    elif "search" in text:
        query = text.replace("search", "").strip()
        return web_search(query)

    else:
        return "❌ Try: weather in Delhi | calculate 2+4 | search Python"


# ---------------- CHAT LOOP ---------------- #
print("🤖 AI Function Calling Assistant Started (type 'exit' to stop)\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("\nAI: Bye 👋")
        print("\n🧠 Session Memory:")

        for item in memory[-5:]:
            print(item)

        break

    response = ai_assistant(user_input)
    print("AI:", response)

    memory.append((user_input, response))