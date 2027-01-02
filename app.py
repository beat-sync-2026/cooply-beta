import hashlib
import time
import uuid
import streamlit as st
from supabase import create_client

st.set_page_config(page_title="Cooply | Game Quest & Co-op", layout="centered")

# ==========================================
# 1. Supabase クラウド接続初期化
# ==========================================
@st.cache_resource
def init_supabase():
    try:
        url = st.secrets["SUPABASE_URL"]
        key = st.secrets["SUPABASE_KEY"]
        return create_client(url, key)
    except Exception:
        return None

sb = init_supabase()

def upload_image(file_obj, prefix: str = "post"):
    if not sb or file_obj is None:
        return None
    try:
        ext = file_obj.name.split(".")[-1].lower()
        file_name = f"{prefix}_{int(time.time())}_{uuid.uuid4().hex[:8]}.{ext}"
        file_bytes = file_obj.getvalue()
        sb.storage.from_("cooply-images").upload(
            file_name,
            file_bytes,
            file_options={"content-type": file_obj.type}
        )
        return sb.storage.from_("cooply-images").get_public_url(file_name)
    except Exception as e:
        st.warning(f"画像アップロードエラー: {e}")
        return None

# ==========================================
# 2. 白 × エメラルドグリーン モダンSNS CSS
# ==========================================
st.markdown("""
<style>
    .stApp { background-color: #F4F7F6; color: #111827; }
    label, p, span, h1, h2, h3 { color: #111827 !important; }
    div.stButton > button[kind="primary"] {
        background-color: #10B981 !important;
        border-color: #10B981 !important;
        color: #FFFFFF !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
    }
    div.stButton > button[kind="primary"] p { color: #FFFFFF !important; }
    .stTextInput input, .stTextArea textarea, div[data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        color: #111827 !important;
    }
    input::placeholder, textarea::placeholder { color: #6B7280 !important; opacity: 1 !important; }
    details > summary { background-color: #FFFFFF !important; color: #111827 !important; border-radius: 10px !important; }
    details > summary:hover { background-color: #ECFDF5 !important; }
    div[data-baseweb="popover"] > div { background-color: #FFFFFF !important; color: #111827 !important; }
    .coop-card {
        background: #FFFFFF;
        border: 1px solid #E5E7EB;
        border-radius: 16px;
        padding: 18px;
        margin-bottom: 14px;
        box-shadow: 0 2px 8px rgba(16, 185, 129, 0.05);
    }
    .coop-img-wrap {
        margin-top: 10px;
        border-radius: 10px;
        overflow: hidden;
        border: 1px solid #E5E7EB;
        background: #F9FAFB;
        display: flex;
        justify-content: center;
    }
    .coop-img-wrap img {
        max-height: 240px;
        width: 100%;
        object-fit: cover;
        display: block;
    }
    .brand-logo {
        font-size: 1.75rem;
        font-weight: 800;
        color: #10B981 !important;
        letter-spacing: -0.03em;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .badge-em {
        background: #ECFDF5;
        color: #059669 !important;
        border: 1px solid #A7F3D0;
        padding: 2px 10px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 600;
        display: inline-flex;
        align-items: center;
        gap: 4px;
    }
    .badge-game {
        background: #EFF6FF;
        color: #1D4ED8 !important;
        border: 1px solid #BFDBFE;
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
        color: #374151 !important;
        padding: 2px 8px;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 700;
    }
    .guest-banner {
        background: #ECFDF5;
        border: 1px solid #A7F3D0;
        border-radius: 12px;
        padding: 10px 14px;
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        gap: 8px;
        font-size: 0.88rem;
        color: #065F46 !important;
    }
    .avatar-sm {
        width: 26px;
        height: 26px;
        border-radius: 50%;
        object-fit: cover;
        border: 1px solid #A7F3D0;
        background: #ECFDF5;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }
    .avatar-lg {
        width: 64px;
        height: 64px;
        border-radius: 50%;
        object-fit: cover;
        border: 2px solid #10B981;
        background: #ECFDF5;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. 線アイコン（SVG）定義 ＆ アバター生成
# ==========================================
ICONS = {
    "logo": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>',
    "thumb": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 10v12"/><path d="M15 5.88 14 10h5.83a2 2 0 0 1 1.92 2.56l-2.33 8A2 2 0 0 1 17.5 22H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2h2.76a2 2 0 0 0 1.79-1.11L12 2h0a3.13 3.13 0 0 1 3 3.88Z"/></svg>',
    "alert": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#DC2626" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>',
    "gamepad": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#1D4ED8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><line x1="6" y1="12" x2="10" y2="12"/><line x1="8" y1="10" x2="8" y2="14"/><line x1="15" y1="13" x2="15.01" y2="13"/><line x1="18" y1="11" x2="18.01" y2="11"/><rect x="2" y="6" width="20" height="12" rx="2"/></svg>',
    "user": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>',
    "user_lg": '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>',
    "edit": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 3a2.85 2.83 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5Z"/></svg>'
}

def render_avatar(url: str | None, size: str = "sm") -> str:
    if url:
        cls = "avatar-lg" if size == "lg" else "avatar-sm"
        return f'<img src="{url}" class="{cls}" alt="avatar">'
    if size == "lg":
        return f'<div class="avatar-lg">{ICONS["user_lg"]}</div>'
    return f'<div class="avatar-sm">{ICONS["user"]}</div>'

# ==========================================
# 4. 日英2言語辞書 (JA / EN)
# ==========================================
T = {
    "JA": {
        "tagline": "ゲームの「次やること」と「信頼できる仲間」が見つかる場所",
        "tab_quest": "クエスト広場（お題）",
        "tab_coop": "マルチ募集（承認制）",
        "tab_post": "新規投稿",
        "tab_me": "マイページ",
        "propose_ph": "例：この平地に天空の城と自動仕分け倉庫を作って！",
        "propose_btn": "お題を提案する",
        "adopt_btn": "このお題に挑戦する",
        "adopted": "挑戦中のお題",
        "req_ph": "一言メッセージ（例：整地得意です！1時間手伝えます）",
        "req_btn": "参加リクエストを送る",
        "approve_btn": "承認する",
        "thanks_btn": "プレイ終了・ありがとう(+1)を送る",
        "report_title": "証拠スクショ付きで運営へ通報",
        "report_btn": "証拠を添付して通報を送信",
        "guest_msg": "現在は閲覧モードです。投稿やお題の提案・マルチ参加には無料ログインが必要です。"
    },
    "EN": {
        "tagline": "Find your next in-game quest & trusted co-op teammates.",
        "tab_quest": "Quest Board",
        "tab_coop": "Co-op Recruit",
        "tab_post": "Create Post",
        "tab_me": "Profile",
        "propose_ph": "e.g., Build a floating castle & auto-sorter right here!",
        "propose_btn": "Propose Quest",
        "adopt_btn": "Accept Quest",
        "adopted": "Active Quest",
        "req_ph": "Short note (e.g., Good at terraforming! Available for 1h)",
        "req_btn": "Request to Join",
        "approve_btn": "Approve",
        "thanks_btn": "Finish & Send Thanks (+1)",
        "report_title": "Report with Screenshot Proof",
        "report_btn": "Submit Report with Proof",
        "guest_msg": "You are in browse mode. Log in or sign up (free) to post, propose quests, or join co-op."
    }
}

MAIN_GAMES = ["Minecraft", "Fortnite", "Apex Legends", "Valorant"]
DEVICE_OPTIONS = ["PC", "Switch", "PS5 / PS4", "Xbox", "モバイル"]


# ==========================================
# 5. アカウント認証コンポーネント（ログイン・新規作成フォーム）
# ==========================================
def hash_pw(pw: str) -> str:
    return hashlib.sha256(pw.encode("utf-8")).hexdigest()

if "user" not in st.session_state:
    st.session_state.user = None

def render_auth_box(key_prefix: str = "main"):
    with st.container(border=True):
        st.markdown(f"**{ICONS['user']} Cooply アカウントログイン / 新規登録（無料）**", unsafe_allow_html=True)
        auth_mode = st.radio(
            "モード選択",
            ["ログイン", "新規アカウント作成"],
            horizontal=True,
            label_visibility="collapsed",
            key=f"mode_{key_prefix}"
        )
        with st.form(f"auth_form_{key_prefix}"):
            u_name = st.text_input("ニックネーム（ゲーマータグ）", placeholder="例：CraftMaster_JP")
            u_pw = st.text_input("パスワード（4文字以上）", type="password", placeholder="他人に推測されないパスワード")
            btn_label = "ログインする" if auth_mode == "ログイン" else "アカウントを作成してはじめる（無料）"
            submitted = st.form_submit_button(btn_label, type="primary", use_container_width=True)

        if submitted:
            clean_name = u_name.strip()
            if not clean_name or len(u_pw) < 4:
                st.warning("ニックネームと4文字以上のパスワードを入力してください。")
                return
            pw_h = hash_pw(u_pw)
            if sb:
                try:
                    res = sb.table("cooply_users").select("*").eq("username", clean_name).execute()
                    if auth_mode == "新規アカウント作成":
                        if res.data:
                            st.error("そのニックネームはすでに使われています。別の名前を選んでください。")
                            return
                        user_data = {"username": clean_name, "edition": "ALL", "karma": 1, "password_hash": pw_h}
                        sb.table("cooply_users").insert(user_data).execute()
                    else:
                        if not res.data:
                            st.error("アカウントが見つかりません。「新規アカウント作成」から登録してください。")
                            return
                        db_user = res.data[0]
                        if not db_user.get("password_hash"):
                            sb.table("cooply_users").update({"password_hash": pw_h}).eq("username", clean_name).execute()
                            db_user["password_hash"] = pw_h
                        elif db_user["password_hash"] != pw_h:
                            st.error("パスワードが間違っています。")
                            return
                        user_data = db_user
                except Exception as e:
                    st.error(f"認証エラー: {e}")
                    return
            else:
                user_data = {"username": clean_name, "edition": "ALL", "karma": 1}
            st.session_state.user = user_data
            st.rerun()

# ==========================================
# 6. ヘッダー（ロゴ・ゲーム切替・日英切替）
# ==========================================
h1, h2, h3 = st.columns([2.2, 1.4, 0.9])
with h1:
    st.markdown(f'<div class="brand-logo">{ICONS["logo"]} Cooply <span style="font-size:0.8rem; color:#6B7280;">BETA</span></div>', unsafe_allow_html=True)
with h2:
    selected_game = st.selectbox(
        "Game",
        ["All Games"] + MAIN_GAMES + ["Other"],
        label_visibility="collapsed"
    )
with h3:
    lang = st.selectbox("Lang", ["JA", "EN"], label_visibility="collapsed")

txt = T[lang]
st.caption(txt["tagline"])

if st.session_state.user is None:
    st.markdown(f'<div class="guest-banner">{ICONS["user"]} <span>{txt["guest_msg"]}</span></div>', unsafe_allow_html=True)

# ==========================================
# 7. メイン4タブ（クラウドDBリアルタイム同期）
# ==========================================
tab1, tab2, tab3, tab4 = st.tabs([txt["tab_quest"], txt["tab_coop"], txt["tab_post"], txt["tab_me"]])
me = st.session_state.user["username"] if isinstance(st.session_state.user, dict) else None

# 全ユーザーのアイコン辞書を取得（タイムライン表示用）
avatar_map = {}
if sb:
    try:
        u_rows = sb.table("cooply_users").select("username, avatar_url").execute().data
        avatar_map = {row["username"]: row.get("avatar_url") for row in u_rows}
    except Exception:
        avatar_map = {}

# ---------- TAB 1: クエスト広場 ----------
with tab1:
    if sb:
        query = sb.table("cooply_quests").select("*").eq("lang", lang)
        if selected_game in MAIN_GAMES:
            query = query.eq("game", selected_game)
        elif selected_game == "Other":
            query = query.not_.in_("game", MAIN_GAMES)
        quests = query.order("id", desc=True).execute().data
    else:
        quests = []

    if not quests:
        st.info("まだこの条件のクエスト投稿がありません。「新規投稿」から最初の投稿をしてみよう！")

    for q in quests:
        q_game = q.get("game") or "Minecraft"
        ed_badge = f'<span class="badge-em">{q["edition"]}</span>' if q.get("edition") and q["edition"] != "指定なし" else ""
        img_html = f'<div class="coop-img-wrap"><img src="{q["image_url"]}" alt="screenshot"></div>' if q.get("image_url") else ""
        av_html = render_avatar(avatar_map.get(q["author"]), "sm")

        st.markdown(f"""
        <div class="coop-card">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px; flex-wrap:wrap; gap:6px;">
                <div style="display:flex; align-items:center; flex-wrap:wrap; gap:6px;">
                    {av_html}
                    <strong>{q['author']}</strong>
                    <span class="badge-em">{ICONS['thumb']} {q['karma']}</span>
                    <span class="badge-game">{ICONS['gamepad']} {q_game}</span>
                    {ed_badge}
                </div>
                <span class="badge-lang">{q['lang']}</span>
            </div>
            <div style="font-size:1.08rem; font-weight:700; margin-bottom:4px;">{q['title']}</div>
            <div style="color:#4B5563; font-size:0.92rem;">{q.get('description') or ''}</div>
            {img_html}
        </div>
        """, unsafe_allow_html=True)

        if q.get("adopted"):
            st.markdown(f'<div style="background:#ECFDF5; border:1px solid #10B981; color:#065F46; padding:10px 14px; border-radius:10px; font-weight:600; margin-bottom:8px;">{txt["adopted"]}: {q["adopted"]}</div>', unsafe_allow_html=True)

        props = q.get("proposals") or []
        with st.expander(f"{txt['propose_btn']} ({len(props)})"):
            for idx, prop in enumerate(props):
                c_p1, c_p2 = st.columns([3, 1.2])
                c_p1.write(f"・ {prop}")
                if me and q["author"] == me and sb:
                    if c_p2.button(txt["adopt_btn"], key=f"ad_{q['id']}_{idx}"):
                        sb.table("cooply_quests").update({"adopted": prop}).eq("id", q["id"]).execute()
                        st.rerun()

            if me:
                new_prop = st.text_input("New Quest", placeholder=txt["propose_ph"], key=f"pr_{q['id']}", label_visibility="collapsed")
                if st.button(txt["propose_btn"], key=f"pbtn_{q['id']}", type="primary") and sb:
                    if new_prop.strip():
                        sb.table("cooply_quests").update({"proposals": props + [new_prop.strip()]}).eq("id", q["id"]).execute()
                        st.rerun()
            else:
                st.caption("お題を提案するにはログインが必要です。")
                render_auth_box(f"q_{q['id']}")


# ---------- TAB 2: マルチ募集（承認制） ----------
with tab2:
    if sb:
        query = sb.table("cooply_coops").select("*").eq("lang", lang)
        if selected_game in MAIN_GAMES:
            query = query.eq("game", selected_game)
        elif selected_game == "Other":
            query = query.not_.in_("game", MAIN_GAMES)
        coops = query.order("id", desc=True).execute().data
    else:
        coops = []

    if not coops:
        st.info("まだこの条件のマルチ募集がありません。「新規投稿」から募集を出してみよう！")

    for c in coops:
        c_game = c.get("game") or "Minecraft"
        slots_str = f" | {c['slots']}" if c.get("slots") else ""
        ed_str = c["edition"] if c.get("edition") and c["edition"] != "指定なし" else "クロスプレイ/指定なし"
        img_html = f'<div class="coop-img-wrap"><img src="{c["image_url"]}" alt="screenshot"></div>' if c.get("image_url") else ""

    for c in coops:
        c_game = c.get("game") or "Minecraft"
        slots_str = f" | {c['slots']}" if c.get("slots") else ""
        ed_str = c["edition"] if c.get("edition") and c["edition"] != "指定なし" else "クロスプレイ/指定なし"
        img_html = f'<div class="coop-img-wrap"><img src="{c["image_url"]}" alt="screenshot"></div>' if c.get("image_url") else ""
        av_html = render_avatar(avatar_map.get(c["author"]), "sm")

        st.markdown(f"""
        <div class="coop-card">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px; flex-wrap:wrap; gap:6px;">
                <div style="display:flex; align-items:center; flex-wrap:wrap; gap:6px;">
                    {av_html}
                    <strong>{c['author']}</strong>
                    <span class="badge-em">{ICONS['thumb']} {c['karma']}</span>
                    <span class="badge-game">{ICONS['gamepad']} {c_game}</span>
                    <span class="badge-em">{c['tag']}</span>
                </div>
                <span class="badge-lang">{ed_str}{slots_str}</span>
            </div>
            <div style="font-size:1.05rem; font-weight:700; margin-bottom:4px;">{c['title']}</div>
            <div style="color:#6B7280; font-size:0.85rem;">{c.get('vc') or ''}</div>
            {img_html}
        </div>
        """, unsafe_allow_html=True)


        reqs = c.get("requests") or []
        apps = c.get("approved") or []
        thanked_list = c.get("thanked") or []

        if me and (c["author"] == me or me in apps):
            with st.container(border=True):
                st.markdown("**専用マッチングルーム（承認済みメンバー限定）**")
                st.code(c.get("room_info") or "チャットでIDを共有")
                if c["author"] == me and reqs and sb:
                    for r_i, req in enumerate(reqs):
                        rc1, rc2 = st.columns([3, 1.5])
                        rc1.markdown(f"**{req['name']}** <span class='badge-em'>{ICONS['thumb']} {req['karma']}</span> : {req['msg']}", unsafe_allow_html=True)
                        if rc2.button(txt["approve_btn"], key=f"app_{c['id']}_{r_i}", type="primary"):
                            new_reqs = [r for j, r in enumerate(reqs) if j != r_i]
                            sb.table("cooply_coops").update({"approved": apps + [req["name"]], "requests": new_reqs}).eq("id", c["id"]).execute()
                            st.rerun()

                b1, b2 = st.columns(2)
                with b1:
                    if c["author"] == me:
                        if apps:
                            target_user = st.selectbox("お礼を送る相手", apps, key=f"sel_thx_{c['id']}", label_visibility="collapsed")
                            pair_key = f"{me}->{target_user}"
                            if pair_key in thanked_list:
                                st.button(f"{target_user} に送信済み", key=f"thx_done_{c['id']}", disabled=True, use_container_width=True)
                            else:
                                if st.button(f"{target_user} にありがとう(+1)", key=f"thx_{c['id']}", type="primary", use_container_width=True) and sb:
                                    t_res = sb.table("cooply_users").select("karma").eq("username", target_user).execute()
                                    if t_res.data:
                                        new_k = t_res.data[0]["karma"] + 1
                                        sb.table("cooply_users").update({"karma": new_k}).eq("username", target_user).execute()
                                        sb.table("cooply_coops").update({"thanked": thanked_list + [pair_key]}).eq("id", c["id"]).execute()
                                        st.toast(f"{target_user} に信頼スコア(+1)を送りました！")
                                        st.rerun()
                        else:
                            st.button("承認メンバーがいません", key=f"no_app_{c['id']}", disabled=True, use_container_width=True)
                    else:
                        target_user = c["author"]
                        pair_key = f"{me}->{target_user}"
                        if pair_key in thanked_list:
                            st.button("ありがとう送信済み", key=f"thx_done_{c['id']}", disabled=True, use_container_width=True)
                        else:
                            if st.button(txt["thanks_btn"], key=f"thx_{c['id']}", type="primary", use_container_width=True) and sb:
                                t_res = sb.table("cooply_users").select("karma").eq("username", target_user).execute()
                                if t_res.data:
                                    new_k = t_res.data[0]["karma"] + 1
                                    sb.table("cooply_users").update({"karma": new_k}).eq("username", target_user).execute()
                                    sb.table("cooply_coops").update({"thanked": thanked_list + [pair_key]}).eq("id", c["id"]).execute()
                                    st.toast(f"{target_user} に信頼スコア(+1)を送りました！")
                                    st.rerun()

                with b2.popover(txt["report_title"], use_container_width=True):
                    st.markdown(f"{ICONS['alert']} **悪用防止のため証拠画像が必須です**", unsafe_allow_html=True)
                    rep_reason = st.text_input("被害内容", key=f"rr_{c['id']}")
                    rep_img = st.file_uploader("被害スクショ（必須）", type=["png", "jpg", "jpeg"], key=f"ri_{c['id']}")
                    if st.button(txt["report_btn"], key=f"rb_{c['id']}") and sb:
                        if rep_img is not None and rep_reason.strip():
                            sb.table("cooply_reports").insert({"reporter": me, "target": c["author"], "reason": rep_reason.strip()}).execute()
                            st.success("運営データベースへ通報を保存しました。")
                        else:
                            st.error("被害内容と証拠画像の両方が必要です。")
        else:
            with st.expander(txt["req_btn"]):
                if me:
                    r_msg = st.text_input("Message", placeholder=txt["req_ph"], key=f"rm_{c['id']}", label_visibility="collapsed")
                    if st.button(txt["req_btn"], key=f"rbtn_{c['id']}", type="primary") and sb:
                        new_req = {"name": me, "karma": st.session_state.user["karma"], "msg": r_msg or "よろしくお願いします！"}
                        sb.table("cooply_coops").update({"requests": reqs + [new_req]}).eq("id", c["id"]).execute()
                        st.success("参加リクエストを送信しました！")
                else:
                    st.caption("マルチ募集に参加リクエストを送るにはログインが必要です。")
                    render_auth_box(f"c_{c['id']}")

# ---------- TAB 3: 新規投稿 ----------
with tab3:
    if not me:
        st.info("クエストの投稿やマルチ募集の作成にはログインが必要です。")
        render_auth_box("tab_post")
    else:
        with st.container(border=True):
            p_type = st.radio("投稿タイプ", [txt["tab_quest"], txt["tab_coop"]], horizontal=True)

            default_idx = MAIN_GAMES.index(selected_game) if selected_game in MAIN_GAMES else (len(MAIN_GAMES) if selected_game == "Other" else 0)
            p_game_sel = st.selectbox("ゲームタイトル", MAIN_GAMES + ["その他（自由入力）"], index=default_idx)

            if p_game_sel == "その他（自由入力）":
                p_game_custom = st.text_input("ゲーム名を入力", placeholder="例：モンスターハンターワイルズ / 原神")
                final_game = p_game_custom.strip() or "Other"
            else:
                final_game = p_game_sel

            if final_game == "Minecraft":
                p_ed = st.selectbox("エディション（必須）", ["Java版", "統合版", "両方"])
            else:
                p_ed = st.selectbox("プレイ環境・機種（任意）", ["指定なし", "PC", "PS5 / PS4", "Switch", "Xbox", "モバイル"])

            p_title = st.text_input("タイトル", placeholder="例：ネザライト装備完成！この平地に何建てる？ / 初心者なのでビクロイ手伝って！")
            p_desc = st.text_area("詳細・条件", placeholder="例：整地済みなので大型建築のお題待ってます！ / VCなしチャットOKです")
            p_img = st.file_uploader("スクショ画像を添付（任意・PNG/JPG）", type=["png", "jpg", "jpeg"], key="post_img_up")

            p_room = ""
            if p_type == txt["tab_coop"]:
                p_room = st.text_input("承認後に公開する連絡先・サーバー情報", placeholder="例：Discord: myname#1234 / フレンドID: Craft123")

            if st.button("投稿を公開する", type="primary", use_container_width=True) and sb:
                if not p_title.strip():
                    st.warning("タイトルを入力してください。")
                else:
                    uploaded_url = upload_image(p_img) if p_img else None
                    if p_type == txt["tab_quest"]:
                        sb.table("cooply_quests").insert({
                            "author": me,
                            "karma": st.session_state.user["karma"],
                            "lang": lang,
                            "game": final_game,
                            "edition": p_ed,
                            "title": p_title.strip(),
                            "description": p_desc.strip(),
                            "image_url": uploaded_url
                        }).execute()
                    else:
                        sb.table("cooply_coops").insert({
                            "author": me,
                            "karma": st.session_state.user["karma"],
                            "lang": lang,
                            "game": final_game,
                            "edition": p_ed,
                            "tag": "マルチ募集",
                            "title": p_title.strip(),
                            "vc": p_desc.strip() or "チャット可",
                            "room_info": p_room.strip() or "チャットで連絡先を共有",
                            "image_url": uploaded_url
                        }).execute()
                    st.success("クラウドに投稿しました！上のタブから確認できます。")
                    st.rerun()

# ---------- TAB 4: マイページ ----------
with tab4:
    if not me:
        st.info("マイページを表示するにはログインしてください。")
        render_auth_box("tab_me")
    else:
        u = st.session_state.user
        av_lg_html = render_avatar(u.get("avatar_url"), "lg")
        user_devices = u.get("devices") or []
        dev_badges = "".join([f'<span class="badge-em">{d}</span>' for d in user_devices])
        bio_text = u.get("bio") or "自己紹介はまだ設定されていません。"

        st.markdown(f"""
        <div class="coop-card">
            <div style="display:flex; align-items:center; gap:14px; margin-bottom:10px;">
                {av_lg_html}
                <div>
                    <div style="font-size:1.3rem; font-weight:800; margin-bottom:4px;">{u['username']}</div>
                    <div style="display:flex; flex-wrap:wrap; gap:6px;">
                        <span class="badge-em">{ICONS['thumb']} 信頼スコア: {u['karma']}</span>
                        {dev_badges}
                    </div>
                </div>
            </div>
            <div style="color:#4B5563; font-size:0.92rem; padding-top:6px; border-top:1px solid #F3F4F6;">{bio_text}</div>
        </div>
        """, unsafe_allow_html=True)

        with st.expander("プロフィールを編集する"):
            new_avatar = st.file_uploader("プロフィールアイコンを変更（丸型表示・PNG/JPG）", type=["png", "jpg", "jpeg"], key="edit_avatar_up")
            new_name = st.text_input("ゲーマータグ（ニックネーム）", value=u["username"])
            new_devices = st.multiselect("メイン機種バッジ（複数選択可・任意）", DEVICE_OPTIONS, default=[d for d in user_devices if d in DEVICE_OPTIONS])
            new_bio = st.text_area("自己紹介（任意）", value=u.get("bio") or "", placeholder="例：マイクラJava版で大型建築やってます！気軽にどうぞ！")

            if st.button("プロフィールを保存する", type="primary", use_container_width=True) and sb:
                clean_new_name = new_name.strip()
                if not clean_new_name:
                    st.warning("ゲーマータグを入力してください。")
                else:
                    # 名前を変更した場合の重複チェック
                    if clean_new_name != me:
                        dup = sb.table("cooply_users").select("username").eq("username", clean_new_name).execute()
                        if dup.data:
                            st.error("そのゲーマータグはすでに使われています。別の名前をお試しください。")
                            st.stop()

                    av_url = upload_image(new_avatar, prefix="avatar") if new_avatar else u.get("avatar_url")
                    update_payload = {
                        "username": clean_new_name,
                        "avatar_url": av_url,
                        "devices": new_devices,
                        "bio": new_bio.strip()
                    }
                    sb.table("cooply_users").update(update_payload).eq("username", me).execute()

                    # 名前変更時は過去の投稿者名も同期更新
                    if clean_new_name != me:
                        sb.table("cooply_quests").update({"author": clean_new_name}).eq("author", me).execute()
                        sb.table("cooply_coops").update({"author": clean_new_name}).eq("author", me).execute()

                    st.session_state.user.update(update_payload)
                    st.success("プロフィールを更新しました！")
                    st.rerun()

        if st.button("ログアウト"):
            st.session_state.user = None
            st.rerun()


