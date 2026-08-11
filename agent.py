# agent.py
import random


class GreedyGridAgent:
    """A simple agent that tries to move around systematically to clear the grid."""

    def __init__(self):
        self.actions_pool = ['Up', 'Down', 'Left', 'Right']

    def sense_and_act(self, percept: dict) -> str:
        return random.choice(self.actions_pool)


class SimpleReflexAgent:
    """Simple reflex agent: acts only on current percept booleans."""

    def sense_and_act(self, percept: dict) -> str:
        # Pure condition-action rules using only the current percepts.
        if percept.get('food_here') or percept.get('smells_food'):
            return 'Up'
        if percept.get('wall_ahead') or percept.get('hit_wall'):
            return 'Left'
        return 'Right'


class ModelBasedAgent:
    """Model-based agent: remembers visited cells and avoids repeated loops."""

    def __init__(self):
        self.visited_cells = set()
        self.blocked_actions = {}
        self.last_pos = None
        self.last_action = None
        self.facing = 'Up'
        self.moves = ['Up', 'Right', 'Down', 'Left']

    def _delta(self, direction: str) -> tuple[int, int]:
        return {
            'Up': (0, 1),
            'Right': (1, 0),
            'Down': (0, -1),
            'Left': (-1, 0),
        }[direction]

    def _turn_left(self, direction: str) -> str:
        return {
            'Up': 'Left',
            'Left': 'Down',
            'Down': 'Right',
            'Right': 'Up',
        }[direction]

    def _turn_right(self, direction: str) -> str:
        return {
            'Up': 'Right',
            'Right': 'Down',
            'Down': 'Left',
            'Left': 'Up',
        }[direction]

    def _move(self, position: tuple[int, int], action: str) -> tuple[int, int]:
        dx, dy = self._delta(action)
        return (position[0] + dx, position[1] + dy)

    def _record_blocked(self, prev_pos: tuple[int, int], action: str, new_pos: tuple[int, int]):
        if action is None:
            return
        if prev_pos == new_pos:
            self.blocked_actions.setdefault(prev_pos, set()).add(action)

    def _preferred_actions(self, position: tuple[int, int]):
        blocked = self.blocked_actions.get(position, set())
        return [move for move in self.moves if move not in blocked]

    def sense_and_act(self, percept: dict) -> str:
        current_pos = tuple(percept['agent_pos'])

        if self.last_pos is not None and self.last_action is not None:
            predicted_pos = self._move(self.last_pos, self.last_action)
            self._record_blocked(self.last_pos, self.last_action, current_pos if current_pos == self.last_pos else predicted_pos)

        self.visited_cells.add(current_pos)
        self.last_pos = current_pos

        if percept.get('smells_food'):
            action = 'Up'
        elif percept.get('wall_ahead'):
            left = self._turn_left(self.facing)
            right = self._turn_right(self.facing)
            candidates = [left, right, self._turn_right(right), self._turn_left(left)]
            for candidate in candidates:
                if candidate in self._preferred_actions(current_pos):
                    action = candidate
                    break
            else:
                action = 'Up'
        else:
            forward = self.facing
            if forward in self._preferred_actions(current_pos) and self._move(current_pos, forward) not in self.visited_cells:
                action = forward
            else:
                action = next((move for move in self._preferred_actions(current_pos)
                               if self._move(current_pos, move) not in self.visited_cells), forward)

        self.last_action = action
        self.facing = action
        return action


class SearchAgent:
    """Provides a BFS shortest-path search over the grid."""

    def __init__(self):
        pass

    def bfs_search(self, start_pos, goal_pos, walls, grid_size):
        width, height = grid_size
        walls_set = set(tuple(w) for w in walls)

        from collections import deque

        moves = [
            ('Up', (0, 1)),
            ('Right', (1, 0)),
            ('Down', (0, -1)),
            ('Left', (-1, 0)),
        ]

        start = tuple(start_pos)
        goal = tuple(goal_pos)
        q = deque()
        q.append((start, []))
        visited = {start}

        while q:
            pos, path = q.popleft()
            if pos == goal:
                return path

            x, y = pos
            for name, (dx, dy) in moves:
                nx, ny = x + dx, y + dy
                if not (0 <= nx < width and 0 <= ny < height):
                    continue
                if (nx, ny) in walls_set:
                    continue
                if (nx, ny) in visited:
                    continue
                visited.add((nx, ny))
                q.append(((nx, ny), path + [name]))

        return None