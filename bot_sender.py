#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bot Telegram untuk mengirim pesan otomatis ke bot lain
Target: @LBskripsi_bot
"""

import asyncio
import os
from telegram import Bot
from telegram.error import TelegramError


class TelegramBotSender:
    def __init__(self, bot_token: str):
        """
        Inisialisasi bot dengan token
        
        Args:
            bot_token: Token bot Telegram ANDA SENDIRI dari @BotFather
                      (BUKAN token dari @LBskripsi_bot!)
                      Bot ini akan digunakan untuk mengirim pesan ke bot target.
        """
        self.bot = Bot(token=bot_token)  # Bot pengirim (bot Anda sendiri)
        self.target_bot_username = "LBskripsi_bot"  # Username bot target (bukan token!)
    
    async def initialize_chat(self, init_message: str = "Hello"):
        """
        Menginisialisasi chat dengan bot target dengan mengirim pesan pertama
        Ini diperlukan untuk bot-to-bot communication di Telegram
        
        Args:
            init_message: Pesan untuk inisialisasi (default: "Hello")
        """
        try:
            target_username = f"@{self.target_bot_username}"
            # Coba kirim pesan untuk menginisialisasi chat
            await self.bot.send_message(chat_id=target_username, text=init_message)
            print(f"✓ Chat berhasil diinisialisasi dengan {target_username}")
            return True
        except TelegramError as e:
            error_msg = str(e)
            print(f"⚠ Error saat inisialisasi: {e}")
            return False
    
    async def check_connection(self):
        """
        Memeriksa apakah bot dapat terhubung dengan bot target
        Returns True jika berhasil, False jika gagal
        """
        try:
            target_username = f"@{self.target_bot_username}"
            chat = await self.bot.get_chat(chat_id=target_username)
            print(f"✓ Koneksi berhasil! Chat ID: {chat.id}")
            return True
        except TelegramError as e:
            error_msg = str(e)
            if "Chat not found" in error_msg or "chat not found" in error_msg.lower():
                print(f"\n⚠ Chat belum terinisialisasi dengan {target_username}")
                print(f"   Mencoba menginisialisasi chat...")
                # Coba inisialisasi chat
                if await self.initialize_chat():
                    print(f"✓ Chat berhasil diinisialisasi!")
                    return True
                else:
                    print(f"⚠ Gagal menginisialisasi chat. Coba kirim pesan pertama secara manual.")
                    return False
            else:
                print(f"⚠ Error: {e}")
                return False
    
    async def get_chat_id(self):
        """
        Mencoba mendapatkan chat_id dari bot target
        Returns chat_id jika berhasil, None jika gagal
        """
        try:
            target_username = f"@{self.target_bot_username}"
            chat = await self.bot.get_chat(chat_id=target_username)
            return chat.id
        except TelegramError:
            return None
    
    async def send_message_to_bot(self, message: str):
        """
        Mengirim pesan ke bot target
        
        Args:
            message: Pesan yang akan dikirim
            
        Returns:
            True jika berhasil, False jika gagal
        """
        target_username = f"@{self.target_bot_username}"
        
        # Coba beberapa metode pengiriman
        methods_to_try = [
            # Metode 1: Coba dengan username langsung
            lambda: self.bot.send_message(chat_id=target_username, text=message),
            # Metode 2: Coba dengan chat_id jika bisa didapatkan
            None  # Akan diisi jika chat_id berhasil didapat
        ]
        
        # Coba dapatkan chat_id terlebih dahulu
        chat_id = await self.get_chat_id()
        if chat_id:
            methods_to_try[1] = lambda: self.bot.send_message(chat_id=chat_id, text=message)
        
        # Coba setiap metode
        for i, method in enumerate(methods_to_try):
            if method is None:
                continue
                
            try:
                sent_message = await method()
                print(f"✓ Pesan berhasil dikirim ke {target_username}")
                print(f"  Message ID: {sent_message.message_id}")
                return True
                
            except TelegramError as e:
                error_msg = str(e)
                
                # Jika error "Chat not found", coba inisialisasi chat terlebih dahulu
                if "Chat not found" in error_msg or "chat not found" in error_msg.lower():
                    print(f"\n⚠ Chat belum terinisialisasi. Mencoba menginisialisasi...")
                    
                    # Coba inisialisasi chat dengan mengirim pesan pertama
                    if await self.initialize_chat():
                        # Setelah inisialisasi berhasil, coba kirim pesan lagi
                        try:
                            sent_message = await method()
                            print(f"✓ Pesan berhasil dikirim ke {target_username}")
                            print(f"  Message ID: {sent_message.message_id}")
                            return True
                        except TelegramError as retry_error:
                            print(f"✗ Error setelah inisialisasi: {retry_error}")
                            if i == len(methods_to_try) - 1:
                                return False
                            continue
                    else:
                        print(f"\n✗ Gagal menginisialisasi chat dengan {target_username}")
                        print(f"\n📋 Catatan:")
                        print(f"   Bot AI tidak memerlukan /start, tapi Telegram perlu inisialisasi chat.")
                        print(f"   Coba kirim pesan pertama secara manual ke {target_username} di Telegram,")
                        print(f"   atau gunakan Opsi 3 untuk menginisialisasi chat.\n")
                        
                        if i == len(methods_to_try) - 1:
                            return False
                        continue
                
                # Error lainnya
                print(f"✗ Error mengirim pesan (metode {i+1}): {e}")
                
                if i == len(methods_to_try) - 1:  # Jika ini metode terakhir
                    return False
        
        return False
    
    async def send_multiple_messages(self, messages: list, delay: float = 1.0):
        """
        Mengirim beberapa pesan dengan delay
        
        Args:
            messages: List pesan yang akan dikirim
            delay: Delay antar pesan dalam detik (default: 1.0)
        """
        for i, message in enumerate(messages, 1):
            print(f"\n[{i}/{len(messages)}] Mengirim pesan...")
            await self.send_message_to_bot(message)
            
            # Delay sebelum pesan berikutnya (kecuali pesan terakhir)
            if i < len(messages):
                await asyncio.sleep(delay)
    
    async def start_command_handler(self, update, context):
        """Handler untuk command /start"""
        await update.message.reply_text(
            "Bot siap! Gunakan /send <pesan> untuk mengirim pesan ke @LBskripsi_bot"
        )
    
    async def send_command_handler(self, update, context):
        """Handler untuk command /send"""
        if not context.args:
            await update.message.reply_text(
                "Gunakan: /send <pesan yang ingin dikirim>"
            )
            return
        
        message = " ".join(context.args)
        success = await self.send_message_to_bot(message)
        
        if success:
            await update.message.reply_text(f"✓ Pesan berhasil dikirim ke @{self.target_bot_username}")
        else:
            await update.message.reply_text("✗ Gagal mengirim pesan. Cek console untuk detail.")


async def main():
    """Fungsi utama untuk menjalankan bot"""
    # Ambil token dari environment variable atau input manual
    bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
    
    if not bot_token:
        print("Token bot tidak ditemukan di environment variable.")
        bot_token = input("Masukkan token bot Telegram Anda (dari @BotFather): ").strip()
    
    if not bot_token:
        print("Error: Token bot diperlukan!")
        return
    
    # Inisialisasi bot sender
    bot_sender = TelegramBotSender(bot_token)
    
    print("\n" + "="*50)
    print("Bot Telegram Sender")
    print("="*50)
    print(f"Target bot: @{bot_sender.target_bot_username}")
    print("="*50 + "\n")
    
    # Cek koneksi dengan bot target
    print("Memeriksa koneksi dengan bot target...")
    await bot_sender.check_connection()
    
    # Menu interaktif
    while True:
        print("\nPilih opsi:")
        print("1. Kirim pesan tunggal")
        print("2. Kirim beberapa pesan")
        print("3. Cek koneksi dengan bot target")
        print("4. Keluar")
        
        choice = input("\nPilihan Anda (1-4): ").strip()
        
        if choice == "1":
            message = input("Masukkan pesan yang ingin dikirim: ").strip()
            if message:
                await bot_sender.send_message_to_bot(message)
            else:
                print("Pesan tidak boleh kosong!")
        
        elif choice == "2":
            print("\nMasukkan pesan (tekan Enter setelah setiap pesan, ketik 'selesai' untuk mengakhiri):")
            messages = []
            while True:
                msg = input(f"Pesan {len(messages) + 1}: ").strip()
                if msg.lower() == "selesai":
                    break
                if msg:
                    messages.append(msg)
            
            if messages:
                delay = float(input("Delay antar pesan (detik, default 1.0): ").strip() or "1.0")
                await bot_sender.send_multiple_messages(messages, delay)
            else:
                print("Tidak ada pesan yang akan dikirim!")
        
        elif choice == "3":
            print("\nMemeriksa koneksi...")
            await bot_sender.check_connection()
        
        elif choice == "4":
            print("Keluar dari program...")
            break
        
        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\nProgram dihentikan oleh user.")
    except Exception as e:
        print(f"\nError: {e}")

