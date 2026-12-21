import hmac
import hashlib
import sqlite3
from contextlib import closing


def verificar_senha(senha_fornecida: str, hash_armazenado: str) -> bool:
    """
    Espera o formato: salt_hex:hash_hex gerado com hashlib.scrypt.
    """
    try:
        salt_hex, expected_hex = hash_armazenado.split(":")
        salt = bytes.fromhex(salt_hex)
        expected_hash = bytes.fromhex(expected_hex)
    except ValueError:
        return False

    derived_hash = hashlib.scrypt(
        senha_fornecida.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
    )
    return hmac.compare_digest(derived_hash, expected_hash)


def fazer_login(usuario: str, senha: str) -> str:
    if not usuario or not senha:
        return "Acesso Negado."

    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        with closing(conexao.cursor()) as cursor:
            cursor.execute(
                "SELECT password_hash FROM usuarios WHERE username = ?",
                (usuario,),
            )
            resultado = cursor.fetchone()

    if resultado and verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."