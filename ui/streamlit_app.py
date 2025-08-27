import streamlit as st
from pathlib import Path
from app.service.search import SearchEngine

st.set_page_config(page_title="SFXSensei", layout="wide")
st.title("SFXSensei — Multilingual Onomatopoeia Explorer (MVP)")

engine = SearchEngine.load()

col1, col2 = st.columns([2,1])
with col1:
    query = st.text_input("Search by feeling/scenario/word", value="gentle sleep" )
with col2:
    k = st.number_input("Top K", min_value=1, max_value=50, value=10, step=1)

filters = st.expander("Filters", expanded=False)
with filters:
    langs = st.multiselect("Languages", options=engine.languages(), default=[])
    cats = st.multiselect("Category", options=engine.categories(), default=[])
    doms = st.multiselect("Domain", options=engine.domains(), default=[])

if st.button("Search"):
    results = engine.search(query, languages=langs or None, category=cats or None, domain=doms or None, k=k)
    if not results:
        st.info("No results. Try fewer filters or a broader query.")
    else:
        for r in results:
            with st.container(border=True):
                st.markdown(f"**{r['script']}**  —  *{r['romanization']}*  ")
                st.caption(f"{r['language']} • {r['category']} • {r['domain']}  |  score: {r['score']:.3f}")
                st.write(f"**EN:** {r['gloss_en']}")
                if r['gloss_local']:
                    st.write(f"**Local Gloss:** {r['gloss_local']}")
                st.write(f"**Example:** {r['example_sentence']}\n\n*{r['example_translation']}*")
