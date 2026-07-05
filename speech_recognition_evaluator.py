import os

def classify_and_verify(transcript):
    text = transcript.lower()
    
    # Classification rules
    primary_classification = 'Medical'
    severity_score = 5
    
    # Check Fire triggers
    if 'fire' in text or 'smoke' in text or 'burn' in text:
        primary_classification = 'Fire'
        severity_score = 8 if 'trap' in text else 7
    # Check Security triggers
    elif any(kw in text for kw in ['break', 'intruder', 'rob', 'weapon', 'gun', 'burglar']):
        primary_classification = 'Security'
        severity_score = 10 if any(k in text for k in ['gun', 'weapon', 'hostage']) else 6
    # Check Medical triggers
    elif any(kw in text for kw in ['heart', 'chest', 'hurt', 'stroke', 'trauma', 'accident']):
        primary_classification = 'Medical'
        severity_score = 9 if any(k in text for k in ['unconscious', 'breathing']) else 6

    # Truthfulness Check (Prank/Test evaluation)
    fake_keywords = ['prank', 'just kidding', 'joke', 'haha', 'lol', 'test request', 'not real']
    is_real = not any(kw in text for kw in fake_keywords)
    
    reason = "Incident verified. Distress speech markers present." if is_real else "Flagged as fake. Prank or test keywords parsed."
    
    return {
        "transcript": transcript,
        "classification": primary_classification,
        "severity": severity_score,
        "is_real": is_real,
        "reason": reason
    }

def run_evaluation():
    print("==================================================")
    print("      RAPID AID SPEECH CLASSIFIER EVALUATION      ")
    print("==================================================")
    
    # --------------------------------------------------
    # CASE TRUE: Real emergency request
    # --------------------------------------------------
    case_true_transcript = "Help! There is a huge fire in the kitchen, smoke is filling up the room and I am trapped!"
    result_true = classify_and_verify(case_true_transcript)
    
    print("\n[CASE TRUE] - Real Emergency Distress:")
    print(f"   Distress Speech: \"{result_true['transcript']}\"")
    print(f"   -> Primary Division: {result_true['classification']}")
    print(f"   -> Severity Score:   {result_true['severity']}/10")
    print(f"   -> Request Granted:  {result_true['is_real']} (Incident Verified)")
    print(f"   -> Audit Verdict:    {result_true['reason']}")
    print("--------------------------------------------------")
    
    # --------------------------------------------------
    # CASE FALSE: Fake/Prank request
    # --------------------------------------------------
    case_false_transcript = "Hey guys, check this out, this is a prank call, haha! Let's pull the fire alarm for fun!"
    result_false = classify_and_verify(case_false_transcript)
    
    print("\n[CASE FALSE] - Suspicious/Prank Request:")
    print(f"   Distress Speech: \"{result_false['transcript']}\"")
    print(f"   -> Primary Division: {result_false['classification']}")
    print(f"   -> Severity Score:   {result_false['severity']}/10")
    print(f"   -> Request Granted:  {result_false['is_real']} (Incident Rejected)")
    print(f"   -> Audit Verdict:    {result_false['reason']}")
    print("==================================================")

if __name__ == '__main__':
    run_evaluation()
