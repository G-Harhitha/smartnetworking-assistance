import streamlit as st
import httpx

API = "http://localhost:8001"

st.set_page_config(page_title="SmartBridge Networking Assistant", page_icon="🤝", layout="wide")
st.title("🤝 Networking Assistant")
st.caption("Generate smart conversation starters for your next networking event.")

tab1, tab2, tab3 = st.tabs(["💬 Generate Starters", "🔍 Fact Check", "📜 History"])

# ── Tab 1: Generate Conversation Starters ─────────────────────────────────────
with tab1:
    col1, col2 = st.columns(2)
    with col1:
        event_desc = st.text_area("Event Description", placeholder="e.g. AI for Sustainable Cities", height=120)
    with col2:
        interests = st.text_area("Your Interests", placeholder="e.g. climate change, urban planning", height=120)

    if st.button("🚀 Generate Conversation Starters", use_container_width=True):
        if not event_desc.strip():
            st.warning("Please enter an event description.")
        else:
            with st.spinner("Analyzing event and generating starters..."):
                try:
                    res = httpx.post(f"{API}/generate-conversation",
                                     json={"description": event_desc, "interests": interests},
                                     timeout=300)
                    data = res.json()

                    st.subheader("🏷️ Extracted Themes")
                    st.write(" | ".join([f"**{t}**" for t in data.get("themes", [])]))

                    st.subheader("💡 Conversation Starters")
                    for i, starter in enumerate(data.get("starters", []), 1):
                        with st.container(border=True):
                            st.write(f"**{i}.** {starter}")
                            col_a, col_b = st.columns(2)
                            with col_a:
                                if st.button("👍 Useful", key=f"up_{i}"):
                                    httpx.post(f"{API}/feedback", json={"starter": starter, "useful": True})
                                    st.success("Feedback recorded!")
                            with col_b:
                                if st.button("👎 Not Useful", key=f"dn_{i}"):
                                    httpx.post(f"{API}/feedback", json={"starter": starter, "useful": False})
                                    st.info("Feedback recorded!")
                except Exception as e:
                    st.error(f"Error connecting to backend: {e}")

# ── Tab 2: Fact Check ──────────────────────────────────────────────────────────
with tab2:
    query = st.text_input("Enter a topic to fact-check", placeholder="e.g. blockchain in healthcare")
    if st.button("🔍 Check Fact", use_container_width=True):
        if not query.strip():
            st.warning("Please enter a topic.")
        else:
            with st.spinner("Fetching from Wikipedia..."):
                try:
                    res = httpx.post(f"{API}/fact-check", json={"query": query}, timeout=30)
                    data = res.json()
                    st.subheader(f"📖 {data['query']}")
                    st.write(data["summary"])
                    if data.get("url"):
                        st.markdown(f"[Read more on Wikipedia]({data['url']})")
                except Exception as e:
                    st.error(f"Error: {e}")

# ── Tab 3: History ─────────────────────────────────────────────────────────────
with tab3:
    if st.button("🔄 Load History", use_container_width=True):
        try:
            res = httpx.get(f"{API}/history", timeout=10)
            history = res.json()
            if not history:
                st.info("No history yet.")
            else:
                for entry in reversed(history):
                    with st.expander(f"📅 {entry['timestamp']} — {entry['event'][:50]}"):
                        st.write("**Themes:**", ", ".join(entry["themes"]))
                        st.write("**Starters:**")
                        for s in entry["starters"]:
                            st.write(f"- {s}")
        except Exception as e:
            st.error(f"Error: {e}")
