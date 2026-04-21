# Enterprise Semantic Router v1.0

> **Technical Specification: Production-Grade Intent Classification Middleware**

---

## Executive Summary

The Enterprise Semantic Router is a high-performance, async middleware designed to reduce LLM operational costs by **30-60%**. By intelligently triaging incoming requests, the router ensures that expensive high-reasoning models (GPT-4/Claude 3 Opus) are only used for complex tasks, while routine queries are handled by lightning-fast, cost-effective models.

---

## Core Value Proposition

### Cost Optimization
- **Automated "Simple vs. Complex" intent classification**
- **50/70% cost reduction** on LLM operations
- **Pay-per-use model** - no upfront infrastructure costs

### Resilience
- **Industrial-grade stability** features to prevent API downtime from affecting your UI
- **Circuit breaker** prevents cascade failures
- **Automatic retries** with exponential backoff

### Observability
- **Real-time tracking** of savings, latency, and model performance
- **Prometheus metrics** for dashboard integration
- **Structured JSON logging** for enterprise monitoring

---

## Technical Architecture

### Engine Logic
- **Classifier**: GPT-4o-mini / GPT-3.5-Turbo (Configurable)
- **Throughput**: Async FastAPI architecture for low-latency overhead (<150ms routing decision)
- **Logic**: 
  - `simple_support` Tier 2 Model (Cost: ~$0.15/1M tokens)
  - `complex_task` Tier 1 Model (Quality: High Reasoning)

### Enterprise Features (The "Stability" Suite)

| Feature | Implementation | Benefit |
|---------|----------------|---------|
| **Circuit Breaker** | 5-fail threshold / 30s reset | Prevents system crash if OpenAI/Anthropic goes down |
| **Rate Limiting** | 100 req/min (Per IP) | Protects your infrastructure from bot abuse/billing spikes |
| **Security** | CORS + Trusted Host Middleware | Production-ready security headers out of the box |
| **Monitoring** | Prometheus Endpoints (/metrics) | View real-time token usage and success rates in Grafana |
| **Structured Logs** | JSON Format (structlog) | Searchable logs for ELK Stack or Datadog |

---

## ROI Calculator

Stop paying GPT-4 prices for "Hello" messages.

| Monthly Volume | All GPT-4 Cost | With Semantic Router | Monthly Savings |
|----------------|----------------|---------------------|-----------------|
| 100k Requests | $600.00 | $240.00 | **$360.00 (60%)** |
| 500k Requests | $3,000.00 | $1,200.00 | **$1,800.00 (60%)** |
| 1M Requests | $6,000.00 | $2,400.00 | **$3,600.00 (60%)** |

*Based on 50/50 split between GPT-4 ($30/1M) and GPT-3.5 ($1/1M)*

---

## Editions

| Feature | Lite (Open Source) | Enterprise ($50/mo) |
|---------|-------------------|-------------------|
| Core Routing | **:heavy_check_mark:** | **:heavy_check_mark:** |
| Circuit Breaker | **:x:** | **:heavy_check_mark:** |
| Prometheus Metrics | **:x:** | **:heavy_check_mark:** |
| Rate Limiting | **:x:** | **:heavy_check_mark:** |
| Async Architecture | **:heavy_check_mark:** | **:heavy_check_mark:** |
| Priority Support | Community | Direct Access |
| Docker Image | Build yourself | Pre-built & Hardened |

### Get the Enterprise Edition

#### 🚀 Live Demo
**Try Enterprise Features**: [Live Demo](https://semantic-router-enterprise.onrender.com)

#### 💰 Purchase Options

**Option 1: Self-Hosted License**
- **Price**: $50/month per instance
- **Includes**: 
  - Private Docker registry access
  - Circuit breaker & metrics
  - Priority email support
  - Free updates for 1 year
- **Purchase**: [Contact Sales](mailto:ye.alfredamara@gmail.com)

**Option 2: Managed Service**
- **Price**: $50/month + hosting fees
- **Includes**:
  - Fully managed deployment
  - Automatic updates
  - 24/7 monitoring
  - White-label options
- **Purchase**: [Contact Sales](mailto:ye.alfredamara@gmail.com)

#### 🔐 Delivery Process
1. **Contact**: Email ye.alfredamara@gmail.com
2. **Payment**: Receive Stripe payment link ($50/month)
3. **Access**: Get private GitHub repository access
4. **Deploy**: Pull Enterprise Docker image
5. **Support**: Priority email support included

#### 📋 Installation (After Purchase)

```bash
# 1. Login to private registry
docker login ghcr.io -u YOUR_GITHUB_USERNAME --password-stdin

# 2. Pull Enterprise image
docker pull ghcr.io/Yeg-oon/enterprise-router-distribution:latest

# 3. Run with your API keys
docker run -d \
  -p 8000:8000 \
  -e OPENAI_API_KEY=sk-proj-YOUR_KEY \
  -e LOCAL_LLM_URL=http://host.docker.internal:11434/v1 \
  --name semantic-router-prod \
  ghcr.io/Yeg-oon/enterprise-router-distribution:latest
```

#### 🎯 Enterprise Features
- ✅ **Circuit Breaker**: Automatic failover protection
- ✅ **Prometheus Metrics**: `/metrics` endpoint
- ✅ **Rate Limiting**: 100 requests/minute per IP
- ✅ **Structured Logging**: JSON format with request tracing
- ✅ **X-Router-Path Header**: For audit trails
- ✅ **Priority Support**: Direct email access
- ✅ **Private Registry**: Secure delivery via GitHub Container Registry

---

## Quick Start

### Lite Version (Free)

```bash
# Clone the repository
git clone https://github.com/your-org/enterprise-semantic-router.git
cd enterprise-semantic-router

# Install dependencies
pip install -r requirements.txt

# Configure your .env file
cp .env.example .env
# Edit .env with your API keys

# Run the Lite version
uvicorn main_lite:app --host 0.0.0.0 --port 8000
```

### Enterprise Version

```bash
# Set your environment secrets
fly secrets set OPENAI_API_KEY=sk-... 
fly secrets set ROUTER_LICENSE_KEY=your_key

# Deploy the image
fly deploy --image ghcr.io/your-repo/semantic-router-enterprise:latest
```

---

## API Usage

### Endpoint: `POST /v1/route`

#### Payload
```json
{
  "message": "Write a Python script to sort a list of dictionaries by date."
}
```

#### Response
```json
{
  "route": "complex_task",
  "response": "Here's a Python script...",
  "model_used": "gpt-4o",
  "processing_time_ms": 245.67,
  "retry_count": 0,
  "request_id": "req_12345",
  "timestamp": "2024-04-17T21:00:00.000Z"
}
```

#### Header
`X-Router-Path` will indicate if the request was routed to 'Simple' or 'Complex' for audit purposes.

---

## Deployment & Integration

The router is delivered as a **Hardened Docker Image**, optimized for:
- **Fly.io** (One-click deploy)
- **AWS ECS** (Enterprise scale)
- **Kubernetes** (Cloud-native)

### Health Check
```bash
GET /health
```

### Metrics (Enterprise Only)
```bash
GET /metrics
```

---

## Licensing & Support

### Monthly License: $50 USD / Instance

**Includes:**
- Access to Private Docker Registry
- Standard Grafana Dashboard Template
- Direct Technical Support for integration

**Terms:** Cancel anytime. License is per active deployment.

---

## Why Enterprise Semantic Router?

### For CTOs
- **Reduce LLM costs by 60%** without sacrificing quality
- **99.9% uptime** with circuit breaker protection
- **Enterprise-grade observability** with Prometheus metrics

### For Developers
- **Drop-in replacement** for existing LLM endpoints
- **Async architecture** for high-performance applications
- **Open source Lite version** for development and testing

### For DevOps
- **One-click deployment** to Fly.io or AWS
- **Docker-based** for container orchestration
- **Health checks** and monitoring built-in

---

## Live Demo

**Try the Enterprise Version**: [https://semantic-router-enterprise.onrender.com](https://semantic-router-enterprise.onrender.com)

*Note: Demo may be rate-limited to prevent abuse*

---

## Contributing

We welcome contributions to the **Lite version**. For Enterprise features, please contact sales@semanticrouter.com.

---

## License

- **Lite Version**: MIT License (Free forever)
- **Enterprise Version**: Commercial License ($50/mo per instance)

---

## Support

- **Lite Version**: Community support via GitHub Issues
- **Enterprise Version**: Direct email support + priority Slack channel

---

*Built with :heart: by the Semantic Router Team*
