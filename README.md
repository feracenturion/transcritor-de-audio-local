# 🎙️ Transcritor de Áudio Local

<div align="center">
  <h3 style="color: #82c91e;">🎉 Projeto: Transcrição de áudio offline com interface GUI</h3>
  <p style="color: #60a5fa;">Python + CustomTkinter + Whisper</p>
</div>

## 🌟 Objetivo

Este projeto é uma aplicação de desktop simples para transcrever arquivos de áudio (`.mp3`, `.wav`, `.m4a`) localmente no seu computador usando o modelo `whisper` da OpenAI (modelo `base`).

- ✅ Suporte a seleção de arquivo via GUI
- ✅ Transcrição assíncrona (thread) para não travar a interface
- ✅ Exibição do texto transcrito na tela
- ✅ Salvamento em arquivo `.txt` com nome único para evitar sobrescrita

## 🧩 Tecnologias usadas

- Python 3.9+ (recomendado 3.11)
- `customtkinter`
- `tkinter`
- `whisper`
- `torch`

## 🚀 Como usar (com venv local no Windows)

1. Clone ou baixe este repositório:

```bash
git clone https://github.com/seu-usuario/transcritor-de-audio-local.git
cd transcritor-de-audio-local
```

2. Crie e ative um ambiente virtual Python local:

```bash
python -m venv venv
venv\Scripts\activate
```

- Se você estiver no PowerShell, use:

```powershell
venv\Scripts\Activate.ps1
```

- Se você estiver no CMD, use:

```cmd
venv\Scripts\activate.bat
```

3. Verifique que o venv está ativo:

```bash
python -V
where python
```

4. Instale dependências:

```bash
pip install -r requirements.txt
```

5. Execute a aplicação:

```bash
python app.py
```

6. Na janela:
- Clique em **Selecionar Áudio** 📁
- Escolha um arquivo `.mp3`, `.wav` ou `.m4a`
- Clique em **Transcrever** 🎧
- Aguarde a mensagem de sucesso e veja o texto no painel

7. Encerrando o venv:

```bash
deactivate
```

## 📂 Arquivos gerados

- O texto transcrito é salvo em um arquivo `.txt` no mesmo diretório do áudio, com timestamp unico, ex: `audio_20260326_151234.txt`

## 🛠️ Configurações e melhorias possíveis

- 📌 Alterar o modelo Whisper para `small`, `medium`, `large` no `app.py` (`whisper.load_model("base")`)
- 📌 Adicionar botão de `Salvar como` para destino customizado
- 📌 Exportar para `.srt` ou `.vtt`
- 📌 Suportar múltiplos arquivos em batch

## 💡 Observações importantes

- O modelo Whisper carrega em memória e pode levar alguns segundos a minutos dependendo do hardware.
- Se ocorrer erro por falta de CUDA, ele usa CPU e será mais lento.

## 🎯 To-do (opcional)

- [ ] Suporte a pastas inteiras
- [ ] Barra de progresso
- [ ] Multi-thread para vários arquivos de uma vez

---

<p style="color: #f76707;">📝 Dica: se quiser, adicione tradução automática no fluxo de resultados.</p>
