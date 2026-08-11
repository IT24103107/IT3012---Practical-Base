# simulator.py
from visual_grid_game import VisualGridHuntGame
from agent import ModelBasedAgent

def run_grid_hunt():
    walls = [(0, 1), (2, 0)]
    env = VisualGridHuntGame(width=4, height=4, num_food=0, num_opponents=0, custom_walls=walls)
    env.food_positions = {(3, 3)}
    agent = ModelBasedAgent()

    print("=== Model-Based Agent Trap Simulation Started ===")
    while not env.is_done():
        percept = env.get_percept()
        action = agent.sense_and_act(percept)
        env.execute_action(action)
        print(f"Step {env.steps}: Pos={env.agent_pos} Facing={env.facing} | wall_ahead={percept['wall_ahead']} food_here={percept['food_here']} | Action={action} | Score={env.score}")

    print(f"\nSimulation Ended. Final Score: {env.score} after {env.steps} steps.")

if __name__ == "__main__":
    run_grid_hunt()