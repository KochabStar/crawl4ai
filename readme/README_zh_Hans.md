# crawl4ai

[![Version](https://img.shields.io/badge/version-0.1.0-blue.svg)](https://github.com/kochabstar/crawl4ai)
[![Python](https://img.shields.io/badge/python-3.12+-green.svg)](https://python.org)
[![Dify](https://img.shields.io/badge/dify-plugin-orange.svg)](https://dify.ai)

**Author:** kochabstar | **Version:** 0.1.0 | **Type:** Dify Plugin Tool

[English Documentation](../README.md) | [中文说明](#)

## 📖 简介

crawl4ai 是一个基于 Crawl4AI 引擎的 Dify 网页抓取工具，支持动态内容加载、精确内容提取和多种输出格式，专为 AI 驱动的网页数据收集和分析而设计。

### ✨ 核心功能

- **动态内容支持**: 处理 JavaScript 渲染的单页应用
- **灵活内容提取**: 基于 CSS 选择器的内容过滤
- **多格式输出**: Markdown、清理后的 HTML 和原始 HTML
- **高级浏览器控制**: 可配置浏览器设置和视口选项
- **等待条件**: 支持 CSS 选择器和 JavaScript 表达式
- **无限滚动**: 自动页面滚动加载动态内容
- **错误处理**: 全面的错误报告和超时管理

## 🚀 快速开始

### 环境要求

- Dify 实例（自托管或 SaaS）
- Crawl4AI 服务器

### 安装步骤

1. **启动 Crawl4AI 服务器**:
   ```bash
   # Docker 方式（推荐）
   docker run -p 11235:11235 unclecode/crawl4ai:latest
   
   # 或本地安装
   pip install crawl4ai
   crawl4ai --host 0.0.0.0 --port 11235
   ```

2. **在 Dify 中安装插件**:
   - 进入 Dify 管理后台
   - 选择 "工具" → "自定义工具"
   - 上传插件文件或使用插件 URL
   - 配置 Crawl4AI 服务器地址

3. **验证安装**:
   ```bash
   curl http://localhost:11235/health
   ```

## 🛠️ 使用方法

### 基础用法

```json
{
  "url": "https://example.com",
  "output_format": "markdown"
}
```

### 高级用法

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

## 📋 参数说明

| 参数 | 类型 | 必需 | 默认值 | 说明 |
|------|------|------|--------|------|
| `url` | string | ✅ | - | 目标网页 URL |
| `css_selector` | string | ❌ | - | CSS 选择器过滤内容 |
| `wait_for` | string | ❌ | - | 等待条件（CSS 选择器或 JS 表达式） |
| `delay_before_return_html` | number | ❌ | 0 | 捕获 HTML 前的额外延迟（秒） |
| `scan_full_page` | boolean | ❌ | false | 启用无限滚动加载动态内容 |
| `output_format` | select | ❌ | markdown | 输出格式（markdown/cleaned_html/html） |
| `browser_config` | string | ❌ | - | 浏览器配置（JSON 字符串） |
| `extract_config` | string | ❌ | - | 内容提取配置（JSON 字符串） |

### 输出格式

- **Markdown**: 清洁、可读的 Markdown 格式
- **Cleaned HTML**: 去除脚本和样式的 HTML
- **HTML**: 原始 HTML 内容

### 等待条件

- **CSS 选择器**: `css:.element-class`
- **JavaScript 表达式**: `js:() => document.querySelector('.element') !== null`

## 🧪 测试

### 在 Dify 中测试

1. **安装插件后**，在 Dify 工作流中添加 "crawl4ai" 工具
2. **配置参数**，输入目标 URL 和其他选项
3. **运行测试**，查看抓取结果

### 测试示例

```json
# 基础功能测试
{
  "url": "https://httpbin.org/html",
  "output_format": "markdown"
}

# CSS 选择器测试
{
  "url": "https://example.com",
  "css_selector": "article",
  "output_format": "cleaned_html"
}

# 动态内容测试
{
  "url": "https://spa-example.com",
  "wait_for": "css:.dynamic-content",
  "scan_full_page": true,
  "output_format": "markdown"
}
```

## 🤝 贡献

1. Fork 仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](../LICENSE) 文件。

## 🆘 支持

- **文档**: [Crawl4AI Docs](https://docs.crawl4ai.com/)
- **问题**: [GitHub Issues](https://github.com/kochabstar/crawl4ai/issues)
- **讨论**: [GitHub Discussions](https://github.com/kochabstar/crawl4ai/discussions)

---

**Made with ❤️ by kochabstar**