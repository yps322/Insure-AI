from services.gemini_service import analyze_insurance_lead

result = analyze_insurance_lead(
    "Need term insurance after marriage."
)

print(result)