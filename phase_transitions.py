"""
Phase Transition and Threshold Mechanics
Models critical thresholds, tipping points, and non-linear system behaviors
"""

import numpy as np
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
import math


@dataclass
class PhaseTransition:
    """Represents a system phase transition point"""
    threshold: float
    name: str
    description: str
    recovery_multiplier: float
    cascade_probability: float


class ThresholdDynamics:
    """Models non-linear threshold behaviors and phase transitions"""

    def __init__(self):
        self.transitions = self._define_transitions()
        self.percolation_threshold = 0.4  # Network fragmentation point
        self.critical_mass = 0.5  # Point of no return
        self.hysteresis_factor = 0.1  # Recovery lag

    def _define_transitions(self) -> List[PhaseTransition]:
        """Define key system phase transitions"""
        return [
            PhaseTransition(
                threshold=0.2,
                name="stress_onset",
                description="System begins showing stress signals",
                recovery_multiplier=0.95,
                cascade_probability=0.1
            ),
            PhaseTransition(
                threshold=0.35,
                name="adaptation_failure",
                description="Normal adaptation mechanisms begin failing",
                recovery_multiplier=0.7,
                cascade_probability=0.25
            ),
            PhaseTransition(
                threshold=0.5,
                name="critical_transition",
                description="System crosses critical threshold - recovery costs explode",
                recovery_multiplier=0.3,
                cascade_probability=0.5
            ),
            PhaseTransition(
                threshold=0.65,
                name="cascade_point",
                description="Cascading failures become self-sustaining",
                recovery_multiplier=0.1,
                cascade_probability=0.75
            ),
            PhaseTransition(
                threshold=0.8,
                name="collapse",
                description="System collapse - recovery may be impossible",
                recovery_multiplier=0.01,
                cascade_probability=0.95
            )
        ]

    def get_current_phase(self, damage_ratio: float) -> PhaseTransition:
        """Identify current phase based on damage level"""
        for transition in reversed(self.transitions):
            if damage_ratio >= transition.threshold:
                return transition
        return PhaseTransition(0, "stable", "System stable", 1.0, 0.05)

    def calculate_recovery_cost(self, damage_ratio: float) -> float:
        """
        Non-linear recovery cost calculation
        Models exponential growth past critical threshold
        """
        if damage_ratio < 0.2:
            # Linear recovery in healthy range
            return damage_ratio * 100

        elif damage_ratio < self.critical_mass:
            # Polynomial growth in stressed range
            return 100 * (damage_ratio ** 2)

        else:
            # Exponential explosion past critical mass
            excess = damage_ratio - self.critical_mass
            base_cost = 100 * (self.critical_mass ** 2)
            exponential_cost = base_cost * math.exp(10 * excess)
            return exponential_cost

    def calculate_cascade_probability(self, damage_ratio: float,
                                     source_damage: float) -> float:
        """
        Calculate probability of damage cascading to dependencies
        Non-linear increase near phase transitions
        """
        phase = self.get_current_phase(damage_ratio)
        base_probability = phase.cascade_probability

        # Amplify near transition points
        min_distance = min(abs(damage_ratio - t.threshold)
                          for t in self.transitions)
        if min_distance < 0.05:
            proximity_multiplier = 2.0 - (min_distance * 20)
        else:
            proximity_multiplier = 1.0

        # Source damage influence
        source_influence = source_damage / 100

        return min(1.0, base_probability * proximity_multiplier * (1 + source_influence))

    def apply_hysteresis(self, current_damage: float, previous_damage: float,
                        recovery_amount: float) -> float:
        """
        Apply hysteresis - system doesn't recover as easily as it degrades
        Models "stickiness" of damaged states
        """
        if current_damage > self.critical_mass:
            # Past critical mass, recovery is severely impaired
            effective_recovery = recovery_amount * 0.1
        elif previous_damage > current_damage:
            # System was worse before - recovery is harder
            damage_memory = (previous_damage - current_damage) * self.hysteresis_factor
            effective_recovery = recovery_amount * (1 - damage_memory)
        else:
            effective_recovery = recovery_amount

        return effective_recovery

    def check_percolation(self, node_states: Dict[str, float]) -> bool:
        """
        Check if system has reached percolation threshold
        (point where network fragments and loses connectivity)
        """
        failed_ratio = sum(1 for damage in node_states.values()
                          if damage > 60) / len(node_states)
        return failed_ratio >= self.percolation_threshold

    def calculate_resilience(self, damage_ratio: float,
                           diversity_index: float = 0.5) -> float:
        """
        Calculate system resilience based on damage and diversity
        Resilience drops non-linearly near transitions
        """
        phase = self.get_current_phase(damage_ratio)

        # Base resilience from phase
        base_resilience = 1.0 - damage_ratio

        # Phase modifier
        phase_modifier = phase.recovery_multiplier

        # Diversity bonus (redundancy helps until critical mass)
        if damage_ratio < self.critical_mass:
            diversity_bonus = diversity_index * 0.2
        else:
            diversity_bonus = 0

        resilience = base_resilience * phase_modifier + diversity_bonus
        return max(0, min(1, resilience))

    def find_bifurcation_point(self, trajectory: List[float],
                              window: int = 5) -> Optional[int]:
        """
        Detect bifurcation point where system behavior changes qualitatively
        (where small changes lead to dramatically different outcomes)
        """
        if len(trajectory) < window * 2:
            return None

        for i in range(window, len(trajectory) - window):
            before_variance = np.var(trajectory[i-window:i])
            after_variance = np.var(trajectory[i:i+window])

            # Sudden increase in variance indicates bifurcation
            if after_variance > before_variance * 3:
                return i

        return None

    def calculate_brittleness(self, damage_ratio: float,
                            shock_history: List[float]) -> float:
        """
        Calculate system brittleness (inverse of robustness)
        Increases with damage and repeated shocks
        """
        # Base brittleness from damage
        base_brittleness = damage_ratio ** 2

        # Shock accumulation effect
        if shock_history:
            shock_effect = sum(shock_history) / (len(shock_history) * 100)
            shock_multiplier = 1 + shock_effect
        else:
            shock_multiplier = 1.0

        # Near-transition amplification
        phase = self.get_current_phase(damage_ratio)
        if damage_ratio > 0.4 and damage_ratio < 0.6:
            transition_amplifier = 1.5
        else:
            transition_amplifier = 1.0

        brittleness = base_brittleness * shock_multiplier * transition_amplifier
        return min(1.0, brittleness)


class MarkovTransitions:
    """Models state transitions using Markov chains with damage-dependent probabilities"""

    def __init__(self):
        self.states = ["healthy", "stressed", "fragile", "failing", "failed"]
        self.base_transitions = self._initialize_base_transitions()

    def _initialize_base_transitions(self) -> Dict[str, Dict[str, float]]:
        """Define base transition probabilities between states"""
        return {
            "healthy": {
                "healthy": 0.8,
                "stressed": 0.15,
                "fragile": 0.04,
                "failing": 0.01,
                "failed": 0.0
            },
            "stressed": {
                "healthy": 0.2,
                "stressed": 0.5,
                "fragile": 0.25,
                "failing": 0.05,
                "failed": 0.0
            },
            "fragile": {
                "healthy": 0.05,
                "stressed": 0.15,
                "fragile": 0.4,
                "failing": 0.35,
                "failed": 0.05
            },
            "failing": {
                "healthy": 0.0,
                "stressed": 0.05,
                "fragile": 0.15,
                "failing": 0.5,
                "failed": 0.3
            },
            "failed": {
                "healthy": 0.0,
                "stressed": 0.0,
                "fragile": 0.02,
                "failing": 0.08,
                "failed": 0.9
            }
        }

    def get_transition_matrix(self, global_damage: float) -> np.ndarray:
        """
        Get transition matrix adjusted for global damage level
        Higher damage biases transitions toward worse states
        """
        matrix = np.zeros((5, 5))
        damage_bias = global_damage * 2  # Amplify effect

        for i, from_state in enumerate(self.states):
            for j, to_state in enumerate(self.states):
                base_prob = self.base_transitions[from_state][to_state]

                # Bias toward degradation
                if j > i:  # Worsening transition
                    adjusted_prob = base_prob * (1 + damage_bias)
                elif j < i:  # Recovery transition
                    adjusted_prob = base_prob * (1 - damage_bias * 0.5)
                else:  # Staying in same state
                    adjusted_prob = base_prob

                matrix[i, j] = adjusted_prob

            # Normalize row
            matrix[i, :] = matrix[i, :] / matrix[i, :].sum()

        return matrix

    def predict_trajectory(self, current_state: str, global_damage: float,
                          steps: int = 10) -> List[Tuple[str, float]]:
        """
        Predict most likely state trajectory over time
        """
        state_index = self.states.index(current_state)
        transition_matrix = self.get_transition_matrix(global_damage)

        trajectory = []
        current_probs = np.zeros(5)
        current_probs[state_index] = 1.0

        for step in range(steps):
            current_probs = current_probs @ transition_matrix
            most_likely = self.states[np.argmax(current_probs)]
            confidence = np.max(current_probs)
            trajectory.append((most_likely, confidence))

        return trajectory