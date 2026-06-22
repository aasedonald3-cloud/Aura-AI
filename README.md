# Aura-AI

Ultimate solution with our full-stack financial platform tailored for the Aurora AI project. We seamlessly integrate a dynamic, high-performance frontend with a resilient, secure backend infrastructure. Features include automated algorithmic fee calculations, full Airwallex API integrations for frictionless international transfers, and more.

## Features

- 🚀 **Next.js Frontend** - Modern React framework with App Router
- ⚡ **FastAPI Backend** - High-performance Python API
- 📊 **Vercel Web Analytics** - Built-in analytics for monitoring user behavior and performance
- 💰 **Financial Platform** - Automated fee calculations
- 🌍 **Airwallex Integration** - International payment processing

## Tech Stack

### Frontend
- Next.js 14 (App Router)
- React 18
- TypeScript
- Vercel Web Analytics

### Backend
- FastAPI
- Python 3.9+

## Getting Started

### Prerequisites
- Node.js 18+ 
- Python 3.9+
- npm or pnpm

### Installation

1. Install Node.js dependencies:
```bash
npm install
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

### Development

Run the development server:
```bash
npm run dev
```

The application will be available at `http://localhost:3000`

### Build

Build for production:
```bash
npm run build
```

## Vercel Web Analytics

This project includes Vercel Web Analytics integration. See [ANALYTICS_SETUP.md](./ANALYTICS_SETUP.md) for detailed information about:
- How analytics is configured
- Enabling analytics in your Vercel dashboard
- Verifying the integration
- Privacy and compliance information

## Deployment

Deploy to Vercel:
```bash
vercel deploy
```

Or connect your Git repository to Vercel for automatic deployments.

## Project Structure

```
aura-ai/
├── app/              # Next.js App Router pages and layouts
├── api/              # FastAPI backend
├── package.json      # Node.js dependencies
├── requirements.txt  # Python dependencies
└── vercel.json      # Vercel configuration
```

## License

MIT
