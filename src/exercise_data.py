"""
Home Dumbbell Training Plan - 动作库（单一数据源）
Home Dumbbell Training Plan - Exercise Library (single source of truth)

每个动作包含：
  name       英文动作名
  name_cn    中文动作名
  beginner   新手参数（组×次数）
  intermediate 进阶参数
  rest       组间休息
  cues       动作要点（跟练指导）
  mistakes   常见错误
  art        示意图标识（对应 site/illustrations.py）
"""

EXERCISES = {
    "chest": [
        {
            "name": "Dumbbell Bench Press",
            "name_cn": "哑铃卧推",
            "beginner": "3 sets × 12 reps",
            "intermediate": "4 sets × 10 reps",
            "rest": "60s",
            "cues": [
                "肩胛骨后缩下沉，把胸廓锁住",
                "大臂下沉到与躯干约 45 度再回推",
                "下放时肘部略低于躯干水平",
                "推起顶点用胸肌挤压，肘关节不锁死",
            ],
            "mistakes": [
                "臀部拱起离凳，核心失稳",
                "下放过深压迫肩关节前侧",
                "靠手臂推伸而不是胸肌发力",
            ],
            "art": "bench_press",
        },
        {
            "name": "Incline Dumbbell Press",
            "name_cn": "上斜哑铃卧推",
            "beginner": "3 sets × 10 reps",
            "intermediate": "4 sets × 8 reps",
            "rest": "60s",
            "cues": [
                "靠背角度 30-45 度，专注上胸",
                "下放到手肘略低于上胸位置",
                "肩胛持续后缩，不要让肩膀前扣",
                "推起时顶点短暂停顿 1 秒",
            ],
            "mistakes": [
                "靠背过陡变成肩推",
                "靠背滑动导致腰部代偿",
            ],
            "art": "incline_press",
        },
        {
            "name": "Dumbbell Fly",
            "name_cn": "哑铃飞鸟",
            "beginner": "3 sets × 12 reps",
            "intermediate": "3 sets × 10 reps",
            "rest": "45s",
            "cues": [
                "手肘微屈并固定约 10-15 度",
                "以胸大肌带动手臂画出弧线",
                "下放到胸前有拉伸感为止",
                "全程慢放慢起，重量宁轻勿重",
            ],
            "mistakes": [
                "手臂完全伸直锁死关节",
                "借身体摆动甩起哑铃",
                "重量过大导致腰腹代偿",
            ],
            "art": "fly",
        },
    ],
    "back": [
        {
            "name": "Bent-Over Dumbbell Row",
            "name_cn": "俯身哑铃划船",
            "beginner": "3 sets × 12 reps/side",
            "intermediate": "4 sets × 10 reps/side",
            "rest": "60s",
            "cues": [
                "髋部后移屈膝，形成稳定的支撑",
                "背部保持中立挺直，颈部延续脊柱",
                "肘部沿身体两侧向后拉",
                "顶峰停顿 1 秒，主动挤压肩胛",
            ],
            "mistakes": [
                "弓背或圆背拉动重量",
                "用躯干起伏借力",
                "拉起时耸肩，把负荷给了斜方肌",
            ],
            "art": "bent_row",
        },
        {
            "name": "Single-Arm Dumbbell Row",
            "name_cn": "单臂哑铃划船",
            "beginner": "3 sets × 10 reps/side",
            "intermediate": "4 sets × 10 reps/side",
            "rest": "60s",
            "cues": [
                "支撑手与膝同高，背部保持平直",
                "肘部贴身后拉，不要外展",
                "躯干不旋转，靠背部发力",
                "缓慢下放至手臂完全伸展",
            ],
            "mistakes": [
                "躯干左右扭转借力",
                "支撑手过低造成腰部塌陷",
            ],
            "art": "single_row",
        },
        {
            "name": "Dumbbell Shrug",
            "name_cn": "哑铃耸肩",
            "beginner": "3 sets × 15 reps",
            "intermediate": "4 sets × 12 reps",
            "rest": "45s",
            "cues": [
                "肩膀垂直向上耸起，不向前伸",
                "顶峰保持 1 秒",
                "下落时肩胛充分下沉",
                "手臂保持自然伸直",
            ],
            "mistakes": [
                "屈肘变成划船",
                "头部前后移动甩重量",
            ],
            "art": "shrug",
        },
    ],
    "shoulder": [
        {
            "name": "Dumbbell Shoulder Press",
            "name_cn": "哑铃肩推",
            "beginner": "3 sets × 12 reps",
            "intermediate": "4 sets × 10 reps",
            "rest": "60s",
            "cues": [
                "核心收紧，肋骨下沉，不要塌腰",
                "前臂在头顶保持垂直",
                "推起时头部轻微后让给路径",
                "下放到耳朵高度即可",
            ],
            "mistakes": [
                "腰部过度后仰借力",
                "手臂过宽压迫肩峰",
                "下放过深造成肩关节撞击",
            ],
            "art": "shoulder_press",
        },
        {
            "name": "Lateral Raise",
            "name_cn": "哑铃侧平举",
            "beginner": "3 sets × 15 reps",
            "intermediate": "4 sets × 12 reps",
            "rest": "45s",
            "cues": [
                "肩胛平面略微前倾，避免耸肩",
                "抬到与地面平行即可",
                "小指略高于拇指",
                "下放时用 3 秒缓慢还原",
            ],
            "mistakes": [
                "重量过大借甩",
                "抬得过高变成耸肩",
                "用斜方肌上束代偿",
            ],
            "art": "lateral_raise",
        },
        {
            "name": "Front Raise",
            "name_cn": "哑铃前平举",
            "beginner": "3 sets × 12 reps",
            "intermediate": "3 sets × 10 reps",
            "rest": "45s",
            "cues": [
                "身体保持直立，不后仰",
                "双臂向前抬至与地面平行",
                "掌心相对，虎口朝下",
                "全程控制下落",
            ],
            "mistakes": [
                "借腰部后仰摆动",
                "抬过肩高变成推举",
            ],
            "art": "front_raise",
        },
    ],
    "arm": [
        {
            "name": "Dumbbell Bicep Curl",
            "name_cn": "哑铃弯举",
            "beginner": "3 sets × 12 reps",
            "intermediate": "4 sets × 10 reps",
            "rest": "45s",
            "cues": [
                "上臂贴紧体侧，全程不摆动",
                "肘部固定，只做屈伸",
                "下放至手臂完全伸展",
                "顶峰挤压肱二头肌 1 秒",
            ],
            "mistakes": [
                "腰部后仰借力",
                "行程过短只做半程",
                "两侧下放不同步",
            ],
            "art": "curl",
        },
        {
            "name": "Hammer Curl",
            "name_cn": "哑铃锤式弯举",
            "beginner": "3 sets × 12 reps",
            "intermediate": "3 sets × 10 reps",
            "rest": "45s",
            "cues": [
                "掌心相对握持，保持中立位",
                "路径与普通弯举一致",
                "手腕保持中立，不折腕",
                "前臂充分伸展再收缩",
            ],
            "mistakes": [
                "不自觉转成旋前弯举",
                "折腕",
            ],
            "art": "hammer_curl",
        },
        {
            "name": "Overhead Tricep Extension",
            "name_cn": "哑铃颈后臂屈伸",
            "beginner": "3 sets × 12 reps",
            "intermediate": "4 sets × 10 reps",
            "rest": "45s",
            "cues": [
                "上臂贴近耳朵固定不动",
                "屈肘让哑铃落到颈后",
                "伸展时上臂位置保持不变",
                "腰部不后仰",
            ],
            "mistakes": [
                "肘部大幅外展变成其他动作",
                "用腰部后仰推动重量",
            ],
            "art": "overhead_ext",
        },
    ],
    "leg": [
        {
            "name": "Dumbbell Goblet Squat",
            "name_cn": "高脚杯深蹲",
            "beginner": "3 sets × 15 reps",
            "intermediate": "4 sets × 12 reps",
            "rest": "60s",
            "cues": [
                "哑铃抱于胸前，肘部自然下垂",
                "膝盖对准脚尖方向",
                "下蹲时髋部先向后坐",
                "起身时脚跟发力，顶端收紧臀部",
            ],
            "mistakes": [
                "膝盖内扣",
                "脚跟离地或重心过度前移",
                "起身时臀部高于起始位置",
            ],
            "art": "goblet_squat",
        },
        {
            "name": "Dumbbell Romanian Deadlift",
            "name_cn": "哑铃罗马尼亚硬拉",
            "beginner": "3 sets × 12 reps",
            "intermediate": "4 sets × 10 reps",
            "rest": "60s",
            "cues": [
                "双手持铃置于大腿前",
                "髋部后推，脊柱保持中立",
                "下放到腿后侧有拉伸感",
                "感受腘绳肌发力回位",
            ],
            "mistakes": [
                "弓背下放",
                "用腰而不是髋部折叠",
                "下放过低超过小腿平行",
            ],
            "art": "rd",
        },
        {
            "name": "Dumbbell Reverse Lunge",
            "name_cn": "哑铃后撤箭步",
            "beginner": "3 sets × 10 reps/side",
            "intermediate": "3 sets × 12 reps/side",
            "rest": "45s",
            "cues": [
                "一脚向后撤步，而不是前跨",
                "前膝对准脚尖，膝盖不越界",
                "后膝下沉接近地面",
                "躯干保持直立",
            ],
            "mistakes": [
                "前膝越过脚尖",
                "前后脚距离过近",
                "躯干前倾",
            ],
            "art": "reverse_lunge",
        },
    ],
    "core": [
        {
            "name": "Dumbbell Plank",
            "name_cn": "哑铃平板支撑",
            "beginner": "3 sets × 30s",
            "intermediate": "3 sets × 60s",
            "rest": "30s",
            "cues": [
                "双手握住哑铃撑地，肘在肩正下方",
                "头、肩、髋、踝成一条直线",
                "臀部和腹部同时收紧",
                "均匀呼吸，不要憋气",
            ],
            "mistakes": [
                "臀部过高或腰部塌陷",
                "低头看地压迫颈椎",
            ],
            "art": "plank",
        },
        {
            "name": "Dumbbell Russian Twist",
            "name_cn": "哑铃俄罗斯转体",
            "beginner": "3 sets × 15 reps/side",
            "intermediate": "3 sets × 20 reps/side",
            "rest": "30s",
            "cues": [
                "坐姿后倾约 45 度，背部挺直",
                "双手持铃于胸前随躯干转动",
                "转动来自躯干而不是手臂",
                "缓慢还原，不借助甩臂",
            ],
            "mistakes": [
                "用手臂甩动哑铃",
                "弓背圆腰",
                "转体幅度过大失去平衡",
            ],
            "art": "russian_twist",
        },
    ],
}

MUSCLE_LABELS = {
    "chest": "胸部",
    "back": "背部",
    "shoulder": "肩部",
    "arm": "手臂",
    "leg": "腿部",
    "core": "核心",
}

MUSCLE_ORDER = ["chest", "back", "shoulder", "arm", "leg", "core"]
