import streamlit as st

st.title("🐟 Fish Welfare Decision Support Tool")
st.caption("This tool translates welfare conditions into policy, advocacy, and financing insights.")

# =========================
# INPUTS
# =========================

species = st.selectbox("Species", ["Carp", "Tilapia", "Salmon", "Shrimp"])

geo = st.selectbox("Geography", ["India", "Nigeria", "Indonesia", "EU"])

stage = st.selectbox("System Stage", ["Emerging", "Growing", "Mature"])

env_ext = st.selectbox("Environmental Externality Level", ["Low", "Medium", "High"])

target_actor = st.selectbox(
    "Target Actor",
    ["Animal Welfare NGO", "Environmental NGO", "Policymaker", "Corporate", "Development Bank"]
)

dev_finance = st.selectbox(
    "Development Finance Exposure",
    ["Low", "Medium", "High"]
)

confidence_level = st.selectbox(
    "Confidence in Evidence (Sentience)",
    ["Low", "Medium", "High"],
    help="How strong is the scientific evidence that this species can feel pain/suffering?"
)

# Welfare Inputs
st.subheader("Key Drivers of Harm")

sd = st.slider("Stocking Density", 1, 5, 3)
wq = st.slider("Water Quality", 1, 5, 3)
hs = st.slider("Handling Stress", 1, 5, 3)
ts = st.slider("Transport Stress", 1, 5, 3)
sl = st.slider("Slaughter Conditions", 1, 5, 3)
db = st.slider("Disease Burden", 1, 5, 3)

# =========================
# RUN BUTTON
# =========================

run_analysis = st.button("🔍 Run Analysis")

if not run_analysis:
    st.info("Configure inputs and click 'Run Analysis' to generate results.")

if run_analysis:

    with st.spinner("Running analysis..."):

        # =========================
        # SENTIENCE MODEL
        # =========================

        sentience_map = {
            "Carp": 0.6,
            "Tilapia": 0.6,
            "Salmon": 0.8,
            "Shrimp": 0.4
        }

        confidence_map = {
            "Low": 0.5,
            "Medium": 0.75,
            "High": 1.0
        }

        sentience = sentience_map[species]
        confidence = confidence_map[confidence_level]
        effective_sentience = sentience * confidence

        # =========================
        # WELFARE
        # =========================

        species_weights = {
            "Carp": {"density":1.2,"water":1.2,"handling":1.0,"transport":1.0,"slaughter":0.9,"disease":1.1},
            "Salmon":{"density":1.0,"water":1.1,"handling":1.1,"transport":1.3,"slaughter":1.2,"disease":1.0},
            "Shrimp":{"density":1.0,"water":1.1,"handling":1.2,"transport":1.0,"slaughter":1.5,"disease":1.0},
            "Tilapia":{"density":1.1,"water":1.1,"handling":1.0,"transport":1.0,"slaughter":1.0,"disease":1.1}
        }

        w = species_weights[species]

        welfare = (
            sd*w["density"] +
            wq*w["water"] +
            hs*w["handling"] +
            ts*w["transport"] +
            sl*w["slaughter"] +
            db*w["disease"]
        ) / 6

        conditions = {
            "Stocking Density": sd,
            "Water Quality": wq,
            "Handling": hs,
            "Transport": ts,
            "Slaughter": sl,
            "Disease": db
        }

        top2 = sorted(conditions, key=conditions.get, reverse=True)[:2]

        # =========================
        # BASE RISK
        # =========================

        scale_score = 3
        base_risk = welfare * scale_score * effective_sentience

        # =========================
        # SYSTEM MODIFIERS
        # =========================

        geo_multipliers = {"India":1.2,"Nigeria":1.3,"Indonesia":1.25,"EU":0.9}
        geo_explanations = {
            "India":"Rapid aquaculture growth with weak enforcement",
            "Nigeria":"Early-stage sector with high expansion potential",
            "Indonesia":"High production intensity and export orientation",
            "EU":"Stronger regulatory frameworks and enforcement"
        }

        geo_multiplier = geo_multipliers[geo]

        stage_multipliers = {"Emerging":0.8,"Growing":1.2,"Mature":1.0}
        stage_multiplier = stage_multipliers[stage]

        if env_ext == "High":
            env_multiplier = 1.2
            env_note = "Environmental damage increases cross-sector pressure and advocacy leverage"
        elif env_ext == "Medium":
            env_multiplier = 1.1
            env_note = "Environmental impacts create secondary advocacy entry points"
        else:
            env_multiplier = 1.0
            env_note = "Limited environmental leverage → welfare-focused advocacy is the primary pathway"

        adjusted_risk = base_risk * geo_multiplier * stage_multiplier * env_multiplier

        # =========================
        # RISK LEVEL
        # =========================

        if adjusted_risk < 3:
            risk_level = "Low"
        elif adjusted_risk < 6:
            risk_level = "Moderate"
        else:
            risk_level = "High"

        # =========================
        # ADVOCACY STRATEGY ENGINE
        # =========================

        def get_strategy(actor):

            if actor == "Animal Welfare NGO":
                return {
                    "strategy": "Campaigns and investigations",
                    "frame": "Animal suffering and sentience",
                    "message": "High stocking density and poor slaughter conditions are causing avoidable suffering.",
                    "objective": "Increase public and regulatory attention",
                    "key_ask": "Introduce stocking density limits and humane slaughter standards",
                    "actions": ["Run campaigns","Conduct investigations","Engage media"],
                    "lever": "Public pressure",
                    "urgency": "Targeted advocacy can prevent escalation.",
                    "why": "This actor is best positioned due to advocacy capacity"
                }

            elif actor == "Environmental NGO":
                return {
                    "strategy": "Coalition advocacy",
                    "frame": "Water pollution and ecosystem damage",
                    "message": "Aquaculture expansion is degrading ecosystems and water systems.",
                    "objective": "Link welfare issues to environmental regulation",
                    "key_ask": "Integrate aquaculture into environmental compliance frameworks",
                    "actions": ["Build coalitions","Highlight pollution impacts","Push regulatory enforcement"],
                    "lever": "Environmental regulation pressure",
                    "urgency": "Environmental framing increases policy traction.",
                    "why": "Expands issue beyond welfare into ecosystem risk"
                }

            elif actor == "Policymaker":
                return {
                    "strategy": "Regulatory reform",
                    "frame": "Governance and compliance gaps",
                    "message": "Lack of welfare standards creates systemic regulatory risks.",
                    "objective": "Establish baseline welfare governance",
                    "key_ask": "Introduce enforceable welfare standards",
                    "actions": ["Draft guidelines","Strengthen inspections","Integrate into policy frameworks"],
                    "lever": "Policy design and enforcement",
                    "urgency": "Early regulation prevents lock-in.",
                    "why": "Controls legal and enforcement systems"
                }

            elif actor == "Corporate":
                return {
                    "strategy": "Supply chain reform",
                    "frame": "Reputational and operational risk",
                    "message": "Poor welfare practices create reputational and supply chain risks.",
                    "objective": "Reduce sourcing risk",
                    "key_ask": "Adopt welfare sourcing standards",
                    "actions": ["Audit suppliers","Set procurement standards","Publish commitments"],
                    "lever": "Procurement policies",
                    "urgency": "Market pressure can drive rapid change.",
                    "why": "Influences production via supply chains"
                }

            else:
                return {
                    "strategy": "Conditional financing",
                    "frame": "Investment risk and system lock-in",
                    "message": "Unchecked investment risks locking in harmful systems.",
                    "objective": "Prevent long-term welfare lock-in",
                    "key_ask": "Integrate welfare into financing conditions",
                    "actions": ["Apply ESG safeguards","Set welfare-linked loan conditions","Fund higher-welfare systems"],
                    "lever": "Financing conditions",
                    "urgency": "Financing decisions determine long-term system trajectory.",
                    "why": "Shapes system through capital flows"
                }

        strategy_data = get_strategy(target_actor)

        if risk_level == "High":
            strategy_data["urgency"] = "Immediate action required — system risks scaling rapidly."
        elif risk_level == "Moderate":
            strategy_data["urgency"] = "Targeted advocacy can prevent escalation."
        else:
            strategy_data["urgency"] = "Early engagement can shape system trajectory."

        # =========================
        # TABS
        # =========================

        tab1, tab2 = st.tabs(["📊 System Analysis", "🎯 Advocacy Strategy"])

        with tab1:

            st.subheader("Risk Summary")
            st.write(f"Risk Score: {adjusted_risk:.2f} / 10")
            st.caption("Risk score ranges from 0 (low) to 10 (high), combining welfare severity, sentience, and system factors.")

            st.write("Adjusted risk reflects the combined effects of geography, system stage, and environmental factors.")
            st.write("Risk incorporates sentience to reflect moral weight, adjusted by confidence in evidence.")

            st.subheader("System Modifiers")
            st.write(f"Geography Multiplier: {geo_multiplier}")
            st.write(f"System Stage Multiplier: {stage_multiplier}")
            st.write(f"Environmental Multiplier: {env_multiplier}")

            st.write(f"Why this matters: {geo_explanations[geo]}")

            st.subheader("Sentience")
            st.write(f"Sentience Level: {sentience}")
            st.write(f"Confidence in Evidence: {confidence_level}")
            st.write(f"Effective Sentience: {round(effective_sentience, 2)}")
            st.caption("Effective sentience = Sentience level × Confidence in evidence. This adjusts moral weight based on scientific certainty.")

            # NEW: Confidence impact visible
            if confidence_level == "Low":
                st.write("Scientific uncertainty is high — precautionary approach recommended due to potential large-scale harm.")
            elif confidence_level == "Medium":
                st.write("Moderate scientific confidence — welfare risks should be taken seriously.")
            else:
                st.write("High scientific confidence — strong basis for welfare intervention.")

            st.subheader("Environmental Externality")
            st.write(env_ext)
            st.write(env_note)

            st.subheader("Key Drivers")
            st.write(f"Primary drivers: {top2[0]} causing acute harm; {top2[1]} contributing to sustained stress.")

        with tab2:

            st.subheader("🎯 Strategy Type")
            st.write(strategy_data["strategy"])

            st.subheader("🧠 Framing")
            st.write(strategy_data["frame"])

            st.subheader("🗣 Message")
            st.write(strategy_data["message"])

            st.subheader("🎯 Strategic Objective")
            st.write(strategy_data["objective"])

            st.subheader("📌 Key Ask")
            st.write(strategy_data["key_ask"])

            st.subheader("⚙️ Tactical Actions")
            for a in strategy_data["actions"]:
                st.write(f"• {a}")

            st.subheader("🔧 Strategic Lever")
            st.write(strategy_data["lever"])

            st.subheader("⚡ Strategic Urgency")
            st.write(strategy_data["urgency"])

            st.caption(strategy_data["why"])

        st.subheader("🧠 Final Takeaway")
        takeaway = "Even when current welfare risk is moderate, system dynamics determine whether harm remains contained or scales significantly over time."
        st.write(takeaway)

        # =========================
        # GENERATE REPORT BUTTON
        # =========================

        # Placeholder texts for report
        policy_recs = ["Monitor welfare standards", "Engage with local regulators"]
        df_text = f"Development finance exposure: {dev_finance}"

        if st.button("📄 Generate Report"):

            report = f"""
🐟 Fish Welfare Decision Support Report

=== SCENARIO ===
Species: {species}
Geography: {geo}
System Stage: {stage}
Target Actor: {target_actor}
Environmental Externality: {env_ext}
Development Finance Exposure: {dev_finance}

=== RISK SUMMARY ===
Risk Score: {adjusted_risk:.1f}/10 ({risk_level})

Geography Multiplier: {geo_multiplier}
System Stage Multiplier: {stage_multiplier}
Environmental Multiplier: {env_multiplier}

=== SENTIENCE ===
Sentience Level: {sentience}
Confidence in Evidence: {confidence_level}
Effective Sentience: {round(effective_sentience,2)}

=== KEY DRIVERS ===
Top Drivers: {top2[0]}, {top2[1]}

=== POLICY RECOMMENDATIONS ===
{chr(10).join(["• " + r for r in policy_recs])}

=== DEVELOPMENT FINANCE ===
{df_text}

=== STRATEGIC INSIGHT ===
{takeaway}

=== ADVOCACY STRATEGY ===
Strategy: {strategy_data["strategy"]}
Frame: {strategy_data["frame"]}
Message: {strategy_data["message"]}
Objective: {strategy_data["objective"]}
Key Ask: {strategy_data["key_ask"]}
Lever: {strategy_data["lever"]}

"""

            st.download_button(
                label="⬇️ Download Report",
                data=report,
                file_name="fish_welfare_report.txt",
                mime="text/plain"
            )