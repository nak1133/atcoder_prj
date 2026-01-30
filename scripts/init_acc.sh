#!/bin/bash

set -e

ACC_DIR="$HOME/.config/atcoder-cli-nodejs/python"

mkdir -p "$ACC_DIR"

cp templates/python/main.py "$ACC_DIR/main.py"
cp templates/python/template.json "$ACC_DIR/template.json"

acc config default-template python
acc config default-task-choice all
acc config default-test-dirname-format test

echo "AtCoder devcontainer setup complete."
