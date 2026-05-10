import streamlit as st

# CONFIG
st.set_page_config(
    page_title="Treino do Goulart",
    layout="wide"
)

# CORES
st.markdown("""
<style>

body {
    background-color: #050505;
}

.main {
    background-color: #050505;
}

h1, h2, h3, h4, h5, h6, p {
    color: white;
}

.card {
    background: #0f172a;
    padding: 20px;
    border-radius: 20px;
    border: 2px solid #2563ff;
    margin-bottom: 20px;
}

.title {
    text-align: center;
    color: #2563ff;
    font-size: 45px;
    font-weight: bold;
}

.sub {
    text-align: center;
    color: white;
    font-size: 20px;
    margin-bottom: 40px;
}

.exercise {
    color: white;
    font-size: 18px;
}

.kcal {
    color: #2563ff;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# TÍTULO
st.markdown(
    '<p class="title">🔥💧 TREINO DO GOULART 💧🔥</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="sub">faça você mesmo</p>',
    unsafe_allow_html=True
)

# TABS
tab1, tab2 = st.tabs(["TREINO", "DIETA DO GOULART"])

# =========================
# TREINO
# =========================

with tab1:

    treinos = {

        "💪 COSTAS": [
            "Puxada Alta",
            "Remada Baixa",
            "Pulldown"
        ],

        "🔥 PEITO": [
            "Supino Reto",
            "Supino Inclinado com Halter",
            "Crucifixo",
            "Voador"
        ],

        "⚡ OMBRO": [
            "Desenvolvimento",
            "Elevação Lateral",
            "Elevação Frontal",
            "Voador Inverso"
        ],

        "💥 BÍCEPS": [
            "Rosca Bíceps",
            "Rosca Martelo",
            "Bíceps na Polia"
        ],

        "🧨 TRÍCEPS": [
            "Tríceps Testa",
            "Tríceps Francês",
            "Tríceps Corda"
        ],

        "🌊 ABDÔMEN": [
            "Abdominal Alta Tradicional",
            "Elevação de Pernas"
        ],

        "🔥 PERNA": [
            "Cadeira Extensora",
            "Cadeira Flexora",
            "Leg Press",
            "Agachamento Hack",
            "Panturrilha no Smith",
            "Adutora",
            "Abdutora"
        ]
    }

    for musculo, exercicios in treinos.items():

        st.markdown('<div class="card">', unsafe_allow_html=True)

        st.subheader(musculo)

        for ex in exercicios:
            st.markdown(
                f'<p class="exercise">• {ex}</p>',
                unsafe_allow_html=True
            )

        st.markdown('</div>', unsafe_allow_html=True)

# =========================
# DIETA
# =========================

with tab2:

    dieta = {

        "💧 JEJUM": (
            "500ml de água",
            0
        ),

        "🔥 CAFÉ DA MANHÃ": (
            "Banana + doce de leite + Rap10 com ovo mexido ou queijo",
            450
        ),

        "🍚 ALMOÇO": (
            "400g arroz ou massa + 300g frango ou carne",
            900
        ),

        "⚡ CAFÉ DA TARDE": (
            "Rap10 com frango OU banana com doce de leite",
            400
        ),

        "💥 PRÉ-TREINO": (
            "Pão francês com 2 ovos mexidos",
            350
        ),

        "🔥 JANTA / PÓS-TREINO": (
            "450g arroz ou massa + 300g frango ou carne",
            900
        )
    }

    total = 0

    for refeicao, dados in dieta.items():

        texto, kcal = dados
        total += kcal

        st.markdown('<div class="card">', unsafe_allow_html=True)

        st.subheader(refeicao)

        st.markdown(
            f'<p class="exercise">{texto}</p>',
            unsafe_allow_html=True
        )

        st.markdown(
            f'<p class="kcal">{kcal} kcal</p>',
            unsafe_allow_html=True
        )

        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown(
        f"""
        <h1 style='text-align:center; color:#2563ff;'>
        🔥 TOTAL: {total} kcal
        </h1>
        """,
        unsafe_allow_html=True
    )