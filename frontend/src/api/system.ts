import http from "./http";

export interface ApiResponse<T> {
  success: boolean;
  message: string;
  data: T;
}

export interface HealthPayload {
  status: string;
  service: string;
}

export interface PingPayload {
  module: string;
  status: string;
  appName: string;
  environment: string;
}

export async function fetchHealth() {
  const response = await http.get<ApiResponse<HealthPayload>>("/health");
  return response.data;
}

export async function fetchSystemPing() {
  const response = await http.get<ApiResponse<PingPayload>>("/api/v1/system/ping");
  return response.data;
}
