#!/bin/bash

grep "passphrase:" secrets/credentials.txt | sha256sum >> secrets/operator.hash | grep "operator_id" secrets/credentials.txt >> secrets/operator.hash | 
echo "passphrase and operator_id stored successfully "

