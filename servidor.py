#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Servidor web simples para a aplicação de simulação de engorda de gado
"""

import http.server
import socketserver
import os
import webbrowser
from urllib.parse import urlparse

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Handler customizado para servir arquivos estáticos"""
    
    def end_headers(self):
        # Adicionar headers para evitar cache
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()
    
    def do_GET(self):
        # Se a requisição for para a raiz, servir index.html
        if self.path == '/':
            self.path = '/index.html'
        
        return super().do_GET()
    
    def log_message(self, format, *args):
        # Log personalizado mais limpo
        print(f"[SERVIDOR] {format % args}")

def iniciar_servidor(porta=5000):
    """Inicia o servidor web na porta especificada"""
    
    print("🌐 Iniciando servidor de simulação de engorda de gado...")
    print(f"📂 Diretório: {os.getcwd()}")
    print(f"🚀 Porta: {porta}")
    print("=" * 50)
    
    try:
        with socketserver.TCPServer(("0.0.0.0", porta), CustomHTTPRequestHandler) as httpd:
            print(f"✅ Servidor rodando em http://0.0.0.0:{porta}")
            print(f"🌍 Acesse: http://localhost:{porta}")
            print("=" * 50)
            print("📊 AgriCalc Pro - Simulação de Engorda de Gado")
            print("💡 Pressione Ctrl+C para parar o servidor")
            print("=" * 50)
            
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n🛑 Servidor interrompido pelo usuário")
    except OSError as e:
        if e.errno == 98:  # Address already in use
            print(f"❌ Erro: Porta {porta} já está em uso")
            print("💡 Tente usar uma porta diferente ou pare o processo que está usando esta porta")
        else:
            print(f"❌ Erro ao iniciar servidor: {e}")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")

if __name__ == "__main__":
    iniciar_servidor()