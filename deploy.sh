#!/bin/bash
set -e

export PATH=/home/ubuntu/.nvm/versions/node/v20.20.2/bin:$PATH
cd /home/ubuntu/pnj/group5

echo ">>> Pulling latest code..."
git pull origin master

echo ">>> Installing dependencies..."
source venv/bin/activate
pip install -r requirements.txt --quiet

echo ">>> Restarting API..."
pm2 restart group5-api

echo ">>> Deploy complete!"
pm2 show group5-api
