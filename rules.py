RULES = [
    # Insomnia rules
    {"id": "R001", "disorder": "Insomnia", "cf": 0.22,
     "description": "Often difficulty falling asleep supports insomnia risk.",
     "condition": lambda f: f.get("sleep_delay") == "Often"},

    {"id": "R002", "disorder": "Insomnia", "cf": 0.15,
     "description": "Sometimes difficulty falling asleep with low sleep duration supports insomnia.",
     "condition": lambda f: f.get("sleep_delay") == "Sometimes" and f.get("sleep_hours", 0) < 6},

    {"id": "R003", "disorder": "Insomnia", "cf": 0.20,
     "description": "Frequent night awakenings support insomnia risk.",
     "condition": lambda f: f.get("night_wakeup") == "Often"},

    {"id": "R004", "disorder": "Insomnia", "cf": 0.16,
     "description": "Waking too early frequently supports insomnia.",
     "condition": lambda f: f.get("wake_too_early") == "Often"},

    {"id": "R005", "disorder": "Insomnia", "cf": 0.18,
     "description": "Sleep difficulty lasting 3 or more weeks increases insomnia confidence.",
     "condition": lambda f: f.get("duration_weeks", 0) >= 3 and f.get("sleep_delay") == "Often"},

    {"id": "R006", "disorder": "Insomnia", "cf": 0.15,
     "description": "Very low sleep duration with daytime tiredness supports insomnia.",
     "condition": lambda f: f.get("sleep_hours", 0) < 5 and f.get("day_sleepiness") in ["Mild", "Moderate", "Severe"]},

    {"id": "R007", "disorder": "Insomnia", "cf": 0.14,
     "description": "High stress with difficulty sleeping supports insomnia.",
     "condition": lambda f: f.get("stress") == "High" and f.get("sleep_delay") == "Often"},

    {"id": "R008", "disorder": "Insomnia", "cf": 0.12,
     "description": "Night caffeine with difficulty sleeping increases insomnia risk.",
     "condition": lambda f: f.get("caffeine") == "Often" and f.get("sleep_delay") == "Often"},

    {"id": "R009", "disorder": "Insomnia", "cf": 0.10,
     "description": "High screen use before bed can delay sleep onset.",
     "condition": lambda f: f.get("screen_usage") == "High" and f.get("sleep_delay") == "Often"},

    {"id": "R010", "disorder": "Insomnia", "cf": 0.18,
     "description": "Difficulty falling asleep plus frequent awakenings strongly supports insomnia.",
     "condition": lambda f: f.get("sleep_delay") == "Often" and f.get("night_wakeup") == "Often"},

    {"id": "R011", "disorder": "Insomnia", "cf": 0.16,
     "description": "Long duration of symptoms suggests chronic sleep difficulty.",
     "condition": lambda f: f.get("duration_weeks", 0) >= 12 and f.get("night_wakeup") in ["Sometimes", "Often"]},

    {"id": "R012", "disorder": "Insomnia", "cf": 0.12,
     "description": "Poor concentration with difficulty sleeping supports insomnia impact.",
     "condition": lambda f: f.get("concentration_problem") == "Yes" and f.get("sleep_delay") == "Often"},

    # Sleep apnea rules
    {"id": "R013", "disorder": "Sleep Apnea Risk", "cf": 0.18,
     "description": "Loud snoring is an important sleep apnea indicator.",
     "condition": lambda f: f.get("snoring") == "Often"},

    {"id": "R014", "disorder": "Sleep Apnea Risk", "cf": 0.35,
     "description": "Observed breathing pauses strongly indicate sleep apnea risk.",
     "condition": lambda f: f.get("breathing_pause") == "Yes"},

    {"id": "R015", "disorder": "Sleep Apnea Risk", "cf": 0.22,
     "description": "Snoring with daytime sleepiness increases sleep apnea suspicion.",
     "condition": lambda f: f.get("snoring") == "Often" and f.get("day_sleepiness") in ["Moderate", "Severe"]},

    {"id": "R016", "disorder": "Sleep Apnea Risk", "cf": 0.14,
     "description": "Morning headache with loud snoring supports sleep apnea risk.",
     "condition": lambda f: f.get("morning_headache") == "Often" and f.get("snoring") == "Often"},

    {"id": "R017", "disorder": "Sleep Apnea Risk", "cf": 0.10,
     "description": "Age above 40 with loud snoring increases sleep apnea risk.",
     "condition": lambda f: f.get("age", 0) >= 40 and f.get("snoring") == "Often"},

    {"id": "R018", "disorder": "Sleep Apnea Risk", "cf": 0.16,
     "description": "Overweight/obesity with snoring increases sleep apnea risk.",
     "condition": lambda f: f.get("bmi_category") in ["Overweight", "Obese"] and f.get("snoring") == "Often"},

    {"id": "R019", "disorder": "Sleep Apnea Risk", "cf": 0.12,
     "description": "Night awakenings with breathing pauses support sleep apnea risk.",
     "condition": lambda f: f.get("night_wakeup") == "Often" and f.get("breathing_pause") == "Yes"},

    {"id": "R020", "disorder": "Sleep Apnea Risk", "cf": 0.15,
     "description": "Severe daytime sleepiness despite enough sleep can indicate breathing-related sleep disturbance.",
     "condition": lambda f: f.get("sleep_hours", 0) >= 7 and f.get("day_sleepiness") == "Severe" and f.get("snoring") == "Often"},

    {"id": "R021", "disorder": "Sleep Apnea Risk", "cf": 0.08,
     "description": "Male gender with loud snoring slightly increases sleep apnea risk.",
     "condition": lambda f: f.get("gender") == "Male" and f.get("snoring") == "Often"},

    {"id": "R022", "disorder": "Sleep Apnea Risk", "cf": 0.10,
     "description": "Alcohol/sedative use with snoring may worsen breathing during sleep.",
     "condition": lambda f: f.get("alcohol_sedatives") == "Often" and f.get("snoring") == "Often"},

    {"id": "R023", "disorder": "Sleep Apnea Risk", "cf": 0.10,
     "description": "Dry mouth in morning with snoring supports sleep apnea possibility.",
     "condition": lambda f: f.get("dry_mouth") == "Yes" and f.get("snoring") in ["Sometimes", "Often"]},

    {"id": "R024", "disorder": "Sleep Apnea Risk", "cf": 0.10,
     "description": "High blood pressure with snoring increases sleep apnea concern.",
     "condition": lambda f: f.get("high_bp") == "Yes" and f.get("snoring") == "Often"},

    # Restless legs syndrome rules
    {"id": "R025", "disorder": "Restless Legs Syndrome", "cf": 0.35,
     "description": "Frequent leg discomfort at night strongly supports restless legs syndrome.",
     "condition": lambda f: f.get("leg_discomfort") == "Often"},

    {"id": "R026", "disorder": "Restless Legs Syndrome", "cf": 0.16,
     "description": "Occasional leg discomfort with night awakenings supports restless legs symptoms.",
     "condition": lambda f: f.get("leg_discomfort") == "Sometimes" and f.get("night_wakeup") in ["Sometimes", "Often"]},

    {"id": "R027", "disorder": "Restless Legs Syndrome", "cf": 0.28,
     "description": "Relief after moving legs is a strong restless legs indicator.",
     "condition": lambda f: f.get("relief_moving_legs") == "Yes"},

    {"id": "R028", "disorder": "Restless Legs Syndrome", "cf": 0.20,
     "description": "Leg symptoms worse in evening/night support restless legs syndrome.",
     "condition": lambda f: f.get("leg_symptoms_evening") == "Yes"},

    {"id": "R029", "disorder": "Restless Legs Syndrome", "cf": 0.14,
     "description": "Leg discomfort with difficulty falling asleep supports restless legs syndrome.",
     "condition": lambda f: f.get("leg_discomfort") == "Often" and f.get("sleep_delay") in ["Sometimes", "Often"]},

    {"id": "R030", "disorder": "Restless Legs Syndrome", "cf": 0.12,
     "description": "Leg discomfort causing frequent awakenings supports restless legs syndrome.",
     "condition": lambda f: f.get("leg_discomfort") in ["Sometimes", "Often"] and f.get("night_wakeup") == "Often"},

    # Narcolepsy rules
    {"id": "R031", "disorder": "Narcolepsy Risk", "cf": 0.35,
     "description": "Frequent sudden daytime sleep attacks strongly support narcolepsy risk.",
     "condition": lambda f: f.get("sleep_attacks") == "Often"},

    {"id": "R032", "disorder": "Narcolepsy Risk", "cf": 0.18,
     "description": "Sudden sleep attacks with severe sleepiness support narcolepsy risk.",
     "condition": lambda f: f.get("sleep_attacks") == "Sometimes" and f.get("day_sleepiness") == "Severe"},

    {"id": "R033", "disorder": "Narcolepsy Risk", "cf": 0.30,
     "description": "Sudden muscle weakness with emotions is a serious narcolepsy-related sign.",
     "condition": lambda f: f.get("cataplexy") == "Yes"},

    {"id": "R034", "disorder": "Narcolepsy Risk", "cf": 0.15,
     "description": "Sleep paralysis with sleep attacks supports narcolepsy risk.",
     "condition": lambda f: f.get("sleep_paralysis") == "Often" and f.get("sleep_attacks") in ["Sometimes", "Often"]},

    {"id": "R035", "disorder": "Narcolepsy Risk", "cf": 0.15,
     "description": "Dream-like hallucinations near sleep with sleep attacks support narcolepsy risk.",
     "condition": lambda f: f.get("hallucinations_sleep") == "Yes" and f.get("sleep_attacks") in ["Sometimes", "Often"]},

    {"id": "R036", "disorder": "Narcolepsy Risk", "cf": 0.16,
     "description": "Severe daytime sleepiness despite enough sleep supports narcolepsy possibility.",
     "condition": lambda f: f.get("day_sleepiness") == "Severe" and f.get("sleep_hours", 0) >= 7},

    {"id": "R037", "disorder": "Narcolepsy Risk", "cf": 0.12,
     "description": "Frequent sleep attacks affecting daily tasks increase narcolepsy risk.",
     "condition": lambda f: f.get("sleep_attacks") == "Often" and f.get("concentration_problem") == "Yes"},

    # Circadian rhythm rules
    {"id": "R038", "disorder": "Circadian Rhythm Sleep Disorder", "cf": 0.28,
     "description": "Often irregular sleep schedule supports circadian rhythm disorder.",
     "condition": lambda f: f.get("irregular_schedule") == "Often"},

    {"id": "R039", "disorder": "Circadian Rhythm Sleep Disorder", "cf": 0.24,
     "description": "Shift work can disturb the body clock.",
     "condition": lambda f: f.get("shift_work") == "Yes"},

    {"id": "R040", "disorder": "Circadian Rhythm Sleep Disorder", "cf": 0.16,
     "description": "Difficulty sleeping with irregular schedule supports circadian issue.",
     "condition": lambda f: f.get("sleep_delay") == "Often" and f.get("irregular_schedule") == "Often"},

    {"id": "R041", "disorder": "Circadian Rhythm Sleep Disorder", "cf": 0.16,
     "description": "Large weekend-weekday sleep difference suggests body clock disturbance.",
     "condition": lambda f: f.get("weekend_difference") == "Yes"},

    {"id": "R042", "disorder": "Circadian Rhythm Sleep Disorder", "cf": 0.14,
     "description": "Frequently sleeping very late supports delayed sleep phase pattern.",
     "condition": lambda f: f.get("late_bedtime") == "Often"},

    {"id": "R043", "disorder": "Circadian Rhythm Sleep Disorder", "cf": 0.14,
     "description": "Difficulty waking in morning supports circadian rhythm issue.",
     "condition": lambda f: f.get("difficulty_waking") == "Often"},

    # Poor sleep hygiene rules
    {"id": "R044", "disorder": "Poor Sleep Hygiene", "cf": 0.20,
     "description": "High screen usage before sleep weakens sleep hygiene.",
     "condition": lambda f: f.get("screen_usage") == "High"},

    {"id": "R045", "disorder": "Poor Sleep Hygiene", "cf": 0.20,
     "description": "Frequent caffeine intake at night weakens sleep hygiene.",
     "condition": lambda f: f.get("caffeine") == "Often"},

    {"id": "R046", "disorder": "Poor Sleep Hygiene", "cf": 0.12,
     "description": "Sometimes irregular schedule indicates poor sleep routine.",
     "condition": lambda f: f.get("irregular_schedule") == "Sometimes"},

    {"id": "R047", "disorder": "Poor Sleep Hygiene", "cf": 0.14,
     "description": "Long or frequent naps can disturb night sleep.",
     "condition": lambda f: f.get("naps") == "Often"},

    {"id": "R048", "disorder": "Poor Sleep Hygiene", "cf": 0.10,
     "description": "Late exercise may disturb sleep for some people.",
     "condition": lambda f: f.get("exercise_late") == "Often"},

    {"id": "R049", "disorder": "Poor Sleep Hygiene", "cf": 0.12,
     "description": "Poor bedroom environment affects sleep quality.",
     "condition": lambda f: f.get("bedroom_environment") == "Poor"},

    {"id": "R050", "disorder": "Poor Sleep Hygiene", "cf": 0.10,
     "description": "Alcohol/sedatives can disturb natural sleep quality.",
     "condition": lambda f: f.get("alcohol_sedatives") == "Often"},

    {"id": "R051", "disorder": "Poor Sleep Hygiene", "cf": 0.12,
     "description": "Low sleep duration with screen use suggests poor sleep habits.",
     "condition": lambda f: f.get("sleep_hours", 0) < 6 and f.get("screen_usage") in ["Medium", "High"]},

    # Stress-related sleep disturbance rules
    {"id": "R052", "disorder": "Stress-related Sleep Disturbance", "cf": 0.30,
     "description": "High stress level strongly supports stress-related sleep disturbance.",
     "condition": lambda f: f.get("stress") == "High"},

    {"id": "R053", "disorder": "Stress-related Sleep Disturbance", "cf": 0.20,
     "description": "Stress with difficulty falling asleep supports stress-related sleep issue.",
     "condition": lambda f: f.get("stress") == "High" and f.get("sleep_delay") in ["Sometimes", "Often"]},

    {"id": "R054", "disorder": "Stress-related Sleep Disturbance", "cf": 0.18,
     "description": "Anxiety/mood symptoms with awakenings support stress-related sleep problem.",
     "condition": lambda f: f.get("mood_anxiety") == "Yes" and f.get("night_wakeup") in ["Sometimes", "Often"]},

    {"id": "R055", "disorder": "Stress-related Sleep Disturbance", "cf": 0.10,
     "description": "Concentration issue with stress supports stress-related sleep disturbance.",
     "condition": lambda f: f.get("concentration_problem") == "Yes" and f.get("stress") == "High"},

    {"id": "R056", "disorder": "Stress-related Sleep Disturbance", "cf": 0.14,
     "description": "Nightmares with stress support stress-related sleep disturbance.",
     "condition": lambda f: f.get("nightmares") == "Often" and f.get("stress") == "High"},

    {"id": "R057", "disorder": "Stress-related Sleep Disturbance", "cf": 0.10,
     "description": "Recent short-term sleep issue with high stress may be acute stress-related.",
     "condition": lambda f: f.get("duration_weeks", 0) < 3 and f.get("stress") == "High"},

    # Parasomnia rules
    {"id": "R058", "disorder": "Parasomnia Risk", "cf": 0.22,
     "description": "Frequent nightmares support parasomnia risk.",
     "condition": lambda f: f.get("nightmares") == "Often"},

    {"id": "R059", "disorder": "Parasomnia Risk", "cf": 0.35,
     "description": "Sleepwalking strongly supports parasomnia risk.",
     "condition": lambda f: f.get("sleepwalking") == "Yes"},

    {"id": "R060", "disorder": "Parasomnia Risk", "cf": 0.28,
     "description": "Abnormal sleep behavior supports parasomnia risk.",
     "condition": lambda f: f.get("abnormal_behaviour") == "Yes"},

    {"id": "R061", "disorder": "Parasomnia Risk", "cf": 0.15,
     "description": "Frequent sleep paralysis may be linked with parasomnia-like symptoms.",
     "condition": lambda f: f.get("sleep_paralysis") == "Often"},

    {"id": "R062", "disorder": "Parasomnia Risk", "cf": 0.28,
     "description": "Injury during sleep is a serious parasomnia warning sign.",
     "condition": lambda f: f.get("injury_sleep") == "Yes"},

    {"id": "R063", "disorder": "Parasomnia Risk", "cf": 0.15,
     "description": "Frequent talking or moving during sleep supports parasomnia risk.",
     "condition": lambda f: f.get("talking_moving") == "Often"},

    # Hypersomnia / excessive sleepiness rules
    {"id": "R064", "disorder": "Hypersomnia / Excessive Sleepiness", "cf": 0.30,
     "description": "Severe sleepiness despite long sleep supports hypersomnia.",
     "condition": lambda f: f.get("day_sleepiness") == "Severe" and f.get("sleep_hours", 0) >= 9},

    {"id": "R065", "disorder": "Hypersomnia / Excessive Sleepiness", "cf": 0.22,
     "description": "Long sleep but still tired supports hypersomnia/excessive sleepiness.",
     "condition": lambda f: f.get("long_sleep_still_tired") == "Yes"},

    {"id": "R066", "disorder": "Hypersomnia / Excessive Sleepiness", "cf": 0.14,
     "description": "Frequent naps with daytime sleepiness support excessive sleepiness.",
     "condition": lambda f: f.get("naps") == "Often" and f.get("day_sleepiness") in ["Moderate", "Severe"]},

    {"id": "R067", "disorder": "Hypersomnia / Excessive Sleepiness", "cf": 0.12,
     "description": "Severe daytime sleepiness without sleep attacks may indicate hypersomnia.",
     "condition": lambda f: f.get("day_sleepiness") == "Severe" and f.get("sleep_attacks") == "No"},

    {"id": "R068", "disorder": "Hypersomnia / Excessive Sleepiness", "cf": 0.10,
     "description": "Concentration problem with severe sleepiness supports excessive sleepiness.",
     "condition": lambda f: f.get("concentration_problem") == "Yes" and f.get("day_sleepiness") == "Severe"},
]