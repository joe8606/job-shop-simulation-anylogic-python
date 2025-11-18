# AnyLogic Integration Guide

## 🎯 Project Origin

This project is an **extension of the AnyLogic Job Shop Tutorial**, demonstrating the ability to:
1. **Design simulations in AnyLogic** - Building upon the official tutorial
2. **Extend to Python analysis** - Creating a complete data analysis pipeline
3. **Apply real-world insights** - Transforming simulation results into actionable decisions

## 📚 Based on AnyLogic Job Shop Tutorial

The foundation of this project comes from AnyLogic's official Job Shop Tutorial, which covers:
- Discrete event simulation modeling
- Resource management (CNC machines, forklifts)
- Material flow (raw materials → storage → processing → finished goods)
- Statistics collection and analysis

### What We Extended

| Tutorial Component | Our Extension |
|-------------------|---------------|
| Basic simulation model | Multiple scenario configurations |
| Built-in AnyLogic charts | Advanced Python visualizations |
| Single scenario analysis | 7 different scenario datasets |
| Manual result interpretation | Automated analysis reports |
| AnyLogic-only workflow | Integrated AnyLogic → Python pipeline |

## 🏗️ AnyLogic Model Structure

### Core Components

1. **Source** - Raw material entry point
2. **Storage** - Material storage with capacity constraints
3. **Forklift Resources** - Material transportation
4. **CNC Machines** - Processing stations
5. **Sink** - Finished goods exit

### Key Parameters

- **Forklift_Count**: Number of forklift resources
- **CNC_Count**: Number of CNC machine resources
- **Storage_Capacity**: Maximum storage capacity
- **Processing Time**: Variable processing times per job

### Statistics Collected

The AnyLogic model collects:
- **Throughput**: Pallets per unit time
- **Avg_System_Time**: Average time in system
- **CNC_Utilization**: CNC machine utilization percentage
- **Forklift_Utilization**: Forklift utilization percentage

## 📊 Data Export from AnyLogic

### Method 1: Using Database Object

1. Add a **Database** object to your AnyLogic model
2. Create a table with columns matching the required format:
   ```
   Scenario, Forklift_Count, CNC_Count, Storage_Capacity, 
   Throughput, Avg_System_Time, CNC_Utilization, Forklift_Utilization
   ```
3. Use `insertInto()` function to record data:
   ```java
   database.insertInto("simulation_results")
       .values(scenarioName, forkliftCount, cncCount, storageCapacity,
               throughput, avgSystemTime, cncUtilization, forkliftUtilization)
       .execute();
   ```
4. Export to CSV: Right-click Database → Export → CSV

### Method 2: Using Statistics Object

1. Add **Statistics** objects for each metric
2. Collect statistics during simulation run
3. Export statistics after simulation:
   ```java
   // In Main agent's action code
   statisticsCNCUtilization.exportToCSV("cnc_utilization.csv");
   statisticsThroughput.exportToCSV("throughput.csv");
   ```
4. Combine exported files in Python

### Method 3: Direct CSV Writing

1. Use AnyLogic's `file()` function:
   ```java
   File file = new File("simulation_results.csv");
   PrintWriter writer = new PrintWriter(new FileWriter(file, true));
   writer.println(String.format("%s,%d,%d,%d,%.2f,%.2f,%.2f,%.2f",
       scenarioName, forkliftCount, cncCount, storageCapacity,
       throughput, avgSystemTime, cncUtilization, forkliftUtilization));
   writer.close();
   ```

## 🔄 Complete Workflow

```
┌─────────────────────────────────────────────────────────────┐
│  Step 1: AnyLogic Job Shop Tutorial                         │
│  - Learn basic job shop modeling                            │
│  - Understand resource management                           │
│  - Collect basic statistics                                 │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│  Step 2: Extend the Tutorial Model                          │
│  - Add multiple scenario configurations                     │
│  - Parameterize resource counts                             │
│  - Create experiment framework                              │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│  Step 3: Run Multiple Scenarios                             │
│  - Original configuration                                   │
│  - High throughput scenarios                                │
│  - Low cost scenarios                                       │
│  - Bottleneck scenarios                                     │
│  - etc.                                                     │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│  Step 4: Export Results to CSV                             │
│  - Use Database, Statistics, or File objects               │
│  - Ensure proper column formatting                         │
│  - Save to datasets/ directory                             │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│  Step 5: Python Analysis                                    │
│  - Load CSV data with pandas                                │
│  - Generate advanced visualizations                        │
│  - Identify bottlenecks                                     │
│  - Create automated reports                                │
└─────────────────────────────────────────────────────────────┘
```

## 🎨 Visualizing the AnyLogic Model

### Demo Materials Included

This project includes visual demonstrations of the AnyLogic model:

1. **Model Overview** (`anylogic_demo/anylogic_model_overview.png`)
   - Static screenshot showing full model layout
   - All components visible (Source, Storage, CNC, Forklift, Sink)
   - Resource pools and material flow paths

2. **Simulation Running** (`anylogic_demo/anylogic_simulation_running.gif`)
   - Dynamic GIF showing the simulation in action
   - Captured from AnyLogic Personal Learning Edition
   - Demonstrates real-time simulation execution
   - Shows material flow and resource utilization

### Additional Screenshots You Can Add

1. **Statistics Dashboard**
   - Real-time charts during simulation
   - Utilization graphs
   - Throughput metrics

2. **Experiment Setup**
   - Parameter variations
   - Scenario configurations
   - Batch run settings

### Creating Additional Demo Materials

#### Option 1: More Static Screenshots
- Take high-resolution screenshots of different views
- Annotate key components
- Save to `anylogic_demo/` directory

#### Option 2: Screen Recording
- Record a short video (30-60 seconds) showing:
  - Model running
  - Statistics updating
  - Resource utilization in real-time
- Convert to GIF for GitHub display

#### Option 3: Interactive Demo
- Use AnyLogic Cloud to publish the model
- Share link in README
- Allows viewers to interact with the model

## 📝 Example: Scenario Configuration

### In AnyLogic Model

```java
// Main agent parameters
int forkliftCount = 3;
int cncCount = 2;
int storageCapacity = 100;

// Scenario name
String scenarioName = "Base";

// Run simulation
root.run();

// Collect results
double throughput = statisticsThroughput.mean();
double avgSystemTime = statisticsSystemTime.mean();
double cncUtilization = resourceCNC.utilization();
double forkliftUtilization = resourceForklift.utilization();

// Export to CSV
exportResults(scenarioName, forkliftCount, cncCount, storageCapacity,
              throughput, avgSystemTime, cncUtilization, forkliftUtilization);
```

### Resulting CSV Format

```csv
Scenario,Forklift_Count,CNC_Count,Storage_Capacity,Throughput,Avg_System_Time,CNC_Utilization,Forklift_Utilization
Base,3,2,100,125.0,178.9,0.89,0.41
A,4,3,120,159.0,145.2,0.92,0.47
B,3,3,100,172.0,132.5,0.88,0.52
...
```

## 🚀 Demonstrating Your Skills

This project showcases:

### 1. **AnyLogic Proficiency**
- ✅ Ability to build discrete event simulation models
- ✅ Understanding of resource management
- ✅ Knowledge of statistics collection
- ✅ Experience with parameter variation

### 2. **Python Data Analysis**
- ✅ Data manipulation with pandas
- ✅ Advanced visualization with matplotlib/seaborn
- ✅ Statistical analysis
- ✅ Automated report generation

### 3. **Integration Skills**
- ✅ Connecting simulation tools with analysis tools
- ✅ Creating end-to-end workflows
- ✅ Transforming raw data into insights

### 4. **Problem-Solving**
- ✅ Extending tutorial examples to real applications
- ✅ Identifying bottlenecks and optimization opportunities
- ✅ Making data-driven decisions

## 💡 Tips for Presentation

1. **Start with the Tutorial**: Mention that you started with AnyLogic's Job Shop Tutorial
2. **Show the Extension**: Highlight what you added beyond the tutorial
3. **Demonstrate Integration**: Show how AnyLogic results flow into Python
4. **Highlight Insights**: Emphasize the actionable insights generated
5. **Show Impact**: Explain how this approach solves real problems

## 📚 References

- [AnyLogic Job Shop Tutorial](https://www.anylogic.com/resources/educational-materials/job-shop-tutorial/)
- [AnyLogic Documentation](https://help.anylogic.com/)
- [AnyLogic Learning Resources](https://www.anylogic.com/learn/)

---

**Key Message**: This project demonstrates the ability to learn from tutorials, extend them with custom features, and integrate multiple tools to create a complete solution.



