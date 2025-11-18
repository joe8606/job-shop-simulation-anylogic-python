# 資料集情境說明 (Dataset Scenarios)

這個資料夾包含多個不同的模擬情境資料集，用於展示不同業務場景下的分析結果。

## 📊 可用資料集

### 1. `simulation_results_original.csv` (原始情境)
- **描述**: 原始模擬結果，包含10個不同的資源配置情境
- **特點**: 平衡的資源配置，中等產能
- **適用場景**: 基準分析、一般業務情境

### 2. `simulation_results_high_throughput.csv` (高產能情境)
- **描述**: 高產能配置，資源充足
- **特點**: 
  - 高 Throughput (135-292 pallets/unit time)
  - 較低的系統時間
  - 較高的資源利用率
- **適用場景**: 展示最大產能潛力、產能優化分析

### 3. `simulation_results_low_cost.csv` (低成本情境)
- **描述**: 資源配置較少，成本導向
- **特點**:
  - 較少的 CNC 和 Forklift 數量
  - 較低的 Throughput (110-182 pallets/unit time)
  - 較高的 CNC 利用率（可能出現瓶頸）
- **適用場景**: 成本效益分析、預算限制情境

### 4. `simulation_results_balanced.csv` (平衡情境)
- **描述**: 資源配置平衡，效率優化
- **特點**:
  - 中等 Throughput (142-205 pallets/unit time)
  - 平衡的資源利用率 (80-90%)
  - 較低的系統時間
- **適用場景**: 最佳實務配置、效率分析

### 5. `simulation_results_bottleneck.csv` (瓶頸明顯情境)
- **描述**: CNC 設備利用率極高，明顯瓶頸
- **特點**:
  - 高 CNC 利用率 (91-97%)
  - 中等 Throughput (118-162 pallets/unit time)
  - 較高的系統時間
- **適用場景**: 瓶頸識別、資源優化分析

### 6. `simulation_results_under_resource.csv` (資源不足情境)
- **描述**: 資源配置不足，系統負荷過高
- **特點**:
  - 低 Throughput (95-135 pallets/unit time)
  - 極高的 CNC 利用率 (89-98%)
  - 很高的系統時間 (188-215)
- **適用場景**: 風險分析、資源需求評估

### 7. `simulation_results_over_resource.csv` (資源過剩情境)
- **描述**: 資源配置過多，利用率較低
- **特點**:
  - 高 Throughput (165-232 pallets/unit time)
  - 較低的資源利用率 (73-78%)
  - 較低的系統時間
- **適用場景**: 資源浪費分析、成本優化

## 🚀 快速切換資料集

在 notebook 中，只需修改一個變數即可切換不同的資料集：

```python
# 選擇要使用的資料集
DATASET_NAME = "original"  # 可選: original, high_throughput, low_cost, balanced, bottleneck, under_resource, over_resource

# 載入資料
df = pd.read_csv(f"datasets/simulation_results_{DATASET_NAME}.csv")
```

## 💡 面試展示建議

當面試官問到「能不能快速變化資料」時，你可以：

1. **展示快速切換**: 改變 `DATASET_NAME` 變數，重新執行 cell
2. **比較不同情境**: 展示同一個分析在不同的資料集下的結果
3. **解釋情境差異**: 說明每個情境代表的業務場景
4. **展示適應性**: 強調分析程式碼可以適應不同的資料結構

## 📈 資料欄位說明

所有資料集都包含以下欄位：

- **Scenario**: 情境名稱 (A-I, Base)
- **Forklift_Count**: 叉車數量
- **CNC_Count**: CNC 機台數量
- **Storage_Capacity**: 倉儲容量
- **Throughput**: 產出數量 / 單位時間 (pallets/unit time)
- **Avg_System_Time**: 平均系統停留時間
- **CNC_Utilization**: CNC 設備利用率 (0-1)
- **Forklift_Utilization**: 叉車設備利用率 (0-1)







