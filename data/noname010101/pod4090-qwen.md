# Noname010101/pod4090-qwen

## Resumen

`pod4090-qwen` no es un modelo de lenguaje en el sentido estricto, sino un repositorio de empaquetado (bundle) publicado por el usuario Noname010101 que contiene los scripts de arranque y las dependencias necesarias para desplegar un pod de agente basado en Qwen sobre RunPod con una GPU RTX A5000. El paquete descarga y orquesta tres componentes de terceros: un modelo Qwen en formato GGUF (procedente de `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF`), un modelo de reconocimiento de voz `faster-whisper-large-v3-turbo` (procedente de `mobiuslabsgmbh`) y una componente de voz llamada OmniVoice (procedente de `Noname010101/avtr1-live`).

El problema que resuelve es la reproducibilidad del entorno: el autor publica un método de arranque en un solo comando (descarga de un archivo `qwen-boot.tar.zst`, extracción en `/` y ejecución de `/workspace/boot/pod_boot.sh`) con instrucciones y variables de entorno (`PUBLIC_KEY`, `UPLOAD_PASSWORD`, `PODBASE`, `PARTS`), junto con una página de subida HTTP en el puerto 7840 que recibe archivos en `/workspace/agent/inbox`. Es relevante para desarrolladores que quieran replicar un agente conversacional con búsqueda web y capacidades de voz con un procedimiento mínimo de configuración.

El repositorio en Hugging Face tiene 0.0 GB en fecha de creación 2026-12-26T16:16:41.000Z, última actualización 2026-12-26T16:25:07.000Z, licencia no disponible, idiomas no disponibles y pipeline no disponible. Los pesos de los modelos no están alojados en este repositorio; son descargados en tiempo de ejecución desde sus repositorios públicos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de arranque/despliegue. Componente Qwen descargada de `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF` (sufijo A3B sugiere arquitectura MoE, no confirmado en la información disponible) |
| Parametros totales | No disponible (el repositorio pesa 0.0 GB; los modelos se descargan externamente; el nombre del componente Qwen indica 35B, no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el componente Qwen se sirve en formato GGUF) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica: el repositorio contiene scripts y un archivo `qwen-boot.tar.zst`; los modelos externos se sirven en GGUF y en otros formatos no especificados |

## Arquitectura y entrenamiento

Este repositorio no contiene pesos ni proceso de entrenamiento propio. Es un bundle de infraestructura: define una imagen Docker (`runpod/pytorch:2.8.0-py3.11-cuda12.8.1-cudnn-devel-ubuntu22.04`), una GPU objetivo (RTX A5000), un disco de contenedor de 150 GB, puertos expuestos (`22/tcp`, `7840/http`, `7841/http`) y variables de entorno (`PUBLIC_KEY`, `UPLOAD_PASSWORD`, `PODBASE`, `PARTS`). El procedimiento de instalación ejecuta `pod_boot.sh`, que a su vez descarga las partes indicadas en `PARTS` desde la URL base `PODBASE`.

Los componentes descargados son: un modelo Qwen en GGUF de `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF` (el nombre indica 35B de parámetros y sufijo A3B compatible con MoE, aunque no hay confirmación), un modelo de reconocimiento de voz `faster-whisper-large-v3-turbo` de `mobiuslabsgmbh` y la componente OmniVoice de `Noname010101/avtr1-live`. El arranque expone dos comandos principales: `qwen` (agente Qwen con búsqueda y componente Pi) y `omnivoice` (OmniVoice con página web en el puerto 7841); cada uno detiene al otro antes de iniciar. La página de subida del puerto 7840 arranca siempre, con usuario por defecto `radu` y contraseña por defecto `password` (sobrescribible con `UPLOAD_PASSWORD`), y sirve `/workspace/agent`, dejando los archivos subidos en `/workspace/agent/inbox`.

Como innovaciones técnicas del empaquetado: arranque idempotente mediante `qwen-boot.tar.zst` extraído sobre `/` con `zstd -dc | tar -xf`, sistema de partes extensibles mediante `ADD_A_PART.md` en `/workspace/boot`, y un flujo de voz que utiliza `voice_ref.wav` y `voice_ref.txt` subidos por la página de subida para seleccionar una voz de referencia en la siguiente petición, cayendo a la voz por defecto si no existen.

## Capacidades

- Reproducibilidad del despliegue: creación de un pod RunPod con imagen, GPU, disco, puertos y variables de entorno especificados en la model card.
- Descarga automática de componentes externos (modelo Qwen GGUF, `faster-whisper-large-v3-turbo`, OmniVoice) desde sus repositorios públicos.
- Arranque de un agente Qwen con búsqueda y componente Pi mediante el comando `qwen`.
- Arranque de OmniVoice con interfaz web en el puerto 7841 mediante el comando `omnivoice`.
- Página de subida de archivos en el puerto 7840 con autenticación básica configurable (`UPLOAD_PASSWORD`) y directorio de destino `/workspace/agent/inbox`.
- Gestión de voz de referencia mediante archivos `voice_ref.wav` y `voice_ref.txt` subidos por la página de subida.
- Extensibilidad mediante partes con un documento `ADD_A_PART.md` en `/workspace/boot`.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling ni razonamiento del agente Qwen dentro de la información disponible.

## Casos de uso

- Replicar un entorno de agente conversacional en RunPod: ejecutando los cuatro comandos de la model card se obtiene un pod desde el cual se lanza el agente Qwen con búsqueda web, útil para equipos que necesitan un entorno reproducible sin configurar manualmente CUDA, dependencias y modelos.
- Prototipado de asistentes con voz: al subir `voice_ref.wav` y `voice_ref.txt` por la página del puerto 7840, OmniVoice utiliza esa voz de referencia en la siguiente petición y expone la interfaz web en el puerto 7841; adecuado para pruebas de clonación o selección de voz.
- Reconocimiento de voz con Whisper: el paquete descarga `faster-whisper-large-v3-turbo` de `mobiuslabsgmbh`, por lo que tras el arranque se dispone de un modelo de transcripción rápida y de mayor tamaño que las variantes compactas, adecuado para pipelines de transcripción en una RTX A5000.
- Recepción de artefactos externos en el pod: la página del puerto 7840 guarda las subidas en `/workspace/agent/inbox`, lo que permite disponer de un punto de entrada HTTP autenticado para entregar archivos al agente o a los modelos de voz.
- Evaluación comparativa de modelos sin censura: el componente Qwen es la variante `Uncensored-Heretic-v3` en GGUF de 35B, lo que permite evaluar comportamiento con peso de 35B en una GPU de gama profesionales (A5000) sin incluir los pesos en el repositorio.
- Extensión del entorno con nuevos componentes: el mecanismo de partes documentado en `ADD_A_PART.md` permite añadir más componentes al arranque sin modificar `pod_boot.sh`, útil para equipos que necesitan un entorno configurado con varias utilidades.
- Banco de pruebas con nombres de variables controlados: las variables `PODBASE` y `PARTS` permiten apuntar a un espejo propio o seleccionar un subconjunto de partes, útil en pruebas de integración con red restringida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU objetivo declarada: RTX A5000 (24 GB de VRAM) en RunPod.
- Disco de contenedor: 150 GB.
- VRAM estimada para el componente Qwen de 35B en GGUF: no disponible (no se indica la cuantización exacta en la model card; un 35B en Q4 ocuparía aproximadamente 20 GB, en el límite de la RTX A5000, dato no confirmado en la información disponible).
- `faster-whisper-large-v3-turbo`: tamaño y VRAM no disponibles en la información proporcionada (es un modelo de reconocimiento de voz, no un LLM).
- Cabe en GPU de consumo: no disponible (la model card solo especifica RTX A5000; no se documentan pruebas con RTX 4090 u otras tarjetas de consumo).
- Opciones de despliegue: RunPod con imagen `runpod/pytorch:2.8.0-py3.11-cuda12.8.1-cudnn-devel-ubuntu22.04`, arranque mediante `qwen-boot.tar.zst` y `pod_boot.sh`; el componente Qwen se sirve en GGUF (el motor exacto no se indica en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | `Noname010101/pod4090-qwen` | `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF` | `mobiuslabsgmbh/faster-whisper-large-v3-turbo` |
|---|---|---|---|
| Tipo de repositorio | Bundle de arranque/despliegue | Pesos GGUF de un modelo Qwen de 35B (sufijo A3B) | Pesos de reconocimiento de voz |
| Formato de pesos | No aplica (scripts + `qwen-boot.tar.zst`) | GGUF | No disponible en esta ficha |
| Licencia | No disponible | No disponible | No disponible |
| Longitud de contexto | No disponible | No disponible | No disponible |
| Descargas en HF | 0 | No disponible en la información proporcionada | No disponible en la información proporcionada |

La model card también menciona `Noname010101/avtr1-live` como origen de OmniVoice, estando el componente conocido en el nombre de este repositorio (Los campos de licencia, parámetros, contexto y benchmarks de los tres repositorios referenciados no están en la información disponible).

## Limitaciones y advertencias

- No es un modelo: el repositorio no contiene pesos ni tiene un pipeline asignado; no se le puede aplicar directamente un benchmark de LLM.
- Licencia no disponible: no se ha declarado licencia para el bundle ni para los componentes referenciados en la información facilitada; es necesario revisar las licencias de los repositorios originales antes de uso comercial.
- Seguridad por defecto: la página de subida del puerto 7840 arranca siempre con usuario `radu` y contraseña `password` si no se define `UPLOAD_PASSWORD`; debe sobrescribirse antes de exponer el pod a internet.
- Exposición de SSH y puertos HTTP: el procedimiento abre `22/tcp`, `7840/http` y `7841/http`; es preciso restringir el acceso por firewall o red privada.
- Dependencia de terceros: el arranque descarga modelos desde `OS-Software` y `mobiuslabsgmbh` mediante `curl`; si esos repositorios cambian o desaparecen, el arranque falla.
- El componente Qwen está etiquetado como `Uncensored`: el nombre indica una versión con restricciones de contenido reducidas, con implicaciones de seguridad, cumplimiento y alineación que no se documentan en la información proporcionada.
- Ejecución de scripts con privilegios: el arranque extrae archivos sobre `/` (`tar -xf - -C / --no-same-owner`) y ejecuta `pod_boot.sh`; debe revisarse el contenido de `qwen-boot.tar.zst` antes de ejecutarlo en producción.
- El comando `qwen` detiene al comando `omnivoice` y viceversa; no pueden utilizarse simultáneamente.
- Idiomas, contexto y cuantizaciones no disponibles: no es posible evaluar sus capacidades lingüísticas ni su coste de memoria a partir de la información del repositorio.
- Sesgos y riesgo de alucinación de los componentes Qwen y Whisper: no documentados en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Noname010101/pod4090-qwen
- Componente Qwen GGUF: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Modelo de voz: https://huggingface.co/mobiuslabsgmbh/faster-whisper-large-v3-turbo
- Componente OmniVoice: https://huggingface.co/Noname010101/avtr1-live
- Base de la descarga de arranque: https://huggingface.co/Noname010101/pod4090-qwen/resolve/main
