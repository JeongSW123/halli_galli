import random
import copy

# 초기 세팅값 
total_card = 56     # 전체 카드수
fruits = ['딸기', '라임', '자두', '바나나']
counts = [1, 1, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 5]
deck = []
field_cards = []

# 덱 생성 및 셔플 
for fruit in fruits:
    for count in counts:
        card = {fruit: count}
        deck.append(card)

random.shuffle(deck)

# 플레이어 수 설정 
while True:
    try:
        member_count = int(input('플레이어 수를 입력하세요!! (2~4) : '))
        if 2 <= member_count <= 4:
            break
        else:
            print("2에서 4 사이의 숫자만 입력 가능합니다.")
    except ValueError:
        print("숫자를 입력해주세요.")

# 플레이어 설정 초기화
players = {
    0: {"hand": [], "open_card": None},
    1: {"hand": [], "open_card": None},
    2: {"hand": [], "open_card": None},
    3: {"hand": [], "open_card": None}
}

# 카드 나누기
c = int(total_card / member_count)
for i in range(member_count):
    give_card_start = i * c
    give_card_finish = (i+1) * c
    players[i]["hand"] = deck[give_card_start:give_card_finish]

# 게임 진행
turn = 0
final_winner = '1' 

print("=============================================")
print("             할리갈리 게임 시작!                  ")
print("  - [Enter]: 카드 뒤집기")
print("  - [번호 입력]: 해당 플레이어가 종 치기 (예: 1)")
print("=============================================")

while final_winner != '':
    i = turn % member_count
    
    # 카드가 없는 플레이어 건너 뛰기
    if len(players[i]["hand"]) == 0:
        turn += 1
        continue

    print(f"\n[순서: 플레이어{i+1}] (남은 카드: {len(players[i]['hand'])}장)")
    check_bell = input("명령 입력 (Enter 또는 번호): ")

    # 카드를 뒤집기
    if check_bell == "":
        open_cards = players[i]["hand"].pop(0)  
        players[i]["open_card"] = open_cards    
        field_cards.append(open_cards)          
        
        print("\n--- 🃏 현재 필드 상태 🃏 ---")
        for j in range(member_count):
            open_card = players[j]['open_card']

            if open_card:
                for fruit, count in open_card.items():
                    display_text = f"{fruit} ({count}개)"
            else:
                display_text = "낸 카드 없음"
                
            print(f"플레이어{j+1}: {display_text}")
        print("--------------------------------------")

        turn += 1

    # 종 결과 확인
    elif check_bell in [str(n+1) for n in range(member_count)]:
        bell_player = int(check_bell) - 1  
        sum_result = {f: 0 for f in fruits}   # 과일 합계 저장용 딕셔너리
        
        # 바닥에 깔린 모든 플레이어의 카드 합산
        for players_num in range(member_count):
            open_check = players[players_num]["open_card"]
            if open_check:
                for fruit, count in open_check.items():
                    sum_result[fruit] += count

        # 판정: 어떤 과일이라도 합이 5인지 확인
        is_correct = False
        for fruit in fruits:
            if sum_result[fruit] == 5:
                is_correct = True
                break
        
        # 결과 처리
        if is_correct:
            print(f" 딩동댕! 플레이어{bell_player+1}가 {len(field_cards)}장을 가져갑니다!")
            players[bell_player]['hand'].extend(field_cards)
            field_cards = [] 
            for players_num in range(member_count):
                players[players_num]['open_card'] = None # 필드 초기화
        else:
            print(f" 땡! 잘못 눌렀습니다! 플레이어{bell_player+1}가 1장씩 나눠줍니다.")
            for penalty_p in range(member_count):
                if penalty_p != bell_player and players[bell_player]['hand']:
                    card = players[bell_player]['hand'].pop(0)
                    players[penalty_p]['hand'].append(card)

    # 승리 조건 확인
    for player in range(member_count):
        if len(players[player]['hand']) == total_card:
            print(f"축하합니다! 플레이어{player+1} 최종 승리!")
            final_winner = ''
            break