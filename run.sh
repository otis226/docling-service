#!/bin/bash
set -e

echo "=========================================="
echo "Starting Docling Serve on Railway"
echo "=========================================="

# Set default environment variables
export DOCLING_SERVE_HOST="${DOCLING_SERVE_HOST:-0.0.0.0}"
export PORT="${PORT:-5001}"
export DOCLING_SERVE_ENABLE_UI="${DOCLING_SERVE_ENABLE_UI:-1}"
export DOCLING_SERVE_ARTIFACTS_PATH="${DOCLING_SERVE_ARTIFACTS_PATH:-/tmp/docling/models}"
export HF_HUB_DOWNLOAD_TIMEOUT="${HF_HUB_DOWNLOAD_TIMEOUT:-300}"
export HF_HUB_ETAG_TIMEOUT="${HF_HUB_ETAG_TIMEOUT:-90}"
export OMP_NUM_THREADS="${OMP_NUM_THREADS:-4}"

# Calculate workers based on available CPUs (default to 2)
if [ -z "$DOCLING_SERVE_WORKERS" ]; then
    CPUS=$(nproc 2>/dev/null || echo 2)
    export DOCLING_SERVE_WORKERS=$((CPUS > 4 ? 4 : CPUS))
fi

echo "Configuration:"
echo "  Host: $DOCLING_SERVE_HOST"
echo "  Port: $PORT"
echo "  UI Enabled: $DOCLING_SERVE_ENABLE_UI"
echo "  Workers: $DOCLING_SERVE_WORKERS"
echo "  Models Path: $DOCLING_SERVE_ARTIFACTS_PATH"
echo "=========================================="

# Create models directory if it doesn't exist
mkdir -p "$DOCLING_SERVE_ARTIFACTS_PATH"

echo ""
echo "Downloading AI models..."
echo "This may take 5-10 minutes on first run."
echo "=========================================="

# List of models to download
MODELS_LIST="layout tableformer picture_classifier rapidocr"

# Download models with timeout
if command -v docling-tools &> /dev/null; then
    docling-tools models download -o "$DOCLING_SERVE_ARTIFACTS_PATH" $MODELS_LIST || {
        echo "Warning: Model download failed. Service may have limited functionality."
    }
else
    echo "Warning: docling-tools not found. Skipping model pre-download."
    echo "Models will be downloaded on first use."
fi

echo ""
echo "=========================================="
echo "Starting Docling Serve..."
echo "=========================================="
echo ""
echo "API will be available at:"
echo "  - API Documentation: http://$DOCLING_SERVE_HOST:$PORT/docs"
echo "  - UI Playground: http://$DOCLING_SERVE_HOST:$PORT/ui"
echo "  - Health Check: http://$DOCLING_SERVE_HOST:$PORT/health"
echo ""
echo "=========================================="

# Start the service
exec docling-serve run \
    --host "$DOCLING_SERVE_HOST" \
    --port "$PORT" \
    --workers "$DOCLING_SERVE_WORKERS" \
    $([ "$DOCLING_SERVE_ENABLE_UI" = "1" ] && echo "--enable-ui" || echo "")
