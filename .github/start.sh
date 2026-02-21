#!/bin/bash
echo "🦞 Initializing OpenClaw Gateway..."

# Start OpenClaw Gateway in background
# 'openclaw onboard --quickstart' ensures it doesn't hang waiting for user input
nohup openclaw gateway start --quickstart > gateway.log 2>&1 &

# Wait for gateway to warm up
sleep 5

# Start the student's Python Bot
if [ -f "app.py" ]; then
    echo "🤖 Starting your Telegram Bot..."
    nohup python app.py > bot.log 2>&1 &
fi

echo "✅ Lab is ready! Check the 'Ports' tab if the UI didn't open."