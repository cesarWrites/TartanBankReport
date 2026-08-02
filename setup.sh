#!/bin/bash

folders=("data" "secrets" "src" "reports")
CSV_FILE=data/transactions.csv

for folder in "${folders[@]}"; do
    if [ ! -d "$folder" ]; then
        echo "Folder '$folder' does not exist."
        mkdir -p "$folder"
    else
        echo "Folder '$folder' already exists."
    fi
done

if [ -f "$CSV_FILE" ]; then 
    echo "transactions.csv file is already created"
else
    echo "Create transactions.csv file in data folder"
fi
