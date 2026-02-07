import random
import time
from version import get_version, __author__, __description__


def main():
    print(f"{__description__}")
    print(f"Author: {__author__}")
    print(f"Version: {get_version()}")

   
    print("Program running...")
    run_game()


sign_energy_vectors = {
    "Aries":      [10, 3, 5, 1, 4],
    "Taurus":     [4, 10, 2, 7, 5],
    "Gemini":     [5, 4, 10, 8, 6],
    "Cancer":     [5, 8, 6, 5, 10],
    "Leo":        [9, 6, 5, 4, 8],
    "Virgo":      [4, 9, 4, 10, 5],
    "Libra":      [5, 5, 8, 7, 8],
    "Scorpio":    [8, 7, 6, 8, 9],
    "Sagittarius":[9, 4, 9, 6, 7],
    "Capricorn":  [8, 10, 3, 9, 4],
    "Aquarius":   [6, 5, 9, 10, 6],
    "Pisces":     [1, 6, 8, 5, 10]
}


base_events = {
    "passion": 10,
    "logic": 10,
    "emotion": 10,
    "stubborn": 10,
    "compromise": 10,
    "shadow": 5,
    "shift": 5
}

event_bias = {
    "Aries": {"passion": 35, "shift": 15, "shadow": 5},
    "Taurus": {"stubborn": 40, "logic": 10, "compromise": -5},
    "Gemini": {"shift": 35, "logic": 15, "emotion": 5},
    "Cancer": {"emotion": 40, "compromise": 15, "shadow": 5},
    "Leo": {"passion": 40, "shadow": 15, "stubborn": 10},
    "Virgo": {"logic": 40, "stubborn": 15, "emotion": -5},
    "Libra": {"compromise": 40, "logic": 15, "stubborn": -10},
    "Scorpio": {"shadow": 40, "emotion": 20, "compromise": -10},
    "Sagittarius": {"passion": 30, "shift": 20, "stubborn": -5},
    "Capricorn": {"logic": 30, "stubborn": 25, "shadow": 10},
    "Aquarius": {"logic": 25, "shift": 30, "emotion": -10},
    "Pisces": {"emotion": 40, "shadow": 15, "logic": -5}
}

stubborn_turns = {sign: 0 for sign in sign_energy_vectors}


temp_buffs = {sign: [0,0,0,0,0] for sign in sign_energy_vectors}


score = {sign: 0 for sign in sign_energy_vectors}

def run_game():
    for round_num in range(1, 6):
        print(f"\n=== ROUND {round_num} ===\n")

  
        user_question = input("Enter the question you would like to ask to the Council of Zoydak (agree/disagree): ")
        print(f"User asked: {user_question}\n")

    
        for sign in sign_energy_vectors:
            print(f"{sign} is now deciding to agree or disagree...")
            time.sleep(1)  

            vote = random.choice(["agree", "disagree"])
            print(f"{sign} votes to {vote.upper()}!")


            dice = random.randint(1, 10)
            if dice > 5:
                print(f"{sign} has encountered an event!\n")

                
                weighted_list = []
                for event in base_events:
                    base_weight = base_events[event]
                    if sign in event_bias and event in event_bias[sign]:
                        weight = base_weight + event_bias[sign][event]
                    else:
                        weight = base_weight
                    weighted_list.extend([event] * weight)

                chosen_event = random.choice(weighted_list)

                if chosen_event == "passion":
                    print(f"{sign} triggered PASSION! +10 points, +5 Zeal temporarily lowering others by 3 for this turn")
                    score[sign] += 10
                    temp_buffs[sign][0] += 5
                    for other in sign_energy_vectors:
                        if other != sign:
                            temp_buffs[other][0] -= 3

                elif chosen_event == "logic":
                    print(f"{sign} triggered LOGIC! +8 points, +5 Logic temporarily lowering others by 3 for this turn")
                    score[sign] += 8
                    temp_buffs[sign][3] += 5
                    for other in sign_energy_vectors:
                        if other != sign:
                            temp_buffs[other][3] -= 3

                elif chosen_event == "emotion":
                    print(f"{sign} triggered EMOTION! +6 points, +5 Emotion temporarily lowering others by 3 for this turn")
                    score[sign] += 6
                    temp_buffs[sign][4] += 5
                    for other in sign_energy_vectors:
                        if other != sign:
                            temp_buffs[other][4] -= 3

                elif chosen_event == "stubborn":
                    print(f"{sign} triggered STUBBORN! Immune to other events for 1 turn. +4 points")
                    score[sign] += 4
                    stubborn_turns[sign] = 1

                elif chosen_event == "compromise":
                    possible_targets = [s for s in sign_energy_vectors if s != sign]
                    target = random.choice(possible_targets)
                    print(f"{sign} triggered COMPROMISE! Attempting to influence {target}.")
                    possible_targets = [s for s in sign_energy_vectors if s != sign]
                    if stubborn_turns.get(target, 0) > 0:
                        print(f"{target} is STUBBORN and unaffected!")
                    else:
                        flex = sign_energy_vectors[target][2]
                        dice_influence = random.randint(1, 10)
                        if dice_influence <= flex:
                            print(f"{sign} successfully influences {target}! +3 points")
                            score[sign] += 3
                        else:
                            print(f"{sign}'s attempt fails.")

                elif chosen_event == "shadow":
                    possible_targets = [s for s in sign_energy_vectors if s != sign]
                    target = random.choice(possible_targets)
                    print(f"{sign} triggered SHADOW! Attempting manipulation on {target}")
                    if stubborn_turns.get(target, 0) > 0:
                        print(f"{target} is STUBBORN and unaffected!")
                    else:
                        caught = False
                        for observer in possible_targets:
                            zeal = sign_energy_vectors[observer][0] + temp_buffs[observer][0]
                            dice_observer = random.randint(1, 10)
                            if dice_observer <= zeal // 2:
                                caught = True
                                print(f"{observer} catches {sign}! {sign} loses 5 points")
                                score[sign] -= 5
                                break
                        if not caught:
                            print(f"{sign}'s SHADOW succeeds! +5 for {sign}, -5 for {target}")
                            score[sign] += 5
                            score[target] -= 5

                elif chosen_event == "shift":
                    print(f"{sign} triggered SHIFT! Chaos ensues!")
                    others = [s for s in sign_energy_vectors if s != sign]
                    clash_pair = random.sample(others, 2)
                    s1, s2 = clash_pair
                    for clash_sign in [s1, s2]:
                        if stubborn_turns.get(clash_sign, 0) == 0:
                            score[clash_sign] -= 5
                    print(f"{s1} and {s2} clash! Both lose 5 points.")

                    
                    audience = [s for s in others if s not in clash_pair]
                    for aud in audience:
                        zeal, stab, flex, logic, emo = sign_energy_vectors[aud]
                        dice_aud = random.randint(1, 10)
                        if dice_aud <= zeal:
                            supporter = random.choice([s1, s2])
                            if stubborn_turns.get(supporter, 0) == 0:
                                score[supporter] += 2
                                print(f"{aud} supports {supporter}! +2 points")
                        elif dice_aud <= emo:
                            for clash_sign in [s1, s2]:
                                if stubborn_turns.get(clash_sign, 0) == 0:
                                    score[clash_sign] -= 5
                            print(f"{aud} escalates the clash! -5 each")
                        else:
                            for clash_sign in [s1, s2]:
                                if stubborn_turns.get(clash_sign, 0) == 0:
                                    score[clash_sign] += 5
                            print(f"{aud} calms the clash! +5 each")
            else:
                print(f"{sign} has not encountered an event this turn")
                print(f"{sign} chooses to {vote} without incident.")
            
            

            
            input("\nPress Enter to continue to the next sign...\n")


        for s in stubborn_turns:
            if stubborn_turns[s] > 0:
                stubborn_turns[s] -= 1

        for s in temp_buffs:
            temp_buffs[s] = [0,0,0,0,0]


        print("\nRound Scores:")
        for s, sc in score.items():
            print(f"{s}: {sc}")

        input("\nPress Enter to see the final results...\n")
        print("\n=== FINAL SCORES ===")
        final_scores = sorted(score.items(), key=lambda x: x[1], reverse=True)
        for s, sc in final_scores:
            print(f"{s}: {sc}")


        print("\nThank you for participating in the Council of Zoydak simulation!")


if __name__ == "__main__":
    main()