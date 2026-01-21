#!/bin/bash
# Setup script for JS-rendering proxy

set -e

INSTALL_DIR="${1:-$HOME/.local/bin}"
mkdir -p "$INSTALL_DIR"

echo "Installing Lightpanda to $INSTALL_DIR..."

# Detect platform
case "$(uname -s)-$(uname -m)" in
    Darwin-arm64)
        URL="https://github.com/lightpanda-io/browser/releases/download/nightly/lightpanda-aarch64-macos"
        ;;
    Darwin-x86_64)
        URL="https://github.com/lightpanda-io/browser/releases/download/nightly/lightpanda-x86_64-macos"
        ;;
    Linux-x86_64)
        URL="https://github.com/lightpanda-io/browser/releases/download/nightly/lightpanda-x86_64-linux"
        ;;
    Linux-aarch64)
        URL="https://github.com/lightpanda-io/browser/releases/download/nightly/lightpanda-aarch64-linux"
        ;;
    *)
        echo "Unsupported platform: $(uname -s)-$(uname -m)"
        exit 1
        ;;
esac

curl -L -o "$INSTALL_DIR/lightpanda" "$URL"
chmod +x "$INSTALL_DIR/lightpanda"

echo "Lightpanda installed to $INSTALL_DIR/lightpanda"
echo ""
echo "Make sure $INSTALL_DIR is in your PATH:"
echo "  export PATH=\"$INSTALL_DIR:\$PATH\""
echo ""
echo "Test with:"
echo "  lightpanda fetch --dump https://example.com"
