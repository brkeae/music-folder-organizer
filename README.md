# 🎵 Music Folder Organizer

Organize automaticamente suas pastas de álbuns musicais com nomenclatura padronizada: **Artista - Ano - Álbum**.

Um organizador inteligente que busca informações faltantes automaticamente usando a API do MusicBrainz.

## ✨ Funcionalidades

- 🎯 **Detecção Inteligente**: Extrai automaticamente artista, ano e álbum dos nomes existentes
- 🌐 **Busca Online**: Pesquisa anos faltantes via MusicBrainz API (sem necessidade de API key)
- 🛡️ **Modo Seguro**: Simula mudanças antes de executar (dry-run por padrão)
- 🎨 **Interface Colorida**: Output formatado com cores para melhor visualização
- 📊 **Relatório Detalhado**: Informações completas sobre cada operação
- ⚙️ **Configurável**: Suporte a variáveis de ambiente e argumentos CLI

## 🚀 Instalação

```bash
# Clone o repositório
git clone https://github.com/yourusername/music-folder-organizer.git
cd music-folder-organizer

# Instale as dependências
pip install -r requirements.txt
```

## 📖 Como Usar

### Uso Básico

```bash
# Simular organização (modo seguro)
python main.py /caminho/para/suas/musicas

# Executar organização de fato
python main.py /caminho/para/suas/musicas --execute
```

### Opções Avançadas

```bash
# Desativar busca online de anos
python main.py /caminho/para/musicas --no-online

# Desativar cores no output
python main.py /caminho/para/musicas --no-colors

# Ajustar nível de log
python main.py /caminho/para/musicas --log-level DEBUG
```

### Configuração via Variáveis de Ambiente

Crie um arquivo `.env` baseado no `.env.example`:

```bash
cp .env.example .env
```

Edite as variáveis conforme necessário:

```env
MUSIC_BASE_PATH=/caminho/para/suas/musicas
SEARCH_ONLINE=true
USE_COLORS=true
LOG_LEVEL=INFO
```

## 🏗️ Arquitetura

O projeto segue princípios de Clean Architecture e Clean Code:

```
music-folder-organizer/
├── main.py              # Ponto de entrada da aplicação
├── src/
│   ├── config.py        # Configurações centralizadas
│   ├── orchestrator.py  # Orquestrador principal
│   ├── exceptions.py    # Exceções customizadas
│   ├── core/           # Lógica de negócio
│   │   ├── folder_parser.py   # Parser de nomes de pastas
│   │   └── folder_renamer.py  # Gerenciador de renomeação
│   ├── services/       # Serviços externos
│   │   └── musicbrainz_service.py  # Cliente API MusicBrainz
│   └── utils/          # Utilitários
│       ├── display.py      # Formatação de output
│       ├── logger.py       # Configuração de logs
│       └── validators.py   # Validações
```

## 📋 Requisitos

- Python 3.6+
- requests >= 2.31.0

## 🔧 Desenvolvimento

### Estrutura Modular

- **Core**: Lógica de negócio isolada e testável
- **Services**: Integrações com APIs externas
- **Utils**: Funções auxiliares reutilizáveis
- **Config**: Configurações centralizadas
- **Orchestrator**: Coordenação entre componentes

### Boas Práticas

- ✅ Separação de responsabilidades
- ✅ Tratamento de erros robusto
- ✅ Logging estruturado
- ✅ Type hints para melhor manutenibilidade
- ✅ Docstrings em todos os módulos

## 🤝 Contribuindo

Contribuições são muito bem-vindas! Por favor:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Add: Nova funcionalidade'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 🙏 Agradecimentos

- [MusicBrainz](https://musicbrainz.org/) pela excelente API gratuita
- Comunidade open source pelas inspirações
