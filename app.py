import streamlit as st
import math

st.title("Premier League Predictor ⚽")

# --- TEAMS DATA ---
teams = {
    "Arsenal": {"home_scored": 2.25, "home_conceded": 0.69, "away_scored": 1.59, "away_conceded": 0.88, "form": "WWWLL"},
    "Man City": {"home_scored": 2.38, "home_conceded": 0.75, "away_scored": 1.69, "away_conceded": 1.06, "form": "WDDWW"},
    "Liverpool": {"home_scored": 1.81, "home_conceded": 1.06, "away_scored": 1.47, "away_conceded": 1.53, "form": "LDLWW"},
    "Chelsea": {"home_scored": 1.35, "home_conceded": 1.24, "away_scored": 1.76, "away_conceded": 1.41, "form": "LLLLL"},
    "Man United": {"home_scored": 1.94, "home_conceded": 1.19, "away_scored": 1.59, "away_conceded": 1.53, "form": "LWDLW"},
    "Tottenham": {"home_scored": 1.18, "home_conceded": 1.76, "away_scored": 1.38, "away_conceded": 1.44, "form": "LDLLD"},
    "Newcastle": {"home_scored": 1.76, "home_conceded": 1.65, "away_scored": 1.0, "away_conceded": 1.31, "form": "WWLLL"},
    "Brighton": {"home_scored": 1.59, "home_conceded": 1.0, "away_scored": 1.24, "away_conceded": 1.29, "form": "WWWDW"},
    "Aston Villa": {"home_scored": 1.59, "home_conceded": 1.06, "away_scored": 1.25, "away_conceded": 1.44, "form": "LLWDW"},
    "West Ham": {"home_scored": 1.38, "home_conceded": 1.75, "away_scored": 1.06, "away_conceded": 1.71, "form": "WDLWD"},

    "Everton": {"home_scored": 1.29, "home_conceded": 1.24, "away_scored": 1.13, "away_conceded": 1.13, "form": "WLWDL"},
    "Crystal Palace": {"home_scored": 0.94, "home_conceded": 1.12, "away_scored": 1.27, "away_conceded": 1.13, "form": "LWDWD"},
    "Brentford": {"home_scored": 1.65, "home_conceded": 1.12, "away_scored": 1.25, "away_conceded": 1.56, "form": "DDDDD"},
    "Fulham": {"home_scored": 1.69, "home_conceded": 1.19, "away_scored": 0.94, "away_conceded": 1.59, "form": "LDWLD"},
    "Wolves": {"home_scored": 1.06, "home_conceded": 1.94, "away_scored": 0.41, "away_conceded": 1.76, "form": "WWDLL"},
    "Bournemouth": {"home_scored": 1.44, "home_conceded": 1.06, "away_scored": 1.59, "away_conceded": 1.94, "form": "DDDWW"},
    "Nottingham Forest": {"home_scored": 1.06, "home_conceded": 1.24, "away_scored": 1.13, "away_conceded": 1.5, "form": "DDWDW"},
    "Leeds": {"home_scored": 1.47, "home_conceded": 1.18, "away_scored": 1.06, "away_conceded": 1.81, "form": "LDDWW"},
    "Sunderland": {"home_scored": 1.44, "home_conceded": 0.88, "away_scored": 0.76, "away_conceded": 1.53, "form": "WLWWL"},
    "Burnley": {"home_scored": 0.94, "home_conceded": 1.56, "away_scored": 1.12, "away_conceded": 2.47, "form": "LDLLL"}
}

# --- dropdown list ---
team_list = list(teams.keys())

teamA = st.selectbox("Lið A (heima)", team_list)
teamB = st.selectbox("Lið B (úti)", team_list)

# --- form converter ---
def form_to_score(form):
    points = 0
    for r in form:
        if r == "W":
            points += 3
        elif r == "D":
            points += 1
    return points / 5


# --- prediction ---
def predict(teamA, teamB):
    A = teams[teamA]
    B = teams[teamB]

    baseA = (A["home_scored"] + B["away_conceded"]) / 2
    baseB = (B["away_scored"] + A["home_conceded"]) / 2

    formA = form_to_score(A["form"])
    formB = form_to_score(B["form"])

    goalsA = baseA * 0.7 + formA * 0.3
    goalsB = baseB * 0.7 + formB * 0.3

    expA = math.exp(goalsA)
    expB = math.exp(goalsB)

    total = expA + expB
    probA = expA / total
    probB = expB / total

    draw = 1 - abs(probA - probB)
    draw = draw * 0.25

    total2 = probA + probB + draw
    probA /= total2
    probB /= total2
    draw /= total2

    return probA, draw, probB, goalsA, goalsB


# --- button ---
if st.button("Spá leik"):
    probA, draw, probB, goalsA, goalsB = predict(teamA, teamB)

    st.subheader(f"{teamA} vs {teamB}")

    st.write(f"{teamA}: {round(probA*100)}%")
    st.write(f"Jafntefli: {round(draw*100)}%")
    st.write(f"{teamB}: {round(probB*100)}%")

    st.write("### Líklegasta úrslit:")
    st.write(f"{teamA} {round(goalsA)} - {round(goalsB)} {teamB}")

