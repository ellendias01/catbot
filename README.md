# 🐱 CatBot - Seu Assistente de Curiosidades sobre Gatos

![CatBot Logo](https://img.shields.io/badge/CatBot-v1.0-ff69b4.svg)
![Rasa](https://img.shields.io/badge/Rasa-3.x-5b45ff.svg)
![Python](https://img.shields.io/badge/Python-3.8+-3776ab.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

---

## 📖 Sobre o Projeto

**CatBot** é um assistente virtual especializado em compartilhar curiosidades fascinantes sobre gatos!  
Desenvolvido com o framework Rasa, o bot oferece uma experiência interativa e divertida para os amantes de felinos.

---

## ✨ Funcionalidades

- 🎲 Curiosidades aleatórias sobre gatos
- 🔄 Comando "próximo" para continuar
- 👍 Feedback do usuário
- 🎯 Interface web moderna
- 💾 Persistência de estado do usuário

---

## 🚀 Tecnologias Utilizadas

- **Rasa Framework** – NLP e gerenciamento de diálogo  
- **Python 3.8+** – Lógica backend  
- **HTML / CSS / JS** – Interface web  
- **JSON** – Persistência simples  

---

## 📋 Pré-requisitos

- Python 3.8+
- pip
- Git (opcional)

---

## 🔧 Instalação

### 1. Clone o repositório

    git clone https://github.com/seu-usuario/catbot.git
    cd catbot
## 2. Crie um ambiente virtual
   
Windows:

      python -m venv rasa_env
      .\rasa_env\Scripts\activate
      
Linux/Mac:

    python3 -m venv rasa_env
    source rasa_env/bin/activate
    
### 3. Instale as dependências
    pip install rasa
    
📁 Estrutura do Projeto

      catbot/
      ├── actions.py
      ├── config.yml
      ├── domain.yml
      ├── nlu.yml
      ├── rules.yml
      ├── endpoints.yml
      ├── index.html
      └── estado.json
      
## 🎮 Como Usar
### ▶️ Terminal 1 - Actions
    rasa run actions --cors "*" -p 5055
### ▶️ Terminal 2 - Rasa
      rasa run --enable-api --cors "*" -p 5005
🌐 Abrir interface

Opção 1:

Abrir index.html diretamente

Opção 2:

    python -m http.server 8000

Acesse:

    http://localhost:8000
    
### 🎯 Comandos Disponíveis
| Comando     | Descrição              |
| ----------- | ---------------------- |
| curiosidade | Mostra uma curiosidade |
| próximo     | Mostra a próxima       |
| gostei      | Feedback positivo      |
| ajuda       | Lista de comandos      |
| tchau       | Encerra conversa       |

### 🎨 Interface

-  Design responsivo
-  Botões rápidos
- Indicador de digitação
- Status de conexão
- Tema com gradiente
  
### 📊 Intents

- saudacao
- despedida
- curiosidade
- proximo_fato
- gostei
- ajuda
  
### 🛠️ Personalização
➕ Adicionar curiosidades 

      CURIOSIDADES.append("🐱 Nova curiosidade aqui!")

 ###  🎨 Alterar tema
    body {
        background: linear-gradient(135deg, #cor1, #cor2);
    }
### 🐛 Solução de Problemas

❌ Rasa não reconhecido

    .\rasa_env\Scripts\activate
    
❌ Porta em uso

Windows

     netstat -ano | findstr :5005
    taskkill /PID <PID> /F
    
❌ Erro de CORS

Use:

    --cors "*"
    
### 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch
    ```bash
        git checkout -b feature/nova-feature 
3. Commit
     ```bash
      git commit -m "feat: nova feature"
4. Push
   ```bash
      git push origin feature/nova-feature
      
5. Abra um Pull Request

### 💡 Observação

Projeto desenvolvido para fins de aprendizado com Rasa + Frontend.

🐱

Feito com café ☕ e muitos gatos 😸
