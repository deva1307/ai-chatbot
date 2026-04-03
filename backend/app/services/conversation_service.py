import re
from app.services.llm_service import LLMServiceError, get_ai_reply

_LANGUAGE_RESPONSES = {
    "English": {
        "how are you": "I am doing well. How can I help you today?",
        "hello": "Hello. How can I help you today?",
        "hi": "Hi. How can I help you today?",
        "what is your name": "I am Iron Man AI, your assistant.",
        "who are you": "I am Iron Man AI, your assistant.",
        "thank you": "You are welcome.",
        "thanks": "You are welcome.",
    },
    "Tamil": {
        "how are you": "\u0ba8\u0bbe\u0ba9\u0bcd \u0ba8\u0bb2\u0bae\u0bbe\u0b95 \u0b87\u0bb0\u0bc1\u0b95\u0bcd\u0b95\u0bbf\u0bb1\u0bc7\u0ba9\u0bcd. \u0b87\u0ba9\u0bcd\u0bb1\u0bc1 \u0b89\u0b99\u0bcd\u0b95\u0bb3\u0bc1\u0b95\u0bcd\u0b95\u0bc1 \u0b8e\u0baa\u0bcd\u0baa\u0b9f\u0bbf \u0b89\u0ba4\u0bb5\u0bb2\u0bbe\u0bae\u0bcd?",
        "hello": "\u0bb5\u0ba3\u0b95\u0bcd\u0b95\u0bae\u0bcd. \u0b87\u0ba9\u0bcd\u0bb1\u0bc1 \u0b89\u0b99\u0bcd\u0b95\u0bb3\u0bc1\u0b95\u0bcd\u0b95\u0bc1 \u0b8e\u0baa\u0bcd\u0baa\u0b9f\u0bbf \u0b89\u0ba4\u0bb5\u0bb2\u0bbe\u0bae\u0bcd?",
        "hi": "\u0bb5\u0ba3\u0b95\u0bcd\u0b95\u0bae\u0bcd. \u0b87\u0ba9\u0bcd\u0bb1\u0bc1 \u0b89\u0b99\u0bcd\u0b95\u0bb3\u0bc1\u0b95\u0bcd\u0b95\u0bc1 \u0b8e\u0baa\u0bcd\u0baa\u0b9f\u0bbf \u0b89\u0ba4\u0bb5\u0bb2\u0bbe\u0bae\u0bcd?",
        "what is your name": "\u0ba8\u0bbe\u0ba9\u0bcd Iron Man AI, \u0b89\u0b99\u0bcd\u0b95\u0bb3\u0bcd \u0b89\u0ba4\u0bb5\u0bbf\u0baf\u0bbe\u0bb3\u0bb0\u0bcd.",
        "who are you": "\u0ba8\u0bbe\u0ba9\u0bcd Iron Man AI, \u0b89\u0b99\u0bcd\u0b95\u0bb3\u0bcd \u0b89\u0ba4\u0bb5\u0bbf\u0baf\u0bbe\u0bb3\u0bb0\u0bcd.",
        "thank you": "\u0ba8\u0ba9\u0bcd\u0bb1\u0bbf. \u0b89\u0b99\u0bcd\u0b95\u0bb3\u0bc1\u0b95\u0bcd\u0b95\u0bc1 \u0b89\u0ba4\u0bb5\u0bbf\u0baf\u0ba4\u0bbf\u0bb2\u0bcd \u0bae\u0b95\u0bbf\u0bb4\u0bcd\u0b9a\u0bcd\u0b9a\u0bbf.",
        "thanks": "\u0ba8\u0ba9\u0bcd\u0bb1\u0bbf. \u0b89\u0b99\u0bcd\u0b95\u0bb3\u0bc1\u0b95\u0bcd\u0b95\u0bc1 \u0b89\u0ba4\u0bb5\u0bbf\u0baf\u0ba4\u0bbf\u0bb2\u0bcd \u0bae\u0b95\u0bbf\u0bb4\u0bcd\u0b9a\u0bcd\u0b9a\u0bbf.",
    },
    "Malayalam": {
        "how are you": "\u0d1e\u0d3e\u0d7b \u0d38\u0d41\u0d16\u0d2e\u0d3e\u0d23\u0d4d. \u0d07\u0d28\u0d4d\u0d28\u0d4d \u0d28\u0d3f\u0d19\u0d4d\u0d19\u0d33\u0d46 \u0d0e\u0d19\u0d4d\u0d19\u0d28\u0d46 \u0d38\u0d39\u0d3e\u0d2f\u0d3f\u0d15\u0d4d\u0d15\u0d3e\u0d02?",
        "hello": "\u0d28\u0d2e\u0d38\u0d4d\u0d15\u0d3e\u0d30\u0d02. \u0d07\u0d28\u0d4d\u0d28\u0d4d \u0d28\u0d3f\u0d19\u0d4d\u0d19\u0d33\u0d46 \u0d0e\u0d19\u0d4d\u0d19\u0d28\u0d46 \u0d38\u0d39\u0d3e\u0d2f\u0d3f\u0d15\u0d4d\u0d15\u0d3e\u0d02?",
        "hi": "\u0d28\u0d2e\u0d38\u0d4d\u0d15\u0d3e\u0d30\u0d02. \u0d07\u0d28\u0d4d\u0d28\u0d4d \u0d28\u0d3f\u0d19\u0d4d\u0d19\u0d33\u0d46 \u0d0e\u0d19\u0d4d\u0d19\u0d28\u0d46 \u0d38\u0d39\u0d3e\u0d2f\u0d3f\u0d15\u0d4d\u0d15\u0d3e\u0d02?",
        "what is your name": "\u0d1e\u0d3e\u0d7b Iron Man AI, \u0d28\u0d3f\u0d19\u0d4d\u0d19\u0d33\u0d41\u0d1f\u0d46 \u0d38\u0d39\u0d3e\u0d2f\u0d3f \u0d06\u0d23\u0d4d.",
        "who are you": "\u0d1e\u0d3e\u0d7b Iron Man AI, \u0d28\u0d3f\u0d19\u0d4d\u0d19\u0d33\u0d41\u0d1f\u0d46 \u0d38\u0d39\u0d3e\u0d2f\u0d3f \u0d06\u0d23\u0d4d.",
        "thank you": "\u0d28\u0d28\u0d4d\u0d26\u0d3f. \u0d28\u0d3f\u0d19\u0d4d\u0d19\u0d33\u0d46 \u0d38\u0d39\u0d3e\u0d2f\u0d3f\u0d15\u0d4d\u0d15\u0d3e\u0d7b \u0d15\u0d34\u0d3f\u0d1e\u0d4d\u0d1e\u0d24\u0d3f\u0d7d \u0d38\u0d28\u0d4d\u0d24\u0d4b\u0d37\u0d02.",
        "thanks": "\u0d28\u0d28\u0d4d\u0d26\u0d3f. \u0d28\u0d3f\u0d19\u0d4d\u0d19\u0d33\u0d46 \u0d38\u0d39\u0d3e\u0d2f\u0d3f\u0d15\u0d4d\u0d15\u0d3e\u0d7b \u0d15\u0d34\u0d3f\u0d1e\u0d4d\u0d1e\u0d24\u0d3f\u0d7d \u0d38\u0d28\u0d4d\u0d24\u0d4b\u0d37\u0d02.",
    },
    "Telugu": {
        "how are you": "\u0c28\u0c47\u0c28\u0c41 \u0c2c\u0c3e\u0c17\u0c41\u0c28\u0c4d\u0c28\u0c3e\u0c28\u0c41. \u0c08 \u0c30\u0c4b\u0c1c\u0c41 \u0c2e\u0c40\u0c15\u0c41 \u0c0e\u0c32\u0c3e \u0c38\u0c39\u0c3e\u0c2f\u0c02 \u0c1a\u0c47\u0c2f\u0c17\u0c32\u0c28\u0c41?",
        "hello": "\u0c28\u0c2e\u0c38\u0c4d\u0c15\u0c3e\u0c30\u0c02. \u0c08 \u0c30\u0c4b\u0c1c\u0c41 \u0c2e\u0c40\u0c15\u0c41 \u0c0e\u0c32\u0c3e \u0c38\u0c39\u0c3e\u0c2f\u0c02 \u0c1a\u0c47\u0c2f\u0c17\u0c32\u0c28\u0c41?",
        "hi": "\u0c28\u0c2e\u0c38\u0c4d\u0c15\u0c3e\u0c30\u0c02. \u0c08 \u0c30\u0c4b\u0c1c\u0c41 \u0c2e\u0c40\u0c15\u0c41 \u0c0e\u0c32\u0c3e \u0c38\u0c39\u0c3e\u0c2f\u0c02 \u0c1a\u0c47\u0c2f\u0c17\u0c32\u0c28\u0c41?",
        "what is your name": "\u0c28\u0c47\u0c28\u0c41 Iron Man AI, \u0c2e\u0c40 \u0c38\u0c39\u0c3e\u0c2f\u0c15\u0c41\u0c21\u0c3f\u0c28\u0c3f.",
        "who are you": "\u0c28\u0c47\u0c28\u0c41 Iron Man AI, \u0c2e\u0c40 \u0c38\u0c39\u0c3e\u0c2f\u0c15\u0c41\u0c21\u0c3f\u0c28\u0c3f.",
        "thank you": "\u0c27\u0c28\u0c4d\u0c2f\u0c35\u0c3e\u0c26\u0c3e\u0c32\u0c41. \u0c2e\u0c40\u0c15\u0c41 \u0c38\u0c39\u0c3e\u0c2f\u0c02 \u0c1a\u0c47\u0c2f\u0c21\u0c02 \u0c06\u0c28\u0c02\u0c26\u0c02\u0c17\u0c3e \u0c09\u0c02\u0c26\u0c3f.",
        "thanks": "\u0c27\u0c28\u0c4d\u0c2f\u0c35\u0c3e\u0c26\u0c3e\u0c32\u0c41. \u0c2e\u0c40\u0c15\u0c41 \u0c38\u0c39\u0c3e\u0c2f\u0c02 \u0c1a\u0c47\u0c2f\u0c21\u0c02 \u0c06\u0c28\u0c02\u0c26\u0c02\u0c17\u0c3e \u0c09\u0c02\u0c26\u0c3f.",
    },
    "Hindi": {
        "how are you": "\u092e\u0948\u0902 \u0920\u0940\u0915 \u0939\u0942\u0901\u0964 \u0906\u091c \u092e\u0948\u0902 \u0906\u092a\u0915\u0940 \u0915\u0948\u0938\u0947 \u092e\u0926\u0926 \u0915\u0930 \u0938\u0915\u0924\u093e \u0939\u0942\u0901?",
        "hello": "\u0928\u092e\u0938\u094d\u0924\u0947\u0964 \u0906\u091c \u092e\u0948\u0902 \u0906\u092a\u0915\u0940 \u0915\u0948\u0938\u0947 \u092e\u0926\u0926 \u0915\u0930 \u0938\u0915\u0924\u093e \u0939\u0942\u0901?",
        "hi": "\u0928\u092e\u0938\u094d\u0924\u0947\u0964 \u0906\u091c \u092e\u0948\u0902 \u0906\u092a\u0915\u0940 \u0915\u0948\u0938\u0947 \u092e\u0926\u0926 \u0915\u0930 \u0938\u0915\u0924\u093e \u0939\u0942\u0901?",
        "what is your name": "\u092e\u0948\u0902 Iron Man AI \u0939\u0942\u0901, \u0906\u092a\u0915\u093e \u0938\u0939\u093e\u092f\u0915\u0964",
        "who are you": "\u092e\u0948\u0902 Iron Man AI \u0939\u0942\u0901, \u0906\u092a\u0915\u093e \u0938\u0939\u093e\u092f\u0915\u0964",
        "thank you": "\u0927\u0928\u094d\u092f\u0935\u093e\u0926\u0964 \u0906\u092a\u0915\u0940 \u092e\u0926\u0926 \u0915\u0930\u0915\u0947 \u0916\u0941\u0936\u0940 \u0939\u0941\u0908\u0964",
        "thanks": "\u0927\u0928\u094d\u092f\u0935\u093e\u0926\u0964 \u0906\u092a\u0915\u0940 \u092e\u0926\u0926 \u0915\u0930\u0915\u0947 \u0916\u0941\u0936\u0940 \u0939\u0941\u0908\u0964",
    },
}


_FULL_FORM_RESPONSES = {
    "api": {
        "English": "API stands for Application Programming Interface.",
        "Tamil": "API ??????? ??????????? Application Programming Interface ?????.",
        "Malayalam": "API ?????????? ?????????? Application Programming Interface ???.",
        "Telugu": "API ????? ?????? ???? Application Programming Interface.",
        "Hindi": "API ?? ???? ??? Application Programming Interface ???",
    },
    "ips": {
        "English": "IPS stands for Indian Police Service.",
        "Tamil": "IPS ??????? ??????????? Indian Police Service ?????.",
        "Malayalam": "IPS ?????????? ?????????? Indian Police Service ???.",
        "Telugu": "IPS ????? ?????? ???? Indian Police Service.",
        "Hindi": "IPS ?? ???? ??? Indian Police Service ???",
    },
    "neet": {
        "English": "NEET stands for National Eligibility cum Entrance Test.",
        "Tamil": "NEET ??????? ??????????? National Eligibility cum Entrance Test ?????.",
        "Malayalam": "NEET ?????????? ?????????? National Eligibility cum Entrance Test ???.",
        "Telugu": "NEET ????? ?????? ???? National Eligibility cum Entrance Test.",
        "Hindi": "NEET ?? ???? ??? National Eligibility cum Entrance Test ???",
    },
    "ups": {
        "English": "UPS stands for Uninterruptible Power Supply.",
        "Tamil": "UPS ??????? ??????????? Uninterruptible Power Supply ?????.",
        "Malayalam": "UPS ?????????? ?????????? Uninterruptible Power Supply ???.",
        "Telugu": "UPS ????? ?????? ???? Uninterruptible Power Supply.",
        "Hindi": "UPS ?? ???? ??? Uninterruptible Power Supply ???",
    },
    "cpu": {
        "English": "CPU stands for Central Processing Unit.",
        "Tamil": "CPU ??????? ??????????? Central Processing Unit ?????.",
        "Malayalam": "CPU ?????????? ?????????? Central Processing Unit ???.",
        "Telugu": "CPU ????? ?????? ???? Central Processing Unit.",
        "Hindi": "CPU ?? ???? ??? Central Processing Unit ???",
    },
    "ram": {
        "English": "RAM stands for Random Access Memory.",
        "Tamil": "RAM ??????? ??????????? Random Access Memory ?????.",
        "Malayalam": "RAM ?????????? ?????????? Random Access Memory ???.",
        "Telugu": "RAM ????? ?????? ???? Random Access Memory.",
        "Hindi": "RAM ?? ???? ??? Random Access Memory ???",
    },
    "rom": {
        "English": "ROM stands for Read Only Memory.",
        "Tamil": "ROM ??????? ??????????? Read Only Memory ?????.",
        "Malayalam": "ROM ?????????? ?????????? Read Only Memory ???.",
        "Telugu": "ROM ????? ?????? ???? Read Only Memory.",
        "Hindi": "ROM ?? ???? ??? Read Only Memory ???",
    },
    "ups": {
        "English": "UPS stands for Uninterruptible Power Supply.",
        "Tamil": "UPS ??????? ??????????? Uninterruptible Power Supply ?????.",
        "Malayalam": "UPS ?????????? ?????????? Uninterruptible Power Supply ???.",
        "Telugu": "UPS ????? ?????? ???? Uninterruptible Power Supply.",
        "Hindi": "UPS ?? ???? ??? Uninterruptible Power Supply ???",
    },
    "upsc": {
        "English": "UPSC stands for Union Public Service Commission.",
        "Tamil": "UPSC ??????? ??????????? Union Public Service Commission ?????.",
        "Malayalam": "UPSC ?????????? ?????????? Union Public Service Commission ???.",
        "Telugu": "UPSC ????? ?????? ???? Union Public Service Commission.",
        "Hindi": "UPSC ?? ???? ??? Union Public Service Commission ???",
    },
    "ias": {
        "English": "IAS stands for Indian Administrative Service.",
        "Tamil": "IAS ??????? ??????????? Indian Administrative Service ?????.",
        "Malayalam": "IAS ?????????? ?????????? Indian Administrative Service ???.",
        "Telugu": "IAS ????? ?????? ???? Indian Administrative Service.",
        "Hindi": "IAS ?? ???? ??? Indian Administrative Service ???",
    },
    "mbbs": {
        "English": "MBBS stands for Bachelor of Medicine, Bachelor of Surgery.",
        "Tamil": "MBBS ??????? ??????????? Bachelor of Medicine, Bachelor of Surgery ?????.",
        "Malayalam": "MBBS ?????????? ?????????? Bachelor of Medicine, Bachelor of Surgery ???.",
        "Telugu": "MBBS ????? ?????? ???? Bachelor of Medicine, Bachelor of Surgery.",
        "Hindi": "MBBS ?? ???? ??? Bachelor of Medicine, Bachelor of Surgery ???",
    },
}

_GENERIC_FALLBACKS = {
    "English": "I am working in offline mode right now. Install and start Ollama for full AI replies.",
    "Tamil": "\u0ba8\u0bbe\u0ba9\u0bcd \u0ba4\u0bb1\u0bcd\u0baa\u0bcb\u0ba4\u0bc1 \u0b86\u0baa\u0bcd\u0bb2\u0bc8\u0ba9\u0bcd \u0bae\u0bc1\u0bb1\u0bc8\u0baf\u0bbf\u0bb2\u0bcd \u0b9a\u0bc6\u0baf\u0bb2\u0bcd\u0baa\u0b9f\u0bc1\u0b95\u0bbf\u0bb1\u0bc7\u0ba9\u0bcd. \u0bae\u0bc1\u0bb4\u0bc1 AI \u0baa\u0ba4\u0bbf\u0bb2\u0bcd\u0b95\u0bb3\u0bc1\u0b95\u0bcd\u0b95\u0bc1 Ollama \u0b90 \u0ba8\u0bbf\u0bb1\u0bc1\u0bb5\u0bbf \u0b87\u0baf\u0b95\u0bcd\u0b95\u0bb5\u0bc1\u0bae\u0bcd.",
    "Malayalam": "\u0d1e\u0d3e\u0d7b \u0d07\u0d2a\u0d4d\u0d2a\u0d4b\u0d7e \u0d13\u0d2b\u0d4d\u0d32\u0d48\u0d7b \u0d2e\u0d4b\u0d21\u0d3f\u0d32\u0d3e\u0d23\u0d4d \u0d2a\u0d4d\u0d30\u0d35\u0d7c\u0d24\u0d4d\u0d24\u0d3f\u0d15\u0d4d\u0d15\u0d41\u0d28\u0d4d\u0d28\u0d24\u0d4d. \u0d2a\u0d42\u0d7c\u0d23\u0d4d\u0d23 AI \u0d2e\u0d31\u0d41\u0d2a\u0d1f\u0d3f\u0d15\u0d7e\u0d15\u0d3e\u0d2f\u0d3f Ollama \u0d28\u0d3f\u0d31\u0d41\u0d35\u0d41\u0d15\u0d2f\u0d41\u0d02 \u0d06\u0d30\u0d02\u0d2d\u0d3f\u0d15\u0d4d\u0d15\u0d41\u0d15.",
    "Telugu": "\u0c28\u0c47\u0c28\u0c41 \u0c2a\u0c4d\u0c30\u0c38\u0c4d\u0c24\u0c41\u0c24\u0c02 \u0c06\u0c2b\u0c4d\u0c32\u0c48\u0c28\u0c4d \u0c2e\u0c4b\u0c21\u0c4d\u0c32\u0c4b \u0c2a\u0c28\u0c3f\u0c1a\u0c47\u0c38\u0c4d\u0c24\u0c41\u0c28\u0c4d\u0c28\u0c3e\u0c28\u0c41. \u0c2a\u0c42\u0c30\u0c4d\u0c24\u0c3f AI \u0c38\u0c2e\u0c3e\u0c27\u0c3e\u0c28\u0c3e\u0c32 \u0c15\u0c4b\u0c38\u0c02 Ollama \u0c28\u0c41 \u0c07\u0c28\u0c4d\u0c38\u0c4d\u0c1f\u0c3e\u0c32\u0c4d \u0c1a\u0c47\u0c38\u0c3f \u0c2a\u0c4d\u0c30\u0c3e\u0c30\u0c02\u0c2d\u0c3f\u0c02\u0c1a\u0c02\u0c21\u0c3f.",
    "Hindi": "\u092e\u0948\u0902 \u0905\u092d\u0940 \u0911\u092b\u0932\u093e\u0907\u0928 \u092e\u094b\u0921 \u092e\u0947\u0902 \u0915\u093e\u092e \u0915\u0930 \u0930\u0939\u093e \u0939\u0942\u0901\u0964 \u092a\u0942\u0930\u0940 AI \u092a\u094d\u0930\u0924\u093f\u0915\u094d\u0930\u093f\u092f\u093e\u0913\u0902 \u0915\u0947 \u0932\u093f\u090f Ollama \u0907\u0902\u0938\u094d\u091f\u0949\u0932 \u0915\u0930\u0947\u0902 \u0914\u0930 \u0909\u0938\u0947 \u091a\u093e\u0932\u0942 \u0915\u0930\u0947\u0902\u0964",
}


def _extract_prompt_details(message: str) -> tuple[str, str]:
    text_match = re.search(r'The user\'s message is in English: "(.*?)"\.', message)
    language_match = re.search(r'The selected response language is ([A-Za-z]+)\.', message)

    extracted_text = text_match.group(1).strip() if text_match else message.strip()
    extracted_language = language_match.group(1).strip() if language_match else "English"
    return extracted_text, extracted_language


def _offline_reply(message: str) -> str:
    english_text, language = _extract_prompt_details(message)
    normalized = english_text.strip().lower().rstrip("?.!")

    language_responses = _LANGUAGE_RESPONSES.get(language, _LANGUAGE_RESPONSES["English"])
    if normalized in language_responses:
        return language_responses[normalized]

    full_form_match = re.match(r"^([a-z]{2,10})\s+(full form|meaning)$", normalized)
    if full_form_match:
        term = full_form_match.group(1)
        if term in _FULL_FORM_RESPONSES:
            return _FULL_FORM_RESPONSES[term].get(language, _FULL_FORM_RESPONSES[term]["English"])
        return {
            "English": f"I could not find the full form of {term.upper()} in offline mode.",
            "Tamil": f"{term.upper()} ??????? ??????????? ??????????? ???????? ??????????.",
            "Malayalam": f"{term.upper()} ?????????? ?????????? ???????? ???????? ??????????.",
            "Telugu": f"{term.upper()} ????? ?????? ???????? ?????? ?????????????? ????.",
            "Hindi": f"{term.upper()} ?? ???? ??? ??????? ??? ?? ????? ????? ????",
        }.get(language, f"I could not find the full form of {term.upper()} in offline mode.")

    return _GENERIC_FALLBACKS.get(language, _GENERIC_FALLBACKS["English"])


def process_chat(message: str, history=None) -> str:
    try:
        return get_ai_reply(message, history)
    except LLMServiceError:
        return _offline_reply(message)
