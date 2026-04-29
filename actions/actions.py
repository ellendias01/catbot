from typing import Text, Dict, Any
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import random
import json
import os

CURIOSIDADES = [
    "1️⃣ 🐱 Gatos passam 70% da vida dormindo! (cerca de 14h por dia)",
    "2️⃣ 🐾 Um gato consegue correr a 48 km/h!",
    "3️⃣ 😺 Gatos têm 32 músculos em cada orelha!",
    "4️⃣ 📖 O gato mais velho do mundo viveu 38 anos!",
    "5️⃣ 🎵 Gatos ronronam numa frequência que ajuda a curar ossos!",
    "6️⃣ 🔊 Gatos fazem mais de 100 sons diferentes (cães fazem só 10!)",
    "7️⃣ 💧 Bigodes de gato detectam mudanças no ar!",
    "8️⃣ 🦷 Gatos adultos têm 30 dentes!",
    "9️⃣ 🌙 Gatos são mais ativos ao amanhecer e entardecer!",
    "🔟 💦 Gatos odeiam água porque seus pelos demoram a secar!",
    "1️⃣1️⃣ 👀 Gatos enxergam melhor no escuro do que humanos!",
    "1️⃣2️⃣ 🧠 O cérebro do gato é 90% parecido com o humano!",
    "1️⃣3️⃣ ❤️ Gatos podem reduzir o estresse dos donos!",
    "1️⃣4️⃣ 🐾 Cada gato tem uma impressão única no nariz (tipo digital)!",
    "1️⃣5️⃣ 😴 Gatos sonham enquanto dormem!",
    "1️⃣6️⃣ 🐱 Eles se limpam para regular a temperatura do corpo!",
    "1️⃣7️⃣ 👃 Gatos têm um órgão especial para \"sentir cheiros\" (flehmen)!",
    "1️⃣8️⃣ 🧗 Gatos sempre caem de pé graças ao reflexo de endireitamento!",
    "1️⃣9️⃣ 🎯 Eles conseguem pular até 6x a própria altura!",
    "2️⃣0️⃣ 🐭 Gatos domésticos ainda têm instinto de caça muito forte!",
    "2️⃣1️⃣ 📦 Gatos amam caixas porque se sentem seguros!",
    "2️⃣2️⃣ 🐾 Eles andam na ponta dos pés (digitígrados)!",
    "2️⃣3️⃣ 🔥 A temperatura normal de um gato é maior que a humana!",
    "2️⃣4️⃣ 🐱 Gatos podem reconhecer o nome, mesmo fingindo que não 😹",
    "2️⃣5️⃣ 🎧 Eles ouvem frequências muito mais altas que humanos!",
    "2️⃣6️⃣ 😼 Gatos piscam devagar para demonstrar confiança!",
    "2️⃣7️⃣ 🏠 Eles marcam território esfregando o rosto nos objetos!",
    "2️⃣8️⃣ 🐾 As patas traseiras são mais fortes que as dianteiras!",
    "2️⃣9️⃣ 🐈 Existem mais de 70 raças de gatos no mundo!",
    "3️⃣0️⃣ 😺 Gatos podem viver mais de 15 anos facilmente!"
]

ARQUIVO = "estado_random.json"

class ActionDarCuriosidade(Action):  # ← Nome correto!
    def name(self) -> str:
        return "action_dar_curiosidade"  # ← Nome correto!
    
    def run(self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: Dict) -> list:
        curiosidade = random.choice(CURIOSIDADES)
        dispatcher.utter_message(text=curiosidade)
        dispatcher.utter_message(text="🐱 Diga 'próximo' para outra curiosidade!")
        return []

class ActionProximoFato(Action):  # ← Nome correto!
    def name(self) -> str:
        return "action_proximo_fato"  # ← Nome correto!
    
    def run(self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: Dict) -> list:
        curiosidade = random.choice(CURIOSIDADES)
        dispatcher.utter_message(text=curiosidade)
        dispatcher.utter_message(text="🐱 Diga 'próximo' para continuar!")
        return []