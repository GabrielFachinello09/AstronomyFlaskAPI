from flask import Flask

app = Flask (__name__)

@app.route('/')
def home():
    return "🌌 Stellar Horizon 🚀"

@app.route('/earth') 
def movie():
    return "🌍 About Earth: Earth is the third planet from the Sun and the only one known so far to support life. It is about 4.5 billion years old and has a unique combination of conditions that make life possible, such as liquid water, an oxygen-rich atmosphere, and suitable temperatures. About 70% of Earth's surface is covered by water, mainly in the oceans, while the remaining 30% consists of continents. This water is essential for life and also plays a key role in regulating the planet’s climate. Earth’s atmosphere acts as a natural shield, blocking harmful solar radiation and maintaining the heat needed for living organisms to survive. In addition, the planet has a magnetic field that protects it from charged particles coming from the Sun. Earth has two main movements: rotation, which takes about 24 hours and causes day and night, and revolution (orbit around the Sun), which takes approximately 365 days and defines a year. Another important feature is the presence of the Moon, which influences ocean tides and helps stabilize the planet’s rotation."


@app.route('/mars') 
def new():
    return "🔴 About Mars: Mars is the fourth planet from the Sun and is often called the “Red Planet” due to its reddish appearance, which is caused by iron oxide (rust) on its surface. Mars is smaller than Earth and has a much thinner atmosphere, composed mostly of carbon dioxide. Because of this, temperatures on Mars are very cold, often dropping far below freezing. The planet has some fascinating geographical features, including Olympus Mons, the largest volcano in the solar system, and Valles Marineris, a massive canyon system that stretches for thousands of kilometers. A day on Mars, known as a “sol,” lasts about 24.6 hours, which is very similar to a day on Earth. However, a year on Mars is much longer, taking about 687 Earth days to orbit the Sun. Scientists believe that Mars once had liquid water on its surface, and today, there is evidence of ice at its poles. Because of this, Mars is one of the most studied planets in the search for past or present life beyond Earth."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
