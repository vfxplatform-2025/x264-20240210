#!/bin/bash
set -e

SRC_DIR=$(dirname "$0")/source
GIT_DIR="${SRC_DIR}/x264"
REPO_URL="https://code.videolan.org/videolan/x264.git"

mkdir -p "$SRC_DIR"

if [ ! -d "$GIT_DIR" ]; then
    echo "🐙 Cloning x264 from Git..."
    git clone "$REPO_URL" "$GIT_DIR"
else
    echo "🔄 Updating existing x264 repo..."
    cd "$GIT_DIR"
    git pull origin master
fi

echo "✅ x264 Git source ready: $GIT_DIR"
