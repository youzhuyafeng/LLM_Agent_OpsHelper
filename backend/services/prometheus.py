import httpx
from prometheus_api_client import PrometheusConnect
from config import config
import logging

logger = logging.getLogger(__name__)

prom = PrometheusConnect(url=config.PROMETHEUS_URL, disable_ssl=True)

async def query_prometheus(query: str, time_range: str = "5m") -> dict:
    """
    执行 PromQL 查询，返回结果。
    time_range 可以是 "5m", "1h" 等。
    """
    try:
        # 使用 prometheus_api_client 的同步方法，但可以转为异步
        # 这里用 httpx 异步查询也可以，为了统一使用 httpx
        # 但我们用 prometheus_api_client 的同步方法，在 FastAPI 中可能阻塞，但简单演示可以。
        # 建议使用异步 httpx 直接调用 API。
        # 下面使用直接 HTTP 请求以获得更好的控制。
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{config.PROMETHEUS_URL}/api/v1/query",
                params={"query": query}
            )
            response.raise_for_status()
            data = response.json()
            if data["status"] != "success":
                raise Exception(f"Prometheus query failed: {data}")
            return data["data"]["result"]
    except Exception as e:
        logger.error(f"Prometheus query error: {e}")
        # 返回模拟数据作为降级
        return simulate_prometheus_result(query)

def simulate_prometheus_result(query: str) -> list:
    """模拟 Prometheus 返回数据"""
    if "cpu" in query.lower():
        return [{"metric": {"instance": "node1"}, "value": [1700000000, "34.2"]}]
    elif "memory" in query.lower():
        return [{"metric": {"instance": "node1"}, "value": [1700000000, "56.7"]}]
    else:
        return [{"metric": {}, "value": [1700000000, "0"]}]