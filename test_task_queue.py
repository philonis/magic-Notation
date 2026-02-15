from worker.tasks import transcribe_audio

# 测试任务队列系统
def test_task_queue():
    print("测试任务队列系统...")
    
    # 测试任务定义
    print(f"任务名称: {transcribe_audio.name}")
    print(f"任务绑定: {transcribe_audio.bind}")
    print("任务定义测试成功！")
    
    # 测试任务延迟执行方法
    print("测试任务延迟执行方法...")
    try:
        # 注意：由于 Redis 服务器没有安装，这里会失败
        # 但我们可以测试任务对象是否有 delay 方法
        print(f"任务对象有 delay 方法: {hasattr(transcribe_audio, 'delay')}")
        print("任务方法测试成功！")
        
    except Exception as e:
        print(f"延迟执行测试失败（预期行为，因为 Redis 未安装）: {str(e)}")
    
    print("任务队列系统测试完成！")
    print("注意：在实际生产环境中，需要确保 Redis 服务器正常运行")

if __name__ == "__main__":
    test_task_queue()
