# 🛒 日本大手小売業 株価比較ダッシュボード

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app-name.streamlit.app)

日本の大手小売業の株価パフォーマンスを簡単に比較できるダッシュボードです。

![Demo Screenshot](docs/screenshot.png)

## 🌟 機能

- **40社以上の小売業銘柄**を収録
- **カテゴリ別フィルタリング**（スーパー、アパレル、家電、ドラッグストアなど）
- **株価推移の比較チャート**（正規化表示）
- **最優秀/最低パフォーマンス銘柄**の自動表示
- **個別銘柄 vs ピア平均**の比較分析
- **1ヶ月〜10年**の期間選択

## 📊 収録銘柄

| カテゴリ | 銘柄例 |
|---------|-------|
| 総合小売・スーパー | セブン&アイHD、イオン、神戸物産、ヤオコー |
| 専門店・アパレル | ファーストリテイリング、パンパシフィックHD、しまむら、ワークマン |
| 家電量販店 | ヤマダHD、ビックカメラ、ケーズHD |
| ホームセンター・家具 | ニトリHD、コメリ、DCM HD |
| ドラッグストア | マツキヨココカラ、ツルハHD、コスモス薬品、ウエルシア |
| 百貨店 | 高島屋、三越伊勢丹HD、丸井グループ |

## 🚀 使い方

### オンラインで利用（Streamlit Cloud）

👉 **[アプリを開く](https://your-app-name.streamlit.app)**

### ローカルで実行

```bash
# リポジトリをクローン
git clone https://github.com/your-username/japan-retail-stocks.git
cd japan-retail-stocks

# 依存関係をインストール
pip install -r requirements.txt

# アプリを起動
streamlit run streamlit_app.py
```

## 📁 ファイル構成

```
japan-retail-stocks/
├── streamlit_app.py      # メインアプリケーション
├── requirements.txt      # 依存関係
├── README.md            # このファイル
├── LICENSE              # MITライセンス
└── .streamlit/
    └── config.toml      # Streamlit設定
```

## 🛠️ 技術スタック

- **[Streamlit](https://streamlit.io/)** - Webアプリフレームワーク
- **[yfinance](https://github.com/ranaroussi/yfinance)** - 株価データ取得
- **[Altair](https://altair-viz.github.io/)** - データ可視化
- **[Pandas](https://pandas.pydata.org/)** - データ処理

## 📈 データソース

株価データは [Yahoo Finance](https://finance.yahoo.com/) から取得しています（yfinance経由）。

**注意**: データはリアルタイムではなく、最大1時間のキャッシュが適用されます。

## 🙏 謝辞

このプロジェクトは [Streamlit demo-stockpeers](https://github.com/streamlit/demo-stockpeers) を参考に作成しました。

## 📄 ライセンス

MIT License - 詳細は [LICENSE](LICENSE) を参照してください。

## 🤝 コントリビューション

Issue や Pull Request は大歓迎です！

1. このリポジトリをフォーク
2. 新しいブランチを作成 (`git checkout -b feature/amazing-feature`)
3. 変更をコミット (`git commit -m 'Add amazing feature'`)
4. ブランチにプッシュ (`git push origin feature/amazing-feature`)
5. Pull Request を作成

---

**免責事項**: このアプリは情報提供のみを目的としており、投資助言ではありません。投資判断は自己責任で行ってください。
