export interface OrderSummary {
  id: string;
  ownerId: string;
  totalCents: number;
  status: "pending" | "paid" | "refunded";
}
