# Job Shop Simulation Analysis Report

## Executive Summary

This report analyzes 10 simulation scenarios for a job shop production system, evaluating throughput, system time, resource utilization, and cost-efficiency trade-offs.

## Key Findings

### 1. Throughput Performance
- **Maximum Throughput**: 198.0 pallets/unit time (Scenario: I)
- **Average Throughput**: 161.5 pallets/unit time
- **Throughput Range**: 125.0 - 198.0 pallets/unit time

### 2. System Time Analysis
- **Minimum System Time**: 125.4 (Scenario: I)
- **Average System Time**: 149.3
- **System Time Range**: 125.4 - 178.9

### 3. Resource Utilization
- **CNC Utilization**:
  - Highest: 95.00% (Scenario: H)
  - Average: 87.50%
  - Bottleneck scenarios (>85%): 7

- **Forklift Utilization**:
  - Average: 53.80%
  - Underutilized scenarios (<50%): 3

### 4. Cost-Efficiency Trade-offs
- **Best Efficiency Scenario**: H (Efficiency: 0.006762)
- **Lowest Cost per Pallet**: 147.89 (Scenario: H)

## Bottleneck Analysis

### CNC Bottleneck
7 scenario(s) exhibit CNC utilization above 85%, indicating potential bottlenecks:

| Scenario | CNC Count | CNC Utilization | Throughput |
|----------|-----------|------------------|------------|
| Base | 2 | 89.00% | 125.0 |
| B | 3 | 92.00% | 159.0 |
| E | 4 | 88.00% | 172.0 |
| F | 4 | 91.00% | 185.0 |
| G | 3 | 87.00% | 178.0 |
| H | 3 | 95.00% | 142.0 |
| I | 5 | 89.00% | 198.0 |

### Forklift Underutilization

3 scenario(s) show forklift utilization below 50%, indicating potential over-provisioning:

| Scenario | Forklift Count | Forklift Utilization | Throughput |
|----------|----------------|----------------------|------------|
| Base | 3 | 41.00% | 125.0 |
| B | 3 | 47.00% | 159.0 |
| H | 2 | 38.00% | 142.0 |

## Recommendations

1. **CNC Bottleneck**: Consider increasing CNC count or optimizing production scheduling to reduce utilization above 85%.

2. **Forklift Over-provisioning**: Consider reducing forklift count in scenarios with utilization below 50% to improve cost efficiency.

3. **Optimal Configuration**:
   - For maximum throughput: Scenario I
   - For best efficiency: Scenario H
   - For minimum system time: Scenario I

## Visualizations

All charts have been saved to the `figures/` directory:
- `throughput_vs_resources.png`: Resource count effects on throughput
- `resource_utilization.png`: Utilization comparison across scenarios
- `system_time_analysis.png`: System time analysis
- `cost_throughput_tradeoff.png`: Cost vs throughput trade-off
- `bottleneck_analysis.png`: Bottleneck identification
