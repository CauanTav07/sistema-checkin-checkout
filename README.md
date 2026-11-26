# Sistema de check-in e check-out

Projeto simples em Python para demonstrar testes automatizados e Integração Contínua (CI).

## Executar o programa

```bash
python sistema.py
```

## Instalar ferramentas

```bash
python -m pip install pytest build
```

## Testar

```bash
python -m pytest -v
```

## Gerar o pacote (build)

```bash
python -m build
```

O GitHub Actions executa testes e build automaticamente após um `push` no GitHub. As execuções ficam na aba **Actions** do repositório.

Os registros ficam somente na memória enquanto o programa está aberto.
