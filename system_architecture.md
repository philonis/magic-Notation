# 自动音乐转谱（AMT）系统架构文档

## 1. 系统概述

自动音乐转谱（AMT）系统是一个基于 AI 技术的音频转谱平台，能够将音频文件自动转换为五线谱。系统采用前后端分离架构，结合现代音频处理技术和深度学习模型，实现高效、准确的音乐转谱功能。

## 2. 技术栈

| 维度 | 技术 | 版本 | 用途 |
|------|------|------|------|
| 后端框架 | FastAPI | 0.129.0 | 提供 RESTful API 服务 |
| 音频处理 | Librosa | 0.11.0 | 音频分析和频谱提取 |
| 音频处理 | PyDub | 0.25.1 | 音频格式转换 |
| AI 推理 | ONNX Runtime | 1.24.1 | 模型推理加速 |
| 音乐处理 | Music21 | 9.9.1 | MIDI 处理和 MusicXML 生成 |
| 任务队列 | Celery | 5.6.2 | 异步任务处理 |
| 消息代理 | Redis | 7.1.1 | 任务队列存储 |
| 前端 | HTML5/CSS3/JS | - | 前端界面 |
| 乐谱渲染 | VexFlow | 4.0.4 | 五线谱可视化 |

## 3. 系统架构

### 3.1 架构图

```
┌─────────────┐       ┌─────────────┐       ┌─────────────┐
│   前端界面   │──────>│   API 服务   │──────>│  任务队列   │
│  (VexFlow)  │<──────│  (FastAPI)   │<──────│ (Celery)    │
└─────────────┘       └─────────────┘       └─────────────┘
                                                   │
                                                   ▼
┌─────────────┐       ┌─────────────┐       ┌─────────────┐
│  乐谱渲染   │<──────│ 符号化引擎  │<──────│ AI 推理引擎 │
│  (VexFlow)  │       │ (Music21)   │       │ (ONNX)      │
└─────────────┘       └─────────────┘       └─────────────┘
                                                   │
                                                   ▼
                                           ┌─────────────┐
                                           │ 音频处理   │
                                           │ (Librosa)   │
                                           └─────────────┘
                                                   │
                                                   ▼
                                           ┌─────────────┐
                                           │  文件存储   │
                                           │ (本地/S3)    │
                                           └─────────────┘
```

### 3.2 核心模块

#### 3.2.1 前端模块
- **功能**: 提供用户界面，支持音频文件上传、任务状态查询和乐谱可视化
- **技术**: HTML5, CSS3, JavaScript, VexFlow
- **关键组件**:
  - 音频上传界面
  - 任务状态监控
  - 乐谱渲染引擎

#### 3.2.2 API 服务模块
- **功能**: 提供 RESTful API 接口，处理前端请求，管理任务队列
- **技术**: FastAPI, Python
- **关键组件**:
  - 文件上传接口
  - 任务管理接口
  - WebSocket 通知机制

#### 3.2.3 音频处理模块
- **功能**: 处理音频文件，包括格式转换、频谱提取和音频切片
- **技术**: Librosa, PyDub, NumPy
- **关键功能**:
  - 音频格式统一转换（16kHz 单声道 WAV）
  - CQT 频谱提取
  - 长音频切片处理

#### 3.2.4 AI 推理引擎模块
- **功能**: 加载和运行 ONNX 模型，生成钢琴卷帘数据
- **技术**: ONNX Runtime, NumPy
- **关键功能**:
  - 模型加载与管理
  - 输入预处理
  - 模型推理
  - 输出后处理

#### 3.2.5 符号化引擎模块
- **功能**: 将钢琴卷帘数据转换为 MIDI 和 MusicXML
- **技术**: Music21, NumPy
- **关键功能**:
  - MIDI 生成
  - 调号检测
  - 节拍对齐
  - 手部分离
  - MusicXML 生成

#### 3.2.6 任务队列模块
- **功能**: 管理异步任务，确保系统稳定性
- **技术**: Celery, Redis
- **关键功能**:
  - 任务提交与调度
  - 任务状态管理
  - 结果存储

## 4. 数据流程

1. **用户上传音频文件**：前端界面接收用户上传的音频文件（支持 mp3, m4a, wav 等格式）。

2. **API 服务处理**：
   - 接收音频文件并保存到存储系统
   - 创建转谱任务并提交到 Celery 队列
   - 返回任务 ID 给前端

3. **任务执行流程**：
   - **音频处理**：将音频转换为 16kHz 单声道 WAV，提取 CQT 频谱
   - **AI 推理**：使用 ONNX 模型生成钢琴卷帘数据
   - **符号化处理**：生成 MIDI，检测调号，对齐节拍，分离声部，生成 MusicXML

4. **任务完成通知**：
   - 任务执行完成后，通过 WebSocket 或轮询通知前端
   - 前端获取 MusicXML 数据

5. **乐谱渲染**：前端使用 VexFlow 渲染五线谱，展示给用户

## 5. 目录结构

```
magic-Notation/
├── api/              # API 服务模块
│   ├── app.py        # 主应用文件
│   ├── routes/       # API 路由
│   ├── schemas/      # 数据模型
│   └── utils/        # 工具函数
├── worker/           # 任务队列模块
│   └── tasks.py      # Celery 任务定义
├── audio_processing/ # 音频处理模块
│   └── core.py       # 核心处理逻辑
├── ai_inference/     # AI 推理引擎模块
│   └── core.py       # 核心推理逻辑
├── symbolic_engine/  # 符号化引擎模块
│   └── core.py       # 核心符号化逻辑
├── frontend/         # 前端模块
│   ├── public/       # 静态文件
│   ├── src/          # 源代码
│   └── components/   # 前端组件
├── storage/          # 文件存储目录
├── models/           # 模型文件目录
├── requirements.txt  # Python 依赖
└── system_architecture.md # 架构文档
```

## 6. 关键接口

### 6.1 API 接口

| 端点 | 方法 | 功能 | 请求体 | 响应 |
|------|------|------|--------|------|
| `/api/upload/audio` | POST | 上传音频文件 | `multipart/form-data` | `{"task_id": "...", "filename": "...", "status": "..."}` |
| `/api/tasks/{task_id}` | GET | 查询任务状态 | N/A | `{"task_id": "...", "status": "...", "result": {...}}` |
| `/api/ws/notify` | WebSocket | 任务状态通知 | N/A | 实时任务状态更新 |

### 6.2 核心类和方法

#### 音频处理模块
- `AudioProcessor.convert_to_wav()`: 音频格式转换
- `AudioProcessor.extract_cqt()`: 提取 CQT 频谱
- `AudioProcessor.split_audio()`: 音频切片处理

#### AI 推理引擎
- `AIEngine.load_model()`: 加载 ONNX 模型
- `AIEngine.process_spectrum()`: 处理频谱并执行推理

#### 符号化引擎
- `SymbolicEngine.piano_roll_to_midi()`: 钢琴卷帘转 MIDI
- `SymbolicEngine.detect_key()`: 调号检测
- `SymbolicEngine.separate_hands()`: 手部分离
- `SymbolicEngine.generate_musicxml()`: 生成 MusicXML

#### 任务队列
- `transcribe_audio()`: 音频转谱主任务

## 7. 部署指南

### 7.1 环境要求

- Python 3.14+
- Redis 6.0+
- FFmpeg (用于音频处理)
- Node.js (可选，用于前端开发)

### 7.2 安装步骤

1. **克隆代码库**
   ```bash
   git clone <repository-url>
   cd magic-Notation
   ```

2. **安装 Python 依赖**
   ```bash
   pip install -r requirements.txt
   ```

3. **配置 Redis**
   - 安装 Redis 服务器
   - 启动 Redis 服务

4. **启动 Celery Worker**
   ```bash
   celery -A worker.tasks worker --loglevel=info
   ```

5. **启动 API 服务**
   ```bash
   uvicorn api.app:app --host 0.0.0.0 --port 8000 --reload
   ```

6. **启动前端服务**
   ```bash
   cd frontend
   npm install
   npm start
   ```

### 7.3 配置项

- **API 服务配置**: 在 `api/app.py` 中配置 CORS、端口等
- **任务队列配置**: 在 `worker/tasks.py` 中配置 Redis 连接
- **存储配置**: 在 `api/routes/upload.py` 中配置文件存储路径

## 8. 性能优化

### 8.1 优化策略

1. **音频处理优化**:
   - 使用多线程处理音频切片
   - 缓存频谱计算结果

2. **AI 推理优化**:
   - 使用 ONNX Runtime 进行推理加速
   - 批量处理输入数据

3. **任务队列优化**:
   - 合理设置任务并发数
   - 定期清理过期任务

4. **前端优化**:
   - 乐谱渲染按需加载
   - 使用 WebSocket 减少轮询开销

### 8.2 监控与日志

- **API 服务监控**: 使用 FastAPI 内置的 OpenAPI 文档
- **任务队列监控**: 使用 Celery Flower
- **日志管理**: 配置结构化日志，便于问题排查

## 9. 扩展与维护

### 9.1 扩展点

- **模型更新**: 支持不同类型的音乐转谱模型
- **格式支持**: 扩展支持更多音频格式
- **功能扩展**: 添加乐谱编辑、导出等功能
- **多语言支持**: 前端界面国际化

### 9.2 常见问题与解决方案

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 音频转换失败 | 缺少 FFmpeg | 安装 FFmpeg 并添加到 PATH |
| 任务队列无响应 | Redis 连接失败 | 检查 Redis 服务状态 |
| 模型推理速度慢 | 硬件限制 | 考虑使用 GPU 加速 |
| 乐谱渲染错误 | MusicXML 格式问题 | 检查符号化引擎输出 |

## 10. 总结

自动音乐转谱系统采用现代技术栈和架构设计，实现了从音频到五线谱的完整转换流程。系统具有良好的扩展性和可维护性，能够满足不同场景下的音乐转谱需求。通过不断优化和更新，系统可以在准确性和性能方面持续提升，为音乐教育和创作提供有力支持。
