import pygame
import numpy as np
import math
import random
from enum import Enum
from dataclasses import dataclass
from typing import List, Tuple, Optional
import json
from datetime import datetime


class GameMode(Enum):
    HUNT = "hunt"
    ESCAPE = "escape"
    MIXED = "mixed"


@dataclass
class Color:
    BLACK = (15, 20, 35)
    DARK_BLUE = (25, 35, 60)
    GRID = (30, 50, 100)
    AGENT = (100, 180, 255)
    AGENT_BEST = (0, 255, 136)
    FOOD = (255, 215, 0)
    PREDATOR = (255, 68, 68)
    TEXT = (200, 220, 240)
    STAT_GOOD = (0, 255, 136)
    STAT_BAD = (255, 100, 100)


class NeuralNetwork:
    """Neural network for agent brains - input: 10, hidden: [16, 16], output: 2"""

    def __init__(self, input_size: int = 10, hidden_sizes: List[int] = None, output_size: int = 2):
        if hidden_sizes is None:
            hidden_sizes = [16, 16]
        
        self.input_size = input_size
        self.hidden_sizes = hidden_sizes
        self.output_size = output_size
        
        layer_sizes = [input_size] + hidden_sizes + [output_size]
        self.weights = []
        self.biases = []
        
        for i in range(len(layer_sizes) - 1):
            w = np.random.randn(layer_sizes[i], layer_sizes[i + 1]) * 0.5
            b = np.random.randn(layer_sizes[i + 1]) * 0.5
            self.weights.append(w)
            self.biases.append(b)

    def forward(self, inputs: np.ndarray) -> np.ndarray:
        """Forward pass: input(10) -> hidden(16) -> hidden(16) -> output(2)"""
        layer = inputs
        
        for i, (w, b) in enumerate(zip(self.weights, self.biases)):
            layer = np.dot(layer, w) + b
            if i < len(self.weights) - 1:
                layer = np.maximum(0, layer)  # ReLU for hidden
            else:
                layer = np.tanh(layer)  # Tanh for output
        
        return layer

    def clone(self) -> 'NeuralNetwork':
        """Create exact copy for breeding"""
        clone = NeuralNetwork(self.input_size, self.hidden_sizes, self.output_size)
        for i in range(len(self.weights)):
            clone.weights[i] = self.weights[i].copy()
            clone.biases[i] = self.biases[i].copy()
        return clone

    def mutate(self, mutation_rate: float = 0.1, mutation_strength: float = 0.3):
        """Randomly mutate weights and biases"""
        for w in self.weights:
            mask = np.random.random(w.shape) < mutation_rate
            w[mask] += np.random.randn(*w[mask].shape) * mutation_strength
        
        for b in self.biases:
            mask = np.random.random(b.shape) < mutation_rate
            b[mask] += np.random.randn(np.sum(mask)) * mutation_strength


class Agent:
    """AI Agent with neural network brain"""

    def __init__(self, x: float, y: float, game_mode: GameMode = GameMode.HUNT):
        self.x = x
        self.y = y
        self.angle = random.uniform(0, 2 * math.pi)
        self.speed = 0.0
        self.turn_speed = 0.0
        self.radius = 5
        self.vision_range = 150
        
        # Brain: 10 inputs -> 16 hidden -> 16 hidden -> 2 outputs
        self.brain = NeuralNetwork(input_size=10, hidden_sizes=[16, 16], output_size=2)
        
        self.fitness = 0.0
        self.energy = 100.0
        self.max_energy = 100.0
        self.lifetime = 0
        self.food_eaten = 0
        self.game_mode = game_mode

    def get_sensors(self, food: Tuple[float, float], predator: Optional['Predator'] = None) -> np.ndarray:
        """
        Get 10 sensor inputs from environment
        [food_cos, food_sin, food_dist, pred_cos, pred_sin, pred_dist, energy, angle_sin, angle_cos, boundary]
        """
        sensors = []
        
        # Food sensing (3)
        food_dx = food[0] - self.x
        food_dy = food[1] - self.y
        food_dist = math.sqrt(food_dx**2 + food_dy**2)
        food_angle = math.atan2(food_dy, food_dx) - self.angle
        
        sensors.append(math.cos(food_angle))
        sensors.append(math.sin(food_angle))
        sensors.append(max(0, 1 - food_dist / self.vision_range))
        
        # Predator sensing (3)
        if predator:
            pred_dx = predator.x - self.x
            pred_dy = predator.y - self.y
            pred_dist = math.sqrt(pred_dx**2 + pred_dy**2)
            pred_angle = math.atan2(pred_dy, pred_dx) - self.angle
            
            sensors.append(math.cos(pred_angle))
            sensors.append(math.sin(pred_angle))
            sensors.append(max(0, 1 - pred_dist / self.vision_range))
        else:
            sensors.extend([0, 0, 0])
        
        # Self state (3)
        sensors.append(self.energy / self.max_energy)
        sensors.append(math.sin(self.angle))
        sensors.append(math.cos(self.angle))
        
        # Boundary (1)
        boundary_dist = min(self.x, self.y, 1200 - self.x, 800 - self.y)
        sensors.append(max(0, 1 - boundary_dist / 100))
        
        return np.array(sensors, dtype=np.float32)

    def think(self, food: Tuple[float, float], predator: Optional['Predator'] = None):
        """Use neural network to decide movement"""
        sensors = self.get_sensors(food, predator)
        outputs = self.brain.forward(sensors)
        
        self.speed = max(-1, min(1, float(outputs[0])))
        self.turn_speed = max(-1, min(1, float(outputs[1])))

    def update(self, food: Tuple[float, float], width: int, height: int) -> bool:
        """Update position and check for food"""
        self.angle += self.turn_speed * 0.1
        self.x += math.cos(self.angle) * self.speed * 2.5
        self.y += math.sin(self.angle) * self.speed * 2.5
        
        # Energy drain
        self.energy -= 0.08 + abs(self.speed) * 0.2 + abs(self.turn_speed) * 0.1
        
        # Wrap at boundaries
        self.x = max(self.radius, min(width - self.radius, self.x))
        self.y = max(self.radius, min(height - self.radius, self.y))
        
        # Food collision
        food_eaten = False
        dx = food[0] - self.x
        dy = food[1] - self.y
        dist = math.sqrt(dx**2 + dy**2)
        
        if dist < self.radius + 5:
            self.energy = min(self.max_energy, self.energy + 35)
            self.food_eaten += 1
            self.fitness += 50
            food_eaten = True
        
        # Survival fitness
        self.fitness += 0.05
        self.lifetime += 1
        
        return food_eaten

    def check_predator_collision(self, predator: 'Predator') -> bool:
        """Check if caught and apply penalty"""
        dx = predator.x - self.x
        dy = predator.y - self.y
        dist = math.sqrt(dx**2 + dy**2)
        
        if dist < self.radius + predator.radius:
            self.fitness *= 0.3
            return True
        return False

    def clone(self) -> 'Agent':
        """Create offspring with same brain"""
        clone = Agent(self.x, self.y, self.game_mode)
        clone.brain = self.brain.clone()
        return clone

    def is_alive(self) -> bool:
        return self.energy > 0

    def reset_for_generation(self):
        """Reset for new generation"""
        self.x = random.uniform(50, 1150)
        self.y = random.uniform(50, 750)
        self.angle = random.uniform(0, 2 * math.pi)
        self.energy = self.max_energy
        self.fitness = 0.0
        self.lifetime = 0
        self.food_eaten = 0


class Predator:
    """AI Predator that hunts agents"""

    def __init__(self, x: float = 150, y: float = 150):
        self.x = x
        self.y = y
        self.radius = 8
        self.speed = 1.8

    def update(self, agents: List[Agent], width: int, height: int):
        """Chase nearest living agent"""
        alive_agents = [a for a in agents if a.is_alive()]
        
        if not alive_agents:
            return
        
        closest = min(alive_agents, key=lambda a: (a.x - self.x)**2 + (a.y - self.y)**2)
        
        dx = closest.x - self.x
        dy = closest.y - self.y
        dist = math.sqrt(dx**2 + dy**2)
        
        if dist > 0:
            self.x += (dx / dist) * self.speed
            self.y += (dy / dist) * self.speed
        
        self.x = max(self.radius, min(width - self.radius, self.x))
        self.y = max(self.radius, min(height - self.radius, self.y))


class Game:
    """Main game logic and evolution"""

    def __init__(self, width: int = 1200, height: int = 800, game_mode: GameMode = GameMode.HUNT):
        self.width = width
        self.height = height
        self.game_mode = game_mode
        
        self.population_size = 50
        self.population = [Agent(random.uniform(50, width - 50),
                                random.uniform(50, height - 50),
                                game_mode)
                          for _ in range(self.population_size)]
        
        self.food = (random.uniform(100, width - 100), random.uniform(100, height - 100))
        self.predator = Predator() if game_mode != GameMode.HUNT else None
        
        self.generation = 0
        self.time_step = 0
        self.max_time_steps = 400
        self.history = []
        
        self.best_fitness_ever = 0

    def reset_game(self):
        """Reset for new mode"""
        self.population = [Agent(random.uniform(50, self.width - 50),
                                random.uniform(50, self.height - 50),
                                self.game_mode)
                          for _ in range(self.population_size)]
        self.generation = 0
        self.time_step = 0
        self.history = []

    def update(self):
        """Update simulation"""
        for agent in self.population:
            if agent.is_alive():
                agent.think(self.food, self.predator)
                food_eaten = agent.update(self.food, self.width, self.height)
                
                if food_eaten:
                    self.food = (random.uniform(100, self.width - 100),
                               random.uniform(100, self.height - 100))
                
                if self.predator:
                    if agent.check_predator_collision(self.predator):
                        agent.energy = -1
        
        if self.predator:
            self.predator.update(self.population, self.width, self.height)
        
        self.time_step += 1
        
        if self.time_step >= self.max_time_steps:
            self.evolve()
            self.time_step = 0

    def evolve(self):
        """Evolution step"""
        alive = [a for a in self.population if a.is_alive()]
        
        if not alive:
            alive = self.population[:10]
        
        alive.sort(key=lambda a: a.fitness, reverse=True)
        
        total_fitness = sum(a.fitness for a in alive)
        avg_fitness = total_fitness / len(alive) if alive else 0
        best_fitness = alive[0].fitness if alive else 0
        
        if best_fitness > self.best_fitness_ever:
            self.best_fitness_ever = best_fitness
        
        self.history.append({
            'generation': self.generation,
            'best_fitness': best_fitness,
            'avg_fitness': avg_fitness,
            'population_alive': len(alive)
        })
        
        # Selection
        survivors = alive[:max(5, len(alive) // 6)]
        
        # Breeding - THIS IS THE KEY LINE THAT MUST USE brain.mutate()
        new_population = [a.clone() for a in survivors]
        
        while len(new_population) < self.population_size:
            parent = random.choice(survivors)
            child = parent.clone()
            child.brain.mutate(mutation_rate=0.15, mutation_strength=0.4)  # CORRECT: mutate the BRAIN
            child.reset_for_generation()
            new_population.append(child)
        
        self.population = new_population
        self.generation += 1

    def get_stats(self) -> dict:
        """Get stats"""
        alive = [a for a in self.population if a.is_alive()]
        
        if alive:
            fitnesses = [a.fitness for a in alive]
            return {
                'generation': self.generation,
                'population_size': len(self.population),
                'alive': len(alive),
                'best_fitness': max(fitnesses),
                'avg_fitness': sum(fitnesses) / len(fitnesses),
                'best_fitness_ever': self.best_fitness_ever
            }
        return {
            'generation': self.generation,
            'population_size': len(self.population),
            'alive': 0,
            'best_fitness': 0,
            'avg_fitness': 0,
            'best_fitness_ever': self.best_fitness_ever
        }


class GameVisualizer:
    """Visualization with Pygame"""

    def __init__(self, width: int = 1200, height: int = 800):
        self.width = width
        self.height = height
        self.font_small = pygame.font.Font(None, 20)
        self.font_medium = pygame.font.Font(None, 28)
        self.font_large = pygame.font.Font(None, 48)
        self.clock = pygame.time.Clock()

    def draw_game(self, screen: pygame.Surface, game: Game):
        """Draw game state"""
        screen.fill(Color.BLACK)
        
        # Grid
        for x in range(0, self.width, 50):
            pygame.draw.line(screen, Color.GRID, (x, 0), (x, self.height), 1)
        for y in range(0, self.height, 50):
            pygame.draw.line(screen, Color.GRID, (0, y), (self.width, y), 1)
        
        # Food
        pygame.draw.circle(screen, Color.FOOD, (int(game.food[0]), int(game.food[1])), 6)
        
        # Predator
        if game.predator:
            pygame.draw.circle(screen, Color.PREDATOR,
                              (int(game.predator.x), int(game.predator.y)),
                              game.predator.radius)
        
        # Agents
        alive_agents = [a for a in game.population if a.is_alive()]
        
        if alive_agents:
            best_agent = max(alive_agents, key=lambda a: a.fitness)
            
            for agent in alive_agents:
                color = Color.AGENT_BEST if agent == best_agent else Color.AGENT
                
                pygame.draw.circle(screen, color,
                                 (int(agent.x), int(agent.y)), agent.radius)
                
                # Direction
                end_x = agent.x + math.cos(agent.angle) * 12
                end_y = agent.y + math.sin(agent.angle) * 12
                pygame.draw.line(screen, color,
                               (int(agent.x), int(agent.y)),
                               (int(end_x), int(end_y)), 2)

    def draw_ui(self, screen: pygame.Surface, game: Game, paused: bool = False):
        """Draw UI"""
        stats = game.get_stats()
        
        panel_height = 120
        pygame.draw.rect(screen, Color.DARK_BLUE, (0, self.height - panel_height, self.width, panel_height))
        pygame.draw.line(screen, Color.GRID, (0, self.height - panel_height), (self.width, self.height - panel_height), 2)
        
        y_offset = self.height - 110
        
        info_texts = [
            f"GEN: {stats['generation']} | MODE: {game.game_mode.value.upper()} | FPS: {int(self.clock.get_fps())}",
            f"Population: {stats['alive']}/{stats['population_size']} | Best: {stats['best_fitness']:.1f} | Avg: {stats['avg_fitness']:.1f}",
            f"All-Time Best: {stats['best_fitness_ever']:.1f} | Status: {'PAUSED' if paused else 'RUNNING'}"
        ]
        
        for i, text in enumerate(info_texts):
            surf = self.font_small.render(text, True, Color.TEXT)
            screen.blit(surf, (20, y_offset + i * 25))
        
        mode_color = {
            GameMode.HUNT: Color.STAT_GOOD,
            GameMode.ESCAPE: Color.STAT_BAD,
            GameMode.MIXED: (255, 150, 0)
        }
        mode_rect = pygame.Rect(self.width - 200, self.height - 110, 180, 100)
        pygame.draw.rect(screen, Color.DARK_BLUE, mode_rect)
        pygame.draw.rect(screen, mode_color[game.game_mode], mode_rect, 2)
        
        mode_text = self.font_medium.render(game.game_mode.value.upper(), True, mode_color[game.game_mode])
        screen.blit(mode_text, (self.width - 180, self.height - 100))

    def draw_title(self, screen: pygame.Surface):
        """Title screen"""
        title_surf = self.font_large.render("GENETIC NEURAL NETWORK", True, Color.AGENT_BEST)
        subtitle_surf = self.font_medium.render("Neuroevolution Game", True, Color.TEXT)
        
        screen.blit(title_surf, (self.width // 2 - title_surf.get_width() // 2, 50))
        screen.blit(subtitle_surf, (self.width // 2 - subtitle_surf.get_width() // 2, 120))

    def handle_mode_selection(self, screen: pygame.Surface) -> Optional[GameMode]:
        """Mode selection"""
        selecting = True
        
        buttons = {
            'hunt': pygame.Rect(100, 300, 300, 100),
            'escape': pygame.Rect(450, 300, 300, 100),
            'mixed': pygame.Rect(800, 300, 300, 100)
        }
        
        while selecting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return None
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = event.pos
                    for mode, rect in buttons.items():
                        if rect.collidepoint(mouse_pos):
                            return GameMode(mode)
            
            screen.fill(Color.BLACK)
            self.draw_title(screen)
            
            for mode, rect in buttons.items():
                color = Color.AGENT_BEST if mode == 'hunt' else (Color.STAT_BAD if mode == 'escape' else (255, 150, 0))
                pygame.draw.rect(screen, color, rect, 3)
                
                text_map = {'hunt': '🎯 HUNT', 'escape': '⚠️ ESCAPE', 'mixed': '⚔️ MIXED'}
                text = self.font_medium.render(text_map[mode], True, color)
                screen.blit(text, (rect.centerx - text.get_width() // 2, rect.centery - text.get_height() // 2))
            
            pygame.display.flip()
            self.clock.tick(60)
        
        return None


def main():
    """Main game loop"""
    pygame.init()
    
    WIDTH, HEIGHT = 1200, 800
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Genetic Neural Network Game")
    
    visualizer = GameVisualizer(WIDTH, HEIGHT)
    
    game_mode = visualizer.handle_mode_selection(screen)
    if game_mode is None:
        pygame.quit()
        return
    
    game = Game(WIDTH, HEIGHT, game_mode)
    
    paused = False
    running = True
    speed_multiplier = 1
    clock = pygame.time.Clock()
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_r:
                    game.reset_game()
                elif event.key == pygame.K_UP:
                    speed_multiplier = min(5, speed_multiplier + 1)
                elif event.key == pygame.K_DOWN:
                    speed_multiplier = max(1, speed_multiplier - 1)
                elif event.key == pygame.K_1:
                    game.game_mode = GameMode.HUNT
                    game.reset_game()
                elif event.key == pygame.K_2:
                    game.game_mode = GameMode.ESCAPE
                    game.reset_game()
                elif event.key == pygame.K_3:
                    game.game_mode = GameMode.MIXED
                    game.reset_game()
        
        if not paused:
            for _ in range(speed_multiplier):
                game.update()
        
        visualizer.draw_game(screen, game)
        visualizer.draw_ui(screen, game, paused)
        
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()


if __name__ == "__main__":
    main()
