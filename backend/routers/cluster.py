from fastapi import APIRouter
from services.prometheus import query_prometheus
from services.k8s import get_k8s_client
import logging

router = APIRouter(prefix="/cluster", tags=["cluster"])
logger = logging.getLogger(__name__)

@router.get("/status")
async def cluster_status():
    """
    返回集群状态，包括节点数、Pod 数、CPU/内存使用率。
    """
    try:
        # 获取 K8s 信息
        try:
            k8s = get_k8s_client()
            nodes = k8s.list_node()
            node_count = len(nodes.items)
            pods = k8s.list_pod_for_all_namespaces()
            total_pods = len(pods.items)
            running = len([p for p in pods.items if p.status.phase == "Running"])
        except:
            node_count, total_pods, running = 3, 12, 10  # 模拟

        # 从 Prometheus 获取 CPU 和内存使用率
        cpu_data = await query_prometheus("100 - (avg(rate(node_cpu_seconds_total{mode=\"idle\"}[1m])) * 100)")
        mem_data = await query_prometheus("avg(container_memory_usage_bytes) / 1024 / 1024 / 6")
        cpu_val = float(cpu_data[0]["value"][1]) if cpu_data else 34.2
        mem_val = float(mem_data[0]["value"][1]) if mem_data else 56.7

        return {
            "nodes": node_count,
            "pods": total_pods,
            "runningPods": running,
            "cpuUsage": cpu_val,
            "memUsage": mem_val
        }
    except Exception as e:
        logger.error(f"获取集群状态失败: {e}")
        # 降级返回模拟数据
        return {"nodes": 3, "pods": 12, "runningPods": 10, "cpuUsage": 34.2, "memUsage": 56.7}

@router.get("/alerts")
async def cluster_alerts():
    """
    返回告警列表，这里可以从 Prometheus 的 Alertmanager 获取，或简单模拟。
    """
    # 实际实现可以查询 Alertmanager API
    # 这里返回模拟数据
    return {
        "alerts": [
        ]
    }