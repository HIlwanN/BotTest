#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Contoh penggunaan bot sender secara programatik
"""

import asyncio
import os
from bot_sender import TelegramBotSender


async def contoh_penggunaan():
    """Contoh cara menggunakan bot sender"""
    
    # Ambil token dari environment variable
    bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
    
    if not bot_token:
        print("Error: Set TELEGRAM_BOT_TOKEN environment variable terlebih dahulu!")
        return
    
    # Buat instance bot sender
    sender = TelegramBotSender(bot_token)
    
    # Contoh 1: Kirim pesan tunggal
    print("Contoh 1: Mengirim pesan tunggal...")
    await sender.send_message_to_bot("Halo, ini pesan dari bot otomatis!")
    
    # Tunggu sebentar
    await asyncio.sleep(2)
    
    # Contoh 2: Kirim beberapa pesan dengan delay
    print("\nContoh 2: Mengirim beberapa pesan...")
    messages = [
        "Pesan pertama",
        "Pesan kedua",
        "Pesan ketiga"
    ]
    await sender.send_multiple_messages(messages, delay=2.0)
    
    print("\nSelesai!")


if __name__ == "__main__":
    try:
        asyncio.run(contoh_penggunaan())
    except KeyboardInterrupt:
        print("\nProgram dihentikan.")
    except Exception as e:
        print(f"Error: {e}")



