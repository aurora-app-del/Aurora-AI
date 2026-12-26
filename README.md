# Aurora Android

Projeto da Aurora com interface Kivy e assistente de IA usando **NVIDIA NIM**.

## Provedor de IA

- Endpoint: `https://integrate.api.nvidia.com/v1/chat/completions`
- Modelo padrão: `nvidia/nemotron-3.5-lightning-30b-a3b`
- Protocolo: Chat Completions compatível com OpenAI.
- A chave NVIDIA é digitada em **Config**, fica apenas na memória durante a sessão e não é gravada no `config.json`.
- Configurações antigas com identificadores Claude são migradas automaticamente para o modelo NVIDIA padrão.

A NVIDIA disponibiliza endpoints de avaliação gratuitos para prototipagem, sujeitos a limites que variam por modelo e tráfego. Confira os limites e as condições no catálogo NVIDIA. Não é uso ilimitado nem uma garantia de disponibilidade.

**Privacidade:** no catálogo de avaliação, a NVIDIA informa que entradas e saídas podem ser registradas para operar e melhorar os serviços. Evite enviar dados pessoais, senhas ou informações confidenciais.

## Gerar o APK pelo GitHub Actions

1. Abra a aba **Actions** do repositório.
2. Selecione **Build Aurora APK**.
3. Use **Run workflow** para iniciar uma compilação manual, ou abra um Pull Request para executar a validação automaticamente.
4. Aguarde a execução terminar.
5. Abra a execução concluída e baixe o artefato **Aurora-APK**.
6. Extraia o arquivo `.apk` e instale no Android.

O workflow valida alterações em Pull Requests para `main`, em pushes para `main` e em branches `fix/**`. A compilação usa Ubuntu 22.04, Java 17, Buildozer 1.5.0, Cython 0.29.34 e Android API 34.

## Dependências do aplicativo

As bibliotecas Python usadas pelo aplicativo são declaradas em `buildozer.spec`: Python, Kivy, PyJNIus e Requests. A plataforma Android configurada é API 34, com API mínima 24.

## Segurança da chave

Nunca coloque a chave NVIDIA no código, em arquivos do repositório ou em mensagens públicas. A Aurora pede a chave dentro do app e mantém o valor somente na memória da sessão. Ao fechar completamente o aplicativo, será necessário digitá-la novamente.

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
