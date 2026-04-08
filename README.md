# Email Assistant OpenEnv (Advanced)

## Overview
This project implements an advanced OpenEnv-compliant environment simulating real-world email handling tasks.

## Tasks
- Email Classification (Easy)
- Information Extraction (Medium)
- Response Generation (Hard)

## Features
- Step-based reward system
- Retry mechanism
- Confidence scoring
- Task descriptions
- Automatic agent simulation
- Logging system (results.txt)
- Average performance evaluation

## Run

### Local
python inference.py

### Docker
docker build -t email-env .
docker run email-env

## Sample Output
Reward: 1.0 (correct)
Reward: -0.2 (incorrect)

## Motivation
This environment simulates real-world AI workflows for handling emails intelligently and efficiently.