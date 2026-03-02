#!/usr/bin/env python3
"""
Axon Reporting API配置示例
复制此文件为config.py并填写您的配置
"""

import os

# ==================== API配置 ====================

# AppLovin Axon Reporting API密钥
# 获取方式: 登录Axon Dashboard → 账户 → Keys
AXON_API_KEY = "your_reporting_key_here"

# API基础URL（通常不需要修改）
AXON_API_BASE_URL = "https://r.applovin.com/report"

# ==================== 应用配置 ====================

# 集团应用列表
GROUP_APPS = {
    "InHisGrip": "InHisGrip应用",
    "HeyBeauty": "HeyBeauty应用（Mulan）",
    "Amy": "Amy应用",
    "Serena": "Serena应用",
    "JoyVox": "JoyVox应用",
    "Joylit": "Joylit应用"
}

# 平台配置
PLATFORMS = {
    "IOS": "iOS平台",
    "AND": "Android平台"
}

# ==================== 查询配置 ====================

# 默认查询指标
DEFAULT_METRICS = [
    "day", "campaign", "impressions", "clicks", "conversions", "cost",
    "roas_7d", "iap_roas_7d", "iap_rev_7d"
]

# 默认时间窗口
DEFAULT_TIME_WINDOW = "7d"

# 默认日期范围（天）
DEFAULT_DATE_RANGE_DAYS = 30

# ==================== 导出配置 ====================

# 默认导出格式
DEFAULT_EXPORT_FORMAT = "json"  # json, csv, excel

# 导出文件目录
EXPORT_DIRECTORY = "./exports"

# 是否自动创建导出目录
AUTO_CREATE_EXPORT_DIR = True

# ==================== 缓存配置 ====================

# 是否启用缓存
ENABLE_CACHE = True

# 缓存过期时间（秒）
CACHE_EXPIRY = 300  # 5分钟

# 缓存目录
CACHE_DIRECTORY = "./cache"

# ==================== 日志配置 ====================

# 日志级别
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR

# 日志文件
LOG_FILE = "./logs/axon_reporting.log"

# 是否输出到控制台
LOG_TO_CONSOLE = True

# ==================== 性能配置 ====================

# 请求超时时间（秒）
REQUEST_TIMEOUT = 30

# 最大重试次数
MAX_RETRIES = 3

# 重试延迟（秒）
RETRY_DELAY = 1

# 批量查询大小
BATCH_SIZE = 10

# ==================== 安全配置 ====================

# 是否验证SSL证书
VERIFY_SSL = True

# 代理设置（如果需要）
PROXY_SETTINGS = {
    "http": None,
    "https": None
}

# ==================== 报告配置 ====================

# 默认报告格式
DEFAULT_REPORT_FORMAT = "markdown"  # markdown, html, json

# 报告模板目录
REPORT_TEMPLATE_DIR = "./templates"

# 是否包含图表
INCLUDE_CHARTS = True

# 图表类型
CHART_TYPE = "line"  # line, bar, pie, scatter

# ==================== 通知配置 ====================

# 是否启用通知
ENABLE_NOTIFICATIONS = False

# 通知方式
NOTIFICATION_METHODS = ["email", "slack"]  # email, slack, webhook

# 邮件配置
EMAIL_CONFIG = {
    "smtp_server": "smtp.example.com",
    "smtp_port": 587,
    "username": "your_email@example.com",
    "password": "your_password",
    "from_email": "axon_reports@example.com",
    "to_emails": ["recipient@example.com"]
}

# Slack配置
SLACK_CONFIG = {
    "webhook_url": "https://hooks.slack.com/services/...",
    "channel": "#axon-reports",
    "username": "Axon Reporter"
}

# ==================== 监控配置 ====================

# 是否启用监控
ENABLE_MONITORING = False

# 监控指标
MONITOR_METRICS = [
    "api_response_time",
    "query_success_rate",
    "data_freshness"
]

# 监控告警阈值
ALERT_THRESHOLDS = {
    "api_response_time": 5.0,  # 秒
    "query_success_rate": 0.95,  # 95%
    "data_freshness": 3600  # 1小时
}

# ==================== 高级配置 ====================

# 自定义指标映射
CUSTOM_METRIC_MAPPING = {
    "展示量": "impressions",
    "点击量": "clicks",
    "转化量": "conversions",
    "成本": "cost",
    "七日ROAS": "roas_7d",
    "七日內购ROAS": "iap_roas_7d"
}

# 自定义Campaign命名规则
CUSTOM_CAMPAIGN_PATTERNS = [
    r"^([A-Za-z]+)_([A-Z]{2,3})_([A-Z]{2,3})_([A-Z0-9]+)_([A-Z]+)_(\d{8})$",
    r"^([A-Za-z]+)-([A-Z]{2,3})-([A-Z]{2,3})-([A-Z0-9]+)-([A-Z]+)-(\d{8})$"
]

# 数据转换规则
DATA_TRANSFORMATIONS = {
    "cost": lambda x: float(x) if x else 0.0,
    "impressions": lambda x: int(x) if x else 0,
    "clicks": lambda x: int(x) if x else 0
}

# ==================== 环境检查 ====================

def check_environment():
    """检查环境配置"""
    issues = []
    
    # 检查API密钥
    if not AXON_API_KEY or AXON_API_KEY == "your_reporting_key_here":
        issues.append("AXON_API_KEY未设置或为默认值")
    
    # 检查导出目录
    if AUTO_CREATE_EXPORT_DIR and EXPORT_DIRECTORY:
        os.makedirs(EXPORT_DIRECTORY, exist_ok=True)
    
    # 检查缓存目录
    if ENABLE_CACHE and CACHE_DIRECTORY:
        os.makedirs(CACHE_DIRECTORY, exist_ok=True)
    
    # 检查日志目录
    if LOG_FILE:
        log_dir = os.path.dirname(LOG_FILE)
        if log_dir:
            os.makedirs(log_dir, exist_ok=True)
    
    return issues

def validate_config():
    """验证配置"""
    issues = check_environment()
    
    if issues:
        print("配置问题:")
        for issue in issues:
            print(f"  - {issue}")
        return False
    
    print("配置验证通过")
    return True

if __name__ == "__main__":
    # 运行配置验证
    if validate_config():
        print("配置示例加载成功")
        print(f"应用数量: {len(GROUP_APPS)}")
        print(f"平台数量: {len(PLATFORMS)}")
        print(f"默认指标: {len(DEFAULT_METRICS)}个")
    else:
        print("请修复配置问题后重试")