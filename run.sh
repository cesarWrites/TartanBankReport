#!/usr/bin/env bash


set -e

python3 /Users/smukuti/Development/tartanbank-toolkit/src/process.py ./data/transactions.csv 


echo "Transactions processed. Report saved in the reports folder"