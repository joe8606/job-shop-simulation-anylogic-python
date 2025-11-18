# Job Shop Simulation Analysis

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)](https://jupyter.org/)
[![AnyLogic](https://img.shields.io/badge/AnyLogic-Integrated-green.svg)](https://www.anylogic.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 🎯 Project Overview

This project is an **extension of the AnyLogic Job Shop Tutorial**, demonstrating the ability to:
1. **Design simulations in AnyLogic** - Building upon the official tutorial to create a production system model
2. **Extend to Python analysis** - Creating a complete data analysis pipeline that transforms simulation results into actionable insights
3. **Apply real-world solutions** - Integrating multiple tools to solve complex production optimization problems

The workflow integrates **AnyLogic** (for discrete event simulation) with **Python** (for advanced analytics and visualization), creating a powerful end-to-end solution for production system optimization.

### 🔗 AnyLogic Integration - The Key Feature

**This is the project's standout feature**: Starting from AnyLogic's Job Shop Tutorial, this project extends the basic model with multiple scenarios, advanced analysis capabilities, and seamless integration with Python. It demonstrates a complete workflow from learning (tutorial) → extending (custom scenarios) → analyzing (Python) → insights (data-driven decisions).

### AnyLogic Model Visualization

**Static Overview:**
![AnyLogic Model Overview](anylogic_demo/anylogic_model_overview.png)

**Dynamic Simulation Running:**
![AnyLogic Simulation Running](anylogic_demo/anylogic_simulation_running.gif)

> **Note**: This project is based on [AnyLogic's Job Shop Tutorial](https://www.anylogic.com/resources/educational-materials/job-shop-tutorial/), extended with custom scenarios, advanced Python analysis, and automated reporting capabilities. The GIF above shows the actual simulation running in AnyLogic Personal Learning Edition.

## 🔄 Workflow: From AnyLogic to Insights

```
┌─────────────────┐      ┌──────────────┐      ┌──────────────────┐      ┌─────────────┐
│  AnyLogic       │      │  Export      │      │  Python          │      │  Actionable │
│  Simulation     │─────▶│  CSV Data    │─────▶│  Analysis        │─────▶│  Insights   │
│  Model          │      │              │      │  & Visualization │      │             │
└─────────────────┘      └──────────────┘      └──────────────────┘      └─────────────┘
```

### Step-by-Step Process

1. **AnyLogic Simulation** → Build and run discrete event simulation models in AnyLogic
2. **Data Export** → Export simulation results to CSV format
3. **Python Analysis** → Load and analyze data using this repository's notebooks
4. **Visualization & Reports** → Generate publication-ready charts and markdown reports

## 📋 Analysis Objectives

1. **Bottleneck Identification**: Identify which equipment is the bottleneck in the production process
2. **Resource Optimization**: Determine which resource allocation maximizes throughput
3. **Cost-Efficiency Analysis**: Examine trade-offs between efficiency and cost

## 🏗️ Project Structure

```
SID Global/
├── README.md                          # Project documentation
├── LICENSE                            # MIT License
├── requirements.txt                   # Python dependencies
├── .gitignore                         # Git ignore file
│
├── job_shop_analysis.ipynb            # Main analysis notebook (AnyLogic results)
├── job_shop_simulation_demo.ipynb     # SimPy simulation demo (pre-AnyLogic validation)
├── test_datasets.py                   # Dataset validation script
│
├── datasets/                          # Multiple scenario datasets
│   ├── README.md                      # Dataset documentation
│   ├── simulation_results_original.csv
│   ├── simulation_results_high_throughput.csv
│   ├── simulation_results_low_cost.csv
│   ├── simulation_results_balanced.csv
│   ├── simulation_results_bottleneck.csv
│   ├── simulation_results_under_resource.csv
│   └── simulation_results_over_resource.csv
│
├── figures/                           # Analysis chart outputs
│   ├── throughput_vs_resources.png
│   ├── resource_utilization.png
│   ├── system_time_analysis.png
│   ├── cost_throughput_tradeoff.png
│   └── bottleneck_analysis.png
│
├── analysis_report.md                 # Auto-generated markdown report
├── README_SIMULATION_DEMO.md          # SimPy demo documentation
├── QUICK_SWITCH_GUIDE.md              # Quick dataset switching guide
├── anylogic.png                       # AnyLogic model visualization
└── anylogic_demo/                     # AnyLogic demonstration materials
    ├── anylogic_model_overview.png    # Static model overview
    └── anylogic_simulation_running.gif # Dynamic simulation demo
```

## 🚀 Quick Start

### Prerequisites

- **AnyLogic** (for simulation modeling) - [Download](https://www.anylogic.com/downloads/)
- **Python 3.8+**
- **Jupyter Notebook** or **JupyterLab**

### Installation

1. **Clone the repository**

```bash
git clone <repository-url>
cd "SID Global"
```

2. **Install Python dependencies**

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install pandas matplotlib seaborn numpy jupyter simpy
```

3. **Run the analysis notebook**

```bash
jupyter notebook job_shop_analysis.ipynb
```

Or using JupyterLab:

```bash
jupyter lab job_shop_analysis.ipynb
```

4. **Execute all cells**

The notebook will automatically:
- Load and analyze simulation data
- Generate 5 types of analysis charts
- Identify bottleneck scenarios
- Generate a markdown report (`analysis_report.md`)

## 📊 Data Format

The CSV files exported from AnyLogic should contain the following columns:

| Column | Description |
|--------|-------------|
| **Scenario** | Scenario name/identifier |
| **Forklift_Count** | Number of forklifts |
| **CNC_Count** | Number of CNC machines |
| **Storage_Capacity** | Storage capacity |
| **Throughput** | Output quantity per unit time (pallets/unit time) |
| **Avg_System_Time** | Average system residence time |
| **CNC_Utilization** | CNC equipment utilization (0-1) |
| **Forklift_Utilization** | Forklift equipment utilization (0-1) |

### Exporting from AnyLogic

To export simulation results from AnyLogic:

1. Run your simulation model in AnyLogic
2. Collect statistics using AnyLogic's built-in statistics objects
3. Export data to CSV using:
   - **Database** object → Export to CSV
   - **Statistics** object → Export functionality
   - Custom Java code → `file()` function
4. Ensure column names match the format above

## 📈 Analysis Features

### 1. Throughput vs Resource Count
Analyzes the impact of CNC and Forklift counts on system throughput

### 2. Resource Utilization Comparison
Compares equipment utilization across scenarios, identifying bottlenecks (>85% utilization)

### 3. Average System Time Analysis
Examines the relationship between system residence time and throughput

### 4. Efficiency vs Cost Trade-off
Cost-benefit analysis to identify optimal resource configurations

### 5. Bottleneck Analysis
Detailed bottleneck identification and visualization

## 🎨 Output Results

After execution, the notebook generates:

1. **Chart Files** (`figures/` directory):
   - High-resolution PNG charts (300 DPI)
   - Publication-ready for reports and presentations

2. **Markdown Report** (`analysis_report.md`):
   - Complete analysis summary
   - Key findings and recommendations
   - Bottleneck scenario tables

## ⚙️ Customization

### Cost Parameters

Modify cost parameters in the "Efficiency vs Cost Trade-off" section:

```python
CNC_COST = 5000      # CNC machine cost
FORKLIFT_COST = 3000  # Forklift cost
```

### Dataset Selection

Switch between different simulation scenarios by modifying the dataset name:

```python
DATASET_NAME = "original"  # Options: original, high_throughput, low_cost, 
                            #          balanced, bottleneck, under_resource, 
                            #          over_resource
df = pd.read_csv(f"datasets/simulation_results_{DATASET_NAME}.csv")
```

## 📚 Available Datasets

The project includes 7 different simulation scenario datasets in the `datasets/` directory:

- **original**: Base scenario (10 configurations)
- **high_throughput**: High-capacity configuration
- **low_cost**: Cost-optimized configuration
- **balanced**: Balanced resource allocation
- **bottleneck**: Clear bottleneck scenarios
- **under_resource**: Resource-constrained scenarios
- **over_resource**: Over-provisioned scenarios

For detailed dataset descriptions, see [datasets/README.md](datasets/README.md)

## 🔬 Two-Tier Analysis Approach

This project demonstrates a **two-tier simulation approach**:

### Tier 1: SimPy Pre-Validation (Optional)
- **File**: `job_shop_simulation_demo.ipynb`
- **Purpose**: Quick validation of assumptions before AnyLogic modeling
- **Benefits**: Fast iteration, concept validation, baseline establishment

### Tier 2: AnyLogic Full Simulation
- **File**: `job_shop_analysis.ipynb`
- **Purpose**: Comprehensive production system analysis
- **Benefits**: Realistic modeling, detailed statistics, production-ready insights

**Why this approach?**
- SimPy models validate logic and identify key bottlenecks quickly
- AnyLogic models provide detailed, realistic simulations
- Python analysis tools extract actionable insights from both

## 🧪 Testing

Validate all datasets:

```bash
python test_datasets.py
```

## 📖 Additional Documentation

- **[AnyLogic Integration Guide](ANYLOGIC_INTEGRATION.md)** ⭐ - Complete guide on AnyLogic model structure, data export, and integration workflow
- [SimPy Simulation Demo](README_SIMULATION_DEMO.md) - Pre-AnyLogic validation model
- [Quick Dataset Switching Guide](QUICK_SWITCH_GUIDE.md) - How to switch between datasets
- [Analysis Report](analysis_report.md) - Example auto-generated report
- [Dataset Documentation](datasets/README.md) - Detailed dataset descriptions

## 💡 Use Cases

- **Production System Optimization**: Identify bottlenecks and optimize resource allocation
- **Cost-Benefit Analysis**: Evaluate trade-offs between efficiency and investment
- **Scenario Planning**: Compare multiple simulation scenarios
- **Performance Benchmarking**: Establish baseline metrics for production systems

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- **Based on**: [AnyLogic Job Shop Tutorial](https://www.anylogic.com/resources/educational-materials/job-shop-tutorial/)
- **Extended with**: Custom scenarios, Python analysis pipeline, and automated reporting
- **Purpose**: Demonstrate ability to learn from tutorials, extend with custom features, and integrate multiple tools

---

## 🎓 Learning Journey

This project demonstrates a complete learning-to-application journey:

1. **Learning Phase**: Started with AnyLogic's official Job Shop Tutorial
2. **Extension Phase**: Added multiple scenarios, parameter variations, and custom configurations
3. **Integration Phase**: Connected AnyLogic results with Python for advanced analysis
4. **Application Phase**: Created automated reports and actionable insights

**Key Highlight**: This project showcases the ability to:
- ✅ Learn from official tutorials and documentation
- ✅ Extend tutorial examples with custom features
- ✅ Integrate **AnyLogic** (industry-standard simulation software) with **Python** (powerful data analysis ecosystem)
- ✅ Create end-to-end workflows from simulation to insights
