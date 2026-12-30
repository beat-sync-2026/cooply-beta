import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Cooply | Game Quest & Co-op", layout="centered")

# ==========================================
# 1. 白 × エメラルドグリーン モダンSNS CSS
# ==========================================
st.markdown("""
<style>
    .stApp { background-color: #F4F7F6; color: #111827; }
        label, p, span, h1, h2, h3 { color: #111827 !important; }
    div.stButton > button[kind="primary"] p { color: #FFFFFF !important; }
    .stTextInput input, .stTextArea textarea, div[data-baseweb="select"] > div { background-color: #FFFFFF !important; color: #111827 !important; }

    .coop-card {
        background: #FFFFFF;
        border: 1px solid #E5E7EB;
        border-radius: 16px;
        padding: 18px;
        margin-bottom: 16px;
        box-shadow: 0 2px 8px rgba(16, 185, 129, 0.05);
    }
    .brand-logo {
        font-size: 1.75rem;
        font-weight: 800;
        color: #10B981;
        letter-spacing: -0.03em;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .badge-em {
        background: #ECFDF5;
        color: #059669;
        border: 1px solid #A7F3D0;
        padding: 2px 10px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 600;
        display: inline-flex;
        align-items: center;
        gap: 4px;
    }
    .badge-lang {
        background: #F3F4F6;
        color: #374151;
        padding: 2px 8px;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 700;
    }
    div.stButton > button[kind="primary"] {
        details > summary { background-color: #FFFFFF !important; color: #111827 !important; border-radius: 10px !important; }
    　　details > summary:hover { background-color: #ECFDF5 !important; }
    　　input::placeholder, textarea::placeholder { color: #6B7280 !important; opacity: 1 !important; }
    　　div[data-baseweb="popover"] > div { background-color: #FFFFFF !important; color: #111827 !important; }

        background-color: #10B981 !important;
        border-color: #10B981 !important;
        color: #FFFFFF !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. 線アイコン（SVG）定義
# ==========================================
ICONS = {
    "logo": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>',
    "quest": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>',
    "users": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
    "thumb": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 10v12"/><path d="M15 5.88 14 10h5.83a2 2 0 0 1 1.92 2.56l-2.33 8A2 2 0 0 1 17.5 22H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2h2.76a2 2 0 0 0 1.79-1.11L12 2h0a3.13 3.13 0 0 1 3 3.88Z"/></svg>',
    "alert": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#DC2626" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>'
}

# ==========================================
# 3. 日英2言語辞書 (JA / EN)
# ==========================================
T = {
    "JA": {
        "tagline": "ゲームの「次やること」と「信頼できる仲間」が見つかる場所",
        "tab_quest": "クエスト広場（お題）",
        "tab_coop": "マルチ募集（承認制）",
        "tab_post": "新規投稿",
        "tab_me": "マイページ",
        "filter_lang": "言語フィルター",
        "propose_ph": "例：この平地に天空の城と自動仕分け倉庫を作って！",
        "propose_btn": "お題を提案する",
        "adopt_btn": "このお題に挑戦する",
        "adopted": "挑戦中のお題",
        "req_ph": "一言メッセージ（例：整地得意です！1時間手伝えます）",
        "req_btn": "参加リクエストを送る",
        "approve_btn": "承認して専用ルームを開く",
        "thanks_btn": "プレイ終了・ありがとう(+1)を送る",
        "report_title": "証拠スクショ付きで運営へ通報",
        "report_btn": "証拠を添付して通報を送信"
    },
    "EN": {
        "tagline": "Find your next in-game quest & trusted co-op teammates.",
        "tab_quest": "Quest Board",
        "tab_coop": "Co-op Recruit",
        "tab_post": "Create Post",
        "tab_me": "Profile",
        "filter_lang": "Language Filter",
        "propose_ph": "e.g., Build a floating castle & auto-sorter right here!",
        "propose_btn": "Propose Quest",
        "adopt_btn": "Accept Quest",
        "adopted": "Active Quest",
        "req_ph": "Short note (e.g., Good at terraforming! Available for 1h)",
        "req_btn": "Request to Join",
        "approve_btn": "Approve & Open Private Room",
        "thanks_btn": "Finish & Send Thanks (+1)",
        "report_title": "Report with Screenshot Proof",
        "report_btn": "Submit Report with Proof"
    }
}

# ==========================================
# 4. 初期データ & セッション管理（ベータ版デモ用）
# ==========================================
if "user" not in st.session_state:
    st.session_state.user = None

if "quests" not in st.session_state:
    st.session_state.quests = [
        {
            "id": 1, "author": "Netherite_Ken", "karma": 28, "lang": "JA",
            "game": "Minecraft", "edition": "Java版",
            "title": "ネザライトフル装備＆ビーコン全種完成！次何作ればいい？",
            "desc": "拠点の隣に100×100の整地済みエリアがあります。やりがいのある建築や装置のお題ください！",
            "proposals": ["巨大な天空の図書館と自動ポーション醸造所", "地下に広がるネザー風コロッセオ"],
            "adopted": None
        },
        {
            "id": 2, "author": "AlexBuilds", "karma": 41, "lang": "EN",
            "game": "Minecraft", "edition": "Bedrock / 統合版",
            "title": "Beat the Ender Dragon in Hardcore. Need a crazy challenge!",
            "desc": "Looking for unique survival or mega-build quests to keep my world alive.",
            "proposals": ["Drain an Ocean Monument and turn it into a modern base"],
            "adopted": "Drain an Ocean Monument and turn it into a modern base"
        }
    ]

if "coops" not in st.session_state:
    st.session_state.coops = [
        {
            "id": 101, "author": "SoraCraft", "karma": 19, "lang": "JA",
            "game": "Minecraft", "edition": "統合版", "tag": "整地手伝い",
            "title": "今から1時間、山削りの整地手伝ってくれる方募集！",
            "slots": "あと2人", "vc": "VCなし（チャットのみ）",
            "requests": [{"name": "Riku_MC", "karma": 12, "msg": "効率強化Vのツルハシ持参できます！"}],
            "approved": [], "room_info": "サーバーIP: play.cooply-demo.mc / フレンドID: SoraCraft99"
        },
        {
            "id": 102, "author": "Mina_Survival", "karma": 7, "lang": "JA",
            "game": "Minecraft", "edition": "Java版", "tag": "ハードコア冒険",
            "title": "初心者です！エンドシティ攻略一緒に連れて行ってくれる方！",
            "slots": "あと1人", "vc": "Discord可",
            "requests": [], "approved": [], "room_info": "Discord: mina_mc#1234"
        }
    ]

if "reports" not in st.session_state:
    st.session_state.reports = []

# ==========================================
# 5. アカウント登録・ログイン画面
# ==========================================
if st.session_state.user is None:
    st.markdown(f'<div class="brand-logo">{ICONS["logo"]} Cooply <span style="font-size:0.8rem; color:#6B7280; font-weight:600;">BETA</span></div>', unsafe_allow_html=True)
    st.write("ゲームの「次やること」と「信頼できる仲間」が見つかるコミュニティ")
    with st.container(border=True):
        st.subheader("アカウント作成 / ログイン")
        u_name = st.text_input("ニックネーム（ゲーマータグ）", placeholder="例：CraftMaster_JP")
        u_ed = st.selectbox("よく遊ぶマイクラのエディション", ["Java版", "統合版 (Bedrock)", "両方"])
        if st.button("Cooply をはじめる（無料）", type="primary", use_container_width=True):
            if u_name.strip():
                st.session_state.user = {"name": u_name.strip(), "edition": u_ed, "karma": 1, "cleared": 0}
                st.rerun()
            else:
                st.warning("ニックネームを入力してください。")
    st.stop()

# ==========================================
# 6. ヘッダー（ロゴ・ゲーム切替・日英切替）
# ==========================================
h1, h2, h3 = st.columns([2.2, 1.3, 1.0])
with h1:
    st.markdown(f'<div class="brand-logo">{ICONS["logo"]} Cooply</div>', unsafe_allow_html=True)
with h2:
    st.selectbox("Game", ["Minecraft (Beta)", "Coming Soon: All Games"], label_visibility="collapsed")
with h3:
    lang = st.selectbox("Lang", ["JA", "EN"], label_visibility="collapsed")

txt = T[lang]
st.caption(txt["tagline"])

# ==========================================
# 7. メイン4タブ（クエスト / マルチ募集 / 新規投稿 / マイページ）
# ==========================================
tab1, tab2, tab3, tab4 = st.tabs([txt["tab_quest"], txt["tab_coop"], txt["tab_post"], txt["tab_me"]])

with tab1:
    for q in st.session_state.quests:
        if q["lang"] != lang:
            continue
        st.markdown(f"""
        <div class="coop-card">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
                <div><strong>{q['author']}</strong> <span class="badge-em">{ICONS['thumb']} {q['karma']}</span> <span class="badge-em">{q['edition']}</span></div>
                <span class="badge-lang">{q['lang']}</span>
            </div>
            <div style="font-size:1.08rem; font-weight:700; margin-bottom:4px;">{q['title']}</div>
            <div style="color:#4B5563; font-size:0.92rem;">{q['desc']}</div>
        </div>
        """, unsafe_allow_html=True)
        if q["adopted"]:
            st.markdown(f'<div style="background:#ECFDF5; border:1px solid #10B981; color:#065F46; padding:10px 14px; border-radius:10px; font-weight:600; margin-bottom:8px;">{txt["adopted"]}: {q["adopted"]}</div>', unsafe_allow_html=True)
        with st.expander(f"{txt['propose_btn']} ({len(q['proposals'])})"):
            for idx, prop in enumerate(q["proposals"]):
                c_p1, c_p2 = st.columns([3, 1.2])
                c_p1.write(f"・ {prop}")
                if q["author"] == st.session_state.user["name"]:
                    if c_p2.button(txt["adopt_btn"], key=f"ad_{q['id']}_{idx}"):
                        q["adopted"] = prop
                        st.rerun()
            new_prop = st.text_input("New Quest", placeholder=txt["propose_ph"], key=f"pr_{q['id']}", label_visibility="collapsed")
            if st.button(txt["propose_btn"], key=f"pbtn_{q['id']}", type="primary"):
                if new_prop.strip():
                    q["proposals"].append(new_prop.strip())
                    st.rerun()


with tab2:
    for c in st.session_state.coops:
        if c["lang"] != lang:
            continue
        st.markdown(f"""
        <div class="coop-card">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
                <div><strong>{c['author']}</strong> <span class="badge-em">{ICONS['thumb']} {c['karma']}</span> <span class="badge-em">{c['tag']}</span></div>
                <span class="badge-lang">{c['edition']} | {c['slots']}</span>
            </div>
            <div style="font-size:1.05rem; font-weight:700; margin-bottom:4px;">{c['title']}</div>
            <div style="color:#6B7280; font-size:0.85rem;">{c['vc']}</div>
        </div>
        """, unsafe_allow_html=True)

        me = st.session_state.user["name"]
        is_owner = (c["author"] == me)
        is_approved = (me in c["approved"])

        if is_owner or is_approved:
            with st.container(border=True):
                st.markdown("**専用マッチングルーム（承認済みメンバー限定）**")
                st.code(c["room_info"])
                if is_owner and c["requests"]:
                    for r_i, req in enumerate(c["requests"]):
                        rc1, rc2 = st.columns([3, 1.5])
                        rc1.write(f"**{req['name']}** (👍 {req['karma']}): {req['msg']}")
                        if rc2.button(txt["approve_btn"], key=f"app_{c['id']}_{r_i}", type="primary"):
                            c["approved"].append(req["name"])
                            c["requests"].pop(r_i)
                            st.rerun()
                b1, b2 = st.columns(2)
                if b1.button(txt["thanks_btn"], key=f"thx_{c['id']}", type="primary", use_container_width=True):
                    st.session_state.user["karma"] += 1
                    st.toast("信頼スコア(+1)を送りました！")
                with b2.popover(txt["report_title"], use_container_width=True):
                    st.markdown(f"{ICONS['alert']} **悪用防止のため証拠画像が必須です**", unsafe_allow_html=True)
                    rep_reason = st.text_input("被害内容", key=f"rr_{c['id']}")
                    rep_img = st.file_uploader("被害スクショ（必須）", type=["png", "jpg", "jpeg"], key=f"ri_{c['id']}")
                    if st.button(txt["report_btn"], key=f"rb_{c['id']}"):
                        if rep_img is not None and rep_reason.strip():
                            st.session_state.reports.append({"target": c["author"], "reason": rep_reason})
                            st.success("運営へ証拠付き通報を送信しました。")
                        else:
                            st.error("被害内容と証拠スクリーンショットの両方が必要です。")
        else:
            with st.expander(txt["req_btn"]):
                r_msg = st.text_input("Message", placeholder=txt["req_ph"], key=f"rm_{c['id']}", label_visibility="collapsed")
                if st.button(txt["req_btn"], key=f"rbtn_{c['id']}", type="primary"):
                    c["requests"].append({"name": me, "karma": st.session_state.user["karma"], "msg": r_msg or "よろしくお願いします！"})
                    st.success("参加リクエストを送信しました！募集主の承認をお待ちください。")

with tab3:
    with st.container(border=True):
        p_type = st.radio("投稿タイプ", [txt["tab_quest"], txt["tab_coop"]], horizontal=True)
        p_lang = lang

        p_ed = st.selectbox("エディション", ["Java版", "統合版", "両方"])
        p_title = st.text_input("タイトル", placeholder="例：ネザライト装備完成！この平地に何建てる？")
        p_desc = st.text_area("詳細・条件", placeholder="例：整地済みなので大型建築のお題待ってます！")
        p_img = st.file_uploader("スクリーンショット（任意）", type=["png", "jpg", "jpeg"])
        if st.button("投稿を公開する", type="primary", use_container_width=True):
            if p_title.strip():
                if p_type == txt["tab_quest"]:
                    st.session_state.quests.insert(0, {
                        "id": int(datetime.now().timestamp()), "author": st.session_state.user["name"],
                        "karma": st.session_state.user["karma"], "lang": p_lang, "game": "Minecraft",
                        "edition": p_ed, "title": p_title, "desc": p_desc, "proposals": [], "adopted": None
                    })

                else:
                    st.session_state.coops.insert(0, {
                        "id": int(datetime.now().timestamp()), "author": st.session_state.user["name"],
                        "karma": st.session_state.user["karma"], "lang": p_lang, "game": "Minecraft",
                        "edition": p_ed, "tag": "マルチ募集", "title": p_title, "slots": "募集中",
                        "vc": p_desc or "チャット可", "requests": [], "approved": [], "room_info": "承認後にフレンドIDを共有"
                    })
                st.success("投稿しました！上のタブから確認できます。")

with tab4:
    u = st.session_state.user
    st.markdown(f"""
    <div class="coop-card">
        <div style="font-size:1.3rem; font-weight:800; margin-bottom:8px;">{u['name']}</div>
        <span class="badge-em">{ICONS['thumb']} 信頼スコア: {u['karma']}</span>
        <span class="badge-em">{u['edition']}</span>
    </div>
    """, unsafe_allow_html=True)

    with st.expander("プロフィールを編集（ユーザー名・エディション変更）"):
        new_name = st.text_input("新しいユーザー名", value=u["name"])
        ed_options = ["Java版", "統合版 (Bedrock)", "両方"]
        cur_ed_idx = ed_options.index(u["edition"]) if u["edition"] in ed_options else 0
        new_ed = st.selectbox("よく遊ぶエディション", ed_options, index=cur_ed_idx)
        if st.button("変更を保存する", type="primary"):
            if new_name.strip():
                st.session_state.user["name"] = new_name.strip()
                st.session_state.user["edition"] = new_ed
                st.success("ユーザー名を変更しました！")
                st.rerun()
            else:
                st.warning("ユーザー名を入力してください。")

    if st.button("ログアウト"):
        st.session_state.user = None
        st.rerun()



