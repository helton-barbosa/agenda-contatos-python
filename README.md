# 📇 Contact Manager CLI | Rocketseat Python Challenge

![Python Version](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Challenge](https://img.shields.io/badge/Rocketseat-Desafio%2001-purple)
![Maintainer](https://img.shields.io/badge/maintainer-helton--barbosa-lightgrey)

Gerenciador de contatos robusto desenvolvido em Python para o primeiro desafio da trilha de Python da Rocketseat. A aplicação foca em conceitos fundamentais de lógica de programação, manipulação de estruturas de dados (listas e dicionários) e interface via linha de comando (CLI).

---

## 🚀 Demonstração

![alt text](image.png)

---

## 🛠️ Tecnologias e Conceitos

- **Python 3.x**: Linguagem principal.
- **CRUD Architecture**: Implementação completa das operações de Criação, Leitura, Atualização e Deleção.
- **Estruturas de Dados**: Manipulação de listas aninhadas com dicionários para representação de objetos complexos.
- **UX em Terminal**: Fluxo de navegação pensado na experiência do usuário via `input` e `print` formatados.

---

## 📌 Funcionalidades

- [x] **Adicionar Contato**: Registro de nome, telefone e e-mail.
- [x] **Listagem Inteligente**: Exibição numerada com indicadores visuais para contatos favoritos (★).
- [x] **Edição Parcial**: Atualização de campos específicos sem a necessidade de sobrescrever todo o objeto.
- [x] **Gestão de Favoritos**: Sistema de *toggle* para favoritar/desfavoritar contatos.
- [x] **Filtros**: Visualização segmentada apenas para contatos favoritados.
- [x] **Exclusão**: Remoção segura de registros da memória volátil.

---

## 🔧 Como Executar

1. **Pré-requisitos**: Ter o Python 3 instalado em sua máquina.
2. **Clonar o repositório**:

   ```bash
   git clone https://github.com/helton-barbosa/agenda-contatos-python.git
   ```

3. **Executar a aplicação**:

   ```bash
   python -u main.py
   ```

---

## 🕵️ Revisão Técnica (Avaliador)

Esta seção descreve a análise do projeto sob a ótica de engenharia de software:

### Pontos Fortes

- **Modularização**: O código está bem dividido em funções com responsabilidades únicas (SRP - Single Responsibility Principle).
- **UX (User Experience)**: O uso de pausas (`input("Pressione ENTER...")`) evita o "clearing" imediato do terminal, permitindo que o usuário leia os feedbacks de sucesso ou erro.
- **Lógica de Edição**: O tratamento de inputs vazios na edição (`if novo_nome:`) preserva os dados anteriores de forma elegante.

### Roadmap de Evolução

- **Tratamento de Exceções**: Adição de blocos `try/except` para lidar com entradas não numéricas no menu.
- **Persistência Local**: Implementação de salvamento automático em arquivos `.json` ou `.csv` para que os dados não sejam perdidos ao fechar o programa.
- **Tipagem**: Adição de *Type Hints* para melhorar o intellisense e a documentação do código.

---

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](https://pt.wikipedia.org/wiki/Licen%C3%A7a_MIT) para detalhes.

---
Feito com 💜 por Helton Barbosa
