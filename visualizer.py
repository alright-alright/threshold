"""
System State Visualization
Interactive visualizations for system damage, phase transitions, and trajectories
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import networkx as nx
import numpy as np
from typing import Dict, List, Optional
import seaborn as sns


class SystemVisualizer:
    """Visualize complex system states and dynamics"""

    def __init__(self):
        sns.set_style("darkgrid")
        self.colors = {
            "healthy": "#2ecc71",
            "stressed": "#f39c12",
            "fragile": "#e67e22",
            "failing": "#e74c3c",
            "failed": "#c0392b"
        }

    def plot_system_network(self, system, save_path: Optional[str] = None):
        """Visualize system as network with damage states"""
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

        # Build network graph
        G = nx.DiGraph()
        for name, node in system.nodes.items():
            G.add_node(name, damage=node.damage, state=node.state.value)
            for dep in node.dependencies:
                if dep in system.nodes:
                    G.add_edge(dep, name)

        # Layout
        pos = nx.spring_layout(G, k=2, iterations=50)

        # Draw network on first subplot
        node_colors = [self.colors[system.nodes[n].state.value] for n in G.nodes()]
        node_sizes = [2000 * system.nodes[n].health_ratio for n in G.nodes()]

        nx.draw_networkx_nodes(G, pos, node_color=node_colors,
                             node_size=node_sizes, alpha=0.9, ax=ax1)
        nx.draw_networkx_edges(G, pos, edge_color='gray',
                             arrows=True, alpha=0.5, ax=ax1)
        nx.draw_networkx_labels(G, pos, font_size=10,
                              font_weight='bold', ax=ax1)

        ax1.set_title(f"System Network - Global Damage: {system.global_damage_ratio:.1%}",
                     fontsize=14, fontweight='bold')
        ax1.axis('off')

        # Damage bars on second subplot
        nodes = list(system.nodes.keys())
        damages = [system.nodes[n].damage for n in nodes]
        colors = [self.colors[system.nodes[n].state.value] for n in nodes]

        y_pos = np.arange(len(nodes))
        ax2.barh(y_pos, damages, color=colors, alpha=0.8)
        ax2.set_yticks(y_pos)
        ax2.set_yticklabels(nodes)
        ax2.set_xlabel('Damage Level')
        ax2.set_title('Node Damage Levels', fontsize=14, fontweight='bold')
        ax2.axvline(x=50, color='red', linestyle='--', alpha=0.5, label='Critical Threshold')
        ax2.legend()

        plt.tight_layout()
        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
        plt.show()

    def plot_phase_diagram(self, threshold_dynamics, save_path: Optional[str] = None):
        """Visualize phase transitions and recovery costs"""
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))

        damage_range = np.linspace(0, 1, 100)

        # Phase regions
        for i, transition in enumerate(threshold_dynamics.transitions):
            if i < len(threshold_dynamics.transitions) - 1:
                next_threshold = threshold_dynamics.transitions[i + 1].threshold
            else:
                next_threshold = 1.0

            ax1.axvspan(transition.threshold, next_threshold,
                       alpha=0.3, label=transition.name)
            ax1.axvline(x=transition.threshold, color='red',
                       linestyle='--', alpha=0.5)

        ax1.set_xlim(0, 1)
        ax1.set_ylim(0, 1)
        ax1.set_xlabel('System Damage Ratio')
        ax1.set_ylabel('Phase Region')
        ax1.set_title('System Phase Transitions', fontsize=14, fontweight='bold')
        ax1.legend(loc='upper left')
        ax1.grid(True, alpha=0.3)

        # Recovery cost curve
        recovery_costs = [threshold_dynamics.calculate_recovery_cost(d)
                         for d in damage_range]

        ax2.semilogy(damage_range, recovery_costs, linewidth=2, color='darkred')
        ax2.axvline(x=0.5, color='red', linestyle='--', alpha=0.7,
                   label='Critical Mass (50%)')
        ax2.fill_between(damage_range, recovery_costs, alpha=0.3, color='red')
        ax2.set_xlabel('System Damage Ratio')
        ax2.set_ylabel('Recovery Cost (log scale)')
        ax2.set_title('Recovery Cost Explosion', fontsize=14, fontweight='bold')
        ax2.legend()
        ax2.grid(True, alpha=0.3)

        plt.tight_layout()
        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
        plt.show()

    def plot_trajectory(self, history: List[Dict], save_path: Optional[str] = None):
        """Plot system trajectory over time"""
        if not history:
            return

        fig, axes = plt.subplots(3, 1, figsize=(14, 12))

        times = [h['time'] for h in history]
        damages = [h['global_damage'] for h in history]

        # Global damage over time
        ax1 = axes[0]
        ax1.plot(times, damages, linewidth=2, color='darkblue')
        ax1.fill_between(times, damages, alpha=0.3)
        ax1.axhline(y=0.5, color='red', linestyle='--', alpha=0.7,
                   label='Critical Threshold')
        ax1.set_xlabel('Time Steps')
        ax1.set_ylabel('Global Damage Ratio')
        ax1.set_title('System Damage Trajectory', fontsize=14, fontweight='bold')
        ax1.legend()
        ax1.grid(True, alpha=0.3)

        # State evolution heatmap
        ax2 = axes[1]
        if 'node_states' in history[0]:
            node_names = list(history[0]['node_states'].keys())
            state_matrix = np.zeros((len(node_names), len(history)))

            state_values = {"healthy": 0, "stressed": 1, "fragile": 2,
                          "failing": 3, "failed": 4}

            for t, h in enumerate(history):
                for i, node in enumerate(node_names):
                    state_matrix[i, t] = state_values.get(h['node_states'][node], 0)

            im = ax2.imshow(state_matrix, aspect='auto', cmap='RdYlGn_r',
                          vmin=0, vmax=4)
            ax2.set_yticks(range(len(node_names)))
            ax2.set_yticklabels(node_names)
            ax2.set_xlabel('Time Steps')
            ax2.set_title('Node State Evolution', fontsize=14, fontweight='bold')
            plt.colorbar(im, ax=ax2, label='State')

        # Phase regions over time
        ax3 = axes[2]
        phases = []
        phase_names = set()
        for h in history:
            damage = h['global_damage']
            if damage < 0.2:
                phase = "stable"
            elif damage < 0.35:
                phase = "stress"
            elif damage < 0.5:
                phase = "adaptation_failure"
            elif damage < 0.65:
                phase = "critical"
            elif damage < 0.8:
                phase = "cascade"
            else:
                phase = "collapse"
            phases.append(phase)
            phase_names.add(phase)

        phase_colors = {
            "stable": "#2ecc71",
            "stress": "#f39c12",
            "adaptation_failure": "#e67e22",
            "critical": "#e74c3c",
            "cascade": "#c0392b",
            "collapse": "#7f1e1e"
        }

        for phase_name in phase_names:
            phase_times = [t for t, p in zip(times, phases) if p == phase_name]
            phase_damages = [d for d, p in zip(damages, phases) if p == phase_name]
            ax3.scatter(phase_times, phase_damages, label=phase_name,
                       color=phase_colors.get(phase_name, 'gray'),
                       s=50, alpha=0.7)

        ax3.set_xlabel('Time Steps')
        ax3.set_ylabel('Damage Level')
        ax3.set_title('Phase Evolution', fontsize=14, fontweight='bold')
        ax3.legend(loc='upper left')
        ax3.grid(True, alpha=0.3)

        plt.tight_layout()
        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
        plt.show()

    def plot_cascade_probability(self, threshold_dynamics,
                                save_path: Optional[str] = None):
        """Visualize cascade probability surface"""
        fig = plt.figure(figsize=(12, 8))
        ax = fig.add_subplot(111, projection='3d')

        # Create meshgrid
        damage_ratio = np.linspace(0, 1, 50)
        source_damage = np.linspace(0, 100, 50)
        DR, SD = np.meshgrid(damage_ratio, source_damage)

        # Calculate cascade probability for each point
        Z = np.zeros_like(DR)
        for i in range(DR.shape[0]):
            for j in range(DR.shape[1]):
                Z[i, j] = threshold_dynamics.calculate_cascade_probability(
                    DR[i, j], SD[i, j])

        # Surface plot
        surf = ax.plot_surface(DR, SD, Z, cmap='coolwarm',
                              alpha=0.8, edgecolor='none')
        ax.set_xlabel('System Damage Ratio')
        ax.set_ylabel('Source Node Damage')
        ax.set_zlabel('Cascade Probability')
        ax.set_title('Cascade Probability Surface', fontsize=14, fontweight='bold')

        fig.colorbar(surf, shrink=0.5, aspect=5)

        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
        plt.show()

    def animate_simulation(self, system, events_sequence: List[Dict],
                          steps: int = 100, save_path: Optional[str] = None):
        """Animate system evolution"""
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7))

        damages_history = []
        states_history = []

        def update(frame):
            # Run simulation step
            if frame < len(events_sequence):
                system.step(events_sequence[frame])
            else:
                system.step()

            # Clear axes
            ax1.clear()
            ax2.clear()

            # Update network plot
            G = nx.DiGraph()
            for name, node in system.nodes.items():
                G.add_node(name)
                for dep in node.dependencies:
                    if dep in system.nodes:
                        G.add_edge(dep, name)

            pos = nx.spring_layout(G, k=2, iterations=20)
            node_colors = [self.colors[system.nodes[n].state.value] for n in G.nodes()]
            node_sizes = [2000 * system.nodes[n].health_ratio for n in G.nodes()]

            nx.draw(G, pos, node_color=node_colors, node_size=node_sizes,
                   with_labels=True, ax=ax1, alpha=0.9)
            ax1.set_title(f"Step {frame} - Damage: {system.global_damage_ratio:.1%}")

            # Update damage history plot
            damages_history.append(system.global_damage_ratio)
            ax2.plot(damages_history, linewidth=2, color='darkred')
            ax2.fill_between(range(len(damages_history)), damages_history,
                           alpha=0.3, color='red')
            ax2.axhline(y=0.5, color='red', linestyle='--', alpha=0.5)
            ax2.set_xlim(0, steps)
            ax2.set_ylim(0, 1)
            ax2.set_xlabel('Time Steps')
            ax2.set_ylabel('Global Damage')
            ax2.set_title('Damage Accumulation')

        anim = FuncAnimation(fig, update, frames=steps, interval=100, blit=False)

        if save_path:
            anim.save(save_path, writer='pillow', fps=10)

        plt.show()
        return anim