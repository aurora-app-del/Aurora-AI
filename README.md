# Aurora Android

Projeto da Aurora com interface Kivy e assistente de IA em **main.py**.

## Gerar o APK pelo GitHub Actions

1. Abra a aba **Actions** do repositório.
2. Selecione **Build Aurora APK**.
3. Toque em **Run workflow** para iniciar uma compilação manual.
4. Aguarde a execução terminar.
5. Abra a execução concluída e baixe o artefato **Aurora-APK**.
6. Extraia o arquivo `.apk` e instale no Android.

O workflow usa uma máquina Linux do GitHub para executar Buildozer e gerar o APK. O celular não precisa instalar Android SDK/NDK.

## Dependências do aplicativo

As bibliotecas Python usadas pelo aplicativo são declaradas em `buildozer.spec`. Atualmente, o projeto usa Kivy, PyJNIus e Requests.
