#!/usr/bin/env python3
"""
Axon Reporting API使用示例
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from axon_reporting import (
    AxonReportingClient,
    get_campaign_roas_data,
    batch_query_campaigns,
    generate_campaign_report
)

def example_basic_query():
    """基础查询示例"""
    print("=== 基础查询示例 ===")
    
    # 初始化客户端
    client = AxonReportingClient(api_key=os.environ.get("AXON_API_KEY"))
    
    # 查询单个Campaign
    try:
        data = client.query_campaign(
            campaign_name="InHisGrip_AL_IOS_D28IAP_ROAS_CPP_20260203",
            start_date="2026-02-01",
            end_date="2026-02-28",
            metrics=["day", "campaign", "impressions", "clicks", "cost", "roas_7d"]
        )
        
        print(f"查询成功，数据点数: {len(data.get('data', []))}")
        if data.get('data'):
            print("第一条数据:", data['data'][0])
            
    except Exception as e:
        print(f"查询失败: {e}")
        print("提示: 请设置AXON_API_KEY环境变量")

def example_roas_analysis():
    """ROAS分析示例"""
    print("\n=== ROAS分析示例 ===")
    
    # 使用便捷函数
    try:
        analysis = get_campaign_roas_data(
            campaign_name="HeyBeauty_AND_AL_D7Ad_ROAS_20260215",
            start_date="2026-02-15",
            end_date="now",
            time_window="7d"
        )
        
        print("ROAS分析结果:")
        for key, value in analysis.items():
            print(f"  {key}: {value}")
            
    except Exception as e:
        print(f"分析失败: {e}")

def example_batch_query():
    """批量查询示例"""
    print("\n=== 批量查询示例 ===")
    
    campaigns = [
        "InHisGrip_AL_IOS_D28IAP_ROAS_CPP_20260203",
        "HeyBeauty_AND_AL_D7Ad_ROAS_20260215",
        "Joylit_IOS_AL_D0IAP_CPP_20260220"
    ]
    
    try:
        results = batch_query_campaigns(
            campaigns=campaigns,
            start_date="2026-02-01",
            end_date="2026-02-20"
        )
        
        print(f"批量查询完成，成功: {sum(1 for r in results.values() if 'error' not in r)}/{len(campaigns)}")
        
        for campaign, result in results.items():
            if 'error' in result:
                print(f"  {campaign}: 失败 - {result['error']}")
            else:
                data_points = len(result.get('data', []))
                print(f"  {campaign}: 成功 - {data_points}个数据点")
                
    except Exception as e:
        print(f"批量查询失败: {e}")

def example_campaign_comparison():
    """Campaign比较示例"""
    print("\n=== Campaign比较示例 ===")
    
    client = AxonReportingClient()
    
    campaigns = [
        "InHisGrip_AL_IOS_D28IAP_ROAS_CPP_20260203",
        "HeyBeauty_AND_AL_D7Ad_ROAS_20260215"
    ]
    
    try:
        comparison = client.compare_campaigns(
            campaigns=campaigns,
            start_date="2026-02-01",
            end_date="2026-02-20",
            primary_metric="roas_7d"
        )
        
        print(f"比较分析 ({comparison['date_range']}):")
        print(f"主要指标: {comparison['primary_metric']}")
        
        print("\n排名:")
        for i, item in enumerate(comparison['ranking'], 1):
            print(f"  {i}. {item['campaign']}: {item['value']:.2f}")
            
        print("\n详细数据:")
        for campaign, info in comparison['campaigns'].items():
            if 'error' in info:
                print(f"  {campaign}: {info['error']}")
            else:
                print(f"  {campaign}:")
                print(f"    应用: {info['app']}, 平台: {info['platform']}")
                print(f"    展示: {info['total_impressions']:,}, 点击: {info['total_clicks']:,}")
                print(f"    成本: ${info['total_cost']:.2f}, CTR: {info['ctr']:.2f}%")
                print(f"    平均{comparison['primary_metric']}: {info.get(f'average_{comparison['primary_metric']}', 'N/A')}")
                
    except Exception as e:
        print(f"比较分析失败: {e}")

def example_report_generation():
    """报告生成示例"""
    print("\n=== 报告生成示例 ===")
    
    try:
        # 生成Markdown报告
        markdown_report = generate_campaign_report(
            campaign_name="InHisGrip_AL_IOS_D28IAP_ROAS_CPP_20260203",
            start_date="2026-02-01",
            end_date="2026-02-28",
            report_format="markdown"
        )
        
        print("Markdown报告预览（前500字符）:")
        print(markdown_report[:500] + "...")
        
        # 保存报告到文件
        with open("campaign_report.md", "w", encoding="utf-8") as f:
            f.write(markdown_report)
        print("报告已保存到: campaign_report.md")
        
    except Exception as e:
        print(f"报告生成失败: {e}")

def example_data_export():
    """数据导出示例"""
    print("\n=== 数据导出示例 ===")
    
    client = AxonReportingClient()
    
    try:
        # 查询数据
        data = client.query_campaign(
            campaign_name="InHisGrip_AL_IOS_D28IAP_ROAS_CPP_20260203",
            start_date="2026-02-01",
            end_date="2026-02-10"
        )
        
        # 导出为JSON
        json_file = client.export_data(data, format="json", filename="campaign_data.json")
        print(f"JSON数据已导出到: {json_file}")
        
        # 导出为CSV
        csv_file = client.export_data(data, format="csv", filename="campaign_data.csv")
        print(f"CSV数据已导出到: {csv_file}")
        
    except Exception as e:
        print(f"数据导出失败: {e}")

def example_campaign_validation():
    """Campaign验证示例"""
    print("\n=== Campaign验证示例 ===")
    
    client = AxonReportingClient()
    
    test_campaigns = [
        "InHisGrip_AL_IOS_D28IAP_ROAS_CPP_20260203",  # 有效
        "Invalid_Campaign_Name",  # 无效
        "HeyBeauty_AND_AL_D7Ad_ROAS_20260215"  # 有效
    ]
    
    for campaign in test_campaigns:
        validation = client.validate_campaign_name(campaign)
        
        print(f"\n验证: {campaign}")
        print(f"  格式有效: {validation['is_valid_format']}")
        
        if validation['is_valid_format']:
            info = validation['parsed_info']
            print(f"  应用: {info['app']}")
            print(f"  平台: {info['platform']}")
            print(f"  目标: {info['target']}")
            print(f"  优化: {info['optimization']}")
            print(f"  日期: {info['date']}")
        else:
            print("  建议:")
            for suggestion in validation['suggestions']:
                print(f"    - {suggestion}")

def example_campaign_suggestions():
    """Campaign建议示例"""
    print("\n=== Campaign建议示例 ===")
    
    client = AxonReportingClient()
    
    # 获取所有建议
    all_suggestions = client.get_campaign_suggestions()
    print(f"所有Campaign建议 ({len(all_suggestions)}个):")
    for campaign in all_suggestions[:5]:  # 只显示前5个
        print(f"  - {campaign}")
    
    if len(all_suggestions) > 5:
        print(f"  ... 还有 {len(all_suggestions) - 5} 个")
    
    # 按应用筛选
    print("\nHeyBeauty应用的建议:")
    beauty_suggestions = client.get_campaign_suggestions(app="HeyBeauty")
    for campaign in beauty_suggestions:
        print(f"  - {campaign}")
    
    # 按平台筛选
    print("\nAndroid平台的建议:")
    android_suggestions = client.get_campaign_suggestions(platform="AND")
    for campaign in android_suggestions:
        print(f"  - {campaign}")

def main():
    """运行所有示例"""
    print("Axon Reporting API使用示例")
    print("=" * 50)
    
    # 检查API密钥
    api_key = os.environ.get("AXON_API_KEY")
    if not api_key:
        print("警告: AXON_API_KEY环境变量未设置")
        print("部分示例可能需要API密钥才能正常运行")
        print("设置方法: export AXON_API_KEY='your_api_key_here'")
        print()
    
    # 运行示例
    example_basic_query()
    example_roas_analysis()
    example_batch_query()
    example_campaign_comparison()
    example_report_generation()
    example_data_export()
    example_campaign_validation()
    example_campaign_suggestions()
    
    print("\n" + "=" * 50)
    print("所有示例执行完成")

if __name__ == "__main__":
    main()