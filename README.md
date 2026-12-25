# Aurora Android

Projeto da Aurora com interface Kivy e assistente de IA da Anthropic em **main.py**.

## Gerar o APK pelo GitHub Actions

1. Abra a aba **Actions** do repositório.
2. Selecione **Build Aurora APK**.
3. Use **Run workflow** para iniciar uma compilação manual, ou abra um Pull Request para executar a validação automaticamente.
4. Aguarde a execução terminar.
5. Abra a execução concluída e baixe o artefato **Aurora-APK**.
6. Extraia o arquivo `.apk` e instale no Android.

O workflow valida alterações em Pull Requests para `main`, em pushes para `main` e em branches `fix/**`. A compilação usa Ubuntu 22.04, Java 17, Buildozer 1.5.0, Cython 0.29.34 e python-for-android na branch `master`, com Python 3.12 suportado por essa linha.

## Dependências do aplicativo

As bibliotecas Python usadas pelo aplicativo são declaradas em `buildozer.spec`: Python, Kivy, PyJNIus e Requests. A plataforma Android configurada é API 34, com API mínima 23.

## Chave da API

Por segurança, a chave da API é mantida somente na memória durante a sessão atual e não é gravada em `config.json`. Se o Android encerrar o processo ou o aplicativo for aberto novamente, será necessário inserir a chave outra vez em **Config**. Personalidade e modelo continuam salvos.

## Comandos locais

- `/lembrar texto`: salva uma memória.
- `/memoria`: lista memórias.
- `/esquecer N`: apaga uma memória existente.
- `/nota texto`: salva uma nota.
- `/notas`: lista notas.
- `/tarefa texto`: cria uma tarefa.
- `/tarefas`: lista tarefas abertas.
- `/feito N`: conclui uma tarefa aberta existente.
- `/limpar`: apaga o histórico e limpa as mensagens da tela; memórias, notas e tarefas permanecem.
