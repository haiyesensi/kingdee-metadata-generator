# 金蝶云苍穹表单元数据与实体元数据关系深度分析

## 📊 核心概念

### 定义对比

| 维度 | 表单元数据 (Form Metadata) | 实体元数据 (Entity Metadata) |
|------|--------------------------|----------------------------|
| **元数据类型** | `bos_formmeta` | `bos_entitymeta` |
| **存储表** | `t_meta_formdesign` | `t_meta_entitydesign` |
| **职责** | 界面展示层 | 数据模型层 |
| **关注点** | "数据如何展示和交互" | "数据是什么" |
| **内容** | 控件、布局、样式、插件、规则 | 字段、数据类型、表映射、关联关系 |
| **独立性** | 依赖于实体元数据 | 可独立存在 |

---

## 🎯 详细对比分析

### 一、存储内容对比

#### 表单元数据（bos_formmeta）包含：

```xml
<FormMetadata>
  <!-- 1. 基础信息 -->
  <Id>...</Id>
  <Key>...</Key>
  <Name>...</Name>
  
  <!-- 2. 字段元数据 - 控件层面的字段定义 -->
  <Fields>
    <Field key="F_StaffName">
      <Caption>员工姓名</Caption>
      <ControlType>TextBox</ControlType>
      <DataType>String</DataType>
      <MaxLength>100</MaxLength>
    </Field>
  </Fields>
  
  <!-- 3. 列表元数据 - 表格列定义 -->
  <ListDefinitions>
    <List key="Entry_List">
      <Columns>
        <Column field="F_StaffName" width="200"/>
      </Columns>
    </List>
  </ListDefinitions>
  
  <!-- 4. 绑定的插件 -->
  <Plugins>
    <Plugin class="com.kingdee.plugin.XXXPlugin"/>
  </Plugins>
  
  <!-- 5. 界面规则 -->
  <Rules>
    <Rule type="Visibility">
      <Condition>F_Status = 'A'</Condition>
      <Action>show(F_Detail)</Action>
    </Rule>
  </Rules>
  
  <!-- 6. 布局信息 -->
  <Layout>
    <Panel>
      <Control ref="F_StaffName" x="10" y="20"/>
    </Panel>
  </Layout>
</FormMetadata>
```

#### 实体元数据（bos_entitymeta）包含：

```xml
<EntityMetadata>
  <!-- 1. 基础信息 -->
  <Id>...</Id>
  <Key>...</Key>
  <Name>...</Name>
  
  <!-- 2. 实体类的字段 - 真正的业务属性 -->
  <Entity key="BonusEntity">
    <!-- 数据库表字段标识 -->
    <Property name="staffId" field="fk_kdcd_staff_id" type="String" length="36">
      <IsPrimaryKey>true</IsPrimaryKey>
      <NotNull>true</NotNull>
    </Property>
    
    <Property name="staffName" field="fk_kdcd_staff_name" type="String" length="100"/>
    
    <!-- 基础资料引用的字段（无数据库字段标识） -->
    <Property name="department" type="BaseDataRef">
      <RefEntity>Department</RefEntity>
      <DisplayMember>Name</DisplayMember>
    </Property>
    
    <!-- 业务规则 -->
    <BusinessRules>
      <Rule type="Validation">
        <Expression>Amount > 0</Expression>
        <Message>奖金金额必须大于 0</Message>
      </Rule>
    </BusinessRules>
  </Entity>
  
  <!-- 3. 物理表映射 -->
  <Mapping>
    <TableName>tk_kdcd_bonus</TableName>
    <Schema>dbo</Schema>
  </Mapping>
  
  <!-- 4. 设计页面实体类操作 -->
  <Operations>
    <Operation name="Calculate" method="calculateBonus()"/>
  </Operations>
  
  <!-- 5. 组织的委托关系 -->
  <Delegation>
    <OrgDelegate from="SaleOrg" to="FinanceOrg"/>
  </Delegation>
</EntityMetadata>
```

---

### 二、设计期与运行期

#### 设计期元数据

```
设计器保存
    ↓
生成两份元数据
    ├─ 表单元数据 (t_meta_formdesign)
    │   └─ 存储页面控件、布局、样式等
    │
    └─ 实体元数据 (t_meta_entitydesign)
        └─ 存储实体字段、物理表映射等
```

**特点**:
- ✅ 人工在设计器中设计
- ✅ 保存时同时生成两份元数据
- ✅ XML 格式存储在数据库表中
- ✅ 元数据顺序 = 设计器添加顺序

#### 运行期元数据

```
设计期元数据
    ↓
解析引擎
    ↓
生成运行期元数据
    ├─ 表单元数据 × N (不同运行类型)
    │   ├─ Web 端表单
    │   ├─ 移动端表单
    │   └─ 打印模板
    │
    └─ 实体元数据 × N (不同场景)
        ├─ 查询实体
        ├─ 编辑实体
        └─ 审核实体
```

**特点**:
- ✅ 由设计期元数据自动解析生成
- ✅ 一个页面对应多份运行期元数据
- ✅ 缓存在内存中提升性能
- ✅ 根据使用场景动态选择

---

### 三、职责分工详解

#### 表单元数据 - 界面展示层

**负责的内容**:
1. **控件定义**
   ```xml
   <Control key="txtStaffName" type="TextBox">
     <Binding field="F_StaffName"/>
     <MaxLength>100</MaxLength>
     <ReadOnly>false</ReadOnly>
   </Control>
   ```

2. **布局配置**
   ```xml
   <Layout type="Absolute">
     <Panel name="pnlBasic">
       <Control ref="txtStaffName" x="10" y="20" width="200" height="30"/>
     </Panel>
   </Layout>
   ```

3. **样式定义**
   ```xml
   <Styles>
     <Style target="txtStaffName">
       <Property name="BackgroundColor">#FFFFFF</Property>
       <Property name="FontSize">14px</Property>
     </Style>
   </Styles>
   ```

4. **交互规则**
   ```xml
   <InteractionRules>
     <Rule event="OnChange" field="F_Amount">
       <Action>updateTotal()</Action>
     </Rule>
   </InteractionRules>
   ```

5. **插件绑定**
   ```xml
   <FormPlugins>
     <Plugin type="com.kingdee.demo.DemoPlugin">
       <Event>OnLoad</Event>
     </Plugin>
   </FormPlugins>
   ```

---

#### 实体元数据 - 数据模型层

**负责的内容**:
1. **实体字段定义**
   ```xml
   <Entity key="BonusEntity">
     <Property name="id" type="String" length="36">
       <IsPrimaryKey>true</IsPrimaryKey>
     </Property>
     
     <Property name="amount" type="Decimal" precision="18" scale="2"/>
   </Entity>
   ```

2. **数据库映射**
   ```xml
   <DatabaseMapping>
     <TableName>tk_kdcd_bonus</TableName>
     <ColumnMappings>
       <Mapping property="id" column="fk_kdcd_id"/>
       <Mapping property="amount" column="fk_kdcd_amount"/>
     </ColumnMappings>
   </DatabaseMapping>
   ```

3. **基础资料引用**
   ```xml
   <Property name="staff" type="BaseDataRef">
     <RefEntity>Staff</RefEntity>
     <RefKey>staffId</RefKey>
     <RefName>staffName</RefName>
   </Property>
   ```

4. **业务规则**
   ```xml
   <BusinessRules>
     <ValidationRule>
       <Expression><![CDATA[
         if (amount > maxAmount) {
           return false;
         }
       ]]></Expression>
       <Message>奖金不能超过上限</Message>
     </ValidationRule>
   </BusinessRules>
   ```

5. **实体间关联**
   ```xml
   <Relations>
     <Relation type="OneToMany" target="BonusEntryEntity">
       <ForeignKey>bonus_id</ForeignKey>
     </Relation>
   </Relations>
   ```

6. **组织委托关系**
   ```xml
   <OrganizationDelegation>
     <Delegate from="saleOrg" to="financeOrg">
       <Permission>read,write</Permission>
     </Delegate>
   </OrganizationDelegation>
   ```

---

### 四、关联方式详解

#### 字段绑定机制

```
实体元数据                        表单元数据
┌─────────────────┐              ┌─────────────────┐
│ Entity: Bonus   │              │ Form: BonusForm │
├─────────────────┤              ├─────────────────┤
│ Property:       │              │ Control:        │
│   - id          │◄────绑定────►│   - txtId       │
│   - amount      │              │   - txtAmount   │
│   - staffName   │              │   - txtStaff    │
└─────────────────┘              └─────────────────┘
```

**绑定示例**:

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

<!-- 表单元数据通过控件展示 -->
<FormMetadata>
  <Controls>
    <TextBox key="txtStaffName">
      <!-- 关键：通过 Binding 绑定到实体字段 -->
      <Binding entity="BonusEntity" property="staffName"/>
      
      <!-- 控件自身的展示属性 -->
      <Caption>员工姓名</Caption>
      <Width>200</Width>
      <ReadOnly>false</ReadOnly>
    </TextBox>
  </Controls>
</FormMetadata>
```

#### 典型场景：物料字段

**实体层面**:
```xml
<EntityMetadata>
  <Entity key="PurchaseOrder">
    <!-- 物料字段定义 -->
    <Property name="material" type="BaseDataRef">
      <RefEntity>Material</RefEntity>
      <RefKey>number</RefKey>
      <RefName>name</RefName>
      <RefSpec>
        <Field>specification</Field>
        <Field>model</Field>
      </RefSpec>
    </Property>
  </Entity>
</EntityMetadata>
```

**表单层面**:
```xml
<FormMetadata>
  <Controls>
    <!-- 基础资料选择控件 -->
    <BaseDataSelector key="selMaterial" binding="material">
      <Caption>物料</Caption>
      <RefType>Material</RefType>
      <DisplayMembers>
        <Member>number</Member>
        <Member>name</Member>
        <Member>specification</Member>
      </DisplayMembers>
      <Width>300</Width>
    </BaseDataSelector>
  </Controls>
</FormMetadata>
```

---

### 五、从属关系分析

#### 实体元数据的独立性

```
实体元数据 (BonusEntity)
    │
    ├─ 被页面 A 使用 (BonusForm)
    ├─ 被页面 B 使用 (BonusListView)
    ├─ 被页面 C 使用 (BonusReport)
    └─ 被服务 D 使用 (BonusService)
```

**特点**:
- ✅ 实体可以脱离具体页面独立存在
- ✅ 一个实体可以被多个页面复用
- ✅ 实体是业务对象的核心定义

#### 表单元数据的依赖性

```
表单元数据 (BonusForm)
    │
    └─ 依赖于 → 实体元数据 (BonusEntity)
                └─ 提供可用的字段列表
                └─ 定义数据结构
                └─ 定义业务规则
```

**特点**:
- ✅ 表单通常依赖实体来定义数据字段
- ✅ 表单上的控件需要绑定到实体字段
- ✅ 没有实体，表单无法展示数据

---

### 六、XML 存储结构

#### 在数据库中的存储

**t_meta_formdesign 表**:
```sql
SELECT fid, fnumber, fdata 
FROM t_meta_formdesign 
WHERE fnumber = 'kdcd_bonus_form';

-- fdata 字段存储的内容:
<?xml version="1.0" encoding="UTF-8"?>
<FormMetadata>
  <Id>5O1YFS=V15AT</Id>
  <Key>kdcd_bonus_form</Key>
  <EntityId>BonusEntity</EntityId>  <!-- 关联到实体 -->
  <Controls>...</Controls>
  <Layout>...</Layout>
  <Rules>...</Rules>
</FormMetadata>
```

**t_meta_entitydesign 表**:
```sql
SELECT fid, fnumber, fdata 
FROM t_meta_entitydesign 
WHERE fnumber = 'kdcd_bonus_entity';

-- fdata 字段存储的内容:
<?xml version="1.0" encoding="UTF-8"?>
<EntityMetadata>
  <Id>BonusEntity</Id>
  <Key>kdcd_bonus_entity</Key>
  <Entity>
    <Property name="id" .../>
    <Property name="amount" .../>
  </Entity>
  <Mapping>...</Mapping>
</EntityMetadata>
```

---

## 🔗 完整关系图谱

```
┌─────────────────────────────────────────────────────────┐
│                    业务页面                              │
│                  (如：奖金单)                            │
└─────────────────────────────────────────────────────────┘
                          │
          ┌───────────────┴───────────────┐
          │                               │
          ▼                               ▼
┌─────────────────┐            ┌─────────────────┐
│   表单元数据     │            │   实体元数据     │
│  (Form Meta)    │            │  (Entity Meta)  │
├─────────────────┤            ├─────────────────┤
│ 存储位置：       │            │ 存储位置：       │
│ t_meta_formdesign│           │ t_meta_entitydesign│
│                 │            │                 │
│ 包含内容：       │            │ 包含内容：       │
│ • 控件定义       │            │ • 实体字段       │
│ • 布局配置       │            │ • 数据库映射     │
│ • 样式定义       │            │ • 业务规则       │
│ • 界面规则       │            │ • 关联关系       │
│ • 插件绑定       │            │ • 组织委托       │
│                 │            │                 │
│ 职责：           │            │ 职责：           │
│ 界面展示层       │            │ 数据模型层       │
│ "如何展示"       │            │ "是什么"         │
└─────────────────┘            └─────────────────┘
          │                               │
          │                               │
          └───────────┬───────────────────┘
                      │
                      │ 通过字段绑定关联
                      │
                      ▼
            ┌─────────────────┐
            │   运行期页面     │
            │  (完整业务功能)  │
            └─────────────────┘
                      │
                      ▼
            ┌─────────────────┐
            │   数据库表       │
            │ tk_kdcd_bonus   │
            └─────────────────┘
```

---

## 💡 实际案例分析

### 案例：奖金单（Bonus）

#### 实体元数据定义

```xml
<?xml version="1.0" encoding="UTF-8"?>
<EntityMetadata xmlns="http://www.kingdee.com/bizobject">
  <Id>BonusEntity</Id>
  <Key>kdcd_bonus_entity</Key>
  <Name>奖金单实体</Name>
  
  <!-- 实体定义 -->
  <Entity key="BonusEntity">
    <!-- 主键字段 -->
    <Property name="id" type="String" length="36">
      <IsPrimaryKey>true</IsPrimaryKey>
      <NotNull>true</NotNull>
    </Property>
    
    <!-- 数据库字段 -->
    <Property name="staffId" field="fk_kdcd_staff_id" type="String" length="36"/>
    <Property name="staffName" field="fk_kdcd_staff_name" type="String" length="100"/>
    <Property name="amount" field="fk_kdcd_amount" type="Decimal" precision="18" scale="2"/>
    <Property name="createTime" field="fk_kdcd_create_time" type="DateTime"/>
    
    <!-- 基础资料引用（无数据库字段） -->
    <Property name="department" type="BaseDataRef">
      <RefEntity>Department</RefEntity>
      <DisplayMember>name</DisplayMember>
    </Property>
    
    <!-- 业务规则 -->
    <BusinessRules>
      <ValidationRule property="amount">
        <Expression>amount &gt; 0 and amount &lt; 1000000</Expression>
        <Message>奖金金额必须在 0-100 万之间</Message>
      </ValidationRule>
    </BusinessRules>
  </Entity>
  
  <!-- 物理表映射 -->
  <Mapping>
    <TableName>tk_kdcd_bonus</TableName>
    <Schema>dbo</Schema>
  </Mapping>
  
  <!-- 操作定义 -->
  <Operations>
    <Operation name="CalculateTax" method="calculateTax()"/>
    <Operation name="Validate" method="validate()"/>
  </Operations>
</EntityMetadata>
```

#### 表单元数据定义

```xml
<?xml version="1.0" encoding="UTF-8"?>
<FormMetadata xmlns="http://www.kingdee.com/bizobject">
  <Id>5O1YFS=V15AT</Id>
  <Key>kdcd_bonus_form</Key>
  <Name>奖金单表单</Name>
  
  <!-- 关联的实体 -->
  <EntityId>BonusEntity</EntityId>
  
  <!-- 控件定义 -->
  <Controls>
    <!-- ID 字段（隐藏） -->
    <HiddenField key="hidId">
      <Binding entity="BonusEntity" property="id"/>
    </HiddenField>
    
    <!-- 员工姓名 -->
    <TextBox key="txtStaffName">
      <Binding entity="BonusEntity" property="staffName"/>
      <Caption>员工姓名</Caption>
      <Width>200</Width>
      <ReadOnly>false</ReadOnly>
    </TextBox>
    
    <!-- 部门（基础资料选择） -->
    <BaseDataSelector key="selDepartment">
      <Binding entity="BonusEntity" property="department"/>
      <Caption>部门</Caption>
      <RefType>Department</RefType>
      <Width>200</Width>
    </BaseDataSelector>
    
    <!-- 奖金金额 -->
    <NumberEditor key="numAmount">
      <Binding entity="BonusEntity" property="amount"/>
      <Caption>奖金金额</Caption>
      <Precision>2</Precision>
      <Scale>18</Scale>
      <Width>150</Width>
    </NumberEditor>
    
    <!-- 创建时间 -->
    <DateTimePicker key="dtmCreateTime">
      <Binding entity="BonusEntity" property="createTime"/>
      <Caption>创建时间</Caption>
      <Format>yyyy-MM-dd HH:mm:ss</Format>
    </DateTimePicker>
    
    <!-- 提交按钮 -->
    <Button key="btnSubmit">
      <Caption>提交</Caption>
      <OnClick>submitForm()</OnClick>
    </Button>
  </Controls>
  
  <!-- 布局配置 -->
  <Layout type="Absolute">
    <Panel name="pnlBasic" caption="基本信息">
      <Control ref="txtStaffName" x="10" y="10"/>
      <Control ref="selDepartment" x="10" y="50"/>
      <Control ref="numAmount" x="10" y="90"/>
      <Control ref="dtmCreateTime" x="10" y="130"/>
    </Panel>
    
    <Panel name="pnlAction">
      <Control ref="btnSubmit" x="10" y="10"/>
    </Panel>
  </Layout>
  
  <!-- 界面规则 -->
  <Rules>
    <VisibilityRule>
      <Condition>numAmount &gt; 10000</Condition>
      <Action>show(btnSubmit)</Action>
    </VisibilityRule>
  </Rules>
  
  <!-- 插件绑定 -->
  <Plugins>
    <Plugin class="com.kingdee.bonus.BonusPlugin">
      <Event>OnLoad</Event>
      <Event>OnSubmit</Event>
    </Plugin>
  </Plugins>
</FormMetadata>
```

---

## 🎯 关键要点总结

### 1. 核心区别

| 问题 | 表单元数据回答 | 实体元数据回答 |
|------|--------------|--------------|
| **What** | 数据如何展示 | 数据是什么 |
| **How** | 如何与用户交互 | 数据如何存储 |
| **Where** | 控件放在哪里 | 字段存在哪张表 |
| **Why** | 为什么这样展示 | 为什么这样设计 |

### 2. 相互依赖

- ✅ 实体元数据是**基础**，定义业务对象的本质
- ✅ 表单元数据是**表现**，定义用户交互的方式
- ✅ 两者通过**字段绑定**建立连接
- ✅ 共同构成**完整的业务页面**

### 3. 设计原则

**实体优先**:
```
先设计实体元数据
  ↓
定义业务字段和规则
  ↓
再设计表单元数据
  ↓
绑定到实体字段
  ↓
完成页面设计
```

**分离关注点**:
- 实体元数据：关注业务逻辑和数据完整性
- 表单元数据：关注用户体验和界面美观

---

## 📋 实际应用建议

### 开发流程建议

1. **第一步：设计实体**
   ```
   分析业务需求
     ↓
   确定需要的字段
     ↓
   在实体设计器中定义 Entity
     ↓
   设置数据库映射
   ```

2. **第二步：设计表单**
   ```
   选择已创建的实体
     ↓
   创建表单元数据
     ↓
   拖拽控件并绑定到实体字段
     ↓
   设置界面规则和插件
   ```

3. **第三步：联调测试**
   ```
   验证表单能否正常展示数据
     ↓
   验证数据能否正确保存
     ↓
   验证业务规则是否生效
   ```

---

*文档版本：v1.0*  
*最后更新：2026-04-01*  
*参考资料：金蝶云苍穹平台架构文档*
