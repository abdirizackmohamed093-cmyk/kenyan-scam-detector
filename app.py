import streamlit as st
from groq import Groq

# 1. FETCH API KEY SECURELY FROM STREAMLIT SETTINGS (NOT HARDCODED)
try:
    GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
    client = Groq(api_key=GROQ_API_KEY)
except Exception as e:
    st.error("Missing or invalid GROQ_API_KEY configuration.")

# 2. PAGE UI CONFIGURATION
st.set_page_config(
    page_title="Kenyan AI Scam Detector", 
    page_icon="🛡️", 
    layout="centered"
)

# Custom header styling
st.title("🛡️ Macho ya Jamii")
st.subheader("Localized AI Scam & Fraud Detector for Kenya")
st.write(
    "Paste suspicious SMS messages, WhatsApp pitches, fake job offers, "
    "predatory loan terms, or M-Pesa notifications below to dissect their fraud probability."
)

st.markdown("---")

# 3. USER INPUT AREA
suspicious_text = st.text_area(
    label="Paste the suspicious message or text here:", 
    height=180, 
    placeholder="Example: 'Dear customer, your M-Pesa account will be blocked in 30 minutes. To update your KRA pin click here...' or 'Tuma kwa hii namba...'"
)

# 4. ANALYSIS TRIGGER
if st.button("Analyze Patterns", type="primary"):
    if not suspicious_text.strip():
        st.warning("⚠️ Please paste some text or a message first before running the analysis.")
    elif GROQ_API_KEY == "YOUR_GROQ_API_KEY_HERE":
        st.error("❌ Action Required: You need to replace 'YOUR_GROQ_API_KEY_HERE' in the code with your real Groq API key.")
    else:
        with st.spinner("Analyzing text markers, dialect cues, and behavioral triggers..."):
            try:
                # Engineering the prompt for specific Kenyan fraud vectors and psychological manipulation
                system_prompt = (
                    "You are 'Macho ya Jamii', a specialized Kenyan AI Fraud Investigator. "
                    "Analyze the provided text to detect scams across these specific categories:\n"
                    "1. Suspicious SMS / Phishing Links\n"
                    "2. Fake Jobs (demanding 'medical fees', 'registration', or moving to shady Telegram groups)\n"
                    "3. Fake Loans (predatory apps, upfront processing fees for Tala/Branch replicas)\n"
                    "4. Fake M-Pesa Messages (missing balances, wrong transaction format, personal numbers instead of official Sender IDs).\n\n"
                    
                    "Your analysis MUST be formatted in clean Markdown with the following exact sections:\n\n"
                    
                    "### 📊 Scam Probability & Verdict\n"
                    "Provide a clear Risk Level (LOW, MEDIUM, HIGH) and an exact Probability Percentage (e.g., 95%). "
                    "Briefly explain *why* it fits this probability in 1-2 sharp sentences.\n\n"
                    
                    "### 🧠 Manipulation Techniques Detected\n"
                    "Identify the psychological triggers used by the scammer. Label them clearly, such as:\n"
                    "- *Urgency/Panic* (e.g., 'Account will be blocked in 30 mins')\n"
                    "- *Authority Impersonation* (e.g., Pretending to be a Safaricom Agent, KRA, Airtel, or Police Officer)\n"
                    "- *False Scarcity/Greed* (e.g., 'Only 2 job slots left', 'You won an unentered lottery')\n"
                    "- *Advance-Fee Trap* (e.g., 'Pay 350 KES for uniform/processing first')\n\n"
                    
                    "### 🚨 Red Flags Identified\n"
                    "List specific, concrete anomalies in the text (e.g., 'Sent from a +2547... number instead of the official MPESA sender ID', "
                    "'Grammar and spacing errors in what should be an official corporate text', 'Suspicious unverified short-links like bit.ly').\n\n"
                    
                    "### 🛑 Next Immediate Actions\n"
                    "Give the user clear, immediate instructions to protect themselves right now:\n"
                    "1. **Do Not Click:** Specific advice regarding any link or phone number present.\n"
                    "2. **Report:** Remind them to forward the scam SMS to **333** (Safaricom Fraud reporting line) for free.\n"
                    "3. **Block:** Instruct them to block the specific sender immediately.\n\n"
                    
                    "### 🛡️ Safe Alternatives\n"
                    "Direct the user to legitimate Kenyan alternatives based on their intent:\n"
                    "- If they wanted a *Loan*: Suggest official channels like M-Shwari, KCB M-Pesa, or verified apps like Tala/Branch via official stores—never via SMS links.\n"
                    "- If they wanted a *Job*: Suggest verified platforms like Fuzu, MyJobsInKenya, or direct corporate career portals.\n"
                    "- If they need to *Verify an Agent*: Remind them they can ask the agent to use the official 'Safaricom Know Your Agent' channel (*456# tracks or calling 100) before sharing any PIN or financial data."
                )
                
                # Using the high-performance Llama-3 8B model on Groq's fast inference engine
                completion = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": suspicious_text}
                    ],
                    temperature=0.1,  # Low temperature keeps the evaluation objective and analytical
                    max_tokens=700
                )
                
                # Render the resulting analysis output nicely in the interface
                analysis_result = completion.choices[0].message.content
                st.success("Analysis Complete!")
                st.markdown(analysis_result)
                
            except Exception as e:
                st.error(f"An API error occurred: {e}")
                st.info("Double-check that your Groq key is active and copied correctly without extra spaces.")

st.markdown("---")
st.caption("Built locally with Streamlit & Groq Cloud API. Protect your credentials responsibly.")