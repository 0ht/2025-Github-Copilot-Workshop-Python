# PomodoroタイマーWebアプリ アーキテクチャ案

## 1. 全体構成
- **フロントエンド**: HTML/CSS/JavaScript（必要に応じてTypeScript化も検討）
- **バックエンド**: Flask（Python）
- **API通信**: RESTful（JSON）
- **テンプレート**: Jinja2（Flask標準）

## 2. ディレクトリ構成例
```
/workspaces/2025-Github-Copilot-Workshop-Python/
├── app.py                # Flaskエントリポイント
├── requirements.txt
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── timer.js
│   └── img/
├── templates/
│   └── index.html
├── tests/
│   └── test_app.py
├── architecture.md
└── README.md
```

## 3. 機能分割・責務
- **タイマー制御**: JavaScriptで実装。状態管理・サウンド・通知もJSで担当。
- **履歴・設定管理**: ログインユーザーはFlask経由でDB保存、未ログインはlocalStorage。
- **API設計**: `/api/history`（GET/POST）、`/api/settings`（GET/POST）、`/api/login`（POST）など。

## 4. テスト容易性のための設計方針
- バックエンドは「ルーティング」と「ビジネスロジック」を分離。
- 依存性注入（DI）でDBや外部サービスを差し替え可能に。
- APIは純粋なJSON入出力。
- mypy等で型安全性を担保。
- テスト用DBや設定を分離。
- フロントエンドはロジックとUI操作を分離し、Jest等で自動テスト可能な形に。

## 5. セキュリティ・ベストプラクティス
- CSRF/XSS対策（Flask-WTFやJinja2の自動エスケープ）
- 認証が必要な場合はFlask-Login等を利用
- APIは一貫したエラーハンドリング

## 6. パフォーマンス・拡張性
- タイマーはJSでローカルに動作、サーバー負荷を最小化
- 履歴・設定APIは非同期通信
- 必要に応じてSPA化やTypeScript化も可能

## 7. CI/CD・テスト
- pytest＋FlaskテストクライアントでAPI自動テスト
- JSロジックはJest等で自動テスト
- CIで自動テスト・型チェック・カバレッジ計測

---

### 補足
- MVPは「JSのみで動くタイマー＋履歴はlocalStorage」から始め、後でFlask連携を拡張するのが現実的
- ロジックとI/Oの分離、依存性注入、型安全、副作用の最小化を徹底することで、ユニットテストが容易になり、保守性・品質も向上する
