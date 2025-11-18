# Job Shop Simulation Demo - SimPy 版本

## 📋 專案說明

這是使用 **SimPy** 建立的離散事件模擬（Discrete Event Simulation）演示 Notebook，完全符合面試回答中提到的：

> "I built a simple job shop model in Python to visualize queue time and machine utilization before doing AnyLogic simulation."

## 🎯 與面試回答的對應

| 面試回答要點 | Notebook 實現 |
|------------|-------------|
| ✅ 使用 SimPy 進行離散事件模擬 | 完整的 SimPy 模擬模型 |
| ✅ 展示 queue time 和 machine utilization | Queue buildup 動態圖 + 機器利用率分析 |
| ✅ 比較不同排程策略 | FIFO、Priority、SJF 三種策略對比 |
| ✅ 用 pandas/matplotlib 分析瓶頸 | 完整的數據分析和視覺化 |
| ✅ 簡化模型驗證假設 | 3 台機器、5 個 job 的簡化案例 |

## 📁 檔案結構

```
job_shop_simulation_demo.ipynb  # SimPy 模擬演示 Notebook
job_shop_analysis.ipynb         # AnyLogic 結果分析 Notebook（之前創建的）
simulation_results.csv          # AnyLogic 模擬結果數據
```

## 🚀 快速開始

### 1. 安裝依賴

```bash
pip install simpy pandas numpy matplotlib seaborn jupyter
```

### 2. 執行 Notebook

```bash
jupyter notebook job_shop_simulation_demo.ipynb
```

### 3. 執行所有 Cell

Notebook 會自動：
- ✅ 建立 SimPy 離散事件模擬模型
- ✅ 執行三種排程策略（FIFO、Priority、SJF）
- ✅ 生成 queue buildup 動態視覺化
- ✅ 生成事件時間線（Gantt Chart）
- ✅ 分析機器利用率
- ✅ 生成綜合分析報告

## 📊 Notebook 內容

### 1. 離散事件模擬模型
- 使用 SimPy 建立事件驅動的 job shop 模型
- 模擬 job 到達、機器處理、完成等事件

### 2. 排程策略比較
- **FIFO** (First In First Out)
- **Priority** (優先級排序)
- **SJF** (Shortest Job First)

### 3. 動態過程視覺化
- Queue buildup 隨時間變化
- 事件時間線（Gantt Chart）
- 機器利用率分析

### 4. 數據驅動決策
- 將模擬結果轉換為 pandas DataFrame
- 統計分析和比較
- 瓶頸識別和優化建議

## 💡 面試演示要點

### 可以說的話：

1. **介紹模型**：
   > "I built a simplified job shop simulation using SimPy to validate assumptions before moving to AnyLogic. The model simulates 3 machines processing 5 jobs with different processing times."

2. **展示排程策略**：
   > "I compared three scheduling policies - FIFO, Priority, and Shortest Job First - to see how they affect total completion time and waiting time."

3. **展示視覺化**：
   > "The queue buildup visualization shows when jobs arrive faster than machines can process, helping identify bottleneck periods. The machine utilization analysis helps identify if resources are over or under-utilized."

4. **連接決策**：
   > "I export the simulation results to pandas DataFrames and use statistical analysis to identify key drivers of delay and make data-driven optimization decisions."

## 🔍 關鍵洞察

### 離散事件模擬的優勢
- ✅ 可以模擬事件驅動系統（job 到達、機器處理）
- ✅ 可以在實際實施前測試不同策略
- ✅ 透過 queue buildup 和利用率識別瓶頸
- ✅ 將模擬輸出連接到數據驅動決策

### 排程策略分析
- 不同策略優化不同目標（makespan vs waiting time）
- SJF 通常能最小化平均等待時間
- Priority 策略適合有優先級要求的場景

### 瓶頸識別
- 機器利用率 > 85% 表示潛在瓶頸
- Queue buildup 模式顯示擁塞點
- 平衡的利用率是最理想的

## 📈 輸出結果

執行後會生成以下圖表（保存在 `figures/` 目錄）：

1. `scheduling_policy_comparison.png` - 排程策略比較
2. `queue_buildup_dynamic.png` - Queue 動態過程
3. `job_timeline_gantt.png` - 事件時間線
4. `machine_utilization.png` - 機器利用率
5. `comprehensive_analysis.png` - 綜合分析

## 🆚 兩個 Notebook 的區別

| 特性 | `job_shop_simulation_demo.ipynb` | `job_shop_analysis.ipynb` |
|------|--------------------------------|---------------------------|
| **目的** | 模擬建模演示 | 結果分析工具 |
| **工具** | SimPy | pandas/matplotlib |
| **輸入** | 程式碼定義的 job | AnyLogic CSV 結果 |
| **展示** | 實際運行模擬 | 分析已有結果 |
| **適合** | 面試演示、概念驗證 | 生產系統分析 |

## 💼 面試使用建議

1. **先展示 SimPy 版本**：展示你如何建立簡化模型
2. **再展示分析版本**：展示如何將 AnyLogic 結果轉換為決策
3. **強調連接**：說明簡化模型如何為複雜模擬提供 baseline

## 📝 注意事項

- 確保已安裝 SimPy：`pip install simpy`
- 執行前會自動創建 `figures/` 目錄
- 所有圖表會自動保存為高解析度 PNG（300 DPI）







