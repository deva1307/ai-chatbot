import { AxiosError } from "axios";
import api from "./api";

const getErrorMessage = (error) => {
  if (error instanceof AxiosError) {
    const backendMessage = error.response?.data?.detail;

    if (backendMessage) {
      return backendMessage;
    }

    if (error.code === "ERR_NETWORK") {
      return "Backend is unreachable. Make sure the API server is running on the configured URL.";
    }
  }

  return "Unable to get AI reply right now.";
};

export const sendChatMessage = async (message, history = []) => {
  try {
    const response = await api.post("/chat/", {
      message,
      history,
    });

    return response.data;
  } catch (error) {
    throw new Error(getErrorMessage(error));
  }
};
