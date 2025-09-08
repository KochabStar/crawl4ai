from collections.abc import Generator
from typing import Any
import json
import httpx
import asyncio
import re
from urllib.parse import urljoin, urlparse

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

class Crawl4aiTool(Tool):
    def _parse_extract_config(self, extract_config: Any) -> dict[str, Any] | None:
        """解析extract_config，支持字典和JSON字符串格式"""
        if not extract_config:
            return None
            
        try:
            # 如果已经是字典，直接使用
            if isinstance(extract_config, dict):
                return extract_config
            
            # 如果是字符串，先清理格式再解析JSON
            if isinstance(extract_config, str):
                # 使用正则表达式清理所有空白字符和特殊字符
                # 移除所有空白字符（包括换行、制表符、非断行空格等）
                cleaned_config = re.sub(r'\s+', ' ', extract_config.strip())
                # 确保JSON格式正确：移除对象前后的多余空格
                cleaned_config = re.sub(r'{\s*', '{', cleaned_config)
                cleaned_config = re.sub(r'\s*}', '}', cleaned_config)
                return json.loads(cleaned_config)
            
            return None
            
        except (json.JSONDecodeError, TypeError) as e:
            print(f"extract_config解析错误: {e}")
            print(f"原始数据: {repr(extract_config)}")
            return None

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        try:
            # 获取必需参数
            url = tool_parameters.get("url")
            if not url:
                yield self.create_text_message("错误：URL参数是必需的")
                return
            
            # 验证URL格式
            if not self._is_valid_url(url):
                yield self.create_text_message("错误：URL格式无效，必须是有效的HTTP或HTTPS URL")
                return
            
            # 获取服务器配置
            credentials = self.runtime.credentials
            server_url = credentials.get("server_url")
            api_token = credentials.get("api_token")
            
            if not server_url:
                yield self.create_text_message("错误：未配置Crawl4AI服务器URL")
                return
            
            # 构建请求参数
            crawl_params = self._build_crawl_params(tool_parameters)
            # 发送爬取请求
            result = self._send_crawl_request(server_url, api_token, crawl_params)
            if result.get("success") and result.get("results"):
                # 根据输出格式返回结果
                output_format = tool_parameters.get("output_format", "markdown")
                formatted_result = self._format_output(result, output_format)
                yield self.create_text_message(formatted_result)
            else:
                error_msg = result.get("error_message", "未知错误")
                yield self.create_text_message(f"爬取失败：{error_msg}")
                
        except Exception as e:
            yield self.create_text_message(f"执行错误：{str(e)}")
    
    def _is_valid_url(self, url: str) -> bool:
        """验证URL格式"""
        try:
            parsed = urlparse(url)
            return parsed.scheme in ('http', 'https') and parsed.netloc
        except:
            return False
    
    def _build_crawl_params(self, tool_parameters: dict[str, Any]) -> dict[str, Any]:
        """构建Crawl4AI API请求参数"""
        # 基础结构 - 根据Crawl4AI API要求构建
        params = {
            "urls": [tool_parameters["url"]]
        }
        
        # 浏览器配置 - 使用Crawl4AI要求的格式
        browser_config = tool_parameters.get("browser_config")
        if browser_config:
            browser_cfg = self._parse_extract_config(browser_config)
            if browser_cfg:
                params["browser_config"] = {
                    "type": "BrowserConfig",
                    "params": browser_cfg
                }
            else:
                # 解析失败，使用默认配置
                params["browser_config"] = {
                    "type": "BrowserConfig",
                    "params": {"headless": True}
                }
        else:
            # 默认浏览器配置
            params["browser_config"] = {
                "type": "BrowserConfig",
                "params": {"headless": True}
            }
        
        # 爬虫配置 - 使用Crawl4AI要求的格式
        crawler_params = {}
        
        # 基本参数
        if tool_parameters.get("css_selector"):
            crawler_params["css_selector"] = tool_parameters["css_selector"]
            
        if tool_parameters.get("wait_for"):
            crawler_params["wait_for"] = tool_parameters["wait_for"]
            
        if tool_parameters.get("delay_before_return_html"):
            crawler_params["delay_before_return_html"] = tool_parameters["delay_before_return_html"]
            
        if tool_parameters.get("scan_full_page"):
            crawler_params["scan_full_page"] = tool_parameters["scan_full_page"]
        
        # 扩展配置
        extract_config = tool_parameters.get("extract_config")
        if extract_config:
            extract_cfg = self._parse_extract_config(extract_config)
            if extract_cfg:
                crawler_params.update(extract_cfg)
        
        # 设置爬虫配置
        if crawler_params:
            params["crawler_config"] = {
                "type": "CrawlerRunConfig",
                "params": crawler_params
            }
        else:
            # 默认爬虫配置
            params["crawler_config"] = {
                "type": "CrawlerRunConfig",
                "params": {"cache_mode": "bypass"}
            }
        
        # 注意：output_format 不发送给API，仅用于Dify中的结果格式化
        
        return params
    
    def _send_crawl_request(self, server_url: str, api_token: str, params: dict[str, Any]) -> dict[str, Any]:
        """发送爬取请求到Crawl4AI API"""
        try:
            # 构建API端点URL
            api_url = urljoin(server_url.rstrip('/') + '/', 'crawl')
            
            # 准备请求头
            headers = {"Content-Type": "application/json"}
            if api_token:
                headers["Authorization"] = f"Bearer {api_token}"
            
            # 发送POST请求
            with httpx.Client(timeout=300.0) as client:
                response = client.post(api_url, json=params, headers=headers)
                
                if response.status_code == 200:
                    return response.json()
                else:
                    return {
                        "success": False,
                        "error_message": f"API请求失败：HTTP {response.status_code} - {response.text}"
                    }
                    
        except httpx.TimeoutException:
            return {
                "success": False,
                "error_message": "请求超时：爬取操作耗时过长"
            }
        except httpx.ConnectError:
            return {
                "success": False,
                "error_message": "连接失败：无法连接到Crawl4AI服务"
            }
        except Exception as e:
            return {
                "success": False,
                "error_message": f"请求异常：{str(e)}"
            }
    
    def _format_output(self, result: dict[str, Any], output_format: str) -> str:
        """格式化输出结果，直接返回文本内容"""
        # 获取所有结果
        results = result.get("results", [])
        if not results:
            return "错误：没有获取到爬取结果"
        
        # 根据输出格式过滤结果并合并为文本
        text_parts = []
        for i, item in enumerate(results):
            filtered_item = self._filter_result_by_format(item, output_format)
            if filtered_item.strip():  # 只添加非空内容
                if len(results) > 1:
                    text_parts.append(f"=== 结果 {i+1} ===\n{filtered_item}")
                else:
                    text_parts.append(filtered_item)
        
        # 合并所有文本内容
        final_text = "\n\n".join(text_parts)
        
        # 添加服务器处理信息（如果有的话）
        info_parts = []
        if "server_processing_time_s" in result:
            info_parts.append(f"处理时间: {result['server_processing_time_s']}秒")
        if "server_memory_delta_mb" in result:
            info_parts.append(f"内存变化: {result['server_memory_delta_mb']}MB")
        if "server_peak_memory_mb" in result:
            info_parts.append(f"峰值内存: {result['server_peak_memory_mb']}MB")
        
        if info_parts:
            final_text += f"\n\n--- 处理信息 ---\n" + "\n".join(info_parts)
        
        return final_text
    
    def _filter_result_by_format(self, result_item: dict[str, Any], output_format: str) -> str:
        """根据输出格式过滤单个结果项，直接返回字符串"""
        if output_format == "markdown":
            # markdown格式只返回raw_markdown字符串
            markdown_data = result_item.get("markdown", {})
            if isinstance(markdown_data, dict):
                return markdown_data.get("raw_markdown", "")
            else:
                return str(markdown_data)
                
        elif output_format == "cleaned_html":
            # cleaned_html格式只返回cleaned_html字符串
            return result_item.get("cleaned_html", "")
            
        elif output_format == "html":
            # html格式只返回html字符串
            return result_item.get("html", "")
            
        else:
            # 默认返回markdown格式
            markdown_data = result_item.get("markdown", {})
            if isinstance(markdown_data, dict):
                return markdown_data.get("raw_markdown", "")
            else:
                return str(markdown_data)
