# Axon Reporting API Skill - 安装包

## 📦 技能包信息

**技能名称**: axon-reporting-api  
**版本**: 1.0.0  
**作者**: Master Karl  
**创建日期**: 2026-03-01  
**兼容性**: OpenClaw v1.0+  

## 🎯 功能概述

Axon Reporting API Skill 是一个完整的AppLovin Axon广告投放数据查询和分析工具，支持：

### 核心功能
- ✅ **Campaign数据查询** - 查询单个或多个campaign的详细数据
- ✅ **周级别聚合分析** - 按周聚合消耗和ROI数据
- ✅ **ROI分析** - 1/2/3/7日总ROI、内购ROI、IAA ROI
- ✅ **批量操作** - 批量查询和比较多个campaign
- ✅ **数据导出** - 支持JSON、CSV、Excel格式导出
- ✅ **报告生成** - 自动生成Markdown和Excel报告

### 高级功能
- 🔍 **Campaign命名解析** - 自动解析campaign命名规则
- 📊 **加权平均计算** - 按消耗加权的ROI计算
- ⚡ **错误处理和重试** - 完善的API错误处理机制
- 🔒 **安全配置** - 环境变量管理API密钥

## 📁 文件结构

```
axon-reporting-api/
├── SKILL.md                    # 技能主文档（使用说明）
├── README.md                   # 项目说明文档
├── axon_reporting.py           # 核心Python实现
├── examples.py                 # 使用示例
├── test_axon_reporting.py      # 单元测试
├── config.example.py           # 配置示例
├── requirements.txt            # Python依赖包
├── PACKAGE.md                  # 安装包说明（本文件）
└── install.sh                  # 一键安装脚本
```

## 🔧 安装方法

### 方法一：一键安装（推荐）
```bash
# 下载安装脚本
curl -O https://raw.githubusercontent.com/your-repo/axon-reporting-api/main/install.sh
chmod +x install.sh

# 运行安装
./install.sh
```

### 方法二：手动安装
```bash
# 1. 克隆或下载技能包
git clone https://github.com/your-repo/axon-reporting-api.git
# 或下载ZIP包并解压

# 2. 复制到OpenClaw skills目录
cp -r axon-reporting-api ~/.openclaw/workspace/skills/

# 3. 安装Python依赖
pip install -r ~/.openclaw/workspace/skills/axon-reporting-api/requirements.txt

# 4. 设置API密钥
export AXON_API_KEY="your_api_key_here"
```

### 方法三：通过ClawHub安装（如果发布）
```bash
npx clawhub install axon-reporting-api
```

## ⚙️ 配置说明

### 1. API密钥设置
```bash
# 临时设置（当前会话有效）
export AXON_API_KEY="your_reporting_key_here"

# 永久设置（添加到shell配置文件）
echo 'export AXON_API_KEY="your_reporting_key_here"' >> ~/.zshrc
source ~/.zshrc
```

### 2. 配置文件
复制 `config.example.py` 为 `config.py` 并修改：
```bash
cp config.example.py config.py
# 编辑config.py文件，填写您的配置
```

## 🚀 快速开始

### 1. 基础查询
```python
from axon_reporting import AxonReportingClient

# 初始化客户端
client = AxonReportingClient(api_key="your_key")

# 查询campaign数据
data = client.query_campaign(
    campaign_name="Campaign_Name",
    start_date="2026-01-01",
    end_date="now"
)
```

### 2. ROAS分析
```python
# 分析7日ROAS
analysis = client.analyze_roas(
    campaign_name="Campaign_Name",
    time_window="7d",
    start_date="2026-01-01"
)
```

### 3. 批量查询
```python
# 批量查询多个campaign
results = client.batch_query_campaigns(
    campaigns=["Campaign1", "Campaign2", "Campaign3"],
    start_date="2026-01-01",
    end_date="now"
)
```

### 4. 生成报告
```python
# 生成周级别报告
report = client.generate_weekly_report(
    campaign_name="Campaign_Name",
    start_date="2026-01-01",
    end_date="now",
    report_format="excel"  # 支持 markdown, excel, csv
)
```

## 📊 使用示例

### 示例1：日常投放监控
```python
from axon_reporting import get_campaign_roas_data

# 监控关键campaign的ROAS
campaigns = ["Campaign1", "Campaign2", "Campaign3"]
for campaign in campaigns:
    analysis = get_campaign_roas_data(campaign, "2026-02-01", time_window="7d")
    if analysis.get("average_roas", 0) < 1.0:
        print(f"⚠️ {campaign} ROAS偏低: {analysis['average_roas']}")
```

### 示例2：周报生成
```python
from axon_reporting import generate_campaign_report

# 自动生成投放周报
report = generate_campaign_report(
    campaign_name="Main_Campaign",
    start_date="2026-02-01",
    end_date="2026-02-07",
    report_format="markdown"
)

# 保存或发送报告
with open("weekly_report.md", "w") as f:
    f.write(report)
```

### 示例3：竞品分析
```python
from axon_reporting import AxonReportingClient

client = AxonReportingClient()
comparison = client.compare_campaigns(
    campaigns=["Our_Campaign", "Competitor1", "Competitor2"],
    start_date="2026-02-01",
    end_date="now",
    primary_metric="roas_7d"
)

# 找出表现最好的campaign
best_campaign = comparison["ranking"][0]["campaign"]
print(f"最佳表现: {best_campaign}")
```

## 🔍 API参考

### 核心类：`AxonReportingClient`

#### 初始化
```python
client = AxonReportingClient(
    api_key=None,           # API密钥，可从环境变量读取
    base_url="https://r.applovin.com/report",
    timeout=30,
    max_retries=3
)
```

#### 主要方法
- `query_campaign()` - 查询单个campaign数据
- `batch_query_campaigns()` - 批量查询campaign数据
- `analyze_roas()` - 分析ROAS数据
- `compare_campaigns()` - 比较多个campaign
- `export_data()` - 导出数据到文件
- `generate_weekly_report()` - 生成周级别报告

### 便捷函数
- `get_campaign_roas_data()` - 快速获取ROAS数据
- `batch_query_campaigns_func()` - 批量查询便捷函数
- `generate_campaign_report()` - 生成campaign报告

## 🧪 测试

运行单元测试确保功能正常：
```bash
cd ~/.openclaw/workspace/skills/axon-reporting-api
python -m pytest test_axon_reporting.py -v
```

## 📈 性能优化

### 1. 缓存策略
技能内置了简单的缓存机制，减少API调用：
```python
client = AxonReportingClient(enable_cache=True, cache_expiry=300)
```

### 2. 批量操作
使用批量查询减少API调用次数：
```python
# 一次查询多个campaign
results = client.batch_query_campaigns(campaigns=["C1", "C2", "C3"])
```

### 3. 异步支持（可选）
```python
# 异步查询（需要asyncio）
import asyncio
from axon_reporting import AsyncAxonReportingClient

async def main():
    client = AsyncAxonReportingClient()
    data = await client.query_campaign_async("Campaign_Name")
```

## 🔒 安全性

### 1. API密钥管理
- 推荐使用环境变量存储API密钥
- 不要在代码中硬编码密钥
- 定期轮换API密钥

### 2. 数据安全
- 不存储敏感数据
- 所有数据传输使用HTTPS
- 支持代理配置

### 3. 权限控制
- 使用只读权限的API密钥
- 限制查询时间范围
- 监控API使用情况

## 🐛 故障排除

### 常见问题

#### Q1: API返回400错误
**可能原因**：
- API密钥无效或过期
- 列名不正确
- 时间范围超过45天限制

**解决方案**：
```python
# 检查API密钥
print(f"API密钥长度: {len(api_key)}")

# 使用正确的列名
columns = "day,campaign,cost,roas_7d,iap_roas_7d"

# 限制时间范围
start_date = (datetime.now() - timedelta(days=45)).strftime("%Y-%m-%d")
```

#### Q2: 无数据返回
**可能原因**：
- campaign名称不正确
- 账户下无投放数据
- 数据有延迟

**解决方案**：
```python
# 验证campaign名称
validation = client.validate_campaign_name(campaign_name)
if validation["is_valid_format"]:
    print(f"Campaign格式正确: {validation['parsed_info']}")

# 获取campaign列表
campaigns = client.get_campaign_suggestions()
print(f"可用campaign: {campaigns}")
```

#### Q3: 依赖包安装失败
**解决方案**：
```bash
# 使用pip安装
pip install --user -r requirements.txt

# 或使用conda
conda install --file requirements.txt
```

## 📚 相关资源

### 官方文档
- [AppLovin Axon Reporting API文档](https://support.axon.ai/en/growth/promoting-your-apps/api/reporting-api/)
- [OpenClaw技能开发指南](https://docs.openclaw.ai/skills/)

### 社区支持
- [OpenClaw Discord社区](https://discord.com/invite/clawd)
- [GitHub Issues](https://github.com/your-repo/axon-reporting-api/issues)

### 示例项目
- [Axon数据分析示例](examples/advanced_analysis.py)
- [自动化报告生成](examples/auto_reporting.py)

## 🔄 更新日志

### v1.0.0 (2026-03-01)
- ✅ 初始版本发布
- ✅ 完整的API封装
- ✅ 周级别数据分析
- ✅ Excel报告生成
- ✅ 单元测试覆盖

### 未来计划
- 🔄 实时数据监控
- 🔄 预测分析功能
- 🔄 多账户支持
- 🔄 可视化仪表板

## 👥 贡献指南

欢迎贡献代码！请遵循以下步骤：

1. Fork本仓库
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启Pull Request

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

## 🙏 致谢

感谢以下项目的启发：
- [OpenClaw](https://github.com/openclaw/openclaw) - 优秀的AI助手框架
- [AppLovin](https://www.applovin.com/) - 强大的移动广告平台
- [Pandas](https://pandas.pydata.org/) - 数据分析利器

---

**如有问题或建议，请提交Issue或联系作者。**

**Happy Analyzing! 🚀**