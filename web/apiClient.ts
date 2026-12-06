import type { OrderSummary } from "./types";

export async function fetchOrderSummary(orderId: string): Promise<OrderSummary> {
  const safeId = encodeURIComponent(orderId);
  const response = await fetch(`/api/orders/${safeId}`);
  if (!response.ok) {
    throw new Error(`Failed to fetch order ${response.status}`);
  }
  return (await response.json()) as OrderSummary;
}
