# 自动音乐转谱（AMT）系统部署指南

## 1. 环境要求

### 1.1 硬件要求
- **CPU**: 至少 4 核
- **内存**: 至少 8GB
- **存储**: 至少 50GB 可用空间
- **网络**: 稳定的网络连接

### 1.2 软件要求
- **操作系统**: Ubuntu 20.04+/CentOS 8+/macOS 12+
- **Python**: 3.14+
- **Redis**: 6.0+
- **FFmpeg**: 4.0+
- **Node.js**: 16.0+ (可选，用于前端开发)

## 2. 安装步骤

### 2.1 克隆代码库

```bash
# 克隆代码库
git clone <repository-url>
cd magic-Notation

# 查看目录结构
ls -la
```

### 2.2 安装系统依赖

#### Ubuntu/Debian

```bash
# 更新包列表
sudo apt update

# 安装 FFmpeg
sudo apt install ffmpeg

# 安装 Redis
sudo apt install redis-server

# 启动 Redis 服务
sudo systemctl start redis-server

# 设置 Redis 开机自启
sudo systemctl enable redis-server
```

#### CentOS/RHEL

```bash
# 安装 EPEL 仓库
sudo yum install epel-release

# 安装 FFmpeg
sudo yum install ffmpeg

# 安装 Redis
sudo yum install redis

# 启动 Redis 服务
sudo systemctl start redis

# 设置 Redis 开机自启
sudo systemctl enable redis
```

#### macOS

```bash
# 使用 Homebrew 安装 FFmpeg
brew install ffmpeg

# 使用 Homebrew 安装 Redis
brew install redis

# 启动 Redis 服务
brew services start redis
```

### 2.3 安装 Python 依赖

```bash
# 创建虚拟环境（可选）
python3 -m venv venv

# 激活虚拟环境（可选）
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt

# 验证依赖安装
pip list
```

### 2.4 配置系统

#### 2.4.1 配置文件存储路径

编辑 `api/routes/upload.py` 文件，修改存储路径配置：

```python
# 配置文件存储路径
UPLOAD_DIR = Path("../storage")
UPLOAD_DIR.mkdir(exist_ok=True, parents=True)
```

#### 2.4.2 配置 Redis 连接

编辑 `worker/tasks.py` 文件，修改 Redis 连接配置：

```python
# 配置 Celery 实例
app = Celery(
    'tasks',
    broker='redis://localhost:6379/0',
    backend='redis://localhost:6379/0'
)
```

#### 2.4.3 配置 API 服务

编辑 `api/app.py` 文件，修改 CORS 和端口配置：

```python
# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应设置具体的前端地址
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### 2.5 启动服务

#### 2.5.1 启动 Celery Worker

```bash
# 启动 Celery Worker
celery -A worker.tasks worker --loglevel=info

# 后台启动（可选）
celery -A worker.tasks worker --loglevel=info --detach
```

#### 2.5.2 启动 API 服务

```bash
# 启动 API 服务
uvicorn api.app:app --host 0.0.0.0 --port 8000 --reload

# 后台启动（使用 nohup）
nohup uvicorn api.app:app --host 0.0.0.0 --port 8000 > api.log 2>&1 &
```

#### 2.5.3 启动前端服务

```bash
# 进入前端目录
cd frontend

# 安装前端依赖（如果使用 npm）
npm install

# 启动前端服务
npm start

# 后台启动（使用 nohup）
nohup npm start > frontend.log 2>&1 &

# 或者使用 Python 内置服务器
cd public
python3 -m http.server 3000
```

## 3. 验证部署

### 3.1 检查服务状态

```bash
# 检查 API 服务状态
curl http://localhost:8000/health

# 检查 Redis 状态
redis-cli ping

# 检查 Celery Worker 状态
celery -A worker.tasks status
```

### 3.2 测试 API 接口

```bash
# 测试健康检查接口
curl http://localhost:8000/health

# 测试根接口
curl http://localhost:8000/
```

### 3.3 访问前端界面

打开浏览器，访问前端服务地址：
- 前端服务：`http://localhost:3000`
- API 文档：`http://localhost:8000/docs`

## 4. 部署模式

### 4.1 开发模式

- **特点**：代码热重载，详细日志
- **启动命令**：
  ```bash
  # API 服务
  uvicorn api.app:app --host 0.0.0.0 --port 8000 --reload
  
  # 前端服务
  npm run dev
  ```

### 4.2 生产模式

- **特点**：性能优化，安全配置
- **启动命令**：
  ```bash
  # API 服务
  uvicorn api.app:app --host 0.0.0.0 --port 8000 --workers 4
  
  # 前端服务（使用 Nginx 代理）
  # 参考 Nginx 配置
  ```

## 5. 配置 Nginx 反向代理

### 5.1 安装 Nginx

#### Ubuntu/Debian

```bash
sudo apt install nginx
```

#### CentOS/RHEL

```bash
sudo yum install nginx
```

### 5.2 配置 Nginx

创建 Nginx 配置文件：

```bash
sudo nano /etc/nginx/sites-available/amt-system
```

添加以下配置：

```nginx
server {
    listen 80;
    server_name example.com;

    # 前端代理
    location / {
        proxy_pass http://localhost:3000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }

    # API 代理
    location /api {
        proxy_pass http://localhost:8000/api;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }

    # WebSocket 代理
    location /api/ws {
        proxy_pass http://localhost:8000/api/ws;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
    }
}
```

启用配置：

```bash
sudo ln -s /etc/nginx/sites-available/amt-system /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

## 6. 监控与维护

### 6.1 日志管理

- **API 服务日志**：`api.log`（如果使用 nohup）
- **前端服务日志**：`frontend.log`（如果使用 nohup）
- **Celery 日志**：默认输出到控制台，可配置日志文件

### 6.2 监控工具

#### 6.2.1 Celery Flower

```bash
# 安装 Celery Flower
pip install flower

# 启动 Flower 监控
tcelery -A worker.tasks flower --port=5555

# 访问监控界面
# http://localhost:5555
```

#### 6.2.2 Redis 监控

```bash
# 使用 redis-cli 监控
redis-cli monitor

# 使用 Redis Insight（图形化工具）
# 下载地址：https://redis.com/redis-enterprise/redis-insight/
```

### 6.3 常见问题排查

| 问题 | 可能原因 | 解决方案 |
|------|---------|----------|
| API 服务启动失败 | 端口被占用 | 检查端口使用情况，修改端口配置 |
| 任务队列无响应 | Redis 连接失败 | 检查 Redis 服务状态，验证连接配置 |
| 音频转换失败 | 缺少 FFmpeg | 安装 FFmpeg 并添加到 PATH |
| 模型推理失败 | ONNX 模型不存在 | 确保模型文件存在且路径正确 |
| 前端无法访问 API | CORS 配置错误 | 检查 CORS 配置，允许前端域名 |

### 6.4 系统维护

#### 6.4.1 清理临时文件

```bash
# 清理存储目录中的临时文件
find storage -type f -mtime +7 -delete

# 清理日志文件
> api.log
> frontend.log
```

#### 6.4.2 更新系统

```bash
# 更新代码
git pull

# 更新依赖
pip install -r requirements.txt

# 重启服务
sudo systemctl restart redis-server
# 重启 Celery Worker
# 重启 API 服务
# 重启前端服务
```

## 7. 扩展与集成

### 7.1 集成对象存储

修改 `api/routes/upload.py` 文件，集成 S3 或其他对象存储：

```python
# 集成 S3 存储
import boto3

# 配置 S3 客户端
s3 = boto3.client(
    's3',
    aws_access_key_id='YOUR_ACCESS_KEY',
    aws_secret_access_key='YOUR_SECRET_KEY',
    region_name='YOUR_REGION'
)

# 上传文件到 S3
def upload_to_s3(file_path, bucket_name, object_name):
    s3.upload_file(file_path, bucket_name, object_name)
    return f"https://{bucket_name}.s3.{region_name}.amazonaws.com/{object_name}"
```

### 7.2 集成监控系统

#### 7.2.1 集成 Prometheus

```bash
# 安装 Prometheus 客户端
pip install prometheus-client

# 在 API 服务中添加监控端点
# 参考：https://github.com/prometheus/client_python
```

#### 7.2.2 集成 Grafana

- **安装 Grafana**：参考官方文档
- **配置数据源**：添加 Prometheus 数据源
- **导入仪表板**：导入适合的仪表板模板

## 8. 安全配置

### 8.1 API 安全

- **使用 HTTPS**：配置 SSL 证书
- **设置 CORS**：限制允许的域名
- **添加认证**：实现 API 密钥或 JWT 认证
- **请求限制**：实现速率限制

### 8.2 系统安全

- **更新系统**：定期更新系统和依赖
- **防火墙**：配置防火墙规则，限制访问端口
- **权限管理**：设置合理的文件权限
- **日志审计**：启用详细的访问日志

## 9. 故障恢复

### 9.1 备份策略

- **代码备份**：使用 Git 版本控制
- **数据备份**：定期备份存储目录
- **配置备份**：备份配置文件

### 9.2 恢复步骤

```bash
# 停止服务
# 恢复代码
git checkout <backup-branch>

# 恢复数据
cp -r /path/to/backup/storage ./

# 恢复配置
cp /path/to/backup/config.py ./api/

# 重启服务
```

## 10. 总结

本部署指南提供了自动音乐转谱系统的完整部署流程，包括环境配置、服务启动、验证测试和维护管理。根据实际部署环境和需求，可以调整配置参数和部署方式，确保系统稳定运行。

对于生产环境部署，建议：
- 使用容器化技术（如 Docker）
- 配置负载均衡
- 实现高可用性架构
- 定期进行性能优化和安全审计
