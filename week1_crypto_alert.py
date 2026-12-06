"""1주차 암호화폐 가격 상태 알림기: 입력한 값으로 상태를 판단합니다."""


def judge_price_status(change_rate):
    if change_rate >= 5:
        return "급등"
    elif change_rate > 0:
        return "상승"
    elif change_rate == 0:
        return "보합"
    elif change_rate > -5:
        return "하락"
    else:
        return "급락"


# 입력: input()은 문자열(str)을 반환합니다.
coin_name = input("암호화폐 이름을 입력하세요: ")
current_price_text = input("현재 가격을 입력하세요: ")
change_rate_text = input("등락률을 정수로 입력하세요: ")

# 처리: 숫자로 바꾼 후 함수를 호출하고 결과를 저장합니다.
current_price = int(current_price_text)
change_rate = int(change_rate_text)
status = judge_price_status(change_rate)

# 출력: 변수의 값을 f-string으로 보여 줍니다.
print(f"{coin_name} 현재 가격: {current_price}원")
print(f"등락률: {change_rate}%")
print(f"가격 상태: {status}")

# 확장 과제(하나 선택): 급등·급락일 때만 주의 문구를 출력합니다.
if status == "급등" or status == "급락":
    print("주의: 가격 변동이 큽니다.")
