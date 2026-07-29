#!/bin/bash
echo "========================================="
echo "   CodeAlpha AI Chatbot — Auto Setup     "
echo "========================================="

python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

if [ ! -f ".env" ]; then
  cp .env.example .env
  echo ""
  echo "⚠️  Add your GEMINI_API_KEY to the .env file, then run: python app.py"
else
  echo ""
  echo "✅ Setup complete! Run: python app.py"
fi
