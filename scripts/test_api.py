# scripts/test_api.py
import os
import openai
from dotenv import load_dotenv

# 1. Nạp file .env và kiểm tra xem file có thực sự tồn tại không
is_loaded = load_dotenv()

def test_connection():
    print("==================================================")
    print("=== BỘ CHẨN ĐOÁN KẾT NỐI OPENROUTER ĐA TÁC NHÂN ===")
    print("==================================================")
    
    # Kiểm tra xem có bị dính bẫy file .env.txt không
    if not is_loaded:
        print("[❌] CẢNH BÁO: Python KHÔNG tìm thấy file '.env' tại thư mục gốc!")
        print("    -> Có thể file của bạn đang bị đặt tên sai thành '.env.txt'.")
        print("    -> Hệ thống sẽ dùng cấu hình mặc định (fallback).")
    else:
        print("[✅] Thành công: Đã tìm thấy và nạp dữ liệu từ file .env.")

    # Đọc cấu hình
    api_base = os.getenv("LLM_API_BASE_URL", "http://localhost:8000/v1")
    api_key = os.getenv("LLM_API_KEY", "fake-key")
    model_name = os.getenv("LLM_MODEL_NAME", "Qwen3.6-Coder-35B-A3B-Instruct")

    print(f"[*] Endpoint URL : {api_base}")
    print(f"[*] Định hình Model: {model_name}")
    print(f"[*] API Key Mask : {api_key[:12]}...****")
    print("==================================================\n")
    
    # Khởi tạo Client kèm Header chuẩn theo tài liệu của OpenRouter
    client = openai.OpenAI(
        base_url=api_base,
        api_key=api_key,
        default_headers={
            "HTTP-Referer": "https://github.com/microsoft/TestExplora", # Thêm để OpenRouter mở cổng
            "X-Title": "FPT University RBL4 Project",
        }
    )
    
    print("--- Đang gửi request test tới OpenRouter ---")
    try:
        response = client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": "Return the string 'API_ONLINE'"}],
            temperature=0.0,
            max_tokens=15
        )
        output = response.choices[0].message.content.strip()
        print(f"[+] Phản hồi từ mô hình: {output}")
        print("\n>>> GATE E3: PASSED SẮP SÀNG RUN EXPERIMENT! <<<")
    except openai.APIStatusError as e:
        print(f"\n[❌] GATE E3 FAILED: Lỗi phản hồi từ Server (Mã HTTP: {e.status_code})")
        print(f"    -> Chi tiết lỗi: {e.message}")
        print("    -> Gợi ý: Kiểm tra xem API Key của bạn có bị copy thiếu hoặc hết hạn mức không.")
    except Exception as e:
        print(f"\n[❌] GATE E3 FAILED: Lỗi đường truyền mạng hệ thống: {str(e)}")
        print("    -> Gợi ý: Kiểm tra mạng internet hoặc tắt VPN/Proxy nếu đang bật.")

if __name__ == "__main__":
    test_connection()