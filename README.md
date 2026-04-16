# CyberSync - Cybersecurity Update Aggregator

CyberSync is a localized, simple, and distraction-free dashboard designed to aggregate the latest thread intelligence and cybersecurity trends all in one clean viewport. It bypasses complex frameworks by relying entirely on native Python processing and high-performance Vanilla Web technologies.

## 🌟 Features
- **Real-time Threat Intelligence**: Pulls current articles and alerts directly from well-regarded RSS feeds in the infosec community.
- **Premium Interface Design**: Features a highly legible, dark-mode glassmorphism interface explicitly optimized to reduce eye strain and promote quick skimming of key data.
- **Micro-Backend Proxy**: Eliminates common browser CORS (Cross-Origin Resource Sharing) restrictions safely using a native Python proxy.
- **Zero Dependencies**: Requires absolutely no `npm`, `node`, or external database installations to run.

## 📡 Current Data Sources
- **The Hacker News**
- **Krebs on Security**
- **BleepingComputer**

## 💻 Tech Stack
- **Backend Setup**: Native Python 3 (`http.server`, `xml.etree.ElementTree`)
- **Frontend Core**: Vanilla HTML5, CSS3, and JavaScript

---

## 🚀 How to Run the App

Because this app utilizes standard native libraries built into macOS, starting it is incredibly easy.

1. Open your **Terminal**.
2. Navigate to the project directory where the app is located:
   ```bash
   cd /Users/bee/Documents/DailyUpdates
   ```
3. Start the local background proxy server:
   ```bash
   python3 server.py
   ```
4. Once the server states it is listening, open any web browser (Chrome, Safari, Firefox, etc.) and navigate to:
   **[http://localhost:8000](http://localhost:8000)**

That's it! The backend will actively proxy and fetch the latest articles continuously while the dashboard is open. To shut down the server, go back to your terminal window and press `Ctrl + C`.
