"""
Configuration Manager
User-updatable system parameters and scenario definitions
"""

import json
import yaml
from typing import Dict, List, Optional, Any
from pathlib import Path
from dataclasses import dataclass, asdict
import copy


@dataclass
class ScenarioConfig:
    """Configuration for a simulation scenario"""
    name: str
    description: str
    duration: int = 100
    events: Dict[str, Dict[int, float]] = None
    node_modifications: Dict[str, Dict[str, Any]] = None
    initial_damages: Dict[str, float] = None
    random_shocks: bool = False
    shock_probability: float = 0.05
    shock_magnitude_range: tuple = (5, 20)

    def to_dict(self) -> Dict:
        return asdict(self)


class ConfigurationManager:
    """Manage system configurations and scenarios"""

    def __init__(self, config_dir: str = "configs"):
        self.config_dir = Path(config_dir)
        self.config_dir.mkdir(exist_ok=True)
        self.current_config = self.get_default_config()
        self.scenarios = {}
        self._initialize_default_scenarios()

    def get_default_config(self) -> Dict:
        """Default system configuration"""
        return {
            "system": {
                "name": "American Institutional System",
                "description": "Complex adaptive system model of interconnected institutions",
                "time_resolution": "months",
                "critical_threshold": 0.5,
                "percolation_threshold": 0.4
            },
            "nodes": [
                {
                    "name": "healthcare",
                    "capacity": 100.0,
                    "recovery_rate": 0.08,
                    "vulnerability": 1.2,
                    "dependencies": ["economy", "education"],
                    "description": "Healthcare system and public health infrastructure"
                },
                {
                    "name": "courts",
                    "capacity": 100.0,
                    "recovery_rate": 0.05,
                    "vulnerability": 0.8,
                    "dependencies": ["democracy", "information"],
                    "description": "Judicial system and rule of law"
                },
                {
                    "name": "media",
                    "capacity": 100.0,
                    "recovery_rate": 0.15,
                    "vulnerability": 1.5,
                    "dependencies": ["democracy", "economy"],
                    "description": "News media and information distribution"
                },
                {
                    "name": "elections",
                    "capacity": 100.0,
                    "recovery_rate": 0.03,
                    "vulnerability": 1.0,
                    "dependencies": ["courts", "media", "information"],
                    "description": "Electoral systems and democratic processes"
                },
                {
                    "name": "education",
                    "capacity": 100.0,
                    "recovery_rate": 0.04,
                    "vulnerability": 1.1,
                    "dependencies": ["economy", "healthcare"],
                    "description": "Educational institutions and human capital development"
                },
                {
                    "name": "economy",
                    "capacity": 100.0,
                    "recovery_rate": 0.12,
                    "vulnerability": 1.3,
                    "dependencies": ["healthcare", "education", "infrastructure"],
                    "description": "Economic systems and financial stability"
                },
                {
                    "name": "democracy",
                    "capacity": 100.0,
                    "recovery_rate": 0.02,
                    "vulnerability": 0.9,
                    "dependencies": ["courts", "elections", "media"],
                    "description": "Democratic norms and civic institutions"
                },
                {
                    "name": "infrastructure",
                    "capacity": 100.0,
                    "recovery_rate": 0.06,
                    "vulnerability": 1.0,
                    "dependencies": ["economy"],
                    "description": "Physical and digital infrastructure"
                },
                {
                    "name": "information",
                    "capacity": 100.0,
                    "recovery_rate": 0.10,
                    "vulnerability": 1.4,
                    "dependencies": ["media", "education"],
                    "description": "Information integrity and epistemic commons"
                },
                {
                    "name": "social_trust",
                    "capacity": 100.0,
                    "recovery_rate": 0.01,
                    "vulnerability": 1.5,
                    "dependencies": ["democracy", "information", "economy"],
                    "description": "Social cohesion and institutional trust"
                }
            ],
            "simulation": {
                "default_steps": 100,
                "damage_propagation_factor": 0.3,
                "cascade_threshold": 0.6,
                "recovery_cost_model": "exponential",
                "hysteresis_enabled": True,
                "random_seed": None
            }
        }

    def _initialize_default_scenarios(self):
        """Create default simulation scenarios"""
        self.scenarios = {
            "baseline": ScenarioConfig(
                name="baseline",
                description="Normal system evolution without major shocks",
                duration=100,
                random_shocks=True,
                shock_probability=0.02,
                shock_magnitude_range=(2, 8)
            ),

            "pandemic": ScenarioConfig(
                name="pandemic",
                description="Major health crisis with cascading effects",
                duration=150,
                events={
                    "healthcare": {0: 30, 10: 20, 20: 15},
                    "economy": {5: 25, 15: 20},
                    "education": {3: 15, 8: 10}
                },
                node_modifications={
                    "healthcare": {"vulnerability": 1.5},
                    "economy": {"recovery_rate": 0.06}
                }
            ),

            "financial_crisis": ScenarioConfig(
                name="financial_crisis",
                description="Economic collapse scenario",
                duration=120,
                events={
                    "economy": {0: 40, 5: 30, 10: 20},
                    "infrastructure": {10: 15},
                    "social_trust": {15: 25, 25: 20}
                },
                node_modifications={
                    "economy": {"vulnerability": 2.0, "recovery_rate": 0.05}
                }
            ),

            "information_war": ScenarioConfig(
                name="information_war",
                description="Disinformation and epistemic breakdown",
                duration=100,
                events={
                    "information": {0: 25, 10: 20, 20: 15, 30: 10},
                    "media": {5: 20, 15: 15},
                    "social_trust": {10: 30, 20: 25}
                },
                node_modifications={
                    "information": {"vulnerability": 2.0},
                    "media": {"vulnerability": 1.8},
                    "social_trust": {"recovery_rate": 0.005}
                }
            ),

            "institutional_decay": ScenarioConfig(
                name="institutional_decay",
                description="Gradual erosion of democratic institutions",
                duration=200,
                events={
                    "democracy": {0: 5, 20: 5, 40: 5, 60: 10, 80: 10},
                    "courts": {30: 10, 60: 15, 90: 20},
                    "elections": {25: 15, 50: 20, 75: 25}
                },
                node_modifications={
                    "democracy": {"recovery_rate": 0.01},
                    "courts": {"vulnerability": 1.2}
                }
            ),

            "compound_crisis": ScenarioConfig(
                name="compound_crisis",
                description="Multiple simultaneous crises",
                duration=150,
                events={
                    "healthcare": {0: 20, 30: 15},
                    "economy": {10: 25, 40: 20},
                    "information": {5: 15, 25: 20, 45: 15},
                    "democracy": {20: 10, 50: 15, 80: 20}
                },
                random_shocks=True,
                shock_probability=0.08
            ),

            "recovery_test": ScenarioConfig(
                name="recovery_test",
                description="Test system recovery capacity",
                duration=100,
                initial_damages={
                    "healthcare": 30,
                    "economy": 25,
                    "social_trust": 40
                },
                node_modifications={
                    "all": {"recovery_rate": 0.15}
                }
            ),

            "tipping_point": ScenarioConfig(
                name="tipping_point",
                description="Push system to critical threshold",
                duration=80,
                events={
                    node: {i: 8 for i in range(0, 60, 15)}
                    for node in ["healthcare", "economy", "democracy"]
                }
            )
        }

    def save_config(self, filename: str, config: Optional[Dict] = None):
        """Save configuration to file"""
        config = config or self.current_config
        filepath = self.config_dir / filename

        if filename.endswith('.yaml') or filename.endswith('.yml'):
            with open(filepath, 'w') as f:
                yaml.dump(config, f, default_flow_style=False)
        else:
            with open(filepath, 'w') as f:
                json.dump(config, f, indent=2)

    def load_config(self, filename: str) -> Dict:
        """Load configuration from file"""
        filepath = self.config_dir / filename

        if not filepath.exists():
            raise FileNotFoundError(f"Configuration file {filepath} not found")

        if filename.endswith('.yaml') or filename.endswith('.yml'):
            with open(filepath, 'r') as f:
                config = yaml.safe_load(f)
        else:
            with open(filepath, 'r') as f:
                config = json.load(f)

        self.current_config = config
        return config

    def modify_node(self, node_name: str, **kwargs):
        """Modify node parameters"""
        for node in self.current_config['nodes']:
            if node['name'] == node_name:
                node.update(kwargs)
                return
        raise ValueError(f"Node {node_name} not found")

    def add_node(self, name: str, capacity: float = 100,
                recovery_rate: float = 0.1, vulnerability: float = 1.0,
                dependencies: List[str] = None, description: str = ""):
        """Add new node to system"""
        new_node = {
            "name": name,
            "capacity": capacity,
            "recovery_rate": recovery_rate,
            "vulnerability": vulnerability,
            "dependencies": dependencies or [],
            "description": description
        }
        self.current_config['nodes'].append(new_node)

    def remove_node(self, node_name: str):
        """Remove node from system"""
        self.current_config['nodes'] = [
            n for n in self.current_config['nodes']
            if n['name'] != node_name
        ]

        # Remove from dependencies
        for node in self.current_config['nodes']:
            if node_name in node['dependencies']:
                node['dependencies'].remove(node_name)

    def create_scenario(self, name: str, description: str, **kwargs) -> ScenarioConfig:
        """Create custom scenario"""
        scenario = ScenarioConfig(name=name, description=description, **kwargs)
        self.scenarios[name] = scenario
        return scenario

    def save_scenario(self, scenario: ScenarioConfig, filename: Optional[str] = None):
        """Save scenario to file"""
        filename = filename or f"scenario_{scenario.name}.json"
        filepath = self.config_dir / filename

        with open(filepath, 'w') as f:
            json.dump(scenario.to_dict(), f, indent=2)

    def load_scenario(self, filename: str) -> ScenarioConfig:
        """Load scenario from file"""
        filepath = self.config_dir / filename

        with open(filepath, 'r') as f:
            data = json.load(f)

        scenario = ScenarioConfig(**data)
        self.scenarios[scenario.name] = scenario
        return scenario

    def export_for_analysis(self, filename: str = "analysis_config.json"):
        """Export current configuration for external analysis"""
        export_data = {
            "configuration": self.current_config,
            "scenarios": {name: s.to_dict() for name, s in self.scenarios.items()},
            "metadata": {
                "version": "1.0",
                "export_timestamp": str(Path.cwd()),
                "description": "System configuration for complex systems analysis"
            }
        }

        filepath = self.config_dir / filename
        with open(filepath, 'w') as f:
            json.dump(export_data, f, indent=2)

        return filepath

    def validate_config(self, config: Optional[Dict] = None) -> List[str]:
        """Validate configuration for errors"""
        config = config or self.current_config
        errors = []

        # Check nodes
        node_names = {n['name'] for n in config['nodes']}

        for node in config['nodes']:
            # Check required fields
            required = ['name', 'capacity', 'recovery_rate', 'vulnerability']
            for field in required:
                if field not in node:
                    errors.append(f"Node {node.get('name', 'unknown')} missing {field}")

            # Check dependencies exist
            for dep in node.get('dependencies', []):
                if dep not in node_names:
                    errors.append(f"Node {node['name']} has unknown dependency: {dep}")

            # Check value ranges
            if node.get('capacity', 0) <= 0:
                errors.append(f"Node {node['name']} has invalid capacity")
            if not 0 <= node.get('recovery_rate', 0) <= 1:
                errors.append(f"Node {node['name']} has invalid recovery rate")
            if node.get('vulnerability', 0) <= 0:
                errors.append(f"Node {node['name']} has invalid vulnerability")

        return errors