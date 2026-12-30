# Home Dumbbell Training Plan
居家哑铃训练计划

## 项目简介
面向居家健身人群的系统化哑铃训练方案，包含分难度训练计划、标准化动作库、自动生成脚本与静态站点，无需健身房器械即可落地执行。

## 在线站点
**https://rdhuht.github.io/Home-Dumbbell-Training-Plan/**

## 跟练功能
- **跟练播放器**（`follow.html`）：逐动作推进，显示示意图 + 动作要点 + 常见错误，组间自动倒计时，支持中文语音播报
- **动作示意图**：全部 17 个动作的 SVG 简笔图，标注运动路径与关键姿势（`site/illustrations.py`）
- **动作库**：每个动作配套 3-4 条动作要点与常见错误提示（`src/exercise_data.py`）

## 目录结构
```
├── docs/          # 需求文档与训练指南资料
├── src/           # 动作库数据 + 训练计划生成代码
├── plans/         # 现成训练计划文档
└── site/          # 静态站点构建脚本（示意图 / 跟练播放器）
```

## 快速开始
1. 健身新手直接查看 `plans/beginner_fullbody_weekly.md` 即可开始训练
2. 进阶用户查看 `plans/intermediate_upper_lower.md`（上下肢分化，每周四练）
3. 自定义计划可运行 `src/workout_generator.py` 生成专属训练方案
4. 训练安全与进阶规则详见 `docs/training_guide.md`

## 训练计划生成器
```bash
# 新手全身训练（每周3练）
python src/workout_generator.py

# 进阶上下肢分化（每周4练）
python -c "
from src.workout_generator import WorkoutGenerator
WorkoutGenerator(level='intermediate', days_per_week=4, mode='upper_lower').print_weekly_plan()
"
```

## 构建静态站点
```bash
pip install markdown
python site/build_site.py     # 输出至 site/public/
```

## 支持的训练模式
- ✅ 新手全身训练（每周3练）
- ✅ 进阶上下肢分化（每周4练）
- ✅ 全动作库覆盖六大肌群
