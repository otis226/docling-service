# Docling Service

[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/template)

**Docling Serve deployment for Railway** - A powerful document conversion API with OCR support, powered by [Docling](https://github.com/docling-project/docling).

Convert PDF, DOCX, PPTX, XLSX, images, and more into structured formats like Markdown, HTML, JSON, and DocTags.

## ✨ Features

- 📄 **Multi-format document conversion**: PDF, DOCX, PPTX, XLSX, HTML, images (PNG, JPEG, TIFF), and more
- 🔍 **Advanced OCR support**: Built-in RapidOCR for scanned documents and images
- 📊 **Table structure extraction**: Preserve complex table layouts and hierarchies
- 🖼️ **Image classification**: Automatic detection of charts, diagrams, and figures
- 📐 **Formula recognition**: Extract mathematical formulas in LaTeX format
- 🎨 **UI Playground**: Interactive web interface at `/ui` for easy testing
- 📖 **OpenAPI documentation**: Auto-generated API docs at `/docs`
- 🚀 **Production-ready**: Optimized for Railway deployment with auto-scaling

## 🎯 Quick Start

### Deploy to Railway (Recommended)

1. **Click the "Deploy on Railway" button** above or follow manual steps below
2. **Connect your GitHub repository** to Railway
3. **Configure environment variables** (see [Configuration](#configuration))
4. **Deploy!** Railway will automatically build and deploy your service

First deployment takes ~10-15 minutes to download AI models.

### Local Development

1. **Clone the repository**
   ```bash
   git clone https://github.com/nguyenhuythanhsang/docling-service.git
   cd docling-service
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Run the service**
   ```bash
   bash run.sh
   ```

6. **Access the service**
   - API: http://localhost:5001
   - API Docs: http://localhost:5001/docs
   - UI Playground: http://localhost:5001/ui
   - Health Check: http://localhost:5001/health

## 📚 API Usage

### Convert a Document (Sync)

```bash
curl -X POST "https://your-service.railway.app/v1/convert/source" \
  -H "accept: application/json" \
  -H "Content-Type: application/json" \
  -d '{
    "sources": [{"kind": "http", "url": "https://arxiv.org/pdf/2408.09869"}]
  }'
```

### Convert a Document (Async)

```bash
# Start conversion
TASK_ID=$(curl -X POST "https://your-service.railway.app/v1/convert/source/async" \
  -H "accept: application/json" \
  -H "Content-Type: application/json" \
  -d '{
    "sources": [{"kind": "http", "url": "https://arxiv.org/pdf/2408.09869"}]
  }' | jq -r '.task_id')

# Check status
curl -X GET "https://your-service.railway.app/v1/status/poll/$TASK_ID?wait=10" \
  -H "accept: application/json"
```

### Upload and Convert a File

```bash
curl -X POST "https://your-service.railway.app/v1/convert/source" \
  -H "accept: application/json" \
  -F "file=@/path/to/document.pdf"
```

### Export Formats

Supported export formats:
- `markdown` (default)
- `json`
- `html`
- `text`
- `doctags`

```bash
curl -X POST "https://your-service.railway.app/v1/convert/source" \
  -H "Content-Type: application/json" \
  -d '{
    "sources": [{"kind": "http", "url": "https://example.com/doc.pdf"}],
    "export_format": "markdown"
  }'
```

## ⚙️ Configuration

### Environment Variables

Copy `.env.example` to `.env` and configure:

| Variable | Default | Description |
|----------|---------|-------------|
| `PORT` | `5001` | Server port (Railway sets automatically) |
| `DOCLING_SERVE_HOST` | `0.0.0.0` | Server host |
| `DOCLING_SERVE_ENABLE_UI` | `1` | Enable UI playground (1=yes, 0=no) |
| `DOCLING_SERVE_WORKERS` | auto | Number of worker processes |
| `DOCLING_SERVE_ARTIFACTS_PATH` | `/tmp/docling/models` | Model storage path |
| `HF_HUB_DOWNLOAD_TIMEOUT` | `300` | HuggingFace download timeout (seconds) |
| `OMP_NUM_THREADS` | `4` | OpenMP threads for CPU operations |
| `OCR_ENGINE` | `rapidocr` | OCR engine to use (rapidocr/easyocr/auto) |
| `RAPIDOCR_LANG` | `en,vi` | OCR languages (comma-separated) |
| `LOG_LEVEL` | `INFO` | Logging level |

### Railway-Specific Configuration

In Railway dashboard, set these environment variables:

```bash
DOCLING_SERVE_ENABLE_UI=1
DOCLING_SERVE_ARTIFACTS_PATH=/tmp/docling/models
HF_HUB_DOWNLOAD_TIMEOUT=300
OMP_NUM_THREADS=4
OCR_ENGINE=rapidocr
RAPIDOCR_LANG=en,vi
```

**Note**: Railway automatically sets `PORT` - don't override it!

## 🔍 OCR Engine Options

Docling Service supports multiple OCR engines. **RapidOCR** is configured by default for optimal Railway performance.

### Comparison

| Feature | RapidOCR ✅ | EasyOCR |
|---------|----------|---------|
| **Size** | ~100MB | ~2GB |
| **Memory** | ~500MB | ~2GB |
| **Speed** | ⚡ Fast | 🐌 Slower |
| **Accuracy** | 📊 Good (92-95%) | 📈 Better (95-98%) |
| **Languages** | 80+ | 80+ |
| **Railway** | ✅ Recommended | ⚠️ Requires 8GB plan |
| **Setup** | Simple | Complex dependencies |
| **Build Time** | 8-10 min | 15+ min |

### When to use RapidOCR (Default)

- ✅ Railway Starter/Developer plans
- ✅ Cost optimization needed
- ✅ Fast response time priority
- ✅ Most document types (good enough)
- ✅ English, Chinese, Vietnamese, and other major languages

### When to use EasyOCR (Optional)

- ✅ Maximum accuracy required
- ✅ Complex/degraded documents
- ✅ Team plan or dedicated server with 8GB+ RAM
- ✅ Budget allows higher resources

### Switching OCR Engines

To switch to EasyOCR, update `requirements.txt`:
```bash
# Replace rapidocr with easyocr
# rapidocr-onnxruntime>=1.3.0
# onnxruntime>=1.7.0
easyocr>=1.7
```

Then update environment variables:
```bash
OCR_ENGINE=easyocr
EASYOCR_LANG=en,vi
```

**Note**: Requires Railway Developer plan (8GB RAM) for EasyOCR.

## 🏗️ Architecture

```
┌─────────────┐
│   Client    │
└──────┬──────┘
       │ HTTP/HTTPS
       │
┌──────▼──────────────────────┐
│   FastAPI (Uvicorn)         │
│   - API Endpoints           │
│   - WebSocket Support       │
│   - OpenAPI Docs            │
└──────┬──────────────────────┘
       │
┌──────▼──────────────────────┐
│   Docling Converter         │
│   - PDF Parser              │
│   - Table Extractor         │
│   - OCR Engine (EasyOCR)    │
│   - Formula Recognition     │
└──────┬──────────────────────┘
       │
┌──────▼──────────────────────┐
│   AI Models (~2-3GB)        │
│   - Layout Detection        │
│   - Table Structure         │
│   - Picture Classifier      │
│   - EasyOCR Models          │
└─────────────────────────────┘
```

## 📊 Resource Requirements

### Railway Plan Recommendations

| Plan | Memory | Storage | CPU | Cost | Recommendation |
|------|--------|---------|-----|------|----------------|
| **Starter** | 512MB-1GB | 1GB | Shared | $5/mo | ⚠️ Tight but possible |
| **Developer** | 8GB | 100GB | 8 vCPU | $20/mo | ✅ **Recommended** |
| **Team** | Custom | Custom | Custom | $20+/user | ✅ For production |

### Estimated Resource Usage

- **Memory**: ~2-3GB (base: 1.5GB + RapidOCR: 500MB + models: 1-2GB)
- **Storage**: ~2GB (models + cache)
- **CPU**: 2-4 vCPUs recommended
- **Build Time**: 8-10 minutes (first deployment)
- **Cold Start**: 2-3 minutes (if service sleeps)

## 🚨 Important Notes

### Railway-Specific Considerations

1. **Ephemeral Storage**: `/tmp` is reset on restart → models re-download on each deployment
   - **Solution**: Consider Railway Volumes (paid) for persistent storage
   
2. **Memory Limits**: EasyOCR requires ~2GB RAM
   - **Solution**: Upgrade to Developer plan or switch to RapidOCR (lighter)

3. **Build Timeout**: Railway has 30-minute build timeout
   - **Solution**: Models download during runtime, not build time

4. **Port Binding**: Must bind to `0.0.0.0:$PORT` (Railway requirement)
   - Already configured in `run.sh`

5. **Cold Starts**: Free/Starter plans may sleep after inactivity
   - **Solution**: Upgrade plan or use external uptime monitoring

### Model Downloads

Models are downloaded on first startup:
- Layout detection (~200MB)
- Table structure (~300MB)  
- Picture classifier (~50MB)
- RapidOCR models (~100MB for en+vi)

**Total**: ~650MB download time: 2-3 minutes on first run

## 🔧 Troubleshooting

### Build Fails with Memory Error

```bash
# In Railway, increase memory allocation or switch to RapidOCR
# Edit requirements.txt: replace easyocr with rapidocr-onnxruntime
```

### Service Crashes on Startup

Check Railway logs:
```bash
# Common issues:
# 1. Insufficient memory → Upgrade plan
# 2. Model download timeout → Increase HF_HUB_DOWNLOAD_TIMEOUT
# 3. Port binding error → Ensure PORT env var is set
```

### Slow Response Times

```bash
# Increase workers (if enough memory):
DOCLING_SERVE_WORKERS=4

# Or reduce OMP threads:
OMP_NUM_THREADS=2
```

### OCR Not Working

```bash
# Check RAPIDOCR_LANG includes target language:
RAPIDOCR_LANG=en,vi,ja,ko

# Verify model download in logs
# Models should be in /tmp/docling/models/
```

## 🎨 UI Playground

Access the interactive UI at `https://your-service.railway.app/ui`

Features:
- Upload documents (PDF, images, etc.)
- Configure conversion options
- Preview extracted content
- Download results in various formats
- Test different OCR languages

## 📖 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API information |
| `/docs` | GET | OpenAPI/Swagger UI |
| `/ui` | GET | Gradio UI playground |
| `/health` | GET | Health check |
| `/v1/convert/source` | POST | Synchronous conversion |
| `/v1/convert/source/async` | POST | Asynchronous conversion |
| `/v1/status/poll/{task_id}` | GET | Check async task status |

## 🔐 Security

### Best Practices

1. **Never commit `.env` file** (already in .gitignore)
2. **Use Railway environment variables** for secrets
3. **Keep repository private** for production deployments
4. **Enable HTTPS** (Railway provides automatically)
5. **Optional**: Add API key authentication

### Adding API Key Authentication

```bash
# In Railway environment variables:
DOCLING_SERVE_API_KEY=your_secret_key_here

# In requests:
curl -X POST "https://your-service.railway.app/v1/convert/source" \
  -H "X-API-Key: your_secret_key_here" \
  -d '...'
```

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Docling Project](https://github.com/docling-project/docling) - The amazing document conversion library
- [Docling Serve](https://github.com/docling-project/docling-serve) - The API wrapper
- [Railway](https://railway.app) - Excellent deployment platform
- [EasyOCR](https://github.com/JaidedAI/EasyOCR) - Powerful OCR engine

## 📞 Support

- **Docling Documentation**: https://docling-project.github.io/docling/
- **Docling GitHub**: https://github.com/docling-project/docling
- **Railway Documentation**: https://docs.railway.app
- **Issues**: https://github.com/nguyenhuythanhsang/docling-service/issues

## 🚀 What's Next?

After successful deployment:

1. ✅ Test API with sample documents
2. ✅ Configure custom domain (Railway Settings → Networking)
3. ✅ Set up monitoring (Railway Metrics or external service)
4. ✅ Enable auto-deploy on push (Railway Settings → GitHub)
5. ✅ Add CI/CD pipeline (optional)
6. ✅ Scale resources based on usage

---

**Made with ❤️ by [Nguyen Huy Thanh Sang](https://github.com/nguyenhuythanhsang)**

**Powered by [Docling](https://github.com/docling-project/docling) | Deployed on [Railway](https://railway.app)**
