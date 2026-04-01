# 表单元数据 vs 实体元数据 - 快速理解指南

## 🎯 一句话总结

**实体元数据** = "数据是什么"（业务对象的结构）  
**表单元数据** = "数据如何展示"（界面的布局和控件）

---

## 📊 对比表格

| 维度 | 表单元数据 | 实体元数据 |
|------|-----------|-----------|
| **类型** | `bos_formmeta` | `bos_entitymeta` |
| **存储表** | `t_meta_formdesign` | `t_meta_entitydesign` |
| **职责** | 界面展示层 | 数据模型层 |
| **包含** | 控件、布局、样式、插件、规则 | 字段、数据类型、表映射、关联 |
| **依赖关系** | 依赖于实体 | 可独立存在 |
| **关注点** | How（如何展示） | What（是什么） |

---

## 🔗 关系图解

```
┌─────────────────────────────────────┐
│         用户看到的页面              │
│      （如：奖金单录入界面）          │
└─────────────────────────────────────┘
                │
        ┌───────┴───────┐
        │               │
        ▼               ▼
┌─────────────┐   ┌─────────────┐
│  表单元数据  │   │  实体元数据  │
│  (Form)     │   │  (Entity)   │
├─────────────┤   ├─────────────┤
│ TextBox     │   │ staffName   │
│ Button      │◄─►│ amount      │
│ Grid        │   │ createTime  │
│ ...         │   │ ...         │
└─────────────┘   └─────────────┘
        │               │
        └───────┬───────┘
                │
                ▼
        ┌─────────────┐
        │  数据库表    │
        │ tk_kdcd_... │
        └─────────────┘
```

---

## 💡 生活化类比

### 餐厅菜单的例子

**实体元数据** = 菜品定义
```
菜品：宫保鸡丁
  - 主料：鸡肉
  - 辅料：花生米、辣椒
  - 口味：麻辣
  - 价格：58 元
```

**表单元数据** = 菜单设计
```
菜单布局:
  - 菜名用大字号（18px）
  - 价格用红色标注
  - 配一张精美图片
  - 放在菜单的第 3 页
```

---

## 🔍 核心内容对比

### 表单元数据包含什么？

```xml
<FormMetadata>
  <!-- 1. 有哪些控件 -->
  <TextBox>文本框</TextBox>
  <Button>按钮</Button>
  <Grid>表格</Grid>
  
  <!-- 2. 控件怎么摆放 -->
  <Layout>
    文本框放上面
    按钮放下面
  </Layout>
  
  <!-- 3. 长什么样 -->
  <Styles>
    字体大小：14px
    背景颜色：白色
  </Styles>
  
  <!-- 4. 有什么交互 -->
  <Rules>
    点击按钮 → 提交数据
    金额变化 → 自动计算
  </Rules>
  
  <!-- 5. 绑定到什么数据 -->
  <Bindings>
    文本框 → 绑定到 entity.staffName
  </Bindings>
</FormMetadata>
```

### 实体元数据包含什么？

```xml
<EntityMetadata>
  <!-- 1. 有哪些字段 -->
  <Property name="staffName" type="String"/>
  <Property name="amount" type="Decimal"/>
  
  <!-- 2. 存在数据库哪里 -->
  <Mapping>
    表名：tk_kdcd_bonus
    staffName → fk_kdcd_staff_name
    amount → fk_kdcd_amount
  </Mapping>
  
  <!-- 3. 有什么规则 -->
  <Rules>
    amount 必须 > 0
    staffName 不能为空
  </Rules>
  
  <!-- 4. 与其他实体的关系 -->
  <Relations>
    引用员工实体
    关联部门实体
  </Relations>
</EntityMetadata>
```

---

## 🎯 实际例子：员工奖金单

### 实体层面（定义数据结构）

```
实体：Bonus（奖金）
├─ id: 主键，VARCHAR(36)
├─ staffId: 员工 ID, VARCHAR(36)
├─ staffName: 员工姓名，VARCHAR(100)
├─ amount: 金额，DECIMAL(18,2)
└─ createTime: 创建时间，DATETIME

业务规则:
  - amount 必须 > 0
  - staffName 不能为空
  
数据库映射:
  - 表名：tk_kdcd_bonus
  - schema: dbo
```

### 表单层面（定义界面展示）

```
表单：BonusForm（奖金录入界面）
├─ 文本框1：员工姓名
│   ├─ 绑定：entity.staffName
│   ├─ 宽度：200px
│   └─ 必填：是
│
├─ 数字框：奖金金额
│   ├─ 绑定：entity.amount
│   ├─ 小数位：2 位
│   └─ 范围：0-1000000
│
├─ 日期选择器：创建时间
│   ├─ 绑定：entity.createTime
│   └─ 格式：yyyy-MM-dd
│
└─ 按钮：提交
    ├─ 点击事件：submitForm()
    └─ 可见条件：金额 > 0

界面规则:
  - 金额 > 10000 时显示"经理审批"按钮
  - 提交后刷新列表
```

---

## 🔄 关键互动：字段绑定

### 绑定的本质

```
表单元数据的控件  ←绑定→  实体元数据的字段
     ↓                           ↓
  txtStaffName              staffName
     ↓                           ↓
  用户输入"张三"             保存到数据库
                             fk_kdcd_staff_name = '张三'
```

### 绑定示例代码

```xml
<!-- 实体元数据定义字段 -->
<EntityMetadata>
  <Entity key="BonusEntity">
    <Property name="staffName" 
              field="fk_kdcd_staff_name" 
              type="String" 
              length="100"/>
  </Entity>
</EntityMetadata>

<!-- 表单元数据通过 binding 绑定 -->
<FormMetadata>
  <TextBox key="txtStaffName">
    <!-- 关键：建立连接 -->
    <Binding entity="BonusEntity" 
             property="staffName"/>
    
    <!-- 控件自身的展示属性 -->
    <Caption>员工姓名</Caption>
    <Width>200</Width>
    <ReadOnly>false</ReadOnly>
  </TextBox>
</FormMetadata>
```

---

## 📋 设计期 vs 运行期

### 设计期（在设计器中）

```
设计师操作:
  1. 创建实体元数据
     └─ 定义字段、类型、规则
     
  2. 创建表单元数据
     └─ 拖拽控件、设置布局
     
  3. 保存
     ├─ 保存到 t_meta_entitydesign
     └─ 保存到 t_meta_formdesign
```

### 运行期（用户使用系统）

```
系统处理:
  1. 读取设计期元数据
  
  2. 解析生成运行期对象
     ├─ Web 端表单
     ├─ 移动端表单
     └─ 打印模板
  
  3. 缓存到内存
  
  4. 用户访问时直接使用
```

---

## ✅ 理解检查清单

要判断一个元数据是表单还是实体，问自己：

### 如果是表单元数据：
- [ ] 是否定义了控件（TextBox、Button）？
- [ ] 是否设置了布局（位置、大小）？
- [ ] 是否定义了样式（颜色、字体）？
- [ ] 是否编写了界面交互规则？
- [ ] 是否需要绑定到实体字段？

### 如果是实体元数据：
- [ ] 是否定义了业务字段？
- [ ] 是否指定了数据类型？
- [ ] 是否映射到数据库表？
- [ ] 是否定义了业务规则？
- [ ] 是否可以被多个页面复用？

---

## 🎓 进阶理解

### 一对多关系

```
一个实体可以被多个表单使用:

        BonusEntity (实体)
           /    |    \
          /     |     \
         ▼      ▼      ▼
    录入表单  查询表单  报表表单
   (Form1)  (Form2)  (Form3)
```

### 运行时转换

```
设计期元数据 (XML)
       ↓
   解析引擎
       ↓
运行期元数据 (内存对象)
       ├─ WebForm (Web 端)
       ├─ MobileForm (移动端)
       └─ PrintTemplate (打印)
```

---

## 💻 数据库中的存储

### 查询示例

```sql
-- 查询表单元数据
SELECT fnumber, fdata 
FROM t_meta_formdesign 
WHERE fnumber = 'kdcd_bonus_form';

-- 查询实体元数据
SELECT fnumber, fdata 
FROM t_meta_entitydesign 
WHERE fnumber = 'kdcd_bonus_entity';
```

### XML 内容片段

**t_meta_formdesign.fdata**:
```xml
<FormMetadata>
  <Id>5O1YFS=V15AT</Id>
  <Key>kdcd_bonus_form</Key>
  <EntityId>BonusEntity</EntityId>
  <Controls>...</Controls>
</FormMetadata>
```

**t_meta_entitydesign.fdata**:
```xml
<EntityMetadata>
  <Id>BonusEntity</Id>
  <Key>kdcd_bonus_entity</Key>
  <Entity>...</Entity>
</EntityMetadata>
```

---

## 🚀 实际应用流程

### 标准开发步骤

```
Step 1: 分析需求
  └─ 需要哪些字段？
  └─ 业务规则是什么？

Step 2: 设计实体
  └─ 在实体设计器中定义字段
  └─ 设置数据库映射
  └─ 编写业务规则

Step 3: 设计表单
  └─ 创建表单元数据
  └─ 拖拽控件
  └─ 绑定到实体字段
  └─ 设置界面效果

Step 4: 测试
  └─ 能否正常显示？
  └─ 能否保存数据？
  └─ 规则是否生效？
```

---

## ⚠️ 常见误区

### ❌ 错误理解

```
误区 1: 实体元数据就是数据库表结构
纠正：实体元数据包含业务逻辑，不只是表结构

误区 2: 表单元数据可以脱离实体存在
纠正：表单通常需要绑定实体才能使用

误区 3: 一个实体只能对应一个表单
纠正：一个实体可以被多个表单复用
```

---

## 📖 相关文档

- **深度分析**: [FORM_ENTITY_RELATIONSHIP.md](FORM_ENTITY_RELATIONSHIP.md)
- **平台规范**: [PLATFORM_SPECIFICATIONS.md](PLATFORM_SPECIFICATIONS.md)
- **技能文档**: [SKILL.md](../SKILL.md)

---

*版本：v1.0*  
*最后更新：2026-04-01*  
*用途：快速理解表单与实体元数据的关系*
