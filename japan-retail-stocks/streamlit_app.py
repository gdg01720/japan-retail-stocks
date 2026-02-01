# -*- coding: utf-8 -*-
"""
日本大手小売業 株価比較ダッシュボード
Japanese Major Retail Stock Peer Analysis Dashboard

Based on Streamlit demo-stockpeers
https://github.com/streamlit/demo-stockpeers
"""

import streamlit as st
import yfinance as yf
import pandas as pd
import altair as alt

st.set_page_config(
    page_title="日本小売業 株価比較ダッシュボード",
    page_icon="🛒",
    layout="wide",
)

"""
# 🛒 日本大手小売業 株価比較

小売業界の株価パフォーマンスを簡単に比較できます。
"""

""  # Add some space.

cols = st.columns([1, 3])

# =============================================================================
# 日本の大手小売業 銘柄リスト（東証）
# =============================================================================
# 銘柄コード: 会社名
STOCK_INFO = {
    # 総合小売・スーパー
    "3382.T": "セブン&アイHD",
    "8267.T": "イオン",
    "8273.T": "イズミ",
    "8194.T": "ライフコーポ",
    "9948.T": "アークス",
    "9956.T": "バローHD",
    "417A.T": "ブルーゾーンホールディングス(ヤオコー)",
    "9974.T": "ベルク",
    "3038.T": "神戸物産",
    
    # 専門店・アパレル
    "9983.T": "ファーストリテイリング",
    "7532.T": "パンパシフィックHD",
    "8227.T": "しまむら",
    "2670.T": "ABCマート",
    "2685.T": "アダストリア",
    "7564.T": "ワークマン",
    "2726.T": "パルグループHD",
    
    # 家電量販店
    "9831.T": "ヤマダHD",
    "3048.T": "ビックカメラ",
    "2730.T": "エディオン",
    "8282.T": "ケーズHD",
    
    # ホームセンター・家具
    "9843.T": "ニトリHD",
    "3050.T": "DCM HD",
    "8218.T": "コメリ",
    "7516.T": "コーナン商事",
    "3191.T": "ジョイフル本田",
    
    # ドラッグストア
    "3088.T": "マツキヨココカラ",
    "3391.T": "ツルハHD",
    "3349.T": "コスモス薬品",
    "3141.T": "ウエルシアHD",
    "9989.T": "サンドラッグ",
    "7649.T": "スギHD",
    "3549.T": "クスリのアオキHD",
    
    # 百貨店
    "8233.T": "高島屋",
    "3099.T": "三越伊勢丹HD",
    "3086.T": "J.フロントリテイリング",
    "8252.T": "丸井グループ",
}

STOCKS = list(STOCK_INFO.keys())

# デフォルトで表示する銘柄（主要小売7社）
DEFAULT_STOCKS = [
    "9983.T",  # ファーストリテイリング
    "3382.T",  # セブン&アイHD
    "8267.T",  # イオン
    "7532.T",  # パンパシフィックHD
    "9843.T",  # ニトリHD
    "3088.T",  # マツキヨココカラ
    "3391.T",  # ツルハHD
]


def stocks_to_str(stocks):
    return ",".join(stocks)


def get_display_name(ticker):
    """銘柄コードから表示名を取得"""
    return STOCK_INFO.get(ticker, ticker)


def format_ticker_option(ticker):
    """選択肢の表示形式"""
    name = STOCK_INFO.get(ticker, "")
    if name:
        return f"{ticker.replace('.T', '')} {name}"
    return ticker


if "tickers_input" not in st.session_state:
    st.session_state.tickers_input = st.query_params.get(
        "stocks", stocks_to_str(DEFAULT_STOCKS)
    ).split(",")


# Callback to update query param when input changes
def update_query_param():
    if st.session_state.tickers_input:
        st.query_params["stocks"] = stocks_to_str(st.session_state.tickers_input)
    else:
        st.query_params.pop("stocks", None)


top_left_cell = cols[0].container(
    border=True, height="stretch", vertical_alignment="center"
)

with top_left_cell:
    # 銘柄選択
    st.markdown("### 📊 銘柄選択")
    
    # カテゴリ別のクイック選択
    category = st.selectbox(
        "カテゴリで絞り込み",
        ["すべて", "総合小売・スーパー", "専門店・アパレル", "家電量販店", "ホームセンター・家具", "ドラッグストア", "百貨店"],
        index=0
    )
    
    # カテゴリに応じて選択肢をフィルタ
    category_map = {
        "総合小売・スーパー": ["3382.T", "8267.T", "8273.T", "8194.T", "9948.T", "9956.T", "417A.T", "9974.T", "3038.T"],
        "専門店・アパレル": ["9983.T", "7532.T", "8227.T", "2670.T", "2685.T", "7564.T", "2726.T"],
        "家電量販店": ["9831.T", "3048.T", "2730.T", "8282.T"],
        "ホームセンター・家具": ["9843.T", "3050.T", "8218.T", "7516.T", "3191.T"],
        "ドラッグストア": ["3088.T", "3391.T", "3349.T", "3141.T", "9989.T", "7649.T", "3549.T"],
        "百貨店": ["8233.T", "3099.T", "3086.T", "8252.T"],
    }
    
    if category == "すべて":
        available_stocks = STOCKS
    else:
        available_stocks = category_map.get(category, STOCKS)
    
    # 銘柄選択（マルチセレクト）
    tickers = st.multiselect(
        "比較する銘柄を選択",
        options=sorted(set(available_stocks) | set(st.session_state.tickers_input)),
        default=[t for t in st.session_state.tickers_input if t in available_stocks or category == "すべて"],
        format_func=format_ticker_option,
        placeholder="銘柄を選択してください",
    )

# 期間選択
horizon_map = {
    "1ヶ月": "1mo",
    "3ヶ月": "3mo",
    "6ヶ月": "6mo",
    "1年": "1y",
    "3年": "3y",
    "5年": "5y",
    "10年": "10y",
}

with top_left_cell:
    horizon = st.pills(
        "📅 分析期間",
        options=list(horizon_map.keys()),
        default="6ヶ月",
    )

# Update query param when text input changes
if tickers:
    st.query_params["stocks"] = stocks_to_str(tickers)
else:
    st.query_params.pop("stocks", None)

if not tickers:
    top_left_cell.info("比較する銘柄を選択してください", icon="ℹ️")
    st.stop()


right_cell = cols[1].container(
    border=True, height="stretch", vertical_alignment="center"
)


@st.cache_resource(show_spinner=False, ttl="1h")
def load_data(tickers, period):
    """株価データを取得"""
    tickers_obj = yf.Tickers(" ".join(tickers))
    data = tickers_obj.history(period=period)
    if data is None or data.empty:
        raise RuntimeError("データを取得できませんでした。")
    return data["Close"]


# Load the data
with st.spinner("株価データを取得中..."):
    try:
        data = load_data(tickers, horizon_map[horizon])
    except Exception as e:
        st.error(f"データ取得エラー: {e}")
        st.info("しばらく待ってから再試行してください。")
        load_data.clear()
        st.stop()

# Check for empty columns
empty_columns = data.columns[data.isna().all()].tolist()

if empty_columns:
    st.error(f"以下の銘柄のデータを取得できませんでした: {', '.join([get_display_name(t) for t in empty_columns])}")
    # Remove empty columns and continue
    data = data.drop(columns=empty_columns)
    tickers = [t for t in tickers if t not in empty_columns]
    if not tickers:
        st.stop()

# Normalize prices (start at 1)
normalized = data.div(data.iloc[0])

# Calculate best/worst performers
latest_norm_values = {normalized[ticker].iat[-1]: ticker for ticker in tickers}
max_norm_value = max(latest_norm_values.items())
min_norm_value = min(latest_norm_values.items())

bottom_left_cell = cols[0].container(
    border=True, height="stretch", vertical_alignment="center"
)

with bottom_left_cell:
    st.markdown("### 🏆 パフォーマンス")
    metric_cols = st.columns(2)
    
    # Best performer
    best_return = (max_norm_value[0] - 1) * 100
    metric_cols[0].metric(
        "最優秀銘柄",
        get_display_name(max_norm_value[1]),
        delta=f"{best_return:+.1f}%",
    )
    
    # Worst performer
    worst_return = (min_norm_value[0] - 1) * 100
    metric_cols[1].metric(
        "最低銘柄",
        get_display_name(min_norm_value[1]),
        delta=f"{worst_return:+.1f}%",
    )

# Prepare data for plotting
plot_data = normalized.reset_index().melt(
    id_vars=["Date"], var_name="Ticker", value_name="Normalized"
)
# Add display names
plot_data["銘柄"] = plot_data["Ticker"].map(get_display_name)

# Plot normalized prices
with right_cell:
    st.markdown("### 📈 株価推移（基準化）")
    st.caption("開始日を1として正規化した株価の推移")
    
    chart = alt.Chart(plot_data).mark_line(strokeWidth=2).encode(
        alt.X("Date:T", title="日付"),
        alt.Y("Normalized:Q", title="正規化株価", scale=alt.Scale(zero=False)),
        alt.Color("銘柄:N", title="銘柄"),
        tooltip=[
            alt.Tooltip("Date:T", title="日付"),
            alt.Tooltip("銘柄:N", title="銘柄"),
            alt.Tooltip("Normalized:Q", format=".2f", title="正規化株価")
        ]
    ).properties(
        height=400
    ).interactive()
    
    st.altair_chart(chart, use_container_width=True)

""
""

# =============================================================================
# 個別銘柄 vs ピア平均
# =============================================================================
"""
## 📊 個別銘柄 vs ピア平均

各銘柄のパフォーマンスを同業他社平均と比較します。
「ピア平均」は、その銘柄自身を除いた他の選択銘柄の平均です。
"""

if len(tickers) <= 1:
    st.warning("2つ以上の銘柄を選択すると、ピア比較が表示されます。")
    st.stop()

NUM_COLS = 4
chart_cols = st.columns(NUM_COLS)

for i, ticker in enumerate(tickers):
    # Calculate peer average (excluding current stock)
    peers = normalized.drop(columns=[ticker])
    peer_avg = peers.mean(axis=1)
    
    display_name = get_display_name(ticker)
    
    # Create DataFrame for plotting
    plot_data = pd.DataFrame({
        "Date": normalized.index,
        display_name: normalized[ticker],
        "ピア平均": peer_avg,
    }).melt(id_vars=["Date"], var_name="Series", value_name="Price")
    
    # Stock vs Peer chart
    chart = (
        alt.Chart(plot_data)
        .mark_line()
        .encode(
            alt.X("Date:T", title=""),
            alt.Y("Price:Q", title="", scale=alt.Scale(zero=False)),
            alt.Color(
                "Series:N",
                scale=alt.Scale(
                    domain=[display_name, "ピア平均"],
                    range=["#e74c3c", "#95a5a6"]
                ),
                legend=alt.Legend(orient="bottom", title=None),
            ),
            tooltip=[
                alt.Tooltip("Date:T", title="日付"),
                alt.Tooltip("Series:N", title="系列"),
                alt.Tooltip("Price:Q", format=".2f", title="株価")
            ],
        )
        .properties(title=f"{display_name} vs ピア平均", height=280)
        .interactive()
    )
    
    cell = chart_cols[(i * 2) % NUM_COLS].container(border=True)
    cell.altair_chart(chart, use_container_width=True)
    
    # Delta chart (stock minus peer average)
    delta_data = pd.DataFrame({
        "Date": normalized.index,
        "Delta": normalized[ticker] - peer_avg,
    })
    
    delta_chart = (
        alt.Chart(delta_data)
        .mark_area(opacity=0.7)
        .encode(
            alt.X("Date:T", title=""),
            alt.Y("Delta:Q", title=""),
            color=alt.condition(
                alt.datum.Delta > 0,
                alt.value("#27ae60"),  # 緑（プラス）
                alt.value("#e74c3c")   # 赤（マイナス）
            ),
            tooltip=[
                alt.Tooltip("Date:T", title="日付"),
                alt.Tooltip("Delta:Q", format=".3f", title="差分")
            ],
        )
        .properties(title=f"{display_name} - ピア平均（差分）", height=280)
        .interactive()
    )
    
    cell = chart_cols[(i * 2 + 1) % NUM_COLS].container(border=True)
    cell.altair_chart(delta_chart, use_container_width=True)

""
""

# =============================================================================
# 生データ
# =============================================================================
"""
## 📋 株価データ（生データ）
"""

# Rename columns to display names for the raw data display
display_data = data.copy()
display_data.columns = [get_display_name(c) for c in display_data.columns]

st.dataframe(display_data, use_container_width=True)

# =============================================================================
# 銘柄一覧
# =============================================================================
with st.expander("📖 対応銘柄一覧"):
    st.markdown("### 日本大手小売業 銘柄コード一覧")
    
    # Create a table of all stocks by category
    for cat_name, cat_tickers in category_map.items():
        st.markdown(f"**{cat_name}**")
        cat_data = []
        for t in cat_tickers:
            cat_data.append({
                "銘柄コード": t.replace(".T", ""),
                "会社名": STOCK_INFO.get(t, ""),
            })
        st.dataframe(pd.DataFrame(cat_data), hide_index=True, use_container_width=True)
