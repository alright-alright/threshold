"""
Complex System Dynamics Model
Models damage accumulation, phase transitions, and system collapse thresholds
"""

import numpy as np
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple
from enum import Enum
import json
import random


class SystemState(Enum):
    """System health states with phase transitions"""
    HEALTHY = "healthy"
    STRESSED = "stressed"
    FRAGILE = "fragile"
    FAILING = "failing"
    FAILED = "failed"


@dataclass
class SystemNode:
    """Represents a subsystem (healthcare, courts, media, etc)"""
    name: str
    capacity: float = 100.0
    damage: float = 0.0
    recovery_rate: float = 0.1
    vulnerability: float = 1.0
    dependencies: List[str] = field(default_factory=list)
    damage_history: List[float] = field(default_factory=list)

    @property
    def health_ratio(self) -> float:
        """Current health as ratio of capacity"""
        return max(0, (self.capacity - self.damage) / self.capacity)

    @property
    def state(self) -> SystemState:
        """Determine state based on damage threshold"""
        ratio = self.health_ratio
        if ratio > 0.8:
            return SystemState.HEALTHY
        elif ratio > 0.6:
            return SystemState.STRESSED
        elif ratio > 0.4:
            return SystemState.FRAGILE
        elif ratio > 0.2:
            return SystemState.FAILING
        else:
            return SystemState.FAILED

    def accumulate_damage(self, amount: float):
        """Add damage with non-linear amplification"""
        amplification = 1.0
        if self.state == SystemState.STRESSED:
            amplification = 1.2
        elif self.state == SystemState.FRAGILE:
            amplification = 1.5
        elif self.state == SystemState.FAILING:
            amplification = 2.0

        self.damage = min(self.capacity, self.damage + amount * amplification * self.vulnerability)
        self.damage_history.append(self.damage)

    def recover(self, global_damage_ratio: float):
        """Recovery slows exponentially with global damage"""
        recovery_efficiency = np.exp(-3 * global_damage_ratio)
        actual_recovery = self.recovery_rate * recovery_efficiency

        # Past threshold, recovery cost explodes
        if global_damage_ratio > 0.5:
            actual_recovery *= 0.1

        self.damage = max(0, self.damage - actual_recovery)


class ComplexSystem:
    """Models interconnected system with cascading failures"""

    def __init__(self, config_file: Optional[str] = None):
        self.nodes: Dict[str, SystemNode] = {}
        self.time_step = 0
        self.history = []

        if config_file:
            self.load_config(config_file)
        else:
            self._initialize_default_system()

    def _initialize_default_system(self):
        """Create default American institutional system"""
        default_nodes = [
            SystemNode("healthcare", capacity=100, recovery_rate=0.08, vulnerability=1.2,
                      dependencies=["economy", "education"]),
            SystemNode("courts", capacity=100, recovery_rate=0.05, vulnerability=0.8,
                      dependencies=["democracy", "information"]),
            SystemNode("media", capacity=100, recovery_rate=0.15, vulnerability=1.5,
                      dependencies=["democracy", "economy"]),
            SystemNode("elections", capacity=100, recovery_rate=0.03, vulnerability=1.0,
                      dependencies=["courts", "media", "information"]),
            SystemNode("education", capacity=100, recovery_rate=0.04, vulnerability=1.1,
                      dependencies=["economy", "healthcare"]),
            SystemNode("economy", capacity=100, recovery_rate=0.12, vulnerability=1.3,
                      dependencies=["healthcare", "education", "infrastructure"]),
            SystemNode("democracy", capacity=100, recovery_rate=0.02, vulnerability=0.9,
                      dependencies=["courts", "elections", "media"]),
            SystemNode("infrastructure", capacity=100, recovery_rate=0.06, vulnerability=1.0,
                      dependencies=["economy"]),
            SystemNode("information", capacity=100, recovery_rate=0.10, vulnerability=1.4,
                      dependencies=["media", "education"]),
            SystemNode("social_trust", capacity=100, recovery_rate=0.01, vulnerability=1.5,
                      dependencies=["democracy", "information", "economy"])
        ]

        for node in default_nodes:
            self.nodes[node.name] = node

    def load_config(self, config_file: str):
        """Load user-defined system configuration"""
        with open(config_file, 'r') as f:
            config = json.load(f)

        for node_config in config['nodes']:
            node = SystemNode(**node_config)
            self.nodes[node.name] = node

    @property
    def global_damage_ratio(self) -> float:
        """Overall system damage as ratio"""
        if not self.nodes:
            return 0.0
        total_damage = sum(n.damage for n in self.nodes.values())
        total_capacity = sum(n.capacity for n in self.nodes.values())
        return total_damage / total_capacity if total_capacity > 0 else 1.0

    @property
    def system_state(self) -> SystemState:
        """Overall system state based on global damage"""
        ratio = 1.0 - self.global_damage_ratio
        if ratio > 0.8:
            return SystemState.HEALTHY
        elif ratio > 0.6:
            return SystemState.STRESSED
        elif ratio > 0.4:
            return SystemState.FRAGILE
        elif ratio > 0.2:
            return SystemState.FAILING
        else:
            return SystemState.FAILED

    def propagate_damage(self, source: str, amount: float):
        """Cascade damage through dependencies"""
        if source not in self.nodes:
            return

        source_node = self.nodes[source]
        source_node.accumulate_damage(amount)

        # Probabilistic cascade based on source damage
        cascade_probability = source_node.damage / source_node.capacity

        for node_name, node in self.nodes.items():
            if source in node.dependencies:
                if random.random() < cascade_probability:
                    cascade_amount = amount * 0.3 * (1 + self.global_damage_ratio)
                    node.accumulate_damage(cascade_amount)

    def step(self, events: Optional[Dict[str, float]] = None):
        """Simulate one time step"""
        self.time_step += 1

        # Apply external events
        if events:
            for node_name, damage in events.items():
                self.propagate_damage(node_name, damage)

        # Recovery phase
        global_damage = self.global_damage_ratio
        for node in self.nodes.values():
            node.recover(global_damage)

        # Check for spontaneous cascades at high damage
        if global_damage > 0.6:
            for node in self.nodes.values():
                if node.state == SystemState.FAILING and random.random() < 0.1:
                    self.propagate_damage(node.name, 5.0)

        # Record history
        self.history.append({
            'time': self.time_step,
            'global_damage': global_damage,
            'system_state': self.system_state.value,
            'node_states': {n: node.state.value for n, node in self.nodes.items()}
        })

    def get_recovery_cost(self) -> float:
        """Calculate recovery cost with exponential growth past threshold"""
        damage_ratio = self.global_damage_ratio

        if damage_ratio < 0.3:
            return damage_ratio * 100
        elif damage_ratio < 0.5:
            return damage_ratio * 200
        elif damage_ratio < 0.7:
            return damage_ratio * 500
        else:
            # Exponential explosion
            return 100 * np.exp(5 * (damage_ratio - 0.5))

    def find_tipping_point(self, node: str, damage_rate: float, steps: int = 100) -> Optional[int]:
        """Find when system crosses irreversible threshold"""
        initial_state = self.system_state

        for i in range(steps):
            self.step({node: damage_rate})

            if self.global_damage_ratio > 0.5 and initial_state in [SystemState.HEALTHY, SystemState.STRESSED]:
                return i

        return None

    def run_counterfactual(self, scenario: Dict, steps: int = 50) -> Dict:
        """Run alternative scenario simulation"""
        # Save current state
        saved_nodes = {name: SystemNode(
            name=node.name,
            capacity=node.capacity,
            damage=node.damage,
            recovery_rate=node.recovery_rate,
            vulnerability=node.vulnerability,
            dependencies=node.dependencies.copy()
        ) for name, node in self.nodes.items()}

        saved_time = self.time_step
        saved_history = self.history.copy()

        # Apply scenario modifications
        for node_name, mods in scenario.get('node_mods', {}).items():
            if node_name in self.nodes:
                for attr, value in mods.items():
                    setattr(self.nodes[node_name], attr, value)

        # Run simulation
        events = scenario.get('events', {})
        for _ in range(steps):
            self.step(events)

        result = {
            'final_damage': self.global_damage_ratio,
            'final_state': self.system_state.value,
            'recovery_cost': self.get_recovery_cost(),
            'trajectory': self.history[saved_time:]
        }

        # Restore state
        self.nodes = saved_nodes
        self.time_step = saved_time
        self.history = saved_history

        return result

    def get_early_warnings(self) -> List[str]:
        """Identify early warning indicators"""
        warnings = []

        if self.global_damage_ratio > 0.3:
            warnings.append(f"System damage above 30%: {self.global_damage_ratio:.1%}")

        failing_nodes = [n for n, node in self.nodes.items()
                        if node.state in [SystemState.FAILING, SystemState.FAILED]]
        if failing_nodes:
            warnings.append(f"Critical nodes failing: {', '.join(failing_nodes)}")

        fragile_count = sum(1 for node in self.nodes.values()
                          if node.state == SystemState.FRAGILE)
        if fragile_count > len(self.nodes) * 0.3:
            warnings.append(f"{fragile_count} nodes in fragile state")

        if self.get_recovery_cost() > 1000:
            warnings.append(f"Recovery cost exponential: ${self.get_recovery_cost():.0f}")

        return warnings