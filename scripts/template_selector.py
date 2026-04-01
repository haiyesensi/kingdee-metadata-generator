#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
金蝶云苍穹智能模板选择工具
根据业务需求自动选择最佳标品模板
"""

from typing import Dict, Optional


class TemplateSelector:
    """智能模板选择器"""
    
    # 模板库定义
    TEMPLATE_LIBRARY = {
        # 基础资料类
        'bos_basetpl': {
            'category': 'BaseData',
            'features': [],
            'description': '基础资料模板（最基础，无组织隔离，无分组）'
        },
        'bos_baseorgtpl': {
            'category': 'BaseData',
            'features': ['OrgControl'],
            'description': '基础资料带组织模板（预置组织字段，支持组织管控）'
        },
        'bos_basegrouptpl': {
            'category': 'BaseData',
            'features': ['Grouping', 'TreeList'],
            'description': '分组基础资料模板（增加分组字段，左树右表）'
        },
        'bos_basegrouporgtpl': {
            'category': 'BaseData',
            'features': ['Grouping', 'OrgControl', 'TreeList'],
            'description': '分组基础资料带组织模板（分组 + 组织双管控，左树右表）⭐'
        },
        'bos_basetreetpl': {
            'category': 'BaseData',
            'features': ['Hierarchy', 'TreeList'],
            'description': '树形基础资料模板（数据有上下级关系，左树右表）'
        },
        'bos_basetreeorgtpl': {
            'category': 'BaseData',
            'features': ['Hierarchy', 'OrgControl', 'TreeList'],
            'description': '树形基础资料带组织模板（树形结构 + 组织管控）'
        },
        
        # 单据类
        'bos_billtpl': {
            'category': 'Bill',
            'features': ['StandardLayout'],
            'description': '单据模板（预置标准布局）'
        },
        'bos_billorgtpl': {
            'category': 'Bill',
            'features': ['StandardLayout', 'OrgControl'],
            'description': '单据带组织模板（预置组织字段，支持组织隔离）⭐'
        },
        
        # 动态表单类
        'bos_dialogtpl': {
            'category': 'DynamicForm',
            'features': ['Dialog'],
            'size': '780x430',
            'description': '内容弹窗（宽 780×高 430，带确定/取消按钮）'
        },
        'bos_dialogtpl_middle': {
            'category': 'DynamicForm',
            'features': ['Dialog'],
            'size': '460x430',
            'description': '内容弹窗 (中)（宽 460×高 430）'
        },
        'bos_wizardtpl': {
            'category': 'Wizard',
            'features': ['StepByStep'],
            'description': '向导模板（预置步骤条，分步录入）'
        },
        
        # 报表类
        'bos_rpttpl': {
            'category': 'Report',
            'features': ['FlatFilter'],
            'description': '报表模板（预置平铺型过滤控件）'
        }
    }
    
    def select_template(self, requirements: Dict) -> Optional[str]:
        """
        根据需求自动选择标品模板
        
        Args:
            requirements: 需求字典，包含：
                - type: 类型（'基础资料'/'单据'/'报表'/'弹窗'等）
                - needs_org: 是否需要组织隔离
                - needs_group: 是否需要分组管理
                - needs_hierarchy: 是否需要树形层级
                - needs_tree_list: 是否需要左树右表
                - dialog_size: 弹窗大小（'large'/'middle'）
        
        Returns:
            str: 推荐的模板编码，如果未找到则返回 None
        
        Examples:
            >>> selector = TemplateSelector()
            >>> selector.select_template({'type': '基础资料'})
            'bos_basetpl'
            
            >>> selector.select_template({'type': '基础资料', 'needs_org': True})
            'bos_baseorgtpl'
            
            >>> selector.select_template({'type': '基础资料', 'needs_org': True, 'needs_group': True})
            'bos_basegrouporgtpl'
        """
        req_type = requirements.get('type', '')
        
        # 基础资料类
        if req_type in ['基础资料', 'BaseData']:
            return self._select_base_data_template(requirements)
        
        # 单据类
        elif req_type in ['单据', 'Bill']:
            return self._select_bill_template(requirements)
        
        # 动态表单类
        elif req_type in ['弹窗', '对话框', 'DynamicForm']:
            return self._select_dialog_template(requirements)
        
        # 报表类
        elif req_type in ['报表', 'Report']:
            return self._select_report_template(requirements)
        
        # 向导类
        elif req_type in ['向导', 'Wizard']:
            return 'bos_wizardtpl'
        
        return None
    
    def _select_base_data_template(self, req: Dict) -> str:
        """选择基础资料类模板"""
        needs_org = req.get('needs_org', False)
        needs_group = req.get('needs_group', False)
        needs_hierarchy = req.get('needs_hierarchy', False)
        
        # 树形结构优先
        if needs_hierarchy and needs_org:
            return 'bos_basetreeorgtpl'
        elif needs_hierarchy:
            return 'bos_basetreetpl'
        
        # 分组结构
        if needs_group and needs_org:
            return 'bos_basegrouporgtpl'
        elif needs_group:
            return 'bos_basegrouptpl'
        
        # 普通结构
        if needs_org:
            return 'bos_baseorgtpl'
        else:
            return 'bos_basetpl'
    
    def _select_bill_template(self, req: Dict) -> str:
        """选择单据类模板"""
        needs_org = req.get('needs_org', False)
        
        if needs_org:
            return 'bos_billorgtpl'
        else:
            return 'bos_billtpl'
    
    def _select_dialog_template(self, req: Dict) -> str:
        """选择弹窗类模板"""
        dialog_size = req.get('dialog_size', 'large')
        
        if dialog_size == 'middle':
            return 'bos_dialogtpl_middle'
        else:
            return 'bos_dialogtpl'
    
    def _select_report_template(self, req: Dict) -> str:
        """选择报表类模板"""
        return 'bos_rpttpl'
    
    def get_template_info(self, template_code: str) -> Optional[Dict]:
        """
        获取模板详细信息
        
        Args:
            template_code: 模板编码
        
        Returns:
            dict: 模板信息，包含 category, features, description
        """
        return self.TEMPLATE_LIBRARY.get(template_code)
    
    def list_templates_by_category(self, category: str) -> list:
        """
        按类别列出模板
        
        Args:
            category: 类别（'BaseData', 'Bill', 'DynamicForm', 'Report'）
        
        Returns:
            list: 该类别下的所有模板编码
        """
        return [
            code for code, info in self.TEMPLATE_LIBRARY.items()
            if info['category'] == category
        ]
    
    def explain_selection(self, template_code: str) -> str:
        """
        解释模板选择理由
        
        Args:
            template_code: 模板编码
        
        Returns:
            str: 选择理由
        """
        info = self.get_template_info(template_code)
        if not info:
            return f"未知的模板编码：{template_code}"
        
        features = ', '.join(info['features']) if info['features'] else '无特殊功能'
        return (
            f"推荐模板：{template_code}\n"
            f"类别：{info['category']}\n"
            f"特性：{features}\n"
            f"说明：{info['description']}"
        )


def main():
    """测试示例"""
    selector = TemplateSelector()
    
    print("=" * 70)
    print("金蝶云苍穹智能模板选择工具")
    print("=" * 70)
    
    # 测试场景 1：简单基础资料
    print("\n【场景 1】员工档案管理（简单基础资料）")
    req1 = {'type': '基础资料'}
    template1 = selector.select_template(req1)
    print(f"需求：{req1}")
    print(f"推荐模板：{template1}")
    print(selector.explain_selection(template1))
    
    # 测试场景 2：带组织的基础资料
    print("\n【场景 2】客户档案（需要组织隔离）")
    req2 = {'type': '基础资料', 'needs_org': True}
    template2 = selector.select_template(req2)
    print(f"需求：{req2}")
    print(f"推荐模板：{template2}")
    print(selector.explain_selection(template2))
    
    # 测试场景 3：分组 + 组织
    print("\n【场景 3】物料管理（分组 + 组织）")
    req3 = {'type': '基础资料', 'needs_org': True, 'needs_group': True}
    template3 = selector.select_template(req3)
    print(f"需求：{req3}")
    print(f"推荐模板：{template3}")
    print(selector.explain_selection(template3))
    
    # 测试场景 4：采购订单
    print("\n【场景 4】采购订单（业务单据）")
    req4 = {'type': '单据', 'needs_org': True}
    template4 = selector.select_template(req4)
    print(f"需求：{req4}")
    print(f"推荐模板：{template4}")
    print(selector.explain_selection(template4))
    
    # 测试场景 5：报表
    print("\n【场景 5】统计报表")
    req5 = {'type': '报表'}
    template5 = selector.select_template(req5)
    print(f"需求：{req5}")
    print(f"推荐模板：{template5}")
    print(selector.explain_selection(template5))
    
    print("\n" + "=" * 70)


if __name__ == '__main__':
    main()
