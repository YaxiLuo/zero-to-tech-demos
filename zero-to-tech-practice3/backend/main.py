import json                                     # ← 存储
from datetime import datetime, timezone          # ← 业务（时间戳是 analyze 生成的）

app = FastAPI()                                 # ← 启动/配置区，不归这三层
# ... CORS ...

HISTORY_FILE = "history.json"                   # ← 存储
def load_history(): ...                         # ← 存储
def save_record(record): ...                    # ← 存储

@app.get("/api/profile")                        # ← 接口
def get_profile():...

def score_label(score):...                      # ← 业务

@app.post("/api/analyze")                       # ← 接口
def analyze(req: AnalyzeRequest):
    text = req.text                             # ← 业务
    score = round(SnowNLP(text).sentiments, 2)  # ← 业务
    result = { ... }                            # ← 业务
    save_record(result)                         #   （接口层喊一声存储层）
    return result

@app.get("/api/history")                        # ← 接口
def history():
    records = load_history()                    # ← 存储？
    records.reverse()                           # ← 存储？
    return records[:10]                         # ← 存储？
