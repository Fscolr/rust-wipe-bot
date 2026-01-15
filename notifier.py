import requests, os
message = "🗑️ ВАЙП НА RAST! IP: :28015"

# Discord
if os.getenv('DISCORD_WEBHOOK'): requests.post(os.getenv('DISCORD_WEBHOOK'), json={"content": message})

# Telegram  
if os.getenv('TELEGRAM_TOKEN'): 
    requests.post(f"https://api.telegram.org/bot{os.getenv('TELEGRAM_TOKEN')}/sendMessage", 
                  data={'chat_id': os.getenv('TELEGRAM_CHAT_ID'), 'text': message})

# VK
try:
    import vk_api
    vk = vk_api.VkApi(token=os.getenv('VK_TOKEN')).get_api()
    vk.wall.post(owner_id=int(os.getenv('VK_GROUP_ID')), from_group=1, message=message)
except: pass
