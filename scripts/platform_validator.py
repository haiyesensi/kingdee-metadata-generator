#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
金蝶云苍穹平台设计器规范验证工具
验证元数据是否符合平台规范（M1-M6 强制规范和 R1 推荐规范）
"""

import re
from typing import List, Tuple


class PlatformValidator:
    """平台设计器规范验证器"""
    
    def __init__(self, isv_prefix: str = 'kdcd'):
        """
        初始化验证器
        
        Args:
            isv_prefix: ISV 开发商标识，如 kdcd, kingdee, isv 等
        """
        self.isv_prefix = isv_prefix
        self.allowed_isv_prefixes = ['kingdee', 'kdcd', 'isv', 'hd']
    
    def validate_business_object_key(self, key: str) -> Tuple[bool, str]:
        """
        【强制 M1】验证业务对象编码格式
        格式：{开发商标识}_{模块}_{业务对象名}[_后缀]
        
        Returns:
            (bool, str): 是否通过验证，消息
        """
        # 检查是否以 ISV 前缀开头
        if not key.startswith(f"{self.isv_prefix}_"):
            return False, f"业务对象编码必须以'{self.isv_prefix}_'开头"
        
        # 检查长度（不超过 36 位）
        if len(key) > 36:
            return False, f"业务对象编码长度为{len(key)}，超过 36 位限制"
        
        # 检查字符合法性（只允许字符、数字、下划线，且以字母开头）
        if not re.match(r'^[a-zA-Z][a-zA-Z0-9_]*$', key):
            return False, "业务对象编码只能包含字母、数字和下划线，且必须以字母开头"
        
        # 检查结构（至少 3 部分：ISV_模块_对象名）
        parts = key.split('_')
        if len(parts) < 3:
            return False, "业务对象编码格式应为：{开发商标识}_{模块}_{业务对象名}"
        
        # 检查每部分非空
        for i, part in enumerate(parts):
            if not part:
                return False, f"编码第{i+1}部分为空"
        
        return True, f"✓ 业务对象编码 '{key}' 符合规范"
    
    def validate_field_keys(self, field_keys: List[str]) -> Tuple[bool, List[str]]:
        """
        【强制 M2】验证字段标识唯一性
        
        Returns:
            (bool, List[str]): 是否通过验证，错误消息列表
        """
        errors = []
        seen_keys = {}
        
        for key in field_keys:
            if key in seen_keys:
                errors.append(f"✗ [M2] 字段标识 '{key}' 在当前对象中重复")
            else:
                seen_keys[key] = True
        
        if errors:
            return False, errors
        return True, ["✓ 通过验证（所有字段标识唯一）"]
    
    def validate_table_name(self, table_name: str) -> Tuple[bool, str]:
        """
        【强制 M3】验证表名格式
        格式：tk_{开发商标识}_{业务名称}
        
        Returns:
            (bool, str): 是否通过验证，消息
        """
        # 检查前缀
        if not table_name.startswith(f"tk_{self.isv_prefix}_"):
            return False, f"表名应以 'tk_{self.isv_prefix}_' 开头"
        
        # 检查长度
        if len(table_name) > 24:
            return False, f"✗ [M6] 表名长度为{len(table_name)}，超过 24 位限制"
        
        return True, f"✓ 表名 '{table_name}' 符合规范"
    
    def validate_field_names(self, field_names: List[str]) -> Tuple[bool, List[str]]:
        """
        【强制 M3】验证数据库字段名格式
        格式：fk_{开发商标识}_{字段名}
        
        Returns:
            (bool, List[str]): 是否通过验证，错误消息列表
        """
        errors = []
        
        for name in field_names:
            # 检查前缀
            if not name.startswith(f"fk_{self.isv_prefix}_"):
                errors.append(f"✗ [M3] 字段名 '{name}' 应以 'fk_{self.isv_prefix}_' 开头")
            
            # 检查长度
            if len(name) > 24:
                errors.append(f"✗ [M6] 字段名 '{name}' 长度为{len(name)}，超过 24 位限制")
        
        if errors:
            return False, errors
        return True, ["✓ 通过验证（所有字段名符合规范）"]
    
    def check_view_definition(self, xml_content: str) -> Tuple[bool, str]:
        """
        【强制 M4】检查是否使用视图
        业务对象不允许使用视图，必须使用物理表
        
        Returns:
            (bool, str): 是否通过验证，消息
        """
        if '<ViewDefinition>' in xml_content:
            return False, "✗ [M4] 检测到视图定义，业务对象必须使用物理表"
        return True, "✓ 未检测到视图定义，符合规范"
    
    def validate_primary_key_consistency(self, entity_pk: str, table_pk: str) -> Tuple[bool, str]:
        """
        【强制 M5】验证主键一致性
        设计器业务对象主键属性必须和表定义主键一致
        
        Returns:
            (bool, str): 是否通过验证，消息
        """
        if entity_pk == table_pk:
            return True, f"✓ 主键一致 ('{entity_pk}')"
        return False, f"✗ [M5] 主键不一致：设计器主键为'{entity_pk}'，数据库主键为'{table_pk}'"
    
    def validate_name_length(self, name: str, name_type: str = "名称") -> Tuple[bool, str]:
        """
        【强制 M6】验证名称长度
        表名、字段名、键名、约束名、缺省值名均不超过 24 位
        
        Returns:
            (bool, str): 是否通过验证，消息
        """
        if len(name) > 24:
            return False, f"✗ [M6] {name_type}长度为{len(name)}，超过 24 位限制"
        return True, f"✓ {name_type} '{name}' 长度符合要求"
    
    def validate_field_key_format(self, key: str) -> Tuple[bool, str]:
        """
        【推荐 R1】验证字段标识格式
        字段标识（Key）应全小写，不需要 F_或 fk_前缀
        
        Returns:
            (bool, str): 是否通过验证，消息
        """
        # 检查是否包含大写字母
        if any(c.isupper() for c in key):
            return False, f"✗ [R1] 字段标识 '{key}' 包含大写字母，应全小写"
        
        # 检查是否使用了 F_前缀
        if key.upper().startswith('F_'):
            return False, f"✗ [R1] 字段标识 '{key}' 不应使用 F_前缀"
        
        # 检查是否使用了 fk_前缀
        if key.lower().startswith('fk_'):
            return False, f"✗ [R1] 字段标识 '{key}' 不应使用 fk_前缀（这是字段名的格式）"
        
        # 检查长度
        if len(key) < 4 or len(key) > 24:
            return False, f"✗ [R1] 字段标识 '{key}' 长度应在 4-24 位之间"
        
        return True, f"✓ 字段标识 '{key}' 符合推荐规范"
    
    def full_validation(self, metadata: dict) -> dict:
        """
        执行完整验证流程
        
        Args:
            metadata: 元数据字典，包含：
                - key: 业务对象编码
                - table_name: 表名
                - fields: 字段列表，每个字段包含 key 和 name
                - entity_pk: 实体主键
                - table_pk: 数据库主键
                - xml_content: XML 内容（可选）
        
        Returns:
            dict: 验证结果，包含 valid, errors, warnings
        """
        errors = []
        warnings = []
        
        # M1: 业务对象编码
        valid, msg = self.validate_business_object_key(metadata.get('key', ''))
        if not valid:
            errors.append(msg)
        
        # M3/M6: 表名
        valid, msg = self.validate_table_name(metadata.get('table_name', ''))
        if not valid:
            errors.append(msg)
        
        # M3/M6: 字段名
        field_names = [f.get('name') for f in metadata.get('fields', [])]
        valid, msgs = self.validate_field_names(field_names)
        if not valid:
            errors.extend(msgs)
        
        # M2: 字段标识唯一性
        field_keys = [f.get('key') for f in metadata.get('fields', [])]
        valid, msgs = self.validate_field_keys(field_keys)
        if not valid:
            errors.extend(msgs)
        
        # R1: 字段标识格式（推荐规范，只警告不报错）
        for key in field_keys:
            valid, msg = self.validate_field_key_format(key)
            if not valid:
                warnings.append(msg.replace('✗ [R1]', '⚠ [R1]'))
        
        # M5: 主键一致性
        if 'entity_pk' in metadata and 'table_pk' in metadata:
            valid, msg = self.validate_primary_key_consistency(
                metadata['entity_pk'], 
                metadata['table_pk']
            )
            if not valid:
                errors.append(msg)
        
        # M4: 检查视图（如果有 XML 内容）
        if 'xml_content' in metadata:
            valid, msg = self.check_view_definition(metadata['xml_content'])
            if not valid:
                errors.append(msg)
        
        return {
            'valid': len(errors) == 0,
            'errors': errors,
            'warnings': warnings
        }


def main():
    """测试示例"""
    validator = PlatformValidator(isv_prefix='kdcd')
    
    # 测试元数据
    metadata = {
        'key': 'kdcd_hr_bonus',
        'table_name': 'tk_kdcd_bonus',
        'fields': [
            {'key': 'staffname', 'name': 'fk_kdcd_staff_name'},
            {'key': 'amount', 'name': 'fk_kdcd_amount'},
            {'key': 'createtime', 'name': 'fk_kdcd_create_time'}
        ],
        'entity_pk': 'fk_kdcd_id',
        'table_pk': 'fk_kdcd_id'
    }
    
    print("=" * 70)
    print("金蝶云苍穹平台设计器规范验证")
    print("=" * 70)
    
    result = validator.full_validation(metadata)
    
    print(f"\n业务对象：{metadata['key']}")
    print(f"表名：{metadata['table_name']}")
    print(f"字段数：{len(metadata['fields'])}")
    
    if result['valid']:
        print("\n✅ 验证通过 - 符合所有强制规范")
    else:
        print("\n❌ 验证失败 - 发现以下问题:")
        for error in result['errors']:
            print(f"  {error}")
    
    if result['warnings']:
        print("\n⚠️  推荐规范建议:")
        for warning in result['warnings']:
            print(f"  {warning}")
    
    print("=" * 70)


if __name__ == '__main__':
    main()
