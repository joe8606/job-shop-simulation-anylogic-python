"""
測試資料集是否正確載入
Test if all datasets can be loaded correctly
"""

import pandas as pd
import os

# 可用的資料集列表
AVAILABLE_DATASETS = {
    "original": "原始情境 - 基準分析",
    "high_throughput": "高產能情境 - 資源充足，高產出",
    "low_cost": "低成本情境 - 資源較少，成本導向",
    "balanced": "平衡情境 - 資源配置平衡",
    "bottleneck": "瓶頸明顯情境 - CNC利用率極高",
    "under_resource": "資源不足情境 - 系統負荷過高",
    "over_resource": "資源過剩情境 - 利用率較低"
}

print("="*70)
print("🧪 測試資料集載入")
print("="*70)

# 測試每個資料集
all_passed = True
for dataset_name, description in AVAILABLE_DATASETS.items():
    dataset_path = f"datasets/simulation_results_{dataset_name}.csv"
    
    try:
        if os.path.exists(dataset_path):
            df = pd.read_csv(dataset_path)
            
            # 檢查必要的欄位
            required_columns = [
                'Scenario', 'Forklift_Count', 'CNC_Count', 'Storage_Capacity',
                'Throughput', 'Avg_System_Time', 'CNC_Utilization', 'Forklift_Utilization'
            ]
            
            missing_columns = [col for col in required_columns if col not in df.columns]
            
            if missing_columns:
                print(f"❌ {dataset_name:20s} - 缺少欄位: {missing_columns}")
                all_passed = False
            else:
                print(f"✅ {dataset_name:20s} - 載入成功 ({len(df)} 個情境)")
        else:
            print(f"❌ {dataset_name:20s} - 檔案不存在: {dataset_path}")
            all_passed = False
    except Exception as e:
        print(f"❌ {dataset_name:20s} - 載入失敗: {str(e)}")
        all_passed = False

print("="*70)
if all_passed:
    print("✅ 所有資料集測試通過！")
else:
    print("❌ 部分資料集測試失敗，請檢查檔案")
print("="*70)







