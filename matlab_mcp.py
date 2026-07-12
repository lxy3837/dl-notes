# matlab_mcp.py 【MCP 全版本通用版 | 兼容 0.x / 1.x 所有版本】
import asyncio
import warnings

# 屏蔽 MATLAB 版本识别误报警告
warnings.filterwarnings("ignore", category=UserWarning, module="matlab")

from mcp.server import Server
from mcp.types import Tool, TextContent
import matlab.engine

# 连接 MATLAB 共享引擎（MATLAB 需保持打开并已执行 shareEngine）
try:
    eng = matlab.engine.connect_matlab()
except Exception as e:
    print(f"连接 MATLAB 失败: {e}")
    exit(1)

# 初始化 MCP 服务
server = Server("matlab-mcp-service")

# 1. 客户端拉取工具列表（通用接口）
@server.list_tools()
async def list_available_tools() -> list[Tool]:
    return [
        Tool(
            name="run_matlab_code",
            description="执行本地 MATLAB 代码，支持计算、绘图、变量操作",
            inputSchema={
                "type": "object",
                "properties": {
                    "code": {
                        "type": "string",
                        "description": "待运行的 MATLAB 代码"
                    }
                },
                "required": ["code"]
            }
        )
    ]

# 2. 处理工具调用（通用接口）
@server.call_tool()
async def handle_tool_call(name: str, arguments: dict | None) -> list[TextContent]:
    if name != "run_matlab_code":
        return [TextContent(text="未知工具")]

    code = arguments.get("code", "")
    try:
        result = eng.eval(code, nargout=1)
        return [TextContent(text=f"✅ 执行成功\n结果: {result}")]
    except Exception as e:
        return [TextContent(text=f"❌ 执行失败\n错误: {str(e)}")]

async def main():
    # STDIO 标准模式，适配 Cursor 等所有 MCP 客户端
    await server.run_stdio()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    finally:
        eng.quit()