# Axon Reporting API Skill for OpenClaw

[![OpenClaw Skill](https://img.shields.io/badge/OpenClaw-Skill-orange)](https://openclaw.ai)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)

A comprehensive AppLovin Axon advertising data query and analysis tool for OpenClaw.

## 🚀 Features

- **Campaign Data Query**: Query single or multiple campaign data
- **Weekly Aggregation Analysis**: Aggregate consumption and ROI data by week
- **ROI Analysis**: 1/2/3/7-day total ROI, in-app purchase ROI, IAA ROI
- **Batch Operations**: Batch query and compare multiple campaigns
- **Data Export**: Support JSON, CSV, Excel format export
- **Report Generation**: Automatically generate Markdown and Excel reports
- **Campaign Management**: Campaign name validation and parsing

## 📦 Installation

### Method 1: One-click Installation (Recommended)
```bash
# Download installation script
curl -O https://raw.githubusercontent.com/karlzhang1023/axon-reporting-api-skill/main/install.sh
chmod +x install.sh

# Run installation
./install.sh
```

### Method 2: Manual Installation
```bash
# Clone repository
git clone https://github.com/karlzhang1023/axon-reporting-api-skill.git
cd axon-reporting-api-skill

# Install Python dependencies
pip install -r requirements.txt

# Set API key
export AXON_API_KEY="your_reporting_key_here"
```

## ⚙️ Configuration

### 1. Set API Key
```bash
# Temporary setting (current session only)
export AXON_API_KEY="your_reporting_key_here"

# Permanent setting (add to shell config)
echo 'export AXON_API_KEY="your_reporting_key_here"' >> ~/.zshrc
source ~/.zshrc
```

### 2. Configuration File
Copy `config.example.py` to `config.py` and modify:
```bash
cp config.example.py config.py
# Edit config.py and fill in your configuration
```

## 🚀 Quick Start

### Basic Query
```python
from axon_reporting import AxonReportingClient

# Initialize client (API key read from environment variable)
client = AxonReportingClient()

# Query campaign data
data = client.query_campaign(
    campaign_name="Campaign_Name",
    start_date="2026-01-01",
    end_date="now"
)
```

### ROAS Analysis
```python
# Analyze 7-day ROAS
analysis = client.analyze_roas(
    campaign_name="Campaign_Name",
    time_window="7d",
    start_date="2026-01-01"
)
```

### Generate Report
```python
# Generate weekly report
report = client.generate_weekly_report(
    campaign_name="Campaign_Name",
    start_date="2026-01-01",
    end_date="now",
    report_format="excel"  # Supports markdown, excel, csv
)
```

## 📊 Examples

See [examples.py](examples.py) for complete code examples.

## 📁 File Structure

```
axon-reporting-api-skill/
├── SKILL.md                    # Skill main documentation
├── README.md                   # Project documentation (this file)
├── axon_reporting.py           # Core Python implementation
├── examples.py                 # Usage examples
├── test_axon_reporting.py      # Unit tests
├── config.example.py           # Configuration example
├── requirements.txt            # Python dependencies
├── PACKAGE.md                  # Package documentation
├── RELEASE.md                  # Release notes
├── SECURITY.md                 # Security documentation
├── install.sh                  # One-click installation script
├── clawhub.json               # ClawHub configuration
└── .github/workflows/test.yml  # CI/CD configuration
```

## 🔒 Security

**Your API key is completely safe!**

- No hardcoded API keys in any files
- Configuration files only contain placeholders
- Installation script prompts users to input their own API key
- API keys are read from environment variables

## 🧪 Testing

Run unit tests to ensure functionality:
```bash
cd axon-reporting-api-skill
python -m pytest test_axon_reporting.py -v
```

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [OpenClaw](https://github.com/openclaw/openclaw) - Excellent AI assistant framework
- [AppLovin](https://www.applovin.com/) - Powerful mobile advertising platform
- [Pandas](https://pandas.pydata.org/) - Data analysis powerhouse

## 📞 Contact

- **Author**: Karl Zhang
- **GitHub**: [@karlzhang1023](https://github.com/karlzhang1023)
- **Project**: [axon-reporting-api-skill](https://github.com/karlzhang1023/axon-reporting-api-skill)

---

**Happy Analyzing! 🚀**
