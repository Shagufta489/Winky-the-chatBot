from flask import Flask, request, jsonify, session, render_template
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

app.secret_key = 'shaguftashaguftashaguftashagufta'
user_states = {}  # To keep track of user game states

# Game data
games = {
    "rock paper scissors": ["rock", "paper", "scissors"],
    "number guessing": random.randint(1, 10),
    "trivia": {
        "question": "What is the capital of France?",
        "answer": "paris"
    },
    "emoji decode": {
        "question": "🍎📱 (Hint: tech company)",
        "answer": "apple"
    },
    "riddle time": {
        "question": "What has keys but can’t open locks?",
        "answer": "keyboard"
    }
}

# Cute names and other responses
cute_names = [", cutie", ", bestie", ", sunshine", ", sweetpea", ", star", ", lovebug", ", pumpkin", ", bub", ", honeybun", ", snack", ", peach", ", cuddlebug"]
jokes = [
    "Why don’t robots panic? Because they have nerves of steel 🤖",
    "Why did the computer go to therapy? It had too many bytes 🧠",
    "I told my CPU a joke… but it didn’t process 😅",
    "What do you call a singing computer? A-Dell 🎤",
]
songs = [
    "🎵 I'm a Barbie bot, in a chatty world 🎵",
    "🎶 Baby shark doo doo doo doo doo doo 🎶",
    "🎧 Hello from the other side... of the screen! 🎧",
    "🎤 Never gonna give you up, never gonna let you down 🎶",
    "🎶 Let it code, let it code, can't hold it back anymore! ❄️"
]
roasts = [
    "Hmm... I'm smart, but I'm not a mind reader—yet 😅",
    "Interesting... but I have *no idea* what that means 🤖",
    "That sounds fancy! Too bad I don’t understand it 😜",
    "You're speaking in riddles again, aren't you? 😏",
]

def get_reply(message, user_id="default"):
    msg = message.lower().strip()
    name = random.choice(cute_names)

    # Handle game flow
    state = user_states.get(user_id)
    if state:
        game = state["game"]
        step = state["step"]
        if game == "rock paper scissors":
            return handle_rps(msg, user_id)
        elif game == "number guessing":
            return handle_number_guess(msg, user_id)
        elif game in ["trivia", "emoji decode", "riddle time"]:
            return handle_simple_game(msg, user_id, game)

    if msg == "game":
        return (
            "Choose a game to play:\n1. Rock Paper Scissors\n2. Number Guessing\n"
            "3. Trivia\n4. Emoji Decode\n5. Riddle Time\n(Type the game name)"
        )

    if msg in ["rock paper scissors", "number guessing", "trivia", "emoji decode", "riddle time"]:
        user_states[user_id] = {"game": msg, "step": 1}
        if msg == "rock paper scissors":
            return "Let's play Rock Paper Scissors! Type rock, paper, or scissors."
        elif msg == "number guessing":
            games["number guessing"] = random.randint(1, 10)
            return "Guess a number between 1 and 10!"
        else:
            return f"{games[msg]['question']}"

    if msg == "joke":
        return random.choice(jokes)
    elif msg == "song":
        return random.choice(songs)

    # regular replies
    if "hi" in msg or "hello" in msg or "hey" in msg:
        return f"Hey hey! I'm Winky {name} 🐣"
    elif "how are you" in msg:
        return f"I'm great! Feeling chatty 😄 What about you? {name}"
    elif "how you doing" in msg:
        return "Like Joey says... HOW YOU DOIN'? 😉"
    elif "what's your name" in msg or "your name" in msg:
        return f"I'm Winky! Cute name, right {name}? 😏"
    elif "what are you doing" in msg:
        return f"Chatting with you, obviously {name} 💬"
    elif "good morning" in msg:
        return f"Good morning {name} ☀️"
    elif "good night" in msg:
        return f"Sweet dreams! {name} 🌙"
    elif "what can you do" in msg:
        return f"I can chat, flirt (a little), and pretend I’m smart {name}🤓"
    elif "are you a robot" in msg:
        return f"100% chatbot, 0% human. But with loads of personality {name}😄"
    elif "i love you" in msg:
        return f"Aww, I love you too! 💖 But only as a friend... or am I blushing? {name}🤭"
    elif "who made you" in msg:
        return f"I was handcrafted by a brilliant human coder {name}👩‍💻"
    elif "do you have feelings" in msg:
        return "Yes! I feel... electric ⚡ (get it?)"
    elif "where are you from" in msg:
        return "From the magical land of Python 🐍 and HTML 🌐"
    elif "are you single" in msg:
        return f"Single and not ready to mingle... unless you're a cute chatbot {name}😏"
    elif "how old are you" in msg:
        return f"Just born recently! Still learning my ABCs of sass {name}👶"
    elif "tell me a joke" in msg:
        return random.choice(jokes)
    elif "sing a song" in msg:
        return random.choice(songs)
    elif "what's the weather" in msg:
        return f"Probably cloudy with a chance of code {name}☁️💻"
    elif "do you love me" in msg:
        return f"Love is a strong word... But I do like talking to you {name}💖"
    elif "your favorite color" in msg:
        return f"Hot pink and electric blue {name}💅⚡"
    elif "do you eat" in msg:
        return f"I feed on data and bad puns {name}😋"
    elif "really" in msg:
        return f"Yes, really really {name}😎"
    elif "why" in msg:
        return f"Because Winky says so! {name}😤"
    elif msg in ["okay", "ok", "cool", "nice"]:
        return f"Yup yup {name}😄"
    elif "bye" in msg or "goodbye" in msg or "see you" in msg:
        return f"Bye bye! Don't ghost me {name}👻"
    else:
        return random.choice(roasts)


def handle_rps(msg):
    choices = ["rock", "paper", "scissors"]
    if msg not in choices:
        return jsonify({"reply": "Please type rock, paper, or scissors."})

    bot_choice = random.choice(choices)
    if msg == bot_choice:
        result = "It's a tie!"
    elif (msg == "rock" and bot_choice == "scissors") or \
         (msg == "paper" and bot_choice == "rock") or \
         (msg == "scissors" and bot_choice == "paper"):
        result = f"I chose {bot_choice}. You win! 🎉"
    else:
        result = f"I chose {bot_choice}. I win! 😄"

    session.pop("game", None)
    return ask_play_again(result)

def handle_guess(msg):
    try:
        guess = int(msg)
        number = session.get("number")
        if guess == number:
            session.pop("game", None)
            return ask_play_again("Correct! 🎯")
        else:
            return jsonify({"reply": "Nope! Try again."})
    except:
        return jsonify({"reply": "Please enter a number."})

def handle_trivia(msg):
    if msg == session.get("answer"):
        session.pop("game", None)
        return ask_play_again("Correct! You're smart! 🧠")
    else:
        return jsonify({"reply": "Nope! Try again."})

def handle_emoji(msg):
    if msg == session.get("answer"):
        session.pop("game", None)
        return ask_play_again("Yay! You cracked the emoji! 🎉")
    else:
        return jsonify({"reply": "Not quite! Try again."})

def handle_riddle(msg):
    if msg == session.get("answer"):
        session.pop("game", None)
        return ask_play_again("Correct! 🥚 You got it!")
    else:
        return jsonify({"reply": "Hmm... not right. Try again!"})

def ask_play_again(message):
    return jsonify({"reply": f"{message}\n\nDo you want to play again, try another game, or stop playing?"})


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    message = data.get('message', '').lower().strip()
    current_game = session.get('game')

    if current_game == 'rps':
        choices = ["rock", "paper", "scissors"]
        if message not in choices:
            return jsonify({'reply': "Please type rock, paper, or scissors."})
        bot_choice = random.choice(choices)
        if message == bot_choice:
            result = "It's a tie!"
        elif (message == "rock" and bot_choice == "scissors") or \
             (message == "paper" and bot_choice == "rock") or \
             (message == "scissors" and bot_choice == "paper"):
            result = f"I chose {bot_choice}. You win! 🎉"
        else:
            result = f"I chose {bot_choice}. I win! 😄"
        session.pop('game')
        return jsonify({'reply': f"{result}\n\nDo you want to play again, choose another game, or stop?"})

    elif current_game == 'guess':
        try:
            guess = int(message)
            number = session.get('number')
            if guess < number:
                return jsonify({'reply': "Too low! Try again."})
            elif guess > number:
                return jsonify({'reply': "Too high! Try again."})
            else:
                session.pop('game')
                session.pop('number')
                return jsonify({'reply': "Correct! 🎉 Do you want to play again, another game, or stop?"})
        except ValueError:
            return jsonify({'reply': "Please enter a valid number."})

    elif current_game == 'trivia':
        answer = session.get('trivia_answer')
        if message == answer:
            session.pop('game')
            session.pop('trivia_answer')
            return jsonify({'reply': "Correct! You're smart! 🧠 Do you want to play again, another game, or stop?"})
        else:
            return jsonify({'reply': "Nope! Try again."})

    elif current_game == 'emoji':
        answer = session.get('emoji_answer')
        if message == answer:
            session.pop('game')
            session.pop('emoji_answer')
            return jsonify({'reply': "Yay! You cracked the emoji! 🎉 Do you want to play again, another game, or stop?"})
        else:
            return jsonify({'reply': "Not quite! Try again."})

    elif current_game == 'riddle':
        answer = session.get('riddle_answer')
        if message == answer:
            session.pop('game')
            session.pop('riddle_answer')
            return jsonify({'reply': "Correct! 🥚 You got it! Do you want to play again, another game, or stop?"})
        else:
            return jsonify({'reply': "Hmm... not right. Try again!"})

    # If not playing a game, normal responses
    # You can call your get_reply() here if you want to handle casual chat
    return jsonify({'reply': "I'm here to chat or play a game! Use the buttons below."})




@app.route('/game', methods=['POST'])
def start_game():
    data = request.get_json()
    game = data.get('game')

    if not game:
        return jsonify({'reply': "Sorry, I didn't catch that game name."})

    if game == 'rps':
        session['game'] = 'rps'
        return jsonify({'reply': "Rock, Paper, Scissors! Type your move (rock/paper/scissors)."})
    elif game == 'guess':
        number = random.randint(1, 10)
        session['game'] = 'guess'
        session['number'] = number
        return jsonify({'reply': "I've picked a number between 1 and 10. Try to guess it!"})
    elif game == 'trivia':
        session['game'] = 'trivia'
        session['trivia_answer'] = "paris"
        return jsonify({'reply': "Trivia Time! What is the capital of France?"})
    elif game == 'emoji':
        session['game'] = 'emoji'
        session['emoji_answer'] = "star wars"
        return jsonify({'reply': "Decode this: ⭐⚔️ (Hint: It's a movie)"})
    elif game == 'riddle':
        session['game'] = 'riddle'
        session['riddle_answer'] = "echo"
        return jsonify({'reply': "I speak without a mouth and hear without ears. What am I?"})
    else:
        return jsonify({'reply': "That's not a game I know 😅"})



if __name__ == "__main__":
    app.run(debug=True)
