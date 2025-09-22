#!/usr/bin/env python3
"""
Script de Build para AgriCalc Pro
Minifica e otimiza arquivos HTML, CSS e JavaScript para produção
"""

import os
import shutil
import rcssmin
import rjsmin
import htmlmin
from pathlib import Path

def create_build_directories():
    """Cria estrutura de diretórios para build"""
    build_dirs = [
        'build',
        'build/static',
        'build/static/css',
        'build/static/js'
    ]
    
    for dir_path in build_dirs:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
    
    print("✅ Estrutura de diretórios criada")

def minify_css():
    """Minifica arquivo CSS"""
    css_input = 'static/css/style.css'
    css_output = 'build/static/css/style.min.css'
    
    try:
        with open(css_input, 'r', encoding='utf-8') as f:
            css_content = f.read()
        
        # Minificar CSS
        minified_css = rcssmin.cssmin(css_content)
        
        with open(css_output, 'w', encoding='utf-8') as f:
            f.write(minified_css)
        
        original_size = len(css_content)
        minified_size = len(minified_css)
        reduction = ((original_size - minified_size) / original_size) * 100
        
        print(f"✅ CSS minificado: {original_size} → {minified_size} bytes ({reduction:.1f}% redução)")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao minificar CSS: {e}")
        return False

def minify_js():
    """Minifica arquivo JavaScript"""
    js_input = 'static/js/calculadora.js'
    js_output = 'build/static/js/calculadora.min.js'
    
    try:
        with open(js_input, 'r', encoding='utf-8') as f:
            js_content = f.read()
        
        # Minificar JavaScript
        minified_js = rjsmin.jsmin(js_content)
        
        with open(js_output, 'w', encoding='utf-8') as f:
            f.write(minified_js)
        
        original_size = len(js_content)
        minified_size = len(minified_js)
        reduction = ((original_size - minified_size) / original_size) * 100
        
        print(f"✅ JavaScript minificado: {original_size} → {minified_size} bytes ({reduction:.1f}% redução)")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao minificar JavaScript: {e}")
        return False

def minify_html():
    """Minifica e otimiza arquivo HTML"""
    html_input = 'index.html'
    html_output = 'build/index.html'
    
    try:
        with open(html_input, 'r', encoding='utf-8') as f:
            html_content = f.read()
        
        # Atualizar referências para arquivos minificados
        html_content = html_content.replace(
            'href="static/css/style.css"',
            'href="static/css/style.min.css"'
        )
        html_content = html_content.replace(
            'src="static/js/calculadora.js"',
            'src="static/js/calculadora.min.js"'
        )
        
        # Minificar HTML
        minified_html = htmlmin.minify(
            html_content,
            remove_comments=True,
            remove_empty_space=True,
            remove_all_empty_space=False,
            reduce_empty_attributes=True,
            reduce_boolean_attributes=True,
            remove_optional_attribute_quotes=False,
            convert_charrefs=True,
            keep_pre=True
        )
        
        with open(html_output, 'w', encoding='utf-8') as f:
            f.write(minified_html)
        
        original_size = len(html_content)
        minified_size = len(minified_html)
        reduction = ((original_size - minified_size) / original_size) * 100
        
        print(f"✅ HTML otimizado: {original_size} → {minified_size} bytes ({reduction:.1f}% redução)")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao otimizar HTML: {e}")
        return False

def copy_server_file():
    """Copia arquivo do servidor para build"""
    try:
        shutil.copy2('servidor.py', 'build/servidor.py')
        print("✅ Servidor copiado para build")
        return True
    except Exception as e:
        print(f"❌ Erro ao copiar servidor: {e}")
        return False

def show_build_summary():
    """Mostra resumo do build"""
    print("\n" + "="*50)
    print("🚀 BUILD CONCLUÍDO - AgriCalc Pro")
    print("="*50)
    print("\n📁 Arquivos criados em build/:")
    print("   • index.html (HTML otimizado)")
    print("   • static/css/style.min.css (CSS minificado)")
    print("   • static/js/calculadora.min.js (JS minificado)")
    print("   • servidor.py (servidor para teste)")
    print("\n💡 Para testar o build:")
    print("   cd build && python servidor.py")
    print("\n🎯 Build pronto para produção!")

def main():
    """Função principal do build"""
    print("🔧 Iniciando build do AgriCalc Pro...")
    print("-" * 40)
    
    # Criar diretórios
    create_build_directories()
    
    # Processar arquivos
    css_ok = minify_css()
    js_ok = minify_js()
    html_ok = minify_html()
    server_ok = copy_server_file()
    
    # Verificar se tudo foi bem-sucedido
    if all([css_ok, js_ok, html_ok, server_ok]):
        show_build_summary()
        return True
    else:
        print("\n❌ Build falhou. Verifique os erros acima.")
        return False

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)