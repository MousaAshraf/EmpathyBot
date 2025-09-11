# 🎭 Emotion-Aware Chatbot

An interactive **Streamlit-based chatbot** that detects emotions, supports **voice input (STT)** and **voice output (TTS)**, and provides empathetic responses in real-time.

---

## 🚀 Features

- 💬 **Text + Voice chat** (multi-modal interaction)
- 🎙️ **Speech-to-Text (STT)** using OpenAI Whisper (with Google STT fallback)
- 🔊 **Text-to-Speech (TTS)** powered by gTTS
- 🎭 **Basic Emotion Detection** for empathetic responses
- 🌍 **Easy Deployment** with ngrok (works in Colab / GCP / local)

---

## 📂 Project Structure

```
EmotionChatbot/
│── app.py                    # Main Streamlit app
│── requirements.txt          # Dependencies
│── README.md                # Project documentation
│── EmotionChatbot.ipynb     # Jupyter notebook version
│
└── utils/
    ├── stt.py               # Speech-to-text helpers
    ├── tts.py               # Text-to-speech helpers
    └── ui.py                # Chat UI utilities
```

---

## ⚙️ Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Microphone access (for voice input)

### Quick Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/MousaAshraf/EmpathyBot.git
   cd EmpathyBot
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate      # Mac/Linux
   venv\Scripts\activate         # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the Streamlit app**
   ```bash
   streamlit run app.py
   ```

---

## 🖥️ Usage

### Local Development

1. **Start the app**
   ```bash
   streamlit run app.py
   ```

2. **Open your browser** and navigate to `http://localhost:8501`

3. **Start chatting!** Use the text input or click the microphone button for voice input

### Cloud Deployment (Colab/Remote)

1. **Install ngrok** for public URL access
   ```bash
   pip install pyngrok
   ```

2. **Run with ngrok tunnel**
   ```bash
   streamlit run app.py &
   ngrok http 8501
   ```

3. **Access via the ngrok URL** (e.g., `https://xyz123.ngrok.io`)

### Jupyter Notebook

Run the `EmotionChatbot.ipynb` notebook in Google Colab or local Jupyter environment for interactive development.

---

## 🎯 Core Components

### Speech-to-Text (STT)
- **Primary**: OpenAI Whisper (local processing)
- **Fallback**: Google Speech Recognition API
- **Supported formats**: WAV, MP3, FLAC

### Text-to-Speech (TTS)
- **Engine**: Google Text-to-Speech (gTTS)
- **Languages**: Multi-language support
- **Output**: High-quality audio playback

### Emotion Detection
- **Method**: BERT-based sentiment analysis
- **Emotions**: Happy, Sad, Angry, Neutral, Surprised
- **Response**: Context-aware empathetic replies

---

## 📋 Requirements

```txt
streamlit>=1.28.0
openai-whisper>=20231117
gTTS>=2.3.0
speech-recognition>=3.10.0
transformers>=4.21.0
torch>=2.0.0
pandas>=1.5.0
numpy>=1.24.0
python-dotenv>=1.0.0
pyngrok>=6.0.0
```

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/amazing-feature`)
3. **Commit your changes** (`git commit -m 'Add amazing feature'`)
4. **Push to the branch** (`git push origin feature/amazing-feature`)
5. **Open a Pull Request**

---

## 📝 License

This project is licensed under the MIT License.

---

## 🙏 Acknowledgments

- [OpenAI Whisper](https://github.com/openai/whisper) for speech recognition
- [Google Text-to-Speech](https://cloud.google.com/text-to-speech) for voice synthesis
- [Streamlit](https://streamlit.io) for the amazing web framework
- [Hugging Face Transformers](https://huggingface.co/transformers/) for emotion detection

---

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/MousaAshraf/EmpathyBot/issues)
- **Email**: [mousaashraf88@gmail.com](mailto:mousa.ashraf@example.com)

---

<div align="center">

**Built with ❤️ by [Mousa Ashraf](https://github.com/MousaAshraf)**

[⭐ Star this repo](https://github.com/MousaAshraf/EmpathyBot) | [🐛 Report Bug](https://github.com/MousaAshraf/EmpathyBot/issues) | [💡 Request Feature](https://github.com/MousaAshraf/EmpathyBot/issues)

</div>
