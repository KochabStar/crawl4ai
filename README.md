# crawl4ai

[![Version](https://img.shields.io/badge/version-0.1.0-blue.svg)](https://github.com/kochabstar/crawl4ai)
[![Python](https://img.shields.io/badge/python-3.12+-green.svg)](https://python.org)
[![Dify](https://img.shields.io/badge/dify-plugin-orange.svg)](https://dify.ai)

**Author:** kochabstar | **Version:** 0.1.0 | **Type:** Dify Plugin Tool

[中文说明](readme/README_zh_Hans.md) | [English Documentation](#)

## 📖 Description

crawl4ai is a powerful web scraping tool for Dify that leverages the Crawl4AI engine to extract content from web pages. It supports dynamic content loading, precise content extraction, and multiple output formats, making it ideal for AI-powered web data collection and analysis.

### ✨ Key Features

- **Dynamic Content Support**: Handles JavaScript-rendered content and single-page applications
- **Flexible Content Extraction**: CSS selector-based content filtering
- **Multiple Output Formats**: Markdown, cleaned HTML, and raw HTML
- **Advanced Browser Control**: Configurable browser settings and viewport options
- **Wait Conditions**: Support for CSS selectors and JavaScript expressions
- **Infinite Scroll Support**: Automatic page scrolling for dynamic content loading
- **Robust Error Handling**: Comprehensive error reporting and timeout management

## 🚀 Quick Start

### Prerequisites

- Dify instance (self-hosted or SaaS)
- Crawl4AI server

### Installation Steps

1. **Start Crawl4AI Server**:
   ```bash
   # Docker method (recommended)
   docker run -p 11235:11235 unclecode/crawl4ai:latest
   
   # Or local installation
   pip install crawl4ai
   crawl4ai --host 0.0.0.0 --port 11235
   ```

2. **Install Plugin in Dify**:
   - Go to Dify admin panel
   - Select "Tools" → "Custom Tools"
   - Upload plugin files or use plugin URL
   - Configure Crawl4AI server address

3. **Verify Installation**:
   ```bash
   curl http://localhost:11235/health
   ```

## 🛠️ Usage

### Basic Usage

```json
{
  "url": "https://example.com",
  "output_format": "markdown"
}
```

### Advanced Usage

```json
{
  "url": "https://example.com",
  "css_selector": ".main-content",
  "wait_for": "css:.loaded-content",
  "delay_before_return_html": 2,
  "scan_full_page": true,
  "output_format": "markdown",
  "browser_config": "{\"headless\": true, \"viewport\": {\"width\": 1920, \"height\": 1080}}",
  "extract_config": "{\"extract_links\": true, \"extract_images\": false}"
}
```

## 📋 Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `url` | string | ✅ | - | Target webpage URL |
| `css_selector` | string | ❌ | - | CSS selector for content filtering |
| `wait_for` | string | ❌ | - | Wait condition (CSS selector or JS expression) |
| `delay_before_return_html` | number | ❌ | 0 | Additional delay before capturing HTML (seconds) |
| `scan_full_page` | boolean | ❌ | false | Enable infinite scroll for dynamic content |
| `output_format` | select | ❌ | markdown | Output format (markdown/cleaned_html/html) |
| `browser_config` | string | ❌ | - | Browser configuration as JSON string |
| `extract_config` | string | ❌ | - | Content extraction configuration as JSON string |

### Output Formats

- **Markdown**: Clean, readable markdown format
- **Cleaned HTML**: Sanitized HTML without scripts and styles
- **HTML**: Raw HTML content

### Wait Conditions

- **CSS Selector**: `css:.element-class`
- **JavaScript Expression**: `js:() => document.querySelector('.element') !== null`

## 🧪 Testing

### Testing in Dify

1. **After installing the plugin**, add "crawl4ai" tool to your Dify workflow
2. **Configure parameters**, input target URL and other options
3. **Run the test**, view the scraping results

### Test Examples

```json
# Basic functionality test
{
  "url": "https://httpbin.org/html",
  "output_format": "markdown"
}

# CSS selector test
{
  "url": "https://example.com",
  "css_selector": "article",
  "output_format": "cleaned_html"
}

# Dynamic content test
{
  "url": "https://spa-example.com",
  "wait_for": "css:.dynamic-content",
  "scan_full_page": true,
  "output_format": "markdown"
}
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation**: [Crawl4AI Docs](https://docs.crawl4ai.com/)
- **Issues**: [GitHub Issues](https://github.com/kochabstar/crawl4ai/issues)
- **Discussions**: [GitHub Discussions](https://github.com/kochabstar/crawl4ai/discussions)

---

**Made with ❤️ by kochabstar**

