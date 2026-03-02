#!/usr/bin/env python3
"""
Axon Reporting API测试
"""

import os
import sys
import json
import pytest
from unittest.mock import Mock, patch, MagicMock

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from axon_reporting import (
    AxonReportingClient,
    AxonAPIError,
    CampaignInfo,
    COMMON_METRICS
)

# 测试数据
SAMPLE_CAMPAIGN_DATA = {
    "data": [
        {
            "day": "2026-02-01",
            "campaign": "Test_Campaign",
            "impressions": 1000,
            "clicks": 50,
            "conversions": 10,
            "cost": 100.0,
            "roas_7d": 1.5,
            "iap_roas_7d": 2.0,
            "iap_rev_7d": 200.0
        },
        {
            "day": "2026-02-02",
            "campaign": "Test_Campaign",
            "impressions": 1200,
            "clicks": 60,
            "conversions": 12,
            "cost": 120.0,
            "roas_7d": 1.6,
            "iap_roas_7d": 2.1,
            "iap_rev_7d": 250.0
        }
    ]
}

class TestCampaignInfo:
    """测试CampaignInfo类"""
    
    def test_from_name_valid(self):
        """测试有效的Campaign名称解析"""
        campaign_name = "InHisGrip_AL_IOS_D28IAP_ROAS_CPP_20260203"
        info = CampaignInfo.from_name(campaign_name)
        
        assert info.name == campaign_name
        assert info.app == "InHisGrip"
        assert info.platform == "AL"
        assert info.network == "IOS"
        assert info.target == "D28IAP"
        assert info.optimization == "ROAS"
        assert info.date == "CPP_20260203"
        assert info.full_name == campaign_name
    
    def test_from_name_invalid(self):
        """测试无效的Campaign名称解析"""
        campaign_name = "Invalid_Campaign"
        info = CampaignInfo.from_name(campaign_name)
        
        assert info.name == campaign_name
        assert info.app == "unknown"
        assert info.platform == "unknown"
        assert info.network == "unknown"
        assert info.target == "unknown"
        assert info.optimization == "unknown"
        assert info.date == "unknown"

class TestAxonReportingClient:
    """测试AxonReportingClient类"""
    
    @pytest.fixture
    def client(self):
        """创建测试客户端"""
        return AxonReportingClient(api_key="test_api_key")
    
    @pytest.fixture
    def mock_response(self):
        """创建模拟响应"""
        mock_resp = Mock()
        mock_resp.status_code = 200
        mock_resp.json.return_value = SAMPLE_CAMPAIGN_DATA
        mock_resp.text = json.dumps(SAMPLE_CAMPAIGN_DATA)
        return mock_resp
    
    def test_init_without_api_key(self):
        """测试无API密钥初始化"""
        client = AxonReportingClient()
        assert client.api_key == ""
    
    def test_init_with_api_key(self):
        """测试带API密钥初始化"""
        client = AxonReportingClient(api_key="test_key")
        assert client.api_key == "test_key"
    
    @patch('axon_reporting.requests.Session')
    def test_make_request_success(self, mock_session, client, mock_response):
        """测试成功的API请求"""
        mock_session_instance = Mock()
        mock_session_instance.get.return_value = mock_response
        mock_session.return_value = mock_session_instance
        
        client.session = mock_session_instance
        
        params = {"api_key": "test_key", "format": "json"}
        result = client._make_request(params)
        
        assert result == SAMPLE_CAMPAIGN_DATA
        mock_session_instance.get.assert_called_once()
    
    @patch('axon_reporting.requests.Session')
    def test_make_request_network_error(self, mock_session, client):
        """测试网络错误"""
        mock_session_instance = Mock()
        mock_session_instance.get.side_effect = Exception("Network error")
        mock_session.return_value = mock_session_instance
        
        client.session = mock_session_instance
        
        params = {"api_key": "test_key"}
        
        with pytest.raises(AxonAPIError, match="API请求失败"):
            client._make_request(params)
    
    def test_query_campaign_no_api_key(self):
        """测试无API密钥查询"""
        client = AxonReportingClient(api_key="")
        
        with pytest.raises(AxonAPIError, match="API密钥未设置"):
            client.query_campaign("test_campaign", "2026-02-01")
    
    @patch.object(AxonReportingClient, '_make_request')
    def test_query_campaign_success(self, mock_make_request, client):
        """测试成功的Campaign查询"""
        mock_make_request.return_value = SAMPLE_CAMPAIGN_DATA
        
        result = client.query_campaign(
            campaign_name="Test_Campaign",
            start_date="2026-02-01",
            end_date="2026-02-28"
        )
        
        assert result == SAMPLE_CAMPAIGN_DATA
        mock_make_request.assert_called_once()
    
    @patch.object(AxonReportingClient, 'query_campaign')
    def test_batch_query_campaigns(self, mock_query_campaign, client):
        """测试批量查询"""
        mock_query_campaign.side_effect = [
            {"data": [{"day": "2026-02-01", "campaign": "Campaign1"}]},
            {"error": "API error"},
            {"data": [{"day": "2026-02-01", "campaign": "Campaign3"}]}
        ]
        
        campaigns = ["Campaign1", "Campaign2", "Campaign3"]
        results = client.batch_query_campaigns(
            campaigns=campaigns,
            start_date="2026-02-01",
            end_date="2026-02-28"
        )
        
        assert len(results) == 3
        assert "data" in results["Campaign1"]
        assert "error" in results["Campaign2"]
        assert "data" in results["Campaign3"]
    
    @patch.object(AxonReportingClient, 'query_campaign')
    def test_analyze_roas(self, mock_query_campaign, client):
        """测试ROAS分析"""
        mock_query_campaign.return_value = SAMPLE_CAMPAIGN_DATA
        
        analysis = client.analyze_roas(
            campaign_name="Test_Campaign",
            time_window="7d",
            start_date="2026-02-01",
            end_date="2026-02-02"
        )
        
        assert analysis["campaign"] == "Test_Campaign"
        assert analysis["time_window"] == "7d"
        assert analysis["average_roas"] == pytest.approx(1.55)
        assert analysis["average_iap_roas"] == pytest.approx(2.05)
        assert analysis["total_cost"] == pytest.approx(220.0)
        assert analysis["total_iap_revenue"] == pytest.approx(450.0)
    
    @patch.object(AxonReportingClient, 'batch_query_campaigns')
    def test_compare_campaigns(self, mock_batch_query, client):
        """测试Campaign比较"""
        mock_batch_query.return_value = {
            "Campaign1": {
                "data": [
                    {"day": "2026-02-01", "campaign": "Campaign1", 
                     "impressions": 1000, "clicks": 50, "cost": 100, "roas_7d": 1.5},
                    {"day": "2026-02-02", "campaign": "Campaign1",
                     "impressions": 1200, "clicks": 60, "cost": 120, "roas_7d": 1.6}
                ]
            },
            "Campaign2": {
                "data": [
                    {"day": "2026-02-01", "campaign": "Campaign2",
                     "impressions": 800, "clicks": 40, "cost": 80, "roas_7d": 2.0}
                ]
            }
        }
        
        comparison = client.compare_campaigns(
            campaigns=["Campaign1", "Campaign2"],
            start_date="2026-02-01",
            end_date="2026-02-02",
            primary_metric="roas_7d"
        )
        
        assert comparison["date_range"] == "2026-02-01 到 2026-02-02"
        assert comparison["primary_metric"] == "roas_7d"
        assert len(comparison["ranking"]) == 2
        assert comparison["ranking"][0]["campaign"] == "Campaign2"  # ROAS更高
    
    def test_export_data_json(self, client, tmp_path):
        """测试JSON数据导出"""
        test_data = {"test": "data", "values": [1, 2, 3]}
        
        filename = tmp_path / "test_export.json"
        result = client.export_data(test_data, format="json", filename=str(filename))
        
        assert result == str(filename)
        assert os.path.exists(result)
        
        with open(result, 'r') as f:
            loaded_data = json.load(f)
        
        assert loaded_data == test_data
    
    def test_export_data_csv(self, client, tmp_path):
        """测试CSV数据导出"""
        test_data = {
            "data": [
                {"day": "2026-02-01", "value": 100},
                {"day": "2026-02-02", "value": 200}
            ]
        }
        
        filename = tmp_path / "test_export.csv"
        result = client.export_data(test_data, format="csv", filename=str(filename))
        
        assert result == str(filename)
        assert os.path.exists(result)
    
    def test_validate_campaign_name(self, client):
        """测试Campaign名称验证"""
        # 有效名称
        valid_result = client.validate_campaign_name(
            "InHisGrip_AL_IOS_D28IAP_ROAS_CPP_20260203"
        )
        assert valid_result["is_valid_format"] is True
        assert valid_result["parsed_info"]["app"] == "InHisGrip"
        
        # 无效名称
        invalid_result = client.validate_campaign_name("Invalid_Name")
        assert invalid_result["is_valid_format"] is False
        assert len(invalid_result["suggestions"]) > 0
    
    def test_get_campaign_suggestions(self, client):
        """测试Campaign建议"""
        # 所有建议
        all_suggestions = client.get_campaign_suggestions()
        assert len(all_suggestions) > 0
        
        # 按应用筛选
        app_suggestions = client.get_campaign_suggestions(app="HeyBeauty")
        for campaign in app_suggestions:
            assert "HeyBeauty" in campaign
        
        # 按平台筛选
        platform_suggestions = client.get_campaign_suggestions(platform="AND")
        for campaign in platform_suggestions:
            assert "_AND_" in campaign
    
    def test_generate_roas_summary(self, client):
        """测试ROAS总结生成"""
        # 优秀ROAS
        summary = client._generate_roas_summary(2.5, 3.0)
        assert "优秀" in summary
        
        # 良好ROAS
        summary = client._generate_roas_summary(1.5, 1.8)
        assert "良好" in summary
        
        # 需优化ROAS
        summary = client._generate_roas_summary(0.8, 0.9)
        assert "需优化" in summary
        
        # 无数据
        summary = client._generate_roas_summary(None, None)
        assert summary == "无ROAS数据"

def test_get_campaign_roas_data():
    """测试便捷函数get_campaign_roas_data"""
    with patch('axon_reporting.AxonReportingClient') as MockClient:
        mock_client = Mock()
        mock_client.analyze_roas.return_value = {"test": "data"}
        MockClient.return_value = mock_client
        
        from axon_reporting import get_campaign_roas_data
        
        result = get_campaign_roas_data(
            campaign_name="Test_Campaign",
            start_date="2026-02-01",
            end_date="now"
        )
        
        assert result == {"test": "data"}
        mock_client.analyze_roas.assert_called_once()

def test_batch_query_campaigns_func():
    """测试便捷函数batch_query_campaigns"""
    with patch('axon_reporting.AxonReportingClient') as MockClient:
        mock_client = Mock()
        mock_client.batch_query_campaigns.return_value = {"test": "data"}
        MockClient.return_value = mock_client
        
        from axon_reporting import batch_query_campaigns
        
        result = batch_query_campaigns(
            campaigns=["Campaign1", "Campaign2"],
            start_date="2026-02-01",
            end_date="now"
        )
        
        assert result == {"test": "data"}
        mock_client.batch_query_campaigns.assert_called_once()

if __name__ == "__main__":
    pytest.main([__file__, "-v"])