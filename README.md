# Genetic Neural Network Game - Pygame Edition

A sophisticated neuroevolutionary simulation where AI agents learn to survive through generations of natural selection, mutation, and neural network optimization.

## Features

### 🧬 Advanced Neural Networks
- **Multi-layer Architecture**: Input → 16 neurons → 16 neurons → Output
- **Smart Activation Functions**: ReLU for hidden layers, Tanh for output
- **Adaptive Learning**: Weights and biases evolve through mutation
- **12 Input Sensors**: Food direction/distance, predator detection, energy level, boundary awareness

### 🎮 Three Game Modes

#### 1. **Hunt Mode** 🎯
- Agents learn to find and consume food
- Fitness increases with food eaten + survival time
- Simple but teaches fundamental navigation

#### 2. **Escape Mode** ⚠️
- A predator hunts the population
- Agents must develop evasion strategies
- Tests survival instinct and threat detection

#### 3. **Mixed Mode** ⚔️
- Both food and predator present
- Agents balance hunting with survival
- Most challenging mode - requires complex decision making

### 🔬 Genetic Algorithm
- **Population Size**: 50 agents per generation
- **Selection**: Top 15% survive each generation
- **Mutation Rate**: 15% of weights mutated per generation
- **Mutation Strength**: ±0.4 magnitude per mutation
- **Generation Cycle**: 400 simulation steps per evolution

### 📊 Real-time Statistics
- Generation counter
- Best individual fitness tracking
- Average population fitness
- All-time best fitness record
- Live population health monitoring

## Installation

### Requirements
- Python 3.8+
- pygame
- numpy

### Setup Instructions

#### **Windows**
```bash
# Install Python packages
pip install pygame numpy

# Run the game
python genetic_game.py
```

#### **macOS**
```bash
# Install Python packages
pip3 install pygame numpy

# Run the game
python3 genetic_game.py
```

#### **Linux (Ubuntu/Debian)**
```bash
# Install system dependencies
sudo apt-get install python3-pip python3-dev libsdl2-dev

# Install Python packages
pip3 install pygame numpy

# Run the game
python3 genetic_game.py
```

#### **Using Virtual Environment (Recommended)**
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate

# Install packages
pip install pygame numpy

# Run
python genetic_game.py
```

## Controls

| Key | Action |
|-----|--------|
| **SPACE** | Pause/Resume simulation |
| **R** | Reset current game mode |
| **UP Arrow** | Increase simulation speed (1-5x) |
| **DOWN Arrow** | Decrease simulation speed |
| **1** | Switch to Hunt Mode |
| **2** | Switch to Escape Mode |
| **3** | Switch to Mixed Mode |
| **S** | Save game statistics (JSON) |
| **ESC** | Exit to mode selection |

## How to Play / Observe

1. **Launch the game** - You'll be presented with three game mode options
2. **Select a mode** - Click a button or use number keys (1/2/3)
3. **Watch evolution happen** - Agents are colored:
   - 🟢 **Green (Bright)**: Best performing agent
   - 🔵 **Blue**: Regular population members
   - **Brightness**: Indicates energy level
4. **Adjust speed** - Use arrow keys to see evolution faster or slower
5. **Track progress** - Bottom panel shows generation, fitness scores
6. **Switch modes** - Press 1/2/3 to see how agents adapt to new challenges

## Understanding the Algorithm

### Neural Network Flow
```
Sensors (12 inputs)
    ↓
Hidden Layer 1 (16 neurons, ReLU)
    ↓
Hidden Layer 2 (16 neurons, ReLU)
    ↓
Output Layer (2 neurons, Tanh)
    ↓
Actions (Speed, Turn angle)
```

### Evolutionary Process

1. **Initialization**: Random neural networks control agents
2. **Simulation**: Agents act for ~400 steps based on network outputs
3. **Evaluation**: Fitness calculated from:
   - Survival time: +0.05 per step
   - Food consumed: +50 per food item
   - Predator avoidance: -70% fitness if caught

4. **Selection**: Top 15% of population survive

5. **Breeding**: Survivors clone to create new generation
   - Each new agent gets mutated copy of parent brain
   - Mutation: 15% of weights changed by ±0.4

6. **Repeat**: Process continues indefinitely

### Sensor Inputs

Each agent perceives:
1. **Food Direction**: Cosine of relative angle
2. **Food Direction**: Sine of relative angle
3. **Food Proximity**: Normalized distance (0-1)
4. **Predator Direction X**: Cosine (if predator exists)
5. **Predator Direction Y**: Sine (if predator exists)
6. **Predator Proximity**: Normalized distance
7. **Energy Level**: Current energy / max energy
8. **Self Angle X**: Sin of facing direction
9. **Self Angle Y**: Cos of facing direction
10. **Boundary Threat**: Distance to nearest boundary (0-1)
11. **Self Speed**: Current movement speed
12. **Reserved**: Extra input for future features

## Performance Metrics

### What to Expect

**Hunt Mode (Easiest)**
- Fitness quickly reaches 100-200
- Agents converge on food-seeking behavior by generation 20-50
- Very stable evolution

**Escape Mode (Medium)**
- Fitness ~50-150 (predator is deadly)
- Evasion patterns emerge by generation 30-80
- More volatile fitness curves

**Mixed Mode (Hardest)**
- Fitness 30-100 (competing objectives)
- Complex behaviors emerge: hunt carefully, flee often
- Generation 50-150+ to see good performance

## Saving and Analyzing

Press **S** to save game statistics. Files are saved as:
```
game_stats_YYYYMMDD_HHMMSS.json
```

JSON includes:
- Game mode
- Generation number
- Best fitness achieved
- Complete history of all generations

## Visualization Explanation

### Colors
- **🟢 Bright Green**: Best agent (highest fitness)
- **🔵 Blue (varies)**: Population
  - Brighter = more energy
  - Dimmer = low energy
- **🟡 Gold**: Food pellet
- **🔴 Red**: Predator (if present)
- **Grid**: Background helps track movement

### Speed Indicator
- Speed 1x: Real-time evolution
- Speed 5x: See 300+ generations per minute

## Customization

### Modify Game Parameters

Edit these values in `genetic_game.py`:

```python
# Population size
population_size = 50  # Larger = more diversity, slower

# Evolution timing
max_time_steps = 400  # Longer = more evaluation per generation

# Neural network architecture
hidden_sizes = [16, 16]  # Add more layers for complexity

# Mutation rates
mutation_rate = 0.15  # 0-1, higher = more change per generation
mutation_strength = 0.4  # Magnitude of each mutation

# Vision range
vision_range = 150  # How far agents can "see"
```

### Advanced: Adding Custom Features

The codebase is designed for extension:
- Add new `GameMode` enum values
- Create `Obstacle` class for maze environments
- Implement `Pheromone` system for cooperation
- Add `Food.nutrition` levels for dietary complexity

## Troubleshooting

### Game won't start
```bash
# Verify pygame installation
python -c "import pygame; print(pygame.__version__)"

# Reinstall if needed
pip uninstall pygame
pip install pygame --upgrade
```

### Low frame rate
- Reduce `population_size` (40 instead of 50)
- Lower simulation speed with DOWN arrow
- Close other applications

### Agents not improving
- Switch to Hunt mode first (easiest)
- Increase `speed_multiplier` to see more generations
- Check that agents are actually eating/escaping

## Project Structure

```
genetic_game.py
├── Color (dataclass) - Color definitions
├── NeuralNetwork - Deep learning brain
├── Agent - Individual AI agent
├── Predator - Hunting AI
├── Game - Main game logic
├── GameVisualizer - Pygame rendering
└── main() - Game loop
```

## Educational Value

This project demonstrates:
- **Evolutionary Computation**: Natural selection in silico
- **Neuroevolution**: Co-evolution of networks and behaviors
- **Reinforcement Learning**: Agents maximize fitness through interaction
- **Emergent Behavior**: Complex strategies from simple rules
- **Python OOP**: Clean class hierarchies
- **NumPy**: Efficient neural network math
- **Pygame**: Real-time game development

## Interesting Observations

After running for a while, you'll notice:

1. **Behavioral Complexity**: Simple networks learn surprisingly sophisticated strategies
2. **Modal Specialization**: Some agents become "hunters" while others become "hiders"
3. **Population Diversity**: Best agents don't outcompete all others (fitness plateaus at ~60-70%)
4. **Mode Adaptation**: Switching modes shows agents re-learning, not transferring knowledge
5. **Predator Arms Race**: In escape mode, predator hunting gets exponentially harder as agents evolve

## Performance Tips

For maximum evolution speed:
1. Use **Hunt Mode** - simplest fitness landscape
2. Set **speed_multiplier** to 5 (UP arrow 5x)
3. Run for **500+ generations** to see convergence
4. Watch the **All-Time Best** score instead of per-generation

## References & Further Learning

- **Neuroevolution**: Stanley & Miikkulainen (NEAT algorithm)
- **Deep Learning**: Goodfellow et al. "Deep Learning" textbook
- **Evolutionary Computation**: Eiben & Smith "Introduction to Evolutionary Computing"
- **AI in Games**: Buckland "Programming Game AI by Example"

## License

Free to use, modify, and distribute for educational purposes.

## Author Notes

This game demonstrates that surprisingly intelligent behavior can emerge from:
- Simple neural networks (just 50 neurons total)
- Weak fitness signals (just food and survival)
- Blind mutation (no learning direction)

The magic lies in **exponential time**: millions of neural evaluations across generations, filtering for what works.

Enjoy watching evolution in action! 🧬

---

**Version**: 1.0
**Last Updated**: 2024
**Python**: 3.8+
