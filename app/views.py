from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def produto(request, categoria, nome):
    categoria_formatada = categoria.replace('-', ' ').title()
    nome_formatado = nome.replace('-', ' ').title()
    
    return HttpResponse(f"Produto: {nome_formatado} | Categoria: {categoria_formatada}")
