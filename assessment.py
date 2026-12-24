import random

questions = [
    {
        "question": "Multimetrde näme ölçelýär?",
        "options": ["Diňe naprýaženiýe", "Naprýaženiýe, tok we garşylyk", "Diňe garşylyk"],
        "answer": 1,
    },
    {
        "question": "Haýsy kanun naprýaženiýäniň, toguň we garşylygyň arasyndaky gatnaşygy görkezýär?",
        "options": ["Kirhgofyň kanuny", "Faradeýiň kanuny", "Omuň kanuny"],
        "answer": 2,
    },
    {
        "question": "Transformatoryň esasy işi nämeden ybarat?",
        "options": [
            "Hemişelik togy üýtgeýän toga geçirmek",
            "Naprýaženiýäniň derejesini üýtgetmek",
            "Elektrik energiýasyny ýitgisiz geçirmek",
        ],
        "answer": 1,
    },
    {
        "question": "Parallel zynjyrdaky garşylyk peselende näme bolýar?",
        "options": [
            "Her elementdäki naprýaženiýe ýokarlanýar",
            "Jemi tok azalýar",
            "Umumy tok ýokarlanýar",
        ],
        "answer": 2,
    },
    {
        "question": "Eger zynjyryň garşylygy nola çenli azaldylsa, onda zynjyrda näme bolup geçýär?",
        "options": [
            "Zynjyrdaky tok tükeniksizlige çenli ýokarlanýar",
            "Zynjyrdaky tok saklanýar",
            "Tok hemişelik bolýar, ýöne naprýaženiýe ýokarlanýar",
        ],
        "answer": 0,
    },
    {
        "question": "Ýylylyk elektrik stansiýalarynda köplenç ýangyjyň haýsy görnüşi ulanylýar?",
        "options": ["Tebigy gaz, kömür, ýangyç ýagy", "Wodorod we bio ýangyç", "Uran we pluton"],
        "answer": 0,
    },
    {
        "question": "Analog signaly sanly signaldan nähili tapawutlanýar?",
        "options": [
            "Analog signal üznüksiz, sanly signal üznükli",
            "Sanly signal bir depginde üýtgeýär, analog signal bolsa bökdençli üýtgeýär",
            "Olaryň arasyndaky ýeke-täk tapawut güýçde",
        ],
        "answer": 0,
    },
    {
        "question": "Haýsy sanly element giriş signalyny tersine öwürýär?",
        "options": ["'NO' logiki element", "'AND' logiki element", "'OR' logiki element"],
        "answer": 0,
    },
    {
        "question": "Haýsy parametr Om-da ölçenilýär?",
        "options": ["Garşylyk", "Güýç", "Naprýaženiýe"],
        "answer": 0,
    },
    {
        "question": "Elektrik energiýasynyň esasy birliklerinden biri haýsy?",
        "options": ["Wolt", "Amper", "Kilowatt-sagat (kWt·sag)"],
        "answer": 2,
    },
]


def run_test() -> None:
    input("Adyňyzy giriziň: ")
    score = 0
    pool = questions.copy()
    random.shuffle(pool)

    for q in pool:
        print(f"\nSorag: {q['question']}")
        for i, option in enumerate(q["options"]):
            print(f"{i + 1}. {option}")
        answer = int(input("Dogry jogabyň belgisini saýlaň (1-3): ")) - 1
        if answer == q["answer"]:
            score += 10

    if score >= 80:
        level = "Bilim dereje - ýokary"
        recommendation = "Siz indiki okuw basgançagyna geçmäge taýýar!"
    elif score >= 50:
        level = "Bilim dereje - orta"
        recommendation = "Käbir temalary gaýtalamak maslahat berilýär."
    else:
        level = "Bilim dereje - pes"
        recommendation = "Kär boýunça wezipä laýyk däl. Goşmaça okuwlar talap edilýär."

    print(f"\nSiziň netijäňiz: {score}/100")
    print(f"Siziň bilim derejäňiz: {level}")
    print(f"Teklip: {recommendation}")


if __name__ == "__main__":
    run_test()
