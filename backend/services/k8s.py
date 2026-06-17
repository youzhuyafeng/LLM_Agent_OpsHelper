from kubernetes import client, config
from kubernetes.client.rest import ApiException
from config import config as app_config
import logging
import os

logger = logging.getLogger(__name__)

def get_k8s_client():
    """获取 Kubernetes API 客户端"""
    try:
        # 使用配置中的路径
        kube_path = os.path.expanduser(app_config.KUBE_CONFIG_PATH)
        config.load_kube_config(config_file=kube_path)
    except Exception as e:
        logger.warning(f"加载 kubeconfig 失败，尝试使用 in-cluster 配置: {e}")
        try:
            config.load_incluster_config()
        except Exception as e2:
            logger.error(f"无法加载 Kubernetes 配置: {e2}")
            raise
    return client.CoreV1Api()

async def get_pod_logs(pod_name: str, namespace: str = "default", tail_lines: int = 50) -> str:
    """
    获取指定 Pod 的日志。
    """
    try:
        api = get_k8s_client()
        # 同步调用，在异步函数中可能阻塞，但可以接受
        logs = api.read_namespaced_pod_log(
            name=pod_name,
            namespace=namespace,
            tail_lines=tail_lines,
            pretty=True
        )
        return logs
    except ApiException as e:
        logger.error(f"Kubernetes API 错误: {e}")
        # 返回模拟日志
        return simulate_pod_log(pod_name)
    except Exception as e:
        logger.error(f"获取 Pod 日志失败: {e}")
        return f"错误: {str(e)}"

def simulate_pod_log(pod_name: str) -> str:
    """模拟 Pod 日志"""
    return f"""模拟日志 for {pod_name}:
[2026-06-17 10:23:45] INFO  Started server on port 8080
[2026-06-17 10:24:01] ERROR Connection refused to database
[2026-06-17 10:25:30] WARN  Retry attempt 3/5
[2026-06-17 10:26:10] INFO  Server is healthy
"""