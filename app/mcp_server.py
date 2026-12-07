"""MCP server exposing healthcare tools to any MCP client."""
from mcp.server.fastmcp import FastMCP

from app.agents import estimate_cost, get_lab_results

mcp = FastMCP("healthcare-tools")


@mcp.tool()
def lab_results(patient_id: str) -> dict:
    """Get recent lab results for a patient."""
    return get_lab_results.invoke({"patient_id": patient_id})


@mcp.tool()
def cost_estimate(procedure: str) -> dict:
    """Estimate procedure cost and coverage."""
    return estimate_cost.invoke({"procedure": procedure})


if __name__ == "__main__":
    mcp.run()
