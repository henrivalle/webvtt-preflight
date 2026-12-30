# WebVTT Preflight

[English](README.md)

Use a ferramenta para checar horários, ordem, duração e identificadores em legendas WebVTT. O relatório informa a linha e o tipo de problema. Sobreposições são permitidas. Para conferir o texto e a sincronia, revise a legenda junto ao vídeo.

Na raiz do repositório, use Python 3.9 ou posterior.

```bash
python3 -m webvtt_preflight examples/captions.vtt
```

## Sobreposição e ordem de início

Execute os exemplos separadamente na raiz do repositório:

```bash
python3 -m webvtt_preflight examples/overlap.vtt
python3 -m webvtt_preflight examples/out-of-order.vtt
```

- [Sobreposição](examples/overlap.vtt): a segunda legenda começa aos 2 s,
  depois do início da primeira (1 s), mas antes do fim dela (4 s).
  A saída é `[]` e o código de saída é **0**.
- [Fora de ordem](examples/out-of-order.vtt): só o início da segunda legenda
  muda para 0,5 s, antes do início da primeira. O resultado é
  `[{"line": 6, "code": "out_of_order"}]` e o código de saída é **1**.
  A linha 6 contém os tempos da segunda legenda, contando o cabeçalho e
  as linhas em branco.

[Como contribuir](CONTRIBUTING.md) · [Licença MIT](LICENSE)
