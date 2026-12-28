# 카페 키오스크 2 - 함수로 묶기
# 이 코드는 이미 잘 돌아갑니다. TODO 1번부터 하나씩 함수로 만들어 보세요.
# 하나 바꿀 때마다 실행해서 결과가 전과 똑같은지 확인하세요.

menus = [
    {"id": 1, "name": "아메리카노", "price": 3000},
    {"id": 2, "name": "라떼", "price": 4500},
    {"id": 3, "name": "쿠키", "price": 2500},
    {"id": 4, "name": "케이크", "price": 6500},
]

cart = []

# ===== 함수 만드는 곳 =====
# 아래 키오스크 코드를 보고 함수로 만들어 보세요. 매개변수와 return은 직접 정합니다.

# TODO 1. print_menu : 메뉴판을 출력한다
def print_menu():
    for menu in menus:
        print(f"{menu['id']}. {menu['name']} - {menu['price']}원")

# TODO 2. find_menu : 번호에 맞는 메뉴를 찾는다
def find_menu(choice):
    for menu in menus:
        if menu["id"] == choice:
            return menu

# TODO 3. add_to_cart : 고른 메뉴를 장바구니에 담는다
def add_to_cart(selected, count):
    return cart.append({"name": selected["name"], "price": selected["price"], "count": count})

# TODO 4. calc_total : 장바구니의 합계를 구한다
def calc_total():
    totalPrice = 0
    for ct in cart:
        totalPrice += ct["price"] * ct["count"]

    return totalPrice

# TODO 5. print_receipt : 영수증을 출력한다
def print_receipt():
    print("=== 영수증 ===")
    for item in cart:
        amount = item["price"] * item["count"]
        print(f"{item['name']} x {item['count']} = {amount}원")

    total = 0
    total = calc_total()

    print(f"합계: {total}원")
    if total >= 10000:
        while True:
            # 할인율 설정
            discountRate = input("적용할 할인율 입력(기본 10%): ")
            if discountRate == "":
                total, discount = calc_discount(total, 10)  # 디폴트 할인율 10%
                print(f"할인: -{discount}원")
                break
            # 예외 처리를 위한 try-except문
            try:
                rate = int(discountRate)
                if rate < 0:
                    print("0 이상의 숫자를 입력하세요.")
                    continue
                # 정상적인 입력의 경우 break
                total, discount = calc_discount(total, rate)
                print(f"할인: -{discount}원")
                break
            except ValueError:
                print("숫자만 입력하세요.")
            
    print(f"결제 금액: {total}원")

# TODO 6. calc_discount : 할인 금액 계산, 따로 명시되지 않은 경우 디폴트 10%
def calc_discount(totalPrice, discountRate):
    discount = totalPrice * int(discountRate) // 100
    totalPrice -= discount
    
    return totalPrice, discount

# ===== 키오스크 시작 =====
print("=== 카페 키오스크 ===")
print_menu()
print("0. 결제하기")

while True:
    choice = int(input("메뉴 번호: "))
    if choice == 0:
        break

    selected = None
    selected = find_menu(choice)

    if selected is None:
        print("없는 메뉴입니다. 다시 선택해주세요.")
        continue

    count = int(input("수량: "))
    if count < 1:
        print("수량은 1개 이상이어야 합니다.")
        continue

    add_to_cart(selected, count)

if len(cart) == 0:
    print("주문 내역이 없습니다.")
else:
    print_receipt()
