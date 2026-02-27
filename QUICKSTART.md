# Quick Start Guide

## 30-Second Setup

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Game
```bash
python genetic_game.py
```

### Step 3: Select a Mode
- Click on one of three buttons (Hunt, Escape, Mixed)
- Or start typing - choose a game mode

## Playing the Game

### What You'll See
- **Green circle** = Best agent (glowing brightly)
- **Blue circles** = Other agents
- **Yellow circle** = Food to eat
- **Red circle** = Predator (if in Escape/Mixed mode)
- **Grid** = Background to track movement

### Basic Controls
| Key | What it does |
|-----|---|
| SPACE | Pause/Play |
| UP | Make simulation faster |
| DOWN | Make simulation slower |
| 1 | Hunt Mode |
| 2 | Escape Mode |
| 3 | Mixed Mode |
| R | Reset/Start over |
| S | Save statistics |

## Three Game Modes

### 🎯 Hunt Mode
**Goal**: Agents learn to find food

**What happens**:
- Yellow food appears randomly
- Agents that find food get stronger
- Agents waste energy moving around
- Fitness = survival time + food eaten

**Timeline**:
- Gen 1-10: Random wandering
- Gen 10-30: Weak food-seeking patterns
- Gen 30+: Reliable food hunting

**Difficulty**: Easy ⭐

---

### ⚠️ Escape Mode
**Goal**: Agents learn to avoid predator

**What happens**:
- Red predator hunts the population
- Predator always chases nearest agent
- Caught agents lose most fitness
- Agents get penalized for wasting energy

**Timeline**:
- Gen 1-20: Random deaths
- Gen 20-50: Some agents survive by chance
- Gen 50-100: Evasion patterns emerge

**Difficulty**: Medium ⭐⭐

---

### ⚔️ Mixed Mode
**Goal**: Hunt food AND avoid predator

**What happens**:
- Both food and predator present
- Agents must decide: hunt or hide?
- Some agents will specialize
- Complex behaviors emerge

**Timeline**:
- Gen 1-50: Mostly chaos
- Gen 50-150: Some agents figure it out
- Gen 150+: Interesting strategies

**Difficulty**: Hard ⭐⭐⭐

## What to Watch For

### Early Game (Gen 0-20)
- Agents move randomly
- Some accidentally find food
- No clear patterns

### Mid Game (Gen 20-80)
- Populations split into types
- Some agents become "explorers"
- Some become "cautious"
- Fitness curves start climbing

### Late Game (Gen 80+)
- Population converges on best strategies
- Fitness plateaus (genetic diversity decreases)
- Can still see slow improvements

## Pro Tips

1. **Start with Hunt Mode**
   - Easiest to understand
   - Fastest convergence
   - Best for seeing clear evolution

2. **Watch the Green Agent**
   - This is the best agent
   - Shows what evolution "discovered"
   - Often moves in smooth, purposeful way

3. **Increase Speed**
   - Press UP arrow 5 times (5x speed)
   - See 100 generations per minute
   - Perfect for observing long-term trends

4. **Check Back Later**
   - Evolution is slow at first
   - After 5 minutes of 5x speed, you'll see real behavior
   - That's 500 generations!

5. **Switch Modes**
   - Press 1, 2, or 3 to switch
   - Watch population reset but agents have old brains
   - They need to re-evolve for new challenge

## Common Questions

**Q: Why are agents not improving?**
A: Give it time. Try Hunt mode first. Increase speed with UP arrow.

**Q: Can I edit the code?**
A: Absolutely! Try changing:
- `population_size` (more agents = more variation)
- `vision_range` (can agents see further?)
- `mutation_rate` (how much change per generation?)

**Q: What does "fitness" mean?**
A: Score showing how good an agent is:
- Hunt: Points for food + time alive
- Escape: Points for avoiding predator
- Mixed: Balance of both

**Q: Why do agents move weirdly?**
A: They're controlled by neural networks learning in real-time. Weird movements = they're still figuring it out!

**Q: Can I save my game?**
A: Press S to save stats (not the agents themselves). JSON file with all data.

## What's Actually Happening

This game uses **genetic algorithms** to evolve artificial brains:

1. **Neural Network** = Agent's brain (50 neurons total)
2. **Mutation** = Random changes to connections
3. **Selection** = Only good agents reproduce
4. **Time** = Millions of decisions across generations

Result: Agents learn without being programmed. They discover solutions themselves!

## Experiment Ideas

1. **Population Size Test**
   - Try `population_size = 10` vs `= 100`
   - Smaller = less diversity, may get stuck
   - Larger = slower, but better solutions

2. **Mutation Test**
   - Make mutations bigger/smaller
   - Faster/slower change
   - Watch convergence time change

3. **Mode Difficulty Progression**
   - Start Hunt (gen 1-100)
   - Switch Escape (reset, gen 1-200)
   - Switch Mixed (reset, gen 1-300)
   - How does difficulty ramp?

4. **Predator Strategy**
   - What does predator chase first?
   - Does it trap agents?
   - Can groups coordinate?

## Next Steps

- **Modify code**: Change neural network size, population size, etc.
- **Add features**: New game modes, obstacles, multiple food types
- **Study results**: Analyze saved JSON files for patterns
- **Share findings**: Document what evolution discovered

---

**Have fun watching evolution in action! 🧬**

Remember: These agents never get explicit instructions. They learn purely by survival.
That's the power of neuroevolution.
