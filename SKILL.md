# Axon Reporting API Skill

## Description
专业的AppLovin Axon广告投放数据查询和分析工具。提供完整的Reporting API访问能力，支持Campaign性能分析、ROAS监控、数据导出等功能。

## When to Use
- 需要查询AppLovin Axon广告投放数据时
- 分析Campaign表现和ROAS指标时
- 生成广告投放报告时
- 监控广告预算和效果时

## Prerequisites
1. AppLovin Axon Reporting API密钥
2. Python requests库（已预装）

## ROAS Terminology

**Default Behavior:**
- **D0/D1/D3/D7/D28 ROAS** = Total ROAS (IAA + IAP combined)
- **D0/D1/D3/D7/D28 IAP ROAS** = IAP ROAS only
- **D0/D1/D3/D7/D28 IAA ROAS** = IAA (Ad) ROAS only

**Examples:**
- "查询D7 ROAS" → 返回 Total ROAS (IAA + IAP)
- "查询D7 IAP ROAS" → 返回 IAP ROAS only
- "查询D7 IAA ROAS" → 返回 Ad ROAS only

## Data Source

**Default: Cohort Data**
- 所有查询默认使用 **cohort data**（按用户获取日期分组）
- Cohort 数据准确，会随时间更新
- 使用 `day_column=day` 参数

**Realtime Data (explicitly requested)**
- 仅在明确要求时使用: "查询realtime数据"
- Realtime 数据是估算值，可能与cohort不同
- 查询时不添加 `day_column` 参数

## API Configuration

### Base Configuration
```python
API_BASE_URL = "https://r.applovin.com/report"
API_KEY = "your_reporting_key_here"  # 从Axon Dashboard获取
```

### Report Types
- `advertiser`: 广告主数据（投放侧）
- `publisher`: 发布者数据（变现侧）

## Core Functions

### 1. 基础数据查询
查询Campaign基础表现数据（展示、点击、转化、成本等）

### 2. ROAS分析
分析不同时间窗口的ROAS指标（7日、28日等）

### 3. 收入分析
查询内购收入和总收入数据

### 4. 留存分析
分析用户留存率数据

### 5. 数据导出
将查询结果导出为JSON、CSV等格式

## Usage Examples

### 查询Campaign D7 IAP ROAS数据
```python
from axon_reporting import get_campaign_roas_data

data = get_campaign_roas_data(
    campaign_name="InHisGrip_AL_IOS_D28IAP_ROAS_CPP_20260203",
    start_date="2026-02-01",
    end_date="now",
    metrics=["impressions", "clicks", "conversions", "cost", "iap_roas_7d", "iap_rev_7d"]
)
```

### 批量查询多个Campaign
```python
from axon_reporting import batch_query_campaigns

campaigns = [
    "InHisGrip_AL_IOS_D28IAP_ROAS_CPP_20260203",
    "HeyBeauty_AND_AL_D7Ad_ROAS_20260215",
    "Joylit_IOS_AL_D0IAP_CPP_20260220"
]

results = batch_query_campaigns(
    campaigns=campaigns,
    start_date="2026-02-01",
    end_date="now"
)
```

### 生成投放报告
```python
from axon_reporting import generate_campaign_report

report = generate_campaign_report(
    campaign_name="InHisGrip_AL_IOS_D28IAP_ROAS_CPP_20260203",
    start_date="2026-02-01",
    end_date="now",
    report_format="markdown"  # 支持markdown, html, json
)
```

## Available Tools

### 工具1: axon_query
查询指定Campaign的投放数据

**参数**:
- `campaign_name`: Campaign名称
- `start_date`: 开始日期（YYYY-MM-DD）
- `end_date`: 结束日期（YYYY-MM-DD或"now"）
- `metrics`: 查询指标列表
- `report_type`: 报告类型（advertiser/publisher）

**返回**: JSON格式的查询结果

### 工具2: axon_analyze_roas
分析Campaign的ROAS表现

**参数**:
- `campaign_name`: Campaign名称
- `time_window`: 时间窗口（7d, 28d等）
- `start_date`: 开始日期
- `end_date`: 结束日期

**返回**: ROAS分析报告

### 工具3: axon_compare_campaigns
比较多个Campaign的表现

**参数**:
- `campaigns`: Campaign名称列表
- `start_date`: 开始日期
- `end_date`: 结束日期
- `primary_metric`: 主要比较指标

**返回**: 比较分析报告

### 工具4: axon_export_data
导出查询数据到文件

**参数**:
- `data`: 查询数据
- `format`: 导出格式（json, csv, excel）
- `filename`: 文件名

**返回**: 文件路径

### 工具5: axon_get_campaign_list
获取可用的Campaign列表

**参数**:
- `app_filter`: 应用筛选（可选）
- `platform_filter`: 平台筛选（可选）

**返回**: Campaign列表

## Error Handling

### 常见错误
1. **API密钥错误**: 检查API密钥是否正确
2. **日期格式错误**: 使用YYYY-MM-DD格式
3. **列名错误**: 使用正确的列名格式
4. **网络错误**: 检查网络连接

### 错误码
- `400`: 请求参数错误
- `401`: 认证失败
- `403`: 权限不足
- `429`: 请求频率过高
- `500`: 服务器错误

## Best Practices

### 1. 数据缓存
对于频繁查询的数据，建议实现缓存机制

### 2. 错误重试
实现指数退避的重试机制

### 3. 数据验证
验证API返回数据的完整性和准确性

### 4. 安全存储
安全存储API密钥，避免硬编码

## Integration Examples

### 与OpenClaw其他技能集成
```python
# 与数据分析技能集成
from data_analysis import analyze_trends
from axon_reporting import get_campaign_data

data = get_campaign_data(...)
analysis = analyze_trends(data)

# 与报告生成技能集成
from report_generator import create_report
from axon_reporting import get_campaign_report

report_data = get_campaign_report(...)
report = create_report(report_data, format="pdf")
```

## Performance Tips

### 1. 批量查询
尽量使用批量查询减少API调用次数

### 2. 数据压缩
对于大量数据，使用压缩传输

### 3. 异步处理
对于长时间查询，使用异步处理

### 4. 内存优化
合理管理内存，及时释放不再使用的数据

## Testing

### 单元测试
```python
def test_axon_query():
    # 测试基础查询功能
    pass

def test_axon_analyze_roas():
    # 测试ROAS分析功能
    pass

def test_axon_export_data():
    # 测试数据导出功能
    pass
```

### 集成测试
测试与真实API的集成

### 性能测试
测试大规模数据查询的性能

## Maintenance

### 版本更新
- 定期检查API更新
- 更新列名和参数规范
- 修复已知问题

### 监控
- 监控API可用性
- 监控查询性能
- 监控错误率

### 文档更新
- 更新使用示例
- 更新最佳实践
- 更新故障排除指南

## Support

### 问题反馈
通过OpenClaw issue tracker反馈问题

### 功能请求
提交功能请求到技能仓库

### 社区支持
加入OpenClaw社区获取支持

## License
MIT License

## Changelog

### v1.0.0 (2026-03-01)
- 初始版本发布
- 基础查询功能
- ROAS分析功能
- 数据导出功能

## Acknowledgments
基于Meta-Extend项目的AppLovin Axon Reporting API文档开发