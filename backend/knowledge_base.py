import json

mock_knowledge_base = {
    # === UI & UX (Low Severity) ===
    "missing_url_bar": {
        "intent_category": "UI_UX",
        "severity_score": 1,
        "resolution": "If your Conversational URL bar or pinned tabs have disappeared, you likely accidentally toggled 'Zen Mode'. Press Cmd+S to restore the standard Dia interface."
    },
    "theme_color_sync_failure": {
        "intent_category": "UI_UX",
        "severity_score": 1,
        "resolution": "To ensure your workspace theme colors sync across devices, verify that 'iCloud Sync' is enabled in Dia Preferences > Sync. Note that custom gradients may take up to 5 minutes to propagate."
    },

    # === BILLING & ACCOUNT ===
    "duplicate_pro_charge": {
        "intent_category": "Billing_and_Account",
        "severity_score": 2,
        "resolution": "To review your $20 Dia Pro subscription or request a refund for a duplicate charge, navigate to Settings > Account > Billing. You can download your invoice or manage your Stripe subscription directly from that portal."
    },
    "ai_usage_cap_reached": {
        "intent_category": "Billing_and_Account",
        "severity_score": 2,
        "resolution": "You have reached the daily LLM inference limit for the Dia Basic free tier. The limit resets at midnight UTC. For unlimited AI chat and custom Skills, you can upgrade to Dia Pro."
    },

    # === AI & SKILLS ===
    "skill_manifest_rejection": {
        "intent_category": "AI_and_Skills",
        "severity_score": 2,
        "resolution": "Your custom declarative Skill failed to load because its manifest file requests UI hooks that exceed your current organizational sandbox permissions. Please review the manifest against your IT department's guidelines."
    },
    "work_memory_desync": {
        "intent_category": "AI_and_Skills",
        "severity_score": 3,
        "resolution": "Your Contextual Work Memory vector embeddings have become desynchronized. Type 'Rebuild Context Index' in the URL bar. Dia will silently re-index your recent Confluence docs and local browsing history."
    },
    "hallucinated_summarization": {
        "intent_category": "AI_and_Skills",
        "severity_score": 3,
        "resolution": "If the AI generated an inaccurate summary of the webpage, the site may be blocking our crawler via robots.txt. Try highlighting the specific text you want summarized and right-clicking to invoke the AI directly on the selection."
    },

    # === PERFORMANCE & STABILITY ===
    "general_browser_lag": {
        "intent_category": "Performance_and_Stability",
        "severity_score": 3,
        "resolution": "Dia is likely holding too many tabs in active memory. Use the 'Archive Workspace' command (Cmd+Shift+K) to suspend inactive tabs and free up your computer's CPU resources."
    },
    "loom_recording_battery_drain": {
        "intent_category": "Performance_and_Stability",
        "severity_score": 3,
        "resolution": "Heavy battery drain during native Loom recordings is a known issue on older Intel Macs. Please ensure your Mac is plugged into power during extensive screen recording sessions, or switch to the cloud-processing mode in Settings."
    },
    "macos_startup_crash": {
        "intent_category": "Performance_and_Stability",
        "severity_score": 5,
        "resolution": "A known rendering conflict with macOS 14.4 is causing startup crashes. Launch Dia in Safe Mode by holding 'Shift' while clicking the icon, then navigate to Settings > Advanced and disable 'Hardware Acceleration'."
    },

    # === INTEGRATIONS ===
    "mcp_figma_auth_drop": {
        "intent_category": "Integrations",
        "severity_score": 3,
        "resolution": "The Model Context Protocol (MCP) connection to Figma has expired. In Dia, type 'Reauthorize Figma' into the URL bar to regenerate the secure enterprise token via Atlassian Guard."
    },
    "jira_intent_failure": {
        "intent_category": "Integrations",
        "severity_score": 4,
        "resolution": "Dia cannot automatically generate the Jira epic because your team's target engineering project requires mandatory custom fields. Please update your natural language intent to explicitly declare the required 'Component' and 'Sprint' fields."
    },

    # === SECURITY & POLICY ===
    "tab_aware_dlp_blindspot": {
        "intent_category": "Security_and_Policy",
        "severity_score": 4,
        "resolution": "Tab-Aware Intelligence cannot read the current page. Your corporate IT policy has flagged this SaaS domain as a 'Zero-Data Leakage' zone. Dia's AI agents are blocked from reading these tabs."
    },
    "zero_trust_network_block": {
        "intent_category": "Security_and_Policy",
        "severity_score": 5,
        "resolution": "Your access is blocked by the Zero-Trust network policy. Dia requires an active VPN connection to your corporate intranet to render this internal Atlassian workspace. Please connect your VPN and refresh the tab."
    },

    # === AUTHENTICATION ===
    "atlassian_guard_sso_loop": {
        "intent_category": "Authentication",
        "severity_score": 5,
        "resolution": "An Atlassian Guard SSO loop is preventing access to your enterprise workspace. Please clear your local browser cache (Cmd+Shift+Backspace), restart Dia, and re-authenticate via your IT department's primary portal."
    }
}

# Export it as a string for the prompt
kb_string = json.dumps(mock_knowledge_base, indent=2)