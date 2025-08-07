# INPI Magazine Downloader

Ferramenta Python para download automatizado de revistas do INPI (Instituto Nacional da Propriedade Industrial do Brasil).

## Descrição

Este projeto faz o download das últimas edições das revistas INPI em formato ZIP, extrai os conteúdos e organiza os arquivos por data de publicação. As revistas são publicadas semanalmente às terças-feiras.

## Funcionalidades

- Download automatizado de revistas INPI
- Extração automática dos arquivos ZIP
- Renomeação dos arquivos com número da revista e data
- Organização por data de publicação
- Relatório de downloads bem-sucedidos e falhas
- Limpeza automática dos arquivos ZIP após extração

## Requisitos

- Python 3.6+
- Bibliotecas listadas em `requirements.txt`

## Instalação

1. Clone este repositório:
```bash
git clone https://github.com/MiqueiasBrandaoDev/inpi-downloader.git
cd inpi-downloader
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

## Uso

Execute o script principal:

```bash
python inpi_downloader.py
```

### Configuração

No arquivo `inpi_downloader.py`, você pode ajustar os seguintes parâmetros:

- `latest_rm_number`: Número da revista mais recente
- `latest_date`: Data da revista mais recente (formato DD/MM/YYYY)
- `num_magazines`: Quantidade de revistas para download

### Estrutura dos Arquivos

Os arquivos são salvos na pasta `inpi_magazines/` com o seguinte formato:
- `RM{número}_{data}.{extensão}` - para arquivos
- `RM{número}_{data}/` - para diretórios

## Estrutura do Projeto

```
inpi-downloader/
├── inpi_downloader.py    # Script principal
├── requirements.txt      # Dependências Python
├── inpi_magazines/      # Pasta de output (criada automaticamente)
└── env/                 # Ambiente virtual (opcional)
```

## Como Funciona

1. **Cálculo de Datas**: Calcula as datas das últimas terças-feiras baseado na data de referência
2. **Download**: Faz download dos arquivos ZIP do site oficial do INPI
3. **Extração**: Extrai automaticamente os conteúdos dos arquivos ZIP
4. **Organização**: Renomeia e organiza os arquivos por data
5. **Limpeza**: Remove os arquivos ZIP após extração bem-sucedida

## URL Base

As revistas são baixadas do site oficial: `https://revistas.inpi.gov.br/txt/RM{número}.zip`

## Tratamento de Erros

O script inclui tratamento para:
- Erros de conexão de rede
- Arquivos ZIP corrompidos
- Erros de sistema de arquivos
- URLs inválidas

## Contribuição

Para contribuir com este projeto:

1. Faça um fork do repositório
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Crie um Pull Request

## Licença

Este projeto é de uso livre para fins educacionais e de pesquisa.

## Aviso Legal

Este projeto é destinado apenas para uso legítimo de acesso a informações públicas do INPI. Respeite os termos de uso do site oficial.
