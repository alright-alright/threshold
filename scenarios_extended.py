"""
Extended Scenarios for Complex System Analysis
Real-world applications of threshold dynamics
"""

from dataclasses import dataclass
from typing import Dict, List, Any
import json


@dataclass
class ExtendedScenario:
    """Extended scenario configurations for various systems"""
    name: str
    description: str
    system_type: str
    duration: int
    events: Dict[str, Dict[int, float]]
    node_modifications: Dict[str, Dict[str, Any]]
    initial_conditions: Dict[str, float]
    monitoring_metrics: List[str]


class ScenarioLibrary:
    """Library of real-world scenarios"""

    def __init__(self):
        self.scenarios = {}
        self._initialize_scenarios()

    def _initialize_scenarios(self):
        """Create comprehensive scenario library"""

        # DEMOCRACY STRESS TEST - Current inflection point analysis
        self.scenarios["democracy_stress_test_2024"] = {
            "name": "democracy_stress_test_2024",
            "description": "American democracy at critical inflection point - testing current conditions",
            "system_type": "political",
            "duration": 200,
            "initial_conditions": {
                # Starting damage reflects current state (non-partisan observable metrics)
                "information": 45,      # Misinformation prevalence metrics
                "social_trust": 55,      # Polling on institutional trust
                "media": 40,             # Media fragmentation/polarization index
                "elections": 25,         # Election integrity concerns
                "courts": 20,            # Judicial independence metrics
                "democracy": 35,         # Democratic norm erosion indicators
            },
            "node_modifications": {
                "information": {
                    "vulnerability": 2.5,     # Highly vulnerable to manipulation
                    "recovery_rate": 0.02     # Very slow recovery from disinfo
                },
                "social_trust": {
                    "vulnerability": 2.0,
                    "recovery_rate": 0.005    # Nearly impossible to rebuild quickly
                },
                "media": {
                    "vulnerability": 2.2,
                    "recovery_rate": 0.03
                },
                "elections": {
                    "vulnerability": 1.5,
                    "recovery_rate": 0.02     # Only recovers every 2-4 years
                },
                "democracy": {
                    "vulnerability": 1.3,
                    "recovery_rate": 0.01     # Generational recovery time
                }
            },
            "events": {
                # Ongoing stressors (agnostic to cause)
                "information": {0: 15, 20: 10, 40: 10, 60: 8, 80: 8, 100: 5},
                "social_trust": {10: 12, 30: 10, 50: 8, 70: 8},
                "elections": {0: 10, 50: 15, 100: 15, 150: 10},
                "media": {5: 10, 25: 8, 45: 8, 65: 5},
                "democracy": {15: 8, 35: 8, 55: 10, 75: 10, 95: 10}
            },
            "monitoring_metrics": [
                "social_trust",
                "democracy",
                "information"
            ]
        }

        # CLIMATE TIPPING POINTS
        self.scenarios["climate_cascade"] = {
            "name": "climate_cascade",
            "description": "Climate system approaching multiple tipping points",
            "system_type": "environmental",
            "duration": 300,
            "initial_conditions": {
                "arctic_ice": 35,        # Ice loss percentage
                "permafrost": 25,        # Thaw percentage
                "amazon": 20,            # Deforestation/degradation
                "ocean_circulation": 15, # AMOC weakening
                "coral_reefs": 60,       # Bleaching/death
                "food_systems": 10,      # Agricultural stress
                "water_cycle": 15,       # Disruption level
                "biodiversity": 30,      # Species loss rate
                "carbon_sinks": 25,      # Sink efficiency loss
                "weather_extremes": 40   # Extreme event frequency
            },
            "node_modifications": {
                "arctic_ice": {
                    "vulnerability": 2.0,
                    "recovery_rate": 0.001,   # Essentially irreversible
                    "dependencies": ["permafrost", "ocean_circulation", "weather_extremes"]
                },
                "permafrost": {
                    "vulnerability": 1.8,
                    "recovery_rate": 0.0001,  # Thousand-year recovery
                    "dependencies": ["arctic_ice", "carbon_sinks"]
                },
                "amazon": {
                    "vulnerability": 1.5,
                    "recovery_rate": 0.01,    # Decades to recover
                    "dependencies": ["water_cycle", "biodiversity", "carbon_sinks"]
                },
                "coral_reefs": {
                    "vulnerability": 3.0,      # Extremely vulnerable
                    "recovery_rate": 0.005,
                    "dependencies": ["biodiversity", "food_systems"]
                }
            },
            "events": {
                # Accelerating damage patterns
                "arctic_ice": {0: 5, 50: 8, 100: 10, 150: 12, 200: 15},
                "permafrost": {25: 5, 75: 8, 125: 10, 175: 12},
                "amazon": {0: 3, 60: 5, 120: 8, 180: 10},
                "coral_reefs": {0: 10, 30: 10, 60: 12, 90: 15}
            },
            "monitoring_metrics": [
                "arctic_ice",
                "permafrost",
                "amazon",
                "carbon_sinks"
            ]
        }

        # CORPORATE COLLAPSE DYNAMICS
        self.scenarios["corporate_death_spiral"] = {
            "name": "corporate_death_spiral",
            "description": "Tech company facing cascading failures",
            "system_type": "organizational",
            "duration": 100,
            "initial_conditions": {
                "revenue": 0,
                "talent": 0,
                "innovation": 0,
                "customer_trust": 0,
                "investor_confidence": 0,
                "technical_debt": 30,      # Starting with accumulated problems
                "market_position": 0,
                "culture": 0,
                "partnerships": 0,
                "regulatory_standing": 0
            },
            "node_modifications": {
                "customer_trust": {
                    "vulnerability": 2.5,       # Very hard to rebuild
                    "recovery_rate": 0.02,
                    "dependencies": ["innovation", "culture", "regulatory_standing"]
                },
                "talent": {
                    "vulnerability": 2.0,       # Talent flees quickly
                    "recovery_rate": 0.05,
                    "dependencies": ["culture", "innovation", "investor_confidence"]
                },
                "investor_confidence": {
                    "vulnerability": 3.0,       # Extremely volatile
                    "recovery_rate": 0.01,
                    "dependencies": ["revenue", "market_position", "regulatory_standing"]
                }
            },
            "events": {
                # Crisis triggers
                "customer_trust": {0: 40},     # Major breach/scandal
                "regulatory_standing": {5: 30}, # Regulatory action
                "talent": {10: 20, 30: 15},    # Exodus begins
                "revenue": {15: 25, 35: 20},   # Revenue impact
                "investor_confidence": {20: 35} # Market reaction
            },
            "monitoring_metrics": [
                "revenue",
                "talent",
                "customer_trust"
            ]
        }

        # MENTAL HEALTH SYSTEM
        self.scenarios["burnout_cascade"] = {
            "name": "burnout_cascade",
            "description": "Individual mental health system under chronic stress",
            "system_type": "psychological",
            "duration": 150,
            "initial_conditions": {
                "sleep_quality": 25,
                "stress_level": 40,
                "cognitive_function": 20,
                "physical_health": 15,
                "relationships": 20,
                "work_performance": 15,
                "emotional_regulation": 25,
                "motivation": 20,
                "self_care": 30,
                "support_network": 15
            },
            "node_modifications": {
                "sleep_quality": {
                    "vulnerability": 1.8,
                    "recovery_rate": 0.1,       # Can improve relatively quickly
                    "dependencies": ["stress_level", "physical_health", "emotional_regulation"]
                },
                "cognitive_function": {
                    "vulnerability": 1.5,
                    "recovery_rate": 0.05,
                    "dependencies": ["sleep_quality", "stress_level", "physical_health"]
                },
                "relationships": {
                    "vulnerability": 1.3,
                    "recovery_rate": 0.02,      # Slow to rebuild
                    "dependencies": ["emotional_regulation", "support_network", "self_care"]
                }
            },
            "events": {
                # Chronic stressors
                "stress_level": {0: 10, 20: 8, 40: 8, 60: 10, 80: 12},
                "work_performance": {10: 15, 35: 10},
                "relationships": {25: 10, 50: 12},
                "physical_health": {30: 8, 60: 10}
            },
            "monitoring_metrics": [
                "cognitive_function",
                "relationships",
                "emotional_regulation"
            ]
        }

        # FINANCIAL CONTAGION
        self.scenarios["financial_contagion_2008_style"] = {
            "name": "financial_contagion_2008_style",
            "description": "Banking system contagion similar to 2008 crisis",
            "system_type": "financial",
            "duration": 120,
            "initial_conditions": {
                "bank_liquidity": 20,
                "interbank_trust": 30,
                "asset_values": 25,
                "credit_flow": 15,
                "regulatory_capacity": 10,
                "consumer_confidence": 15,
                "employment": 10,
                "housing_market": 35,
                "derivatives_exposure": 40,
                "sovereign_debt": 20
            },
            "node_modifications": {
                "interbank_trust": {
                    "vulnerability": 3.0,        # Collapses instantly
                    "recovery_rate": 0.01,       # Takes years to rebuild
                    "dependencies": ["bank_liquidity", "regulatory_capacity", "asset_values"]
                },
                "bank_liquidity": {
                    "vulnerability": 2.5,
                    "recovery_rate": 0.05,
                    "dependencies": ["interbank_trust", "credit_flow", "asset_values"]
                },
                "credit_flow": {
                    "vulnerability": 2.0,
                    "recovery_rate": 0.03,
                    "dependencies": ["bank_liquidity", "interbank_trust", "consumer_confidence"]
                }
            },
            "events": {
                # Lehman-style trigger
                "derivatives_exposure": {0: 50},  # Massive exposure revealed
                "asset_values": {5: 30, 15: 25},  # Asset price collapse
                "interbank_trust": {10: 60},      # Freeze
                "bank_liquidity": {12: 40, 20: 30},
                "credit_flow": {15: 45}
            },
            "monitoring_metrics": [
                "interbank_trust",
                "credit_flow",
                "employment"
            ]
        }

        # ECOSYSTEM COLLAPSE
        self.scenarios["ecosystem_collapse"] = {
            "name": "ecosystem_collapse",
            "description": "Natural ecosystem approaching collapse",
            "system_type": "ecological",
            "duration": 200,
            "initial_conditions": {
                "apex_predators": 40,
                "herbivores": 20,
                "vegetation": 15,
                "soil_health": 20,
                "water_quality": 25,
                "pollinators": 50,
                "decomposers": 30,
                "nitrogen_cycle": 25,
                "carbon_cycle": 30,
                "food_web_integrity": 35
            },
            "node_modifications": {
                "apex_predators": {
                    "vulnerability": 2.0,
                    "recovery_rate": 0.01,       # Slow reproduction
                    "dependencies": ["herbivores", "food_web_integrity"]
                },
                "pollinators": {
                    "vulnerability": 2.5,         # Very vulnerable
                    "recovery_rate": 0.03,
                    "dependencies": ["vegetation", "water_quality"]
                },
                "soil_health": {
                    "vulnerability": 1.2,
                    "recovery_rate": 0.005,       # Takes decades
                    "dependencies": ["vegetation", "decomposers", "nitrogen_cycle"]
                }
            },
            "events": {
                "pollinators": {0: 20, 30: 15, 60: 15},  # Colony collapse
                "apex_predators": {20: 25},              # Hunting/habitat loss
                "water_quality": {10: 20, 50: 15},       # Pollution
                "vegetation": {40: 20, 80: 15}           # Deforestation
            },
            "monitoring_metrics": [
                "food_web_integrity",
                "soil_health",
                "pollinators"
            ]
        }

    def get_scenario(self, name: str) -> Dict:
        """Retrieve scenario by name"""
        return self.scenarios.get(name)

    def list_scenarios_by_type(self, system_type: str) -> List[str]:
        """List all scenarios of a given type"""
        return [name for name, scenario in self.scenarios.items()
                if scenario.get("system_type") == system_type]

    def export_scenario(self, name: str, filepath: str):
        """Export scenario to JSON file"""
        if name in self.scenarios:
            with open(filepath, 'w') as f:
                json.dump(self.scenarios[name], f, indent=2)

    def create_comparison_matrix(self) -> Dict:
        """Create comparison matrix of all scenarios"""
        comparison = {}
        for name, scenario in self.scenarios.items():
            initial_damage = sum(scenario["initial_conditions"].values()) / \
                           (len(scenario["initial_conditions"]) * 100)

            total_events = 0
            for node_events in scenario["events"].values():
                total_events += sum(node_events.values())

            comparison[name] = {
                "type": scenario["system_type"],
                "duration": scenario["duration"],
                "initial_damage": initial_damage,
                "total_shock": total_events,
                "critical_nodes": scenario["monitoring_metrics"]
            }

        return comparison