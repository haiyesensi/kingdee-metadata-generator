#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
金蝶云苍穹命名规范工具
根据平台规范自动生成符合标准的命名
"""

from typing import Optional


class NamingUtils:
    """命名规范工具类"""
    
    def __init__(self, isv_prefix: str = 'kdcd'):
        """
        初始化工具
        
        Args:
            isv_prefix: ISV 开发商标识
        """
        self.isv_prefix = isv_prefix
    
    def create_business_object_key(self, module: str, name: str, suffix: Optional[str] = None) -> str:
        """
        生成业务对象编码（Key）
        格式：{开发商标识}_{模块}_{业务对象名}[_后缀]
        
        Args:
            module: 模块名（如 hr, finance, sc）
            name: 业务对象名（如 bonus, staff, order）
            suffix: 可选后缀（如 change, summary）
        
        Returns:
            str: 业务对象编码
        
        Examples:
            >>> utils.create_business_object_key('hr', 'bonus')
            'kdcd_hr_bonus'
            
            >>> utils.create_business_object_key('sc', 'order', 'change')
            'kdcd_sc_order_change'
        """
        key = f"{self.isv_prefix}_{module}_{name}"
        if suffix:
            key += f"_{suffix}"
        
        # 检查长度
        if len(key) > 36:
            raise ValueError(f"业务对象编码长度为{len(key)}，超过 36 位限制")
        
        return key
    
    def create_table_name(self, business_name: str) -> str:
        """
        生成表名
        格式：tk_{开发商标识}_{业务名称}
        
        Args:
            business_name: 业务名称（如 bonus, staff）
        
        Returns:
            str: 表名
        
        Examples:
            >>> utils.create_table_name('bonus')
            'tk_kdcd_bonus'
            
            >>> utils.create_table_name('staff_summary')
            'tk_kdcd_staff_summary'
        """
        table_name = f"tk_{self.isv_prefix}_{business_name}"
        
        # 检查长度
        if len(table_name) > 24:
            raise ValueError(f"表名长度为{len(table_name)}，超过 24 位限制")
        
        return table_name
    
    def create_field_name(self, field_name: str) -> str:
        """
        生成数据库字段名
        格式：fk_{开发商标识}_{字段名}
        
        Args:
            field_name: 字段名（如 staff_name, amount）
        
        Returns:
            str: 数据库字段名
        
        Examples:
            >>> utils.create_field_name('staff_name')
            'fk_kdcd_staff_name'
            
            >>> utils.create_field_name('amount')
            'fk_kdcd_amount'
        """
        field_name_lower = field_name.lower()
        result = f"fk_{self.isv_prefix}_{field_name_lower}"
        
        # 检查长度
        if len(result) > 24:
            raise ValueError(f"字段名长度为{len(result)}，超过 24 位限制")
        
        return result
    
    def create_field_key(self, field_name: str) -> str:
        """
        生成字段标识（Key）
        格式：全小写字母、数字、下划线，不需要 F_或 fk_前缀
        
        Args:
            field_name: 字段名（如 StaffName, CreateTime）
        
        Returns:
            str: 字段标识（全小写）
        
        Examples:
            >>> utils.create_field_key('StaffName')
            'staffname'
            
            >>> utils.create_field_key('CreateTime')
            'createtime'
            
            >>> utils.create_field_key('Department_ID')
            'department_id'
        """
        # 转换为全小写
        return field_name.lower()
    
    def parse_business_object_key(self, key: str) -> dict:
        """
        解析业务对象编码
        
        Args:
            key: 业务对象编码（如 kdcd_hr_bonus_change）
        
        Returns:
            dict: 包含各部分的字典
                - isv: 开发商标识
                - module: 模块名
                - name: 业务对象名
                - suffix: 后缀（如果有）
        
        Examples:
            >>> utils.parse_business_object_key('kdcd_hr_bonus')
            {'isv': 'kdcd', 'module': 'hr', 'name': 'bonus', 'suffix': None}
            
            >>> utils.parse_business_object_key('kdcd_sc_order_change')
            {'isv': 'kdcd', 'module': 'sc', 'name': 'order', 'suffix': 'change'}
        """
        parts = key.split('_')
        
        if len(parts) < 3:
            raise ValueError(f"无效的业务对象编码：{key}")
        
        result = {
            'isv': parts[0],
            'module': parts[1],
            'name': parts[2],
            'suffix': '_'.join(parts[3:]) if len(parts) > 3 else None
        }
        
        return result
    
    def validate_naming_consistency(self, 
                                    business_key: str, 
                                    table_name: str, 
                                    field_keys: list,
                                    field_names: list) -> dict:
        """
        验证命名一致性
        
        Args:
            business_key: 业务对象编码
            table_name: 表名
            field_keys: 字段标识列表
            field_names: 字段名列表
        
        Returns:
            dict: 验证结果
        """
        results = {
            'valid': True,
            'errors': [],
            'warnings': []
        }
        
        # 1. 验证业务对象编码
        try:
            parsed = self.parse_business_object_key(business_key)
            if parsed['isv'] != self.isv_prefix:
                results['errors'].append(
                    f"业务对象编码的 ISV 标识'{parsed['isv']}'与配置'{self.isv_prefix}'不一致"
                )
                results['valid'] = False
        except Exception as e:
            results['errors'].append(str(e))
            results['valid'] = False
        
        # 2. 验证表名
        expected_table_prefix = f"tk_{self.isv_prefix}_"
        if not table_name.startswith(expected_table_prefix):
            results['errors'].append(
                f"表名 '{table_name}' 应以 '{expected_table_prefix}' 开头"
            )
            results['valid'] = False
        
        # 3. 验证字段名
        for name in field_names:
            expected_prefix = f"fk_{self.isv_prefix}_"
            if not name.startswith(expected_prefix):
                results['errors'].append(
                    f"字段名 '{name}' 应以 '{expected_prefix}' 开头"
                )
                results['valid'] = False
        
        # 4. 验证字段标识（推荐规范）
        for key in field_keys:
            if any(c.isupper() for c in key):
                results['warnings'].append(
                    f"字段标识 '{key}' 包含大写字母，建议全小写"
                )
            if key.upper().startswith('F_'):
                results['warnings'].append(
                    f"字段标识 '{key}' 不应使用 F_前缀"
                )
            if key.lower().startswith('fk_'):
                results['warnings'].append(
                    f"字段标识 '{key}' 不应使用 fk_前缀"
                )
        
        return results


def main():
    """测试示例"""
    utils = NamingUtils(isv_prefix='kdcd')
    
    print("=" * 70)
    print("金蝶云苍穹命名规范工具")
    print("=" * 70)
    
    # 示例 1：生成命名
    print("\n【示例 1】生成标准命名")
    print("-" * 70)
    
    business_key = utils.create_business_object_key('hr', 'bonus')
    table_name = utils.create_table_name('bonus')
    field_name = utils.create_field_name('staff_name')
    field_key = utils.create_field_key('StaffName')
    
    print(f"业务对象编码：{business_key}")
    print(f"表名：{table_name}")
    print(f"数据库字段名：{field_name}")
    print(f"字段标识：{field_key}")
    
    # 示例 2：解析编码
    print("\n【示例 2】解析业务对象编码")
    print("-" * 70)
    
    parsed = utils.parse_business_object_key('kdcd_hr_bonus_change')
    print(f"编码：kdcd_hr_bonus_change")
    print(f"  ISV: {parsed['isv']}")
    print(f"  模块：{parsed['module']}")
    print(f"  名称：{parsed['name']}")
    print(f"  后缀：{parsed['suffix']}")
    
    # 示例 3：验证一致性
    print("\n【示例 3】验证命名一致性")
    print("-" * 70)
    
    test_data = {
        'business_key': 'kdcd_hr_bonus',
        'table_name': 'tk_kdcd_bonus',
        'field_keys': ['staffname', 'amount', 'createtime'],
        'field_names': ['fk_kdcd_staff_name', 'fk_kdcd_amount', 'fk_kdcd_create_time']
    }
    
    result = utils.validate_naming_consistency(
        test_data['business_key'],
        test_data['table_name'],
        test_data['field_keys'],
        test_data['field_names']
    )
    
    if result['valid']:
        print("✅ 验证通过 - 命名一致")
    else:
        print("❌ 验证失败 - 发现以下问题:")
        for error in result['errors']:
            print(f"  {error}")
    
    if result['warnings']:
        print("\n⚠️  建议:")
        for warning in result['warnings']:
            print(f"  {warning}")
    
    print("=" * 70)


if __name__ == '__main__':
    main()
