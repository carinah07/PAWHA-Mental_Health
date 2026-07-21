SEVERITY_MESSAGES = {
    "phq9": {
        "Minimal": (
            "**Your score suggests you're doing well emotionally.**\n\n"
            "Your responses indicate minimal to no signs of depression. That's great to hear! "
            "Keep maintaining your current habits — regular exercise, good sleep, and staying connected with loved ones.\n\n"
            "**Tips to stay well:**\n"
            "- Keep a gratitude journal\n"
            "- Stay physically active\n"
            "- Maintain a consistent sleep schedule\n\n"
            "You're on the right track! Keep taking care of yourself."
        ),
        "Mild": (
            "**Your score suggests mild mood concerns.**\n\n"
            "You may be experiencing some mild symptoms. This is common and often manageable with self-care.\n\n"
            "**Suggestions that may help:**\n"
            "- Talk to someone you trust about how you feel\n"
            "- Try relaxation techniques like deep breathing\n"
            "- Engage in activities you usually enjoy\n"
            "- Ensure you're getting enough rest\n\n"
            "If these feelings persist, consider speaking with a counselor. You deserve support."
        ),
        "Moderate": (
            "**Your score suggests moderate symptoms that may need attention.**\n\n"
            "It's important to acknowledge what you're feeling. Reaching out for support is a sign of strength.\n\n"
            "**What you can do:**\n"
            "- Consider speaking with a mental health professional\n"
            "- Reach out to a trusted friend or family member\n"
            "- Practice grounding exercises when feeling overwhelmed\n"
            "- Set small, achievable daily goals\n\n"
            "You don't have to go through this alone. Help is available and you matter."
        ),
        "Moderately Severe": (
            "**Your score suggests considerably distressing symptoms.**\n\n"
            "Please take your feelings seriously. What you're experiencing is real and worthy of attention.\n\n"
            "**Recommended steps:**\n"
            "- Seek professional support as soon as possible\n"
            "- Contact a counselor or psychologist\n"
            "- Let someone close to you know how you're feeling\n"
            "- Avoid isolating yourself, even when it feels hard\n\n"
            "Reaching out for help is the bravest step you can take. You are not alone."
        ),
        "Severe": (
            "**Your score suggests severe symptoms that need immediate attention.**\n\n"
            "Your wellbeing matters. Please do not go through this alone.\n\n"
            "**Immediate steps to take:**\n"
            "- Contact a mental health professional right away\n"
            "- Reach out to a trusted person in your life\n"
            "- If you're having thoughts of harm, call a crisis helpline immediately\n"
            "- Go to your nearest health facility if needed\n\n"
            "You are valuable and your life matters. Please seek help now."
        ),
    },
    "gad7": {
        "Minimal": (
            "**Your score suggests minimal anxiety — you're doing well!**\n\n"
            "Your responses show low levels of anxiety, which is a positive sign. "
            "Continue practicing the habits that keep you balanced.\n\n"
            "**Staying balanced:**\n"
            "- Practice mindfulness or meditation\n"
            "- Stay connected with supportive people\n"
            "- Keep a healthy routine\n\n"
            "Well done on taking care of your mental health!"
        ),
        "Mild": (
            "**Your score suggests mild anxiety.**\n\n"
            "Some worry is a normal part of life, and there are simple ways to manage it.\n\n"
            "**What may help:**\n"
            "- Try deep breathing exercises when you feel anxious\n"
            "- Write down your worries to get them out of your head\n"
            "- Limit caffeine and screen time before bed\n"
            "- Go for a walk or move your body\n\n"
            "These feelings are manageable. Be kind to yourself."
        ),
        "Moderate": (
            "**Your score suggests moderate anxiety.**\n\n"
            "It's okay to feel this way. Many people experience anxiety, and there is support available.\n\n"
            "**Steps to consider:**\n"
            "- Practice grounding techniques (5-4-3-2-1 method)\n"
            "- Talk to someone you trust about your worries\n"
            "- Consider speaking with a counselor\n"
            "- Create a calming bedtime routine\n\n"
            "You are stronger than your anxiety. Take it one step at a time."
        ),
        "Severe": (
            "**Your score suggests severe anxiety that needs attention.**\n\n"
            "Please take this seriously. Your mental health is important.\n\n"
            "**What to do now:**\n"
            "- Contact a mental health professional\n"
            "- Reach out to a trusted friend or family member\n"
            "- Practice calming breathing: inhale 4s, hold 4s, exhale 6s\n"
            "- If symptoms feel overwhelming, visit a health facility\n\n"
            "You don't have to face this alone. Help is available."
        ),
    },
    "sdq": {
        "Normal": (
            "**Your child's responses are within the normal range.**\n\n"
            "This is encouraging! Your child appears to be doing well emotionally and behaviorally.\n\n"
            "**Tips to keep supporting your child:**\n"
            "- Continue providing a loving and stable environment\n"
            "- Encourage open communication\n"
            "- Praise their efforts and strengths\n"
            "- Spend quality time together\n\n"
            "You're doing a great job supporting your child's wellbeing."
        ),
        "Borderline": (
            "**Your child's responses show some areas of concern.**\n\n"
            "This doesn't mean there's a serious problem, but it may be worth paying closer attention.\n\n"
            "**Suggestions:**\n"
            "- Observe your child's behavior in different settings\n"
            "- Talk gently with your child about how they're feeling\n"
            "- Maintain consistent routines at home\n"
            "- Consider discussing with a school counselor\n\n"
            "Early support can make a big difference. You're doing the right thing by paying attention."
        ),
        "Abnormal": (
            "**Your child's responses indicate significant concerns that need attention.**\n\n"
            "Please take this seriously. Your child may benefit from professional support.\n\n"
            "**Recommended steps:**\n"
            "- Consult a child psychologist or counselor\n"
            "- Talk with your child's teacher about their behavior at school\n"
            "- Create a safe, calm environment at home\n"
            "- Be patient and listen without judgment\n\n"
            "Getting help early is the best gift you can give your child. You are not alone in this."
        ),
    },
}

CHATBOT_FALLBACK = (
    "Thank you for reaching out to Mia. I'm here to support you, "
    "though I'm currently running in offline mode with limited responses.\n\n"
    "**Here are some general tips that may help:**\n"
    "- **Breathe deeply:** Inhale for 4 seconds, hold for 4, exhale for 6\n"
    "- **Ground yourself:** Name 5 things you can see, 4 you can touch, 3 you can hear, 2 you can smell, 1 you can taste\n"
    "- **Reach out:** Talk to someone you trust about how you're feeling\n"
    "- **Move your body:** A short walk can help shift your mood\n\n"
    "If you're in crisis, please contact a mental health helpline or visit your nearest health facility.\n\n"
    "When the internet connection is restored, I'll be able to respond with more personalized support."
)


def get_assessment_fallback(assessment_type, score, severity, age_group, is_child=False):
    type_key = "sdq" if is_child else assessment_type
    severity_msgs = SEVERITY_MESSAGES.get(type_key, {})
    msg = severity_msgs.get(severity, severity_msgs.get("Moderate", ""))
    intro = "*I'm currently offline, so this is a general response based on your results.*\n\n"
    return intro + msg
