# Complex System Dynamics Simulator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![NumPy](https://img.shields.io/badge/NumPy-1.21%2B-orange)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.4%2B-green)
![Pandas](https://img.shields.io/badge/Pandas-1.3%2B-red)
![NetworkX](https://img.shields.io/badge/NetworkX-2.6%2B-purple)
![License](https://img.shields.io/badge/License-MIT-yellow)

A Python framework for modeling damage accumulation, phase transitions, and collapse thresholds in complex adaptive systems.

## System Architecture Diagram

```mermaid
graph TB
    subgraph "System Nodes"
        HC[Healthcare]
        CT[Courts]
        MD[Media]
        EL[Elections]
        ED[Education]
        EC[Economy]
        DM[Democracy]
        IN[Infrastructure]
        IF[Information]
        ST[Social Trust]
    end

    subgraph "State Transitions"
        H[Healthy >80%]
        S[Stressed 60-80%]
        F[Fragile 40-60%]
        FL[Failing 20-40%]
        FD[Failed <20%]
    end

    HC --> EC
    ED --> EC
    EC --> IN
    CT --> DM
    EL --> DM
    MD --> DM
    MD --> IF
    ED --> IF
    DM --> ST
    IF --> ST
    EC --> ST

    H --> S
    S --> F
    F --> FL
    FL --> FD

    style HC fill:#2ecc71
    style CT fill:#2ecc71
    style MD fill:#f39c12
    style EL fill:#f39c12
    style ED fill:#e67e22
    style EC fill:#e67e22
    style DM fill:#e74c3c
    style IN fill:#e74c3c
    style IF fill:#c0392b
    style ST fill:#c0392b
```

## Phase Transition Dynamics

```mermaid
graph LR
    subgraph "Damage Accumulation"
        D0[0% Stable] -->|20%| D1[Stress Onset]
        D1 -->|35%| D2[Adaptation Failure]
        D2 -->|50%| D3[Critical Mass]
        D3 -->|65%| D4[Cascade Point]
        D4 -->|80%| D5[System Collapse]
    end

    subgraph "Recovery Cost"
        R1[Linear Cost] -->|<30%| R1
        R1 -->|30-50%| R2[Polynomial Cost]
        R2 -->|>50%| R3[Exponential Cost]
    end

    D0 -.-> R1
    D1 -.-> R1
    D2 -.-> R2
    D3 -.-> R3
    D4 -.-> R3
    D5 -.-> R3

    style D0 fill:#2ecc71
    style D1 fill:#f39c12
    style D2 fill:#e67e22
    style D3 fill:#e74c3c
    style D4 fill:#c0392b
    style D5 fill:#7f1e1e
```

## Core Concepts

This simulator models:
- **Damage Accumulation**: Non-linear damage propagation through interconnected nodes
- **Phase Transitions**: Critical thresholds where system behavior changes qualitatively
- **Recovery Dynamics**: Exponentially increasing recovery costs past critical mass
- **Cascading Failures**: Probabilistic damage propagation through dependencies
- **Hysteresis Effects**: Systems don't recover as easily as they degrade

## Key Insight

The model implements the principle that complex systems have mathematical thresholds beyond which recovery becomes exponentially expensive or impossible. This is not a political opinion but a universal property of complex systems.

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```bash
# Run baseline scenario
python simulation_runner.py --scenario baseline --visualize

# Test democracy at inflection point
python analysis_runner.py

# List available scenarios
python simulation_runner.py --list-scenarios

# Run Monte Carlo simulation
python simulation_runner.py --scenario pandemic --monte-carlo 100

# Find critical thresholds
python simulation_runner.py --thresholds

# Compare all system types
python analysis_runner.py
```

## Usage Examples

### Basic Simulation

```python
from system_model import ComplexSystem
from phase_transitions import ThresholdDynamics
from visualizer import SystemVisualizer

# Create system
system = ComplexSystem()

# Apply damage event
system.propagate_damage("healthcare", 20)

# Run simulation
for step in range(100):
    system.step()
    print(f"Step {step}: Damage {system.global_damage_ratio:.1%}")

# Check warnings
warnings = system.get_early_warnings()
for warning in warnings:
    print(warning)

# Visualize
viz = SystemVisualizer()
viz.plot_system_network(system)
viz.plot_trajectory(system.history)
```

### Custom Configuration

```python
from config_manager import ConfigurationManager, ScenarioConfig

# Create custom configuration
config = ConfigurationManager()

# Add custom node
config.add_node(
    name="new_institution",
    capacity=100,
    recovery_rate=0.1,
    vulnerability=1.2,
    dependencies=["economy", "democracy"]
)

# Create custom scenario
scenario = config.create_scenario(
    name="custom_crisis",
    description="User-defined crisis scenario",
    duration=150,
    events={
        "healthcare": {0: 30, 20: 20},
        "economy": {10: 25}
    }
)

# Save configuration
config.save_config("my_config.json")
config.save_scenario(scenario)
```

### Counterfactual Analysis

```python
from simulation_runner import SimulationRunner

runner = SimulationRunner()

# Define alternative scenarios
alternatives = [
    {
        "name": "early_intervention",
        "events": {"healthcare": {0: 10}},  # Less initial damage
        "node_mods": {"healthcare": {"recovery_rate": 0.2}}
    },
    {
        "name": "resilient_system",
        "node_mods": {"all": {"vulnerability": 0.7}}
    }
]

# Run analysis
results = runner.run_counterfactuals("pandemic", alternatives)

for result in results:
    print(f"{result['name']}: Final damage {result['result']['final_damage']:.1%}")
```

## System Architecture

### Nodes (Subsystems)
- Healthcare
- Courts
- Media
- Elections
- Education
- Economy
- Democracy
- Infrastructure
- Information
- Social Trust

Each node has:
- **Capacity**: Maximum functioning level
- **Damage**: Current damage level
- **Recovery Rate**: Natural healing rate
- **Vulnerability**: Damage susceptibility
- **Dependencies**: Connected nodes

### States
- **Healthy**: >80% capacity
- **Stressed**: 60-80% capacity
- **Fragile**: 40-60% capacity
- **Failing**: 20-40% capacity
- **Failed**: <20% capacity

### Phase Transitions
1. **Stress Onset** (20% damage): System shows stress signals
2. **Adaptation Failure** (35%): Normal mechanisms fail
3. **Critical Transition** (50%): Recovery costs explode
4. **Cascade Point** (65%): Self-sustaining failures
5. **Collapse** (80%): Recovery may be impossible

## Available Scenarios

### Original Scenarios
- **baseline**: Normal evolution with minor random shocks
- **pandemic**: Health crisis with cascading effects
- **financial_crisis**: Economic collapse scenario
- **information_war**: Disinformation and epistemic breakdown
- **institutional_decay**: Gradual erosion of institutions
- **compound_crisis**: Multiple simultaneous crises
- **recovery_test**: Test system recovery capacity
- **tipping_point**: Push system to critical threshold

### Extended Real-World Scenarios

#### Democracy Stress Test 2024
Tests American democracy at current inflection point with realistic parameters:
- Initial damage based on observable metrics (trust polls, polarization indices)
- Information/social trust vulnerability set high, recovery near-zero
- Models whether system has crossed critical 50% threshold

#### Climate Cascade
Models climate tipping points and their interactions:
- Arctic ice → permafrost → methane → accelerated warming
- Amazon dieback → rainfall patterns → agricultural collapse
- Coral death → food systems → human migration

#### Corporate Death Spiral
Tech company facing cascading failures:
- Customer trust breach → talent exodus → innovation collapse
- Investor confidence → revenue → ability to recover
- Models how companies become "un-saveable"

#### Financial Contagion (2008-style)
Banking system cascade:
- Interbank trust freeze → liquidity crisis → credit crunch
- Models why small triggers cause system-wide collapse

#### Ecosystem Collapse
Natural system degradation:
- Apex predator loss → herbivore explosion → vegetation loss → soil death
- Pollinator collapse → crop failure → starvation feedback

#### Burnout Cascade
Individual mental health system:
- Sleep → cognition → performance → stress → sleep
- Models why burnout becomes self-reinforcing

## User Customization

All parameters are user-updatable through JSON/YAML configuration files:

```json
{
  "nodes": [
    {
      "name": "custom_node",
      "capacity": 100,
      "recovery_rate": 0.1,
      "vulnerability": 1.0,
      "dependencies": ["node1", "node2"]
    }
  ],
  "simulation": {
    "default_steps": 100,
    "damage_propagation_factor": 0.3,
    "cascade_threshold": 0.6
  }
}
```

## Mathematical Foundation

The model implements:
- **Percolation Theory**: Network fragmentation at ~40% node failure
- **Phase Transitions**: Non-linear state changes at critical thresholds
- **Exponential Recovery Costs**: `cost = base * exp(k * excess_damage)` past 50%
- **Markov Chains**: State transition probabilities based on damage
- **Hysteresis**: Recovery lag and state "stickiness"

## Output

The simulator generates:
- Network visualizations showing node states and connections
- Trajectory plots of damage accumulation over time
- Phase diagrams showing transition regions
- Recovery cost curves
- Early warning indicators
- Monte Carlo uncertainty analysis

## Theory References

This implementation is based on:
- Complex Systems Theory
- Percolation Theory
- Critical Transitions in Nature and Society
- Network Science
- Resilience Theory

The "Rule of 9s" analogy from medical triage applies: systems can tolerate damage up to a point, after which survival probability drops non-linearly.