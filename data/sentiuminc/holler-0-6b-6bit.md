# sentiuminc/holler-0.6b-6bit

## Resumen

Holler 0.6B (6-bit) es una version cuantizada a 6 bits del modelo de sintesis de voz Holler 0.6B, publicado por sentiuminc. Se trata de un fine-tune de Qwen3-TTS, la familia de modelos text-to-speech del equipo Qwen de Alibaba Cloud, adaptado para ofrecer seis voces en ingles americano orientadas a asistentes de voz en tiempo real. El modelo resuelve el problema de la latencia en sintesis de voz local: alcanza 133 ms hasta el primer audio y un factor de tiempo real (RTF) de 0.45 con 12 codebooks sobre un Apple M1 Pro, lo que lo hace viable para conversacion interactiva sin depender de la nube.

La relevancia actual del modelo reside en su combinacion de tamano contenido (905,8 millones de parametros reales en safetensors), licencia Apache 2.0 y ejecucion nativa sobre Apple Silicon mediante la libreria MLX. Frente a la variante bf16, reduce la descarga de 2,3 GB a 1,7 GB y el pico de memoria de 3,3 GB a 2,6 GB, manteniendo una calidad descrita por el autor como "muy cercana". Esta pensado para integrarse en aplicaciones de escritorio y asistentes locales donde el coste por inferencia y la privacidad importan.

El modelo pertenece a la categoria text-to-speech, no es un modelo de lenguaje general: recibe texto y produce audio. Su idioma declarado es unicamente el ingles (variante americana) y su ecosistema de despliegue esta centrado en MLX, con soporte adicional a traves de mlx-audio, un servidor Python y un kit Swift (HollerKit).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (fine-tune), modelo de sintesis de voz basado en codebooks; pesos en MLX |
| Parametros totales | 905.788.672 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine, group size 64 (via `mlx_audio.convert`); existe variante bf16 del modelo base |
| Idiomas soportados | en (ingles americano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tokenizer de voz en `speech_tokenizer/` sin cuantizar |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3-TTS, la arquitectura de sintesis de voz del equipo Qwen de Alibaba Cloud, publicada bajo Apache 2.0. Qwen3-TTS genera audio a partir de texto mediante una representacion discreta en codebooks: el modelo produce multiples secuencias de tokens de audio que luego se decodifican a forma de onda. Holler conserva esa arquitectura y anade seis voces en ingles americano (Kit, Dakota, Nora, Oliver, Tessa y una sexta no listada en los ejemplos de audio) entrenadas por sentiuminc. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion practica de esta variante es la cuantizacion: se aplica cuantizacion afina de 6 bits con tamano de grupo 64 mediante `mlx_audio.convert`, mientras que el tokenizer de voz se mantiene compartido con la variante bf16 y sin cuantizar. Ademas, el numero de codebooks es un parametro de inferencia, no un atributo fijado en los pesos: con 16 codebooks se obtiene la maxima calidad y con 12 se gana aproximadamente un 18% de velocidad a costa de una pequena perdida de detalle. El pipeline de entrenamiento completo se documenta en el repositorio de GitHub del proyecto y en la model card del modelo bf16.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles americano con seis voces predefinidas.
- Generacion de audio en tiempo real: 133 ms hasta el primer audio y RTF de 0.45 con 12 codebooks en un M1 Pro.
- Control de calidad/velocidad en inferencia mediante el numero de codebooks (16 para maxima calidad, 12 para maxima velocidad).
- Ejecucion local sobre Apple Silicon mediante MLX, sin necesidad de GPU dedicada ni servicio en la nube.
- Integracion mediante CLI, servidor Python, HollerKit (Swift) y la libreria estandar mlx-audio.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es un modelo especializado en TTS.
- No soporta vision, audio de entrada ni modos de razonamiento extendido.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.

## Casos de uso

- Asistentes de voz en tiempo real en aplicaciones de escritorio macOS: el modelo sintetiza respuestas con 133 ms de latencia hasta el primer audio, lo que permite conversaciones fluidas sin pausas perceptibles; es el caso que el propio autor cita (ivi.computer).
- Lectura de notificaciones y resumenes en aplicaciones nativas de Apple Silicon: con 2,6 GB de pico de memoria y ejecucion via MLX, puede ejecutarse en segundo plano en un Mac sin GPU dedicada, sintetizando texto del sistema con una de las seis voces.
- Audiolibros y contenido narrado de forma local: la calidad con 16 codebooks y la licencia Apache 2.0 permiten generar narraciones para uso personal o comercial sin coste por caracter ni dependencia de API externa.
- Prototipado de interfaces conversacionales: el servidor Python (`inference/server.py`) expone el modelo en `http://localhost:8100`, lo que facilita integrarlo en demos web o pruebas de concepto de asistentes sin infraestructura adicional.
- Accesibilidad: conversion de texto a voz para usuarios con discapacidad visual o dificultades de lectura en entornos macOS, con procesamiento 100% local y sin enviar contenido a terceros.
- Integracion en apps iOS/macOS mediante HollerKit (Swift): el API `HollerModel.load` y `model.synthesize` permiten incorporar sintesis de voz nativa en aplicaciones Swift con unas pocas lineas.
- Generacion de locuciones para videojuegos o prototipos multimedia: seis voces distintas y control de codebooks permiten producir variaciones de voz rapidamente en un equipo de desarrollo con Mac.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la variante 6-bit con la bf16:

| Metrica | bf16 | 6-bit (esta variante) |
|---|---|---|
| Descarga | 2,3 GB | 1,7 GB |
| Pico de memoria | 3,3 GB | 2,6 GB |
| RTF (16 codebooks) | 0,67 | 0,53 |
| RTF (12 codebooks) | no disponible | 0,45 |
| Tiempo hasta primer audio (16 codebooks) | 182 ms | 150 ms |
| Tiempo hasta primer audio (12 codebooks) | no disponible | 133 ms |
| Calidad | Mejor | Muy cercana |

Mediciones realizadas sobre un Apple M1 Pro. No se han publicado resultados de benchmarks estandar de TTS (MOS, WER, SIM) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,6 GB de pico en inferencia con 6 bits (frente a 3,3 GB en bf16).
- Hardware objetivo: Apple Silicon (M1 Pro y posteriores segun las mediciones del autor); el modelo usa MLX y no esta pensado para GPU NVIDIA.
- Cabe en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; no requiere GPU dedicada.
- Opciones de despliegue: CLI (`./holler --6bit --codebooks 12`), servidor Python (`inference/server.py`), HollerKit (Swift) y mlx-audio (`mlx_audio.tts.load`).
- Latencia y throughput: RTF de 0,45 con 12 codebooks y 0,53 con 16 codebooks en M1 Pro, es decir, entre 1,9x y 2,2x mas rapido que tiempo real; 133-150 ms hasta el primer audio.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje y depende de MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Holler 0.6B 6-bit (este) | 905,8 M | en | Apache 2.0 | MLX (Apple Silicon) | 6 voces, 133 ms al primer audio en M1 Pro |
| Holler 0.6B bf16 | 905,8 M | en | Apache 2.0 | MLX (Apple Silicon) | Misma calidad base, 2,3 GB de descarga, RTF 0,67 |
| Qwen3-TTS (modelo base) | no disponible | no disponible | Apache 2.0 | no disponible | Arquitectura original de Alibaba Cloud; Holler es un fine-tune |
| Otros TTS open source (p. ej. Piper, Kokoro) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de comparaciones con benchmarks estandar frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles americano; no es adecuado para sintesis en castellano u otros idiomas.
- Es un modelo de TTS especializado: no genera texto, no razona, no ejecuta herramientas ni soporta agentes.
- Requiere Apple Silicon y la libreria MLX; no hay soporte documentado para CUDA, ROCm ni despliegue en servidores Linux con GPU.
- La cuantizacion a 6 bits introduce una perdida de calidad descrita como "muy cercana" al bf16, pero no identica; para produccion con maxima fidelidad conviene evaluar la variante bf16.
- Reducir a 12 codebooks acelera la inferencia pero degrada el detalle del audio; el autor lo califica como perdida pequena, no medida objetivamente en la model card.
- Riesgo de artefactos o pronunciacion incorrecta en textos con nombres propios, siglas o vocabulario fuera del dominio de entrenamiento; no se documentan tasas de error.
- No se detallan sesgos de las voces ni la composicion del dataset de entrenamiento, por lo que no es posible evaluar sesgos demograficos o de acento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-TTS tambien es Apache 2.0; conviene conservar la atribucion a Alibaba Cloud y a sentiuminc.
- El numero de descargas (16) y likes (1) es muy bajo, lo que sugiere poca validacion por parte de la comunidad; no hay evidencia externa de robustez en produccion.

## Enlaces

- Modelo en Hugging Face (6-bit): https://huggingface.co/sentiuminc/holler-0.6b-6bit
- Modelo base bf16: https://huggingface.co/sentiuminc/holler-0.6b
- Repositorio GitHub: https://github.com/sentiuminc/holler
- Qwen3-TTS (arquitectura original): https://github.com/QwenLM/Qwen3-TTS
- Producto que lo usa (ivi): https://ivi.computer
