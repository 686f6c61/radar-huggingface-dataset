# UmarML/loudkey

## Resumen

LoudKey es una aplicación de dictado por voz push-to-talk para Windows que transcribe en local sobre CPU y escribe el texto directamente en la ventana con foco. No es un modelo entrenado por su autor: es un front end en Rust, con licencia Apache-2.0, que integra el sistema de reconocimiento de voz TinyASR de Telegram (modelos Zipformer cuantizados a INT4, 37 MB para inglés) y lo empaqueta con una GUI, atajos de teclado y utilidades de consola. El repositorio de Hugging Face (ID `UmarML/loudkey`, autor `UmarML`) aloja la distribución y el build de Windows; el código fuente está en GitHub.

El problema que resuelve es el de la dictadura de escritura diaria sin depender de la nube: mantiene pulsada una tecla (por defecto Right Ctrl), habla, suelta y el texto se inyecta en el campo activo, con un consumo en torno a 65 MB de RAM. Su relevancia radica en la huella: reconocimiento en tiempo real con modelos Zipformer INT4 de 37 MB que se pueden dejar funcionando todo el día en un equipo Windows.

Etiquetas del repo: `speech-to-text`, `dictation`, `push-to-talk`, `rust`, `windows`, `tinyasr`, idioma `en`, licencia `apache-2.0`. Fecha de creación y actualización: 30 de diciembre de 2026. Descargas: 0; likes: 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Front end en Rust sobre el reconocedor TinyASR (modelos Zipformer cuantizados a INT4) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de audio gestionadas por el reconocedor; `--max-secs 60` en la CLI) |
| Tipos de cuantizacion | INT4 (según la model card, para los modelos Zipformer de TinyASR) |
| Idiomas soportados | Inglés documentado en el repo (`en`); packs adicionales de TinyASR para am, ar, fa, fr-de, he, hi-mr-ur, ja, ko, nl-sv-no-da-is-af, pl-cs-sk, ta-te-kn-ml, th, tr-az, vi, yue, entre otros |
| Licencia | Apache-2.0 (front end); el reconocedor TinyASR se incluye en `third_party/tinyasr` |
| Formato de pesos | No disponible (packs `.tzf` descargados por `get_model.cmd`; el build de Windows se distribuye como `loudkey-0.1.0-windows-x64.zip`) |

## Arquitectura y entrenamiento

LoudKey es una aplicación de escritorio, no un modelo de lenguaje generativo: la parte de reconocimiento procede de TinyASR de Telegram, con modelos Zipformer cuantizados a INT4 (37 MB para el pack inglés) pensados para ejecución local en CPU. El autor declara que el reconocedor está incluido en el repositorio bajo `third_party/tinyasr` en lugar de descargarse como dependencia, porque el historial git upstream contiene blobs de modelos de unos 900 MB.

El front end está escrito en Rust y se compila con `cargo build --release` (toolchain MSVC) generando `bin\loudkey.exe`. La interfaz gráfica (`gui.cmd`) muestra un indicador de estado (listo, escuchando, transcribiendo), selector de hotkey, casillas de configuración y un cuadro con la salida; al cerrarse se oculta a la bandeja del sistema y sigue escuchando. Los modelos no se versionan en git: se colocan en `models\` o en la ruta indicada por `LOUDKEY_MODELS` o `--models DIR`, y se descargan con `scripts\get_model.cmd`. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, ya que el autor no entrena el reconocedor.

## Capacidades

- Transcription de voz en tiempo real a texto en local, en CPU, con un consumo en torno a 65 MB de RAM.
- Modo push-to-talk: mantener pulsada una tecla (Right Ctrl por defecto; también `lctrl`, `ralt`, `lalt`, `rwin`, `lwin`, `apps`, `caps`, `insert`, `pause`, `scroll`, `f1`–`f12`), hablar y soltar; el texto se inyecta en la ventana que tenga el foco.
- Umbral de pulsación mínima (`--min-hold 300` ms por defecto) para no interferir con el uso normal de la tecla.
- Modos de salida: escritura directa, portapapeles (`--clip`), pegado automático con Ctrl+V y restauración del portapapeles (`--paste`), y tecla Enter al final (`--enter`) para chats.
- Modo consola: `talk.cmd`, `dictate.cmd` (dictado continuo hacia consola, se detiene con Enter), `transcribe.cmd` para ficheros de audio/vídeo (con conversión previa con ffmpeg y salida `--txt` o `--srt`).
- Ajustes de decodificación y recursos: `--beam 4` o `1`, `--low-cpu`, `--delay`, `--tail`, `--max-secs`, beep (`--beep`), `--no-clip`, `--context` para sesgar vocabulario (por ejemplo, nombres propios) y `--lang` explícito.
- Gestión de idiomas: el idioma no se adivina; un mismo pack puede cubrir varios idiomas (por ejemplo, `en-es-it-pt.tzf`).
- Integración con el sistema: icono en la bandeja del sistema, opción `--NoStart` para la carpeta de inicio, y diagnóstico de dispositivos de audio con `bin\loudkey.exe devices`.
- Selección de idioma en la CLI, con soporte para los packs publicados de TinyASR en Hugging Face (am, ar, fa, fr-de, he, hi-mr-ur, ja, ko, nl-sv-no-da-is-af, pl-cs-sk, ta-te-kn-ml, th, tr-az, vi, yue, entre otros).

## Casos de uso

- Dictado en el puesto de trabajo: escribir correos, documentación o mensajes manteniendo pulsada Right Ctrl. El texto se inyecta en el campo activo al soltar y el uso de RAM (unos 65 MB) permite dejarlo corriendo toda la jornada.
- Rellenado de formularios y herramientas internas: en campos que ignora la inyección de texto se usa `--paste` (envía Ctrl+V y restaura el portapapeles) o `--clip` para pegar manualmente, lo que cubre aplicaciones web protegidas.
- Asistentes de chat y mensajería: con `--enter` la transcripción se envía automáticamente al pulsar Enter, útil en clientes de correo o mensajería habituales.
- Transcripción de reuniones o notas de voz: `transcribe.cmd` procesa ficheros de vídeo o audio (`mp4`, `mp3`, `mkv`) a texto o a subtítulos `.srt`, convirtiendo previamente a WAV con ffmpeg.
- Accesibilidad y reducción de teclado: usuarios con limitaciones motoras pueden sustituir la escritura por dictado en Windows 11 con un hotkey y bajo consumo de recursos.
- Flujos de trabajo con vocabulario específico: el parámetro `--context` (por ejemplo, términos técnicos) sesga el reconocimiento hacia nombres propios y jerga que de otro modo aparecerían distorsionados.
- Dictado multiidioma: seleccionando el pack correspondiente (`get_model.cmd` con el idioma y `--lang` en la CLI) se puede usar el mismo front end para transcripciones en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la página de benchmarks de TinyASR (<https://dkaraush.github.io/tinyasr/benchmark.html>) para las cifras de precisión. Como datos de consumo declarados: 37 MB para el pack inglés, aproximadamente 65 MB de RAM en ejecución y una elevada tasa de tiempo de proceso sin GPU; no hay cifras de latencia ni throughput publicadas en esta ficha.

## Requisitos de hardware

- CPU: el dictado se ejecuta en local sobre CPU; no se requiere GPU.
- RAM: en torno a 65 MB declarados por el autor para el proceso de dictado; el pack inglés ocupa 37 MB. No hay desglose por idioma ni por modelo.
- GPU recomendadas: no aplica; la model card indica explícitamente ejecución en CPU.
- Compatibilidad con GPU de consumo: no relevante.
- Sistema operativo: Windows (`loudkey-0.1.0-windows-x64.zip`); se menciona Windows 11 en la model card.
- Opciones de despliegue: build de Windows distribuido en la pestaña Files de Hugging Face, compilación desde fuente con Rust y MSVC (`rustup`), ejecución mediante `gui.cmd`, `talk.cmd`, `dictate.cmd` y `transcribe.cmd`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no procede para este tipo de aplicación).
- Dependencias: `ffmpeg` solo para `transcribe.cmd` (conversión de mp3/mp4/mkv a WAV); modelos descargados con `scripts\get_model.cmd` en `models\`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | LoudKey (con TinyASR) | Whisper (streaming/variantes) | Dictado nativo de Windows |
|---|---|---|---|
| Tipo | Aplicación de dictado push-to-talk local | Modelo ASR genérico | Función integrada del sistema |
| Tamaño del pack | 37 MB (inglés, INT4) | Depende de la variante | No aplica |
| Ejecución en GPU | No, CPU | GPU opcional o CPU | No aplica |
| Idiomas | Inglés en este repo; packs TinyASR adicionales | Multilingüe | Según sistema |
| Licencia | Apache-2.0 (front end) | MIT (según variante) | Propietaria |
| Integración con escritorio | Inyección de texto, atajos, bandeja | Requiere envoltorio | Nativa |
| Distribución | ZIP de Windows y código en GitHub | Pesos y multiple toolkits | Incluida en Windows |

Nota: las cifras de rendimiento relativas entre estos sistemas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El texto se inyecta en la ventana que tenga el foco al soltar la tecla: hay que hacer clic antes en el campo o usar `--clip`.
- Los campos que ignoran la inyección de texto requieren `--paste`.
- Si la aplicación destino se ejecuta con privilegios elevados, LoudKey necesita una consola elevada; el autor propone `bin\loudkey.exe talk --demo "check"` para diagnosticar.
- Problemas de audio: conviene comprobar `bin\loudkey.exe devices`, los permisos de micrófono de Windows, el silencio del dispositivo y si otra aplicación ocupa el micrófono (solo una herramienta de dictado puede usarlo a la vez).
- Los números se transcriben como palabras y los nombres propios poco comunes requieren `--context`; en habitaciones muy silenciosas puede aparecer alguna palabra parasitaria con `--beam 4`.
- El idioma nunca se adivina: hay que indicar `--lang` y disponer del pack adecuado.
- El repositorio de Hugging Face tiene 0 descargas y 1 like en el momento de la consulta; el proyecto está en fase 0.1.0 según el nombre del ZIP. No hay pipeline declarado.
- Licencia: Apache-2.0 para el front end; el reconocedor TinyASR y los modelos incluidos tienen su propia procedencia y licencia (conviene revisar `third_party/tinyasr` y los pesos de TinyASR antes de redistribuir). El glifo de micrófono procede de Fluent UI System Icons (MIT, Microsoft), con atribución en `assets/ATTRIBUTION.md`.
- No se documentan sesgos ni tasas de alucinación del reconocedor; no hay benchmarks propios en el repo.

## Enlaces

- Hugging Face: <https://huggingface.co/UmarML/loudkey>
- Repositorio en GitHub: <https://github.com/umarmuzammil/loudkey>
- TinyASR (repositorio): <https://github.com/dkaraush/tinyasr>
- Benchmarks de TinyASR: <https://dkaraush.github.io/tinyasr/benchmark.html>
- Packs de modelos de TinyASR: <https://huggingface.co/TelegramMessenger/TinyASR/tree/main/models>
- Fluent UI System Icons: <https://github.com/microsoft/fluentui-system-icons>
- Rustup (toolchain): <https://rustup.rs>
