# 金蝶云苍穹标品模板选择指南

本文档详细说明如何根据业务需求选择合适的金蝶云苍穹标准模板。

---

## 📋 模板分类总览

金蝶云苍穹提供四大类标准模板：

1. **基础资料类** - 企业管理的基础数据
2. **单据类** - 业务交易单据
3. **动态表单类** - 灵活的交互式页面
4. **报表类** - 数据统计和分析

---

## 一、基础资料类模板

### 选择决策树

```
是否需要按组织隔离数据？
├─ 是 → 是否需要分组管理（左树右表）？
│      ├─ 是 → bos_basegrouporgtpl（分组基础资料带组织模板）
│      │        典型：物料、客户、供应商
│      └─ 否 → 是否是树形层级结构？
│               ├─ 是 → bos_basetreeorgtpl（树形基础资料带组织模板）
│               │        典型：费用项目、资金用途
│               └─ 否 → bos_baseorgtpl（基础资料带组织模板）
│                        典型：凭证类型、业务组
│
└─ 否 → 是否需要分组管理（左树右表）？
         ├─ 是 → bos_basegrouptpl（分组基础资料模板）
         │        典型：汇率、计量单位
         └─ 否 → 是否是树形层级结构？
                  ├─ 是 → bos_basetreetpl（树形基础资料模板）
                  │        典型：行政组织、业务单元
                  └─ 否 → bos_basetpl（基础资料模板）
                           典型：币种、国家地区、税率、结算方式
```

### 模板详解

#### 1. bos_basetpl - 基础资料模板
**特点**:
- 最基础的基础资料模板
- 无需按组织隔离
- 不需要分组管理
- 数据间无任何关系

**适用场景**:
- ✅ 币种
- ✅ 国家地区
- ✅ 税率
- ✅ 结算方式

**关键字段**:
```xml
<Fields>
  <Field name="FNumber" type="String">编码</Field>
  <Field name="FName" type="String">名称</Field>
  <Field name="FDescription" type="String">描述</Field>
</Fields>
```

---

#### 2. bos_baseorgtpl - 基础资料带组织模板
**特点**:
- 继承自基础资料模板
- 预置多个组织字段
- 支持按组织进行基础资料管控

**适用场景**:
- ✅ 凭证类型
- ✅ 业务组

**新增字段**:
```xml
<Fields>
  <!-- 继承自 bos_basetpl -->
  <Field name="FOrgId" type="String">组织 ID</Field>
  <Field name="FOrgCode" type="String">组织编码</Field>
  <Field name="FOrgName" type="String">组织名称</Field>
</Fields>
```

---

#### 3. bos_basegrouptpl - 分组基础资料模板
**特点**:
- 继承自基础资料模板
- 增加分组字段
- 组别之间存在上下级关系
- 预置左树右表型列表
- 无需按组织隔离
- 分组需要绑定关联的基础资料

**适用场景**:
- ✅ 汇率
- ✅ 计量单位

**新增字段**:
```xml
<Fields>
  <!-- 继承自 bos_basetpl -->
  <Field name="FGroupId" type="String">分组 ID</Field>
  <Field name="FGroupName" type="String">分组名称</Field>
  <Field name="FParentGroupId" type="String">上级分组 ID</Field>
  <Field name="FLevel" type="Integer">层级</Field>
</Fields>
```

---

#### 4. bos_basegrouporgtpl - 分组基础资料带组织模板 ⭐
**特点**:
- 继承自基础资料模板
- 增加分组字段
- 组别之间存在上下级关系
- 预置左树右表型列表
- **支持按组织进行基础资料管控**
- 分组需要绑定关联的基础资料

**适用场景**:
- ✅ **物料**
- ✅ **客户**
- ✅ **供应商**

**新增字段**:
```xml
<Fields>
  <!-- 继承自 bos_basetpl -->
  <Field name="FOrgId" type="String">组织 ID</Field>
  <Field name="FGroupId" type="String">分组 ID</Field>
  <Field name="FGroupName" type="String">分组名称</Field>
  <Field name="FParentGroupId" type="String">上级分组 ID</Field>
</Fields>
```

**典型页面布局**:
```
┌─────────────────────────────────────┐
│ 分组树 (左)    │  数据列表 (右)     │
│ ├─ 原材料组    │  编码  名称  规格  │
│ │  ├─ 钢材    │  001   A3   Φ10mm  │
│ │  └─ 塑料    │  002   ABS  颗粒   │
│ └─ 成品组     │                     │
└─────────────────────────────────────┘
```

---

#### 5. bos_basetreetpl - 树形基础资料模板
**特点**:
- 继承自基础资料模板
- 数据间存在上下级关系
- 预置左树右表型列表
- 无需按组织隔离

**适用场景**:
- ✅ 行政组织
- ✅ 业务单元

**关键字段**:
```xml
<Fields>
  <!-- 继承自 bos_basetpl -->
  <Field name="FParentId" type="String">父节点 ID</Field>
  <Field name="FLevel" type="Integer">层级</Field>
  <Field name="FPath" type="String">路径</Field>
</Fields>
```

---

#### 6. bos_basetreeorgtpl - 树形基础资料带组织模板
**特点**:
- 继承自基础资料模板
- 数据间存在上下级关系
- 预置左树右表型列表
- 支持按组织进行基础资料管控

**适用场景**:
- ✅ 费用项目
- ✅ 资金用途

---

#### 7. bos_baseorgreltpl - 基础资料组织数据关系模板
**特点**:
- 处理基础资料与组织之间的复杂关系
- 支持多组织关联

**适用场景**:
- 跨组织共享的基础资料
- 组织间分配关系

---

## 二、单据类模板

### 选择决策树

```
是否需要按组织隔离数据？
├─ 是 → bos_billorgtpl（单据带组织模板）
│        典型：采购订单、财务应收单
└─ 否 → bos_billtpl（单据模板）
         典型：通用单据
```

### 模板详解

#### 1. bos_billtpl - 单据模板
**特点**:
- 预置常用操作
- 预置常用字段
- 标准单据布局
- 标准列表

**预置操作**:
- 保存、提交、审核、反审核
- 作废、反作废
- 新增、修改、删除
- 打印、预览

**预置字段**:
```xml
<Fields>
  <Field name="FBillNo" type="String">单据编号</Field>
  <Field name="FDate" type="Date">业务日期</Field>
  <Field name="FBillType" type="String">单据类型</Field>
  <Field name="FCreatorId" type="String">创建人</Field>
  <Field name="FCreateTime" type="DateTime">创建时间</Field>
  <Field name="FModifierId" type="String">修改人</Field>
  <Field name="FModifyTime" type="DateTime">修改时间</Field>
  <Field name="FDocumentStatus" type="String">单据状态</Field>
</Fields>
```

**典型布局**:
```
┌─────────────────────────────────────┐
│ 单据头                              │
│ 编码：SO-2024-001    日期：2024-01-01│
│ 客户：XX 公司        部门：销售部    │
├─────────────────────────────────────┤
│ 单据体（明细表格）                   │
│ 行号 | 物料 | 数量 | 单价 | 金额    │
│  1   |  A   | 100  |  10  | 1000   │
│  2   |  B   |  50  |  20  | 1000   │
├─────────────────────────────────────┤
│ 单据尾                              │
│ 合计：2000 元                       │
└─────────────────────────────────────┘
```

---

#### 2. bos_billorgtpl - 单据带组织模板 ⭐
**特点**:
- 继承自单据模板
- 已预置组织字段
- 将组织设置为主业务组织
- 支持按组织隔离数据

**适用场景**:
- ✅ 采购订单
- ✅ 财务应收单
- ✅ 销售订单
- ✅ 入库单

**新增字段**:
```xml
<Fields>
  <!-- 继承自 bos_billtpl -->
  <Field name="FSaleOrgId" type="String">销售组织 ID</Field>
  <Field name="FPurchaseOrgId" type="String">采购组织 ID</Field>
  <Field name="FStockOrgId" type="String">库存组织 ID</Field>
</Fields>
```

---

## 三、动态表单类模板

### 选择决策树

```
页面使用场景是什么？
├─ 弹窗交互 → 需要多大尺寸？
│            ├─ 大 (780x430) → bos_dialogtpl
│            └─ 中 (460x430) → bos_dialogtpl_middle
│
├─ 应用首页 → bos_portal_apphome_grid
│
├─ 卡片式页面 → bos_portal_gridcontainer
│
├─ 分步录入 → bos_wizardtpl
│
└─ 完全自定义 → 空白页面
```

### 模板详解

#### 1. bos_dialogtpl - 内容弹窗
**特点**:
- 弹出窗形式交互
- 宽度 780 × 高度 430
- 带【确定】、【取消】按钮
- 可包含字段、表格、图像、图表

**适用场景**:
- ✅ 聚合信息查看
- ✅ 批量数据录入
- ✅ 复杂选择器

**示例**:
```xml
<BizObject>
  <Id>Dialog_PaymentInfo</Id>
  <Name>收款信息弹窗</Name>
  <WindowSize width="780" height="430"/>
  <Buttons>
    <Button type="OK">确定</Button>
    <Button type="Cancel">取消</Button>
  </Buttons>
</BizObject>
```

---

#### 2. bos_dialogtpl_middle - 内容弹窗 (中)
**特点**:
- 宽度 460 × 高度 430
- 其他同 bos_dialogtpl

**适用场景**:
- ✅ 简单信息确认
- ✅ 少量字段录入

---

#### 3. bos_portal_apphome_grid - 应用首页 - 栅格
**特点**:
- 预置标准菜单
- 预置首页布局
- 预置栅格布局
- 可快速自定义卡片式首页
- 自适应不同屏幕尺寸

**适用场景**:
- ✅ CRM 应用首页
- ✅ ERP 应用首页
- ✅ OA 应用首页

---

#### 4. bos_portal_gridcontainer - 门户模板
**特点**:
- 预置栅格容器的动态表单
- 可快速自定义卡片式页面
- 自适应不同屏幕尺寸

**适用场景**:
- ✅  dashboard 页面
- ✅ 数据看板
- ✅ 工作台

---

#### 5. bos_wizardtpl - 向导模板
**特点**:
- 预置步骤条的动态表单
- 明确呈现步骤关系
- 适用于分步录入

**适用场景**:
- ✅ 新员工入职向导
- ✅ 订单创建向导
- ✅ 项目实施向导

**典型步骤**:
```
步骤 1: 基本信息 → 步骤 2: 详细信息 → 步骤 3: 确认提交
   ○           ○           ○
```

---

## 四、报表类模板

### 模板详解

#### bos_rpttpl - 报表模板
**特点**:
- 预置平铺型过滤控件
- 需点击"查询"按钮加载数据
- 适用用户查询范围多变

**适用场景**:
- ✅ 科目余额表
- ✅ 物料收发明细表
- ✅ 即时库存查询

**预置元素**:
```xml
<Report>
  <Filters>
    <!-- 平铺型过滤控件 -->
    <Filter field="FOrgId" type="String">组织</Filter>
    <Filter field="FDateFrom" type="Date">开始日期</Filter>
    <Filter field="FDateTo" type="Date">结束日期</Filter>
  </Filters>
  <Columns>
    <!-- 动态列定义 -->
  </Columns>
</Report>
```

---

## 五、空白页面模板

### 选择建议

**何时选择空白页面？**

✅ **适合**:
- 字段和操作完全自定义
- 有特殊业务逻辑需要插件实现
- 不受标准模板约束

❌ **不适合**:
- 常规业务场景（优先选择标准模板）
- 需要快速开发（标准模板更快）

### 类型

#### 1. 基础资料空白页面
- 无预置字段
- 能作为企业的基础资料被其他表单引用

#### 2. 单据空白页面
- 无预置字段
- 自带表单、列表、移动表单、移动列表框架逻辑

#### 3. 动态表单空白页面
- 空白的动态表单页面
- 无预置内容
- 功能大多使用插件实现

---

## 六、模板选择速查表

### 基础资料类速查

| 需求特征 | 推荐模板 |
|---------|---------|
| 最简单，无组织无分组 | `bos_basetpl` |
| 需要按组织管控 | `bos_baseorgtpl` |
| 需要分组（左树右表） | `bos_basegrouptpl` |
| 需要分组 + 组织管控 | `bos_basegrouporgtpl` ⭐ |
| 树形层级结构 | `bos_basetreetpl` |
| 树形 + 组织管控 | `bos_basetreeorgtpl` |

### 单据类速查

| 需求特征 | 推荐模板 |
|---------|---------|
| 标准单据 | `bos_billtpl` |
| 需要组织隔离 | `bos_billorgtpl` ⭐ |

### 动态表单速查

| 需求特征 | 推荐模板 |
|---------|---------|
| 大弹窗 (780x430) | `bos_dialogtpl` |
| 中弹窗 (460x430) | `bos_dialogtpl_middle` |
| 应用首页 | `bos_portal_apphome_grid` |
| 卡片式页面 | `bos_portal_gridcontainer` |
| 分步录入 | `bos_wizardtpl` |

---

## 七、智能模板选择算法

### 自动选择逻辑

```python
def select_template(requirements):
    """
    根据需求自动选择模板
    
    requirements 字典:
    - category: 'BaseData' | 'Bill' | 'DynamicForm' | 'Report'
    - needsOrgControl: bool - 是否需要组织管控
    - needsGrouping: bool - 是否需要分组
    - needsHierarchy: bool - 是否需要树形层级
    - needsTreeList: bool - 是否需要左树右表
    - size: 'large' | 'medium' - 弹窗尺寸
    - layout: 'wizard' | 'grid' | 'card' - 布局类型
    """
    
    if requirements['category'] == 'BaseData':
        if requirements.get('needsGrouping'):
            return 'bos_basegrouporgtpl' if requirements.get('needsOrgControl') else 'bos_basegrouptpl'
        elif requirements.get('needsHierarchy'):
            return 'bos_basetreeorgtpl' if requirements.get('needsOrgControl') else 'bos_basetreetpl'
        elif requirements.get('needsOrgControl'):
            return 'bos_baseorgtpl'
        else:
            return 'bos_basetpl'
    
    elif requirements['category'] == 'Bill':
        return 'bos_billorgtpl' if requirements.get('needsOrgControl') else 'bos_billtpl'
    
    elif requirements['category'] == 'DynamicForm':
        if requirements.get('layout') == 'wizard':
            return 'bos_wizardtpl'
        elif requirements.get('size') == 'large':
            return 'bos_dialogtpl'
        elif requirements.get('size') == 'medium':
            return 'bos_dialogtpl_middle'
        # ... 其他判断
    
    return None
```

### 使用示例

```python
# 示例 1: 创建客户基础资料
requirements = {
    'category': 'BaseData',
    'needsOrgControl': True,
    'needsGrouping': True,
    'needsTreeList': True
}
template = select_template(requirements)
# 输出：bos_basegrouporgtpl

# 示例 2: 创建采购订单
requirements = {
    'category': 'Bill',
    'needsOrgControl': True
}
template = select_template(requirements)
# 输出：bos_billorgtpl

# 示例 3: 创建费用项目
requirements = {
    'category': 'BaseData',
    'needsOrgControl': True,
    'needsHierarchy': True,
    'needsTreeList': True
}
template = select_template(requirements)
# 输出：bos_basetreeorgtpl
```

---

## 八、最佳实践

### ✅ 推荐做法

1. **优先使用标准模板**
   - 标准模板经过充分验证
   - 减少开发和维护成本
   - 保持系统一致性

2. **理解模板特点**
   - 充分了解每个模板的预置内容
   - 根据业务场景选择最匹配的模板
   - 避免过度自定义

3. **合理使用继承**
   - 在标准模板基础上扩展
   - 只覆盖必要的属性
   - 保持与标品的兼容性

### ❌ 避免的做法

1. **不要重复造轮子**
   - 能用标准模板就不要用空白页面
   - 充分利用现有模板的预置功能

2. **不要随意修改标准模板**
   - 标准模板本身不要修改
   - 通过继承和覆盖来扩展

3. **不要忽略组织管控**
   - 需要多组织管理的业务一定要选带组织的模板
   - 后期改造成本高

---

## 九、常见问题

### Q1: 如何判断是否需要组织管控？
**A**: 问自己以下问题：
- 数据是否需要按不同公司/部门隔离？
- 不同组织的用户是否只能看到自己组织的数据？
- 是否存在多组织架构？

如果任一答案为"是"，则需要组织管控。

### Q2: 分组和树形层级有什么区别？
**A**: 
- **分组**: 用于分类管理，如"原材料组"、"成品组"
- **树形层级**: 用于上下级关系，如"总公司→分公司→部门"

### Q3: 左树右表是什么意思？
**A**: 一种页面布局：
- 左侧显示树形或分组结构
- 右侧显示对应的数据列表
- 点击左侧节点，右侧显示该节点下的数据

### Q4: 选择了错误的模板怎么办？
**A**: 
1. 如果只是缺少某些功能，可以通过继承扩展
2. 如果完全不匹配，建议重新创建并迁移数据
3. 在创建前仔细分析需求，避免返工

---

## 十、总结

选择合适的模板是成功开发的第一步。遵循以下原则：

1. **充分理解业务** - 了解数据的特性和管理需求
2. **熟悉模板体系** - 掌握各类模板的特点和适用场景
3. **优先使用标品** - 最大化利用标准模板的价值
4. **合理扩展** - 在标准基础上按需扩展，不破坏原有结构

通过本指南，您应该能够快速准确地选择合适的模板，高效完成元数据开发工作！

---

*参考文档*: [SKILL.md](../SKILL.md) - 1.3.4 标品模板分类体系
