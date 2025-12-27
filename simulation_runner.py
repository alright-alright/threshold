#!/usr/bin/env python3
"""
Simulation Runner
Main interface for running system dynamics simulations and counterfactual analyses
"""

import argparse
import json
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import numpy as np
from datetime import datetime
import pandas as pd

from system_model import ComplexSystem, SystemState
from phase_transitions import ThresholdDynamics, MarkovTransitions
from visualizer import SystemVisualizer
from config_manager import ConfigurationManager, ScenarioConfig


class SimulationRunner:
    """Run and analyze complex system simulations"""

    def __init__(self, config_path: Optional[str] = None):
        self.config_manager = ConfigurationManager()
        if config_path:
            self.config_manager.load_config(config_path)

        self.threshold_dynamics = ThresholdDynamics()
        self.markov = MarkovTransitions()
        self.visualizer = SystemVisualizer()
        self.results = []

    def run_scenario(self, scenario_name: str, visualize: bool = True,
                    save_results: bool = True) -> Dict:
        """Run a specific scenario"""
        if scenario_name not in self.config_manager.scenarios:
            raise ValueError(f"Scenario {scenario_name} not found")

        scenario = self.config_manager.scenarios[scenario_name]
        print(f"\n{'='*60}")
        print(f"Running Scenario: {scenario.name}")
        print(f"Description: {scenario.description}")
        print(f"Duration: {scenario.duration} steps")
        print(f"{'='*60}\n")

        # Initialize system
        system = ComplexSystem()

        # Apply initial damages if specified
        if scenario.initial_damages:
            for node_name, damage in scenario.initial_damages.items():
                if node_name in system.nodes:
                    system.nodes[node_name].damage = damage

        # Apply node modifications
        if scenario.node_modifications:
            for node_name, mods in scenario.node_modifications.items():
                if node_name == "all":
                    for node in system.nodes.values():
                        for attr, value in mods.items():
                            setattr(node, attr, value)
                elif node_name in system.nodes:
                    for attr, value in mods.items():
                        setattr(system.nodes[node_name], attr, value)

        # Run simulation
        for step in range(scenario.duration):
            # Scheduled events
            events = {}
            if scenario.events:
                for node_name, event_schedule in scenario.events.items():
                    if step in event_schedule:
                        events[node_name] = event_schedule[step]

            # Random shocks
            if scenario.random_shocks and np.random.random() < scenario.shock_probability:
                shock_node = np.random.choice(list(system.nodes.keys()))
                shock_magnitude = np.random.uniform(*scenario.shock_magnitude_range)
                events[shock_node] = events.get(shock_node, 0) + shock_magnitude
                print(f"  Step {step}: Random shock to {shock_node} ({shock_magnitude:.1f})")

            system.step(events)

            # Check for warnings
            warnings = system.get_early_warnings()
            if warnings and step % 10 == 0:
                print(f"  Step {step} warnings: {warnings[0]}")

            # Check for phase transitions
            phase = self.threshold_dynamics.get_current_phase(system.global_damage_ratio)
            if step > 0:
                prev_phase = self.threshold_dynamics.get_current_phase(
                    system.history[-2]['global_damage'] if len(system.history) > 1 else 0
                )
                if phase.name != prev_phase.name:
                    print(f"  Step {step}: PHASE TRANSITION -> {phase.name}")

        # Compile results
        result = {
            "scenario": scenario_name,
            "final_state": system.system_state.value,
            "final_damage": system.global_damage_ratio,
            "recovery_cost": system.get_recovery_cost(),
            "warnings": system.get_early_warnings(),
            "trajectory": system.history,
            "node_damages": {name: node.damage for name, node in system.nodes.items()},
            "failed_nodes": [name for name, node in system.nodes.items()
                           if node.state == SystemState.FAILED]
        }

        # Visualize if requested
        if visualize:
            self.visualizer.plot_system_network(system,
                save_path=f"output/{scenario_name}_network.png")
            self.visualizer.plot_trajectory(system.history,
                save_path=f"output/{scenario_name}_trajectory.png")

        # Save results if requested
        if save_results:
            self._save_results(result, scenario_name)

        self.results.append(result)
        self._print_summary(result)

        return result

    def run_counterfactuals(self, base_scenario: str,
                          alternatives: List[Dict]) -> List[Dict]:
        """Run counterfactual analyses"""
        print(f"\n{'='*60}")
        print(f"Running Counterfactual Analysis")
        print(f"Base scenario: {base_scenario}")
        print(f"Alternatives: {len(alternatives)}")
        print(f"{'='*60}\n")

        results = []

        # Run base scenario
        base_result = self.run_scenario(base_scenario, visualize=False)
        results.append({"name": "base", "result": base_result})

        # Run alternatives
        system = ComplexSystem()
        for i, alt in enumerate(alternatives):
            print(f"\nCounterfactual {i+1}: {alt.get('name', 'unnamed')}")
            cf_result = system.run_counterfactual(alt, steps=50)
            results.append({
                "name": alt.get('name', f'alt_{i}'),
                "result": cf_result,
                "delta_damage": cf_result['final_damage'] - base_result['final_damage'],
                "delta_cost": cf_result['recovery_cost'] - base_result['recovery_cost']
            })

            print(f"  Final damage: {cf_result['final_damage']:.1%}")
            print(f"  Delta from base: {results[-1]['delta_damage']:.1%}")

        return results

    def sensitivity_analysis(self, parameter_ranges: Dict) -> pd.DataFrame:
        """Perform sensitivity analysis on system parameters"""
        print(f"\n{'='*60}")
        print("Running Sensitivity Analysis")
        print(f"{'='*60}\n")

        results = []

        for param_name, values in parameter_ranges.items():
            print(f"Testing {param_name}: {values}")

            for value in values:
                # Create modified config
                system = ComplexSystem()

                # Apply parameter modification
                if "." in param_name:  # Node-specific parameter
                    node_name, attr = param_name.split(".")
                    if node_name in system.nodes:
                        setattr(system.nodes[node_name], attr, value)
                else:  # Global parameter
                    if param_name == "damage_propagation":
                        pass  # Would modify propagation logic

                # Run simulation
                for _ in range(50):
                    system.step()

                results.append({
                    "parameter": param_name,
                    "value": value,
                    "final_damage": system.global_damage_ratio,
                    "recovery_cost": system.get_recovery_cost(),
                    "failed_nodes": len([n for n in system.nodes.values()
                                        if n.state == SystemState.FAILED])
                })

        df = pd.DataFrame(results)
        return df

    def find_critical_thresholds(self) -> Dict:
        """Identify critical system thresholds"""
        print(f"\n{'='*60}")
        print("Finding Critical Thresholds")
        print(f"{'='*60}\n")

        thresholds = {}

        # Test different damage rates
        for damage_rate in [5, 10, 15, 20]:
            system = ComplexSystem()

            # Find tipping point for each critical node
            for node_name in ["healthcare", "economy", "democracy"]:
                tipping = system.find_tipping_point(node_name, damage_rate)
                if tipping:
                    thresholds[f"{node_name}_{damage_rate}"] = tipping
                    print(f"  {node_name} @ {damage_rate} damage: "
                         f"tipping point at step {tipping}")

        return thresholds

    def monte_carlo_simulation(self, scenario_name: str,
                              runs: int = 100) -> Dict:
        """Run Monte Carlo simulation for uncertainty analysis"""
        print(f"\n{'='*60}")
        print(f"Running Monte Carlo Simulation")
        print(f"Scenario: {scenario_name}, Runs: {runs}")
        print(f"{'='*60}\n")

        outcomes = []
        scenario = self.config_manager.scenarios[scenario_name]

        for run in range(runs):
            if run % 20 == 0:
                print(f"  Run {run}/{runs}")

            system = ComplexSystem()

            # Add random variations
            for node in system.nodes.values():
                node.vulnerability *= np.random.uniform(0.8, 1.2)
                node.recovery_rate *= np.random.uniform(0.9, 1.1)

            # Run scenario with random shocks
            for step in range(scenario.duration):
                events = {}

                # Random shocks
                if np.random.random() < 0.05:
                    shock_node = np.random.choice(list(system.nodes.keys()))
                    events[shock_node] = np.random.uniform(5, 15)

                system.step(events)

            outcomes.append({
                "run": run,
                "final_damage": system.global_damage_ratio,
                "final_state": system.system_state.value,
                "recovery_cost": system.get_recovery_cost()
            })

        # Analyze outcomes
        damages = [o['final_damage'] for o in outcomes]
        costs = [o['recovery_cost'] for o in outcomes]

        analysis = {
            "mean_damage": np.mean(damages),
            "std_damage": np.std(damages),
            "p95_damage": np.percentile(damages, 95),
            "mean_cost": np.mean(costs),
            "collapse_probability": sum(1 for o in outcomes
                                      if o['final_state'] == 'failed') / runs,
            "outcomes": outcomes
        }

        print(f"\n  Results:")
        print(f"    Mean damage: {analysis['mean_damage']:.1%}")
        print(f"    95th percentile: {analysis['p95_damage']:.1%}")
        print(f"    Collapse probability: {analysis['collapse_probability']:.1%}")

        return analysis

    def _print_summary(self, result: Dict):
        """Print simulation summary"""
        print(f"\n{'='*60}")
        print("SIMULATION SUMMARY")
        print(f"{'='*60}")
        print(f"Final System State: {result['final_state']}")
        print(f"Global Damage: {result['final_damage']:.1%}")
        print(f"Recovery Cost: ${result['recovery_cost']:.0f}")

        if result['failed_nodes']:
            print(f"Failed Nodes: {', '.join(result['failed_nodes'])}")

        if result['warnings']:
            print(f"\nWarnings:")
            for warning in result['warnings']:
                print(f"  - {warning}")

        print(f"{'='*60}\n")

    def _save_results(self, result: Dict, scenario_name: str):
        """Save simulation results"""
        output_dir = Path("output")
        output_dir.mkdir(exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = output_dir / f"{scenario_name}_{timestamp}.json"

        # Remove non-serializable data
        save_data = {
            "scenario": result['scenario'],
            "final_state": result['final_state'],
            "final_damage": result['final_damage'],
            "recovery_cost": result['recovery_cost'],
            "warnings": result['warnings'],
            "node_damages": result['node_damages'],
            "failed_nodes": result['failed_nodes'],
            "trajectory_length": len(result['trajectory'])
        }

        with open(filename, 'w') as f:
            json.dump(save_data, f, indent=2)

        print(f"Results saved to {filename}")


def main():
    """Command-line interface"""
    parser = argparse.ArgumentParser(
        description="Complex System Dynamics Simulator")

    parser.add_argument("--scenario", "-s", type=str,
                       default="baseline",
                       help="Scenario to run")
    parser.add_argument("--config", "-c", type=str,
                       help="Configuration file path")
    parser.add_argument("--visualize", "-v", action="store_true",
                       help="Generate visualizations")
    parser.add_argument("--monte-carlo", "-m", type=int,
                       help="Run Monte Carlo simulation with N iterations")
    parser.add_argument("--counterfactual", "-cf", action="store_true",
                       help="Run counterfactual analysis")
    parser.add_argument("--sensitivity", action="store_true",
                       help="Run sensitivity analysis")
    parser.add_argument("--thresholds", action="store_true",
                       help="Find critical thresholds")
    parser.add_argument("--list-scenarios", "-l", action="store_true",
                       help="List available scenarios")

    args = parser.parse_args()

    runner = SimulationRunner(args.config)

    if args.list_scenarios:
        print("\nAvailable Scenarios:")
        for name, scenario in runner.config_manager.scenarios.items():
            print(f"  {name}: {scenario.description}")
        return

    if args.monte_carlo:
        runner.monte_carlo_simulation(args.scenario, runs=args.monte_carlo)

    elif args.counterfactual:
        # Example counterfactuals
        alternatives = [
            {
                "name": "increased_recovery",
                "node_mods": {"healthcare": {"recovery_rate": 0.2}},
                "events": {}
            },
            {
                "name": "reduced_vulnerability",
                "node_mods": {"all": {"vulnerability": 0.8}},
                "events": {}
            }
        ]
        runner.run_counterfactuals(args.scenario, alternatives)

    elif args.sensitivity:
        params = {
            "healthcare.vulnerability": [0.5, 1.0, 1.5, 2.0],
            "economy.recovery_rate": [0.05, 0.1, 0.15, 0.2]
        }
        df = runner.sensitivity_analysis(params)
        print(df)

    elif args.thresholds:
        runner.find_critical_thresholds()

    else:
        runner.run_scenario(args.scenario, visualize=args.visualize)


if __name__ == "__main__":
    main()