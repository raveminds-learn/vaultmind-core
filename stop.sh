#!/bin/bash

echo "Stopping VaultMind..."
docker compose down
echo "VaultMind stopped. Your data is safe in the ./data folder."
