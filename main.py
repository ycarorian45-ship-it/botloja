from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

import database
from config import TOKEN, ADMIN_ID


# ==========================
# START
# ==========================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await mostrar_menu_principal(update, context)


async def mostrar_menu_principal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    produtos = database.listar_produtos()
    total = len(produtos)

    keyboard = [
        [
            InlineKeyboardButton("🛒 Menu", callback_data="menu"),
            InlineKeyboardButton("💎 Perfil", callback_data="perfil"),
        ],
        [
            InlineKeyboardButton("💰 Adicionar Saldo", callback_data="saldo")
        ]
    ]

    if user.id == ADMIN_ID:
        keyboard.append(
            [InlineKeyboardButton("⚙ Painel Admin", callback_data="admin")]
        )

    mensagem = (
        f"✨ | Bem-vindo(a) {user.first_name}!\n\n"
        "🛍 Produtos digitais com entrega automática.\n\n"
        f"📦 {total} produtos disponíveis."
    )

    if update.callback_query:
        await update.callback_query.message.edit_text(
            mensagem,
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
    else:
        await update.message.reply_text(
            mensagem,
            reply_markup=InlineKeyboardMarkup(keyboard)
        )


# ==========================
# BOTÕES
# ==========================

async def botoes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    # MENU PRODUTOS
    if query.data == "menu":
        produtos = database.listar_produtos()

        texto = "🛒 Produtos disponíveis:\n\n"
        for p in produtos:
            texto += f"• {p[1]} - R${p[2]}\n"

        keyboard = [
            [InlineKeyboardButton("🔙 Voltar", callback_data="voltar")]
        ]

        await query.message.edit_text(
            texto,
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # PERFIL
    elif query.data == "perfil":
        texto = (
            f"👤 Seu ID: {query.from_user.id}\n"
            f"💎 Saldo: R$0.00"
        )

        keyboard = [
            [InlineKeyboardButton("🔙 Voltar", callback_data="voltar")]
        ]

        await query.message.edit_text(
            texto,
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # SALDO
    elif query.data == "saldo":
        texto = (
            "💰 Para adicionar saldo envie via PIX.\n\n"
            "Chave: exemplo@email.com"
        )

        keyboard = [
            [InlineKeyboardButton("🔙 Voltar", callback_data="voltar")]
        ]

        await query.message.edit_text(
            texto,
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # ADMIN
    elif query.data == "admin":
        if query.from_user.id != ADMIN_ID:
            return

        keyboard = [
            [InlineKeyboardButton("📦 Ver Produtos", callback_data="ver")],
            [InlineKeyboardButton("🔙 Voltar", callback_data="voltar")]
        ]

        await query.message.edit_text(
            "⚙ Painel Administrativo",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # VER PRODUTOS ADMIN
    elif query.data == "ver":
        produtos = database.listar_produtos()

        texto = "📦 Produtos cadastrados:\n\n"
        for p in produtos:
            texto += f"ID {p[0]} | {p[1]} - R${p[2]}\n"

        keyboard = [
            [InlineKeyboardButton("🔙 Voltar", callback_data="admin")]
        ]

        await query.message.edit_text(
            texto,
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # VOLTAR
    elif query.data == "voltar":
        await mostrar_menu_principal(update, context)


# ==========================
# MAIN
# ==========================

def main():
    database.criar_tabelas()

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(botoes))

    print("Bot rodando...")
    app.run_polling()


if __name__ == "__main__":
    main()