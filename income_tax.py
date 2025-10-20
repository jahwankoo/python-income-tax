income = 4500
tax = 0

if income >= 7000:
    level = "고소득층"
    tax = income * 0.5   # 50% 세율
elif income >= 4000:
    level = "중간소득층"
    tax = income * 0.25  # 25% 세율
else:
    level = "저소득층"
    tax = income * 0.1   # 10% 세율

print("소득 수준:", level)
print("예상 세금:", tax, "달러")
