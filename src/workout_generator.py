"""
Home Dumbbell Training Plan Generator
居家哑铃训练计划生成器

动作库定义在 exercise_data.py（与网站跟练页共用同一数据源）。
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from exercise_data import EXERCISES, MUSCLE_LABELS, MUSCLE_ORDER


class WorkoutGenerator:
    def __init__(self, level="beginner", days_per_week=3, mode="fullbody"):
        """
        :param level: 难度，beginner(新手) / intermediate(进阶)
        :param days_per_week: 每周训练天数，支持3或4天
        :param mode: 训练模式，fullbody(全身) / upper_lower(上下肢分化)
        """
        self.level = level
        self.days_per_week = days_per_week
        self.mode = mode
        self.exercise_library = self._init_exercises()

    def _init_exercises(self):
        """从共享动作库构建生成器所需的精简结构"""
        return {
            mg: [
                {
                    "name": ex["name"],
                    "name_cn": ex["name_cn"],
                    "beginner": ex["beginner"],
                    "intermediate": ex["intermediate"],
                    "rest": ex["rest"],
                    "cues": ex["cues"],
                    "mistakes": ex["mistakes"],
                }
                for ex in items
            ]
            for mg, items in EXERCISES.items()
        }

    def generate_fullbody_plan(self):
        """生成全身训练单课内容"""
        plan = []
        for mg in MUSCLE_ORDER:
            # 每个肌群选取2个核心动作
            for ex in self.exercise_library[mg][:2]:
                plan.append({
                    "muscle_group": mg,
                    "name": ex["name"],
                    "params": ex[self.level],
                    "rest": ex["rest"],
                })
        return plan

    def generate_upper_lower_plan(self):
        """生成上下肢分化计划（每周4练：上肢×2 + 下肢×2）"""
        sessions = {
            "upper_1": (["chest", "back", "shoulder", "arm"], 0),
            "lower_1": (["leg", "core"], 0),
            "upper_2": (["chest", "back", "shoulder", "arm"], 2),
            "lower_2": (["leg", "core"], 2),
        }
        plan = []
        for session, (muscle_groups, offset) in sessions.items():
            exercises = []
            for mg in muscle_groups:
                pool = self.exercise_library[mg]
                # 轮转取用，避免第二次训练与第一次完全重复
                rotated = pool[offset % len(pool):] + pool[:offset % len(pool)]
                for ex in rotated[:2]:
                    exercises.append({
                        "muscle_group": mg,
                        "name": ex["name"],
                        "params": ex[self.level],
                        "rest": ex["rest"],
                    })
            plan.append({"session": session, "exercises": exercises})
        return plan

    def print_upper_lower_plan(self):
        """打印上下肢分化周计划"""
        print(f"=== {self.level.upper()} Level Home Dumbbell Training Plan ===")
        print(f"Training frequency: {self.days_per_week} days/week (Upper/Lower split)\n")

        for idx, session in enumerate(self.generate_upper_lower_plan(), 1):
            print(f"--- Day {idx}: {session['session'].replace('_', ' ').title()} ---")
            for i, ex in enumerate(session["exercises"], 1):
                print(f"{i}. {ex['name']:30} | {ex['params']:20} | Rest: {ex['rest']}")
            print()

    def print_weekly_plan(self):
        """打印完整周训练计划"""
        if self.mode == "upper_lower":
            self.print_upper_lower_plan()
            return

        print(f"=== {self.level.upper()} Level Home Dumbbell Training Plan ===")
        print(f"Training frequency: {self.days_per_week} days/week (Full-body mode)\n")

        fullbody_workout = self.generate_fullbody_plan()
        for day in range(1, self.days_per_week + 1):
            print(f"--- Day {day}: Full-body Training ---")
            for idx, ex in enumerate(fullbody_workout, 1):
                print(f"{idx}. {ex['name']:30} | {ex['params']:20} | Rest: {ex['rest']}")
            print("\nRest 1 day between training days\n")


if __name__ == "__main__":
    # 示例：生成新手每周3练全身计划
    generator = WorkoutGenerator(level="beginner", days_per_week=3)
    generator.print_weekly_plan()
