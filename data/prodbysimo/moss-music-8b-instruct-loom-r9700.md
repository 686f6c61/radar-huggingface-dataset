# prodbysimo/MOSS-Music-8B-Instruct-loom-r9700

## Resumen

MOSS-Music-8B-Instruct-loom-r9700 es un paquete de inferencia y cuantización del modelo OpenMOSS-Team/MOSS-Music-8B-Instruct, publicado por el usuario prodbysimo. El modelo base es un sistema de audio-texto a texto orientado a la generación de descripciones (captioning) musicales: recibe audio y produce texto descriptivo sobre género, estado de ánimo e instrumentación. La relevancia de esta variante concreta es que empaqueta los pesos en formato GGUF y proporciona un ejecutable nativo para Windows x64 orientado a GPU AMD RDNA4 (Radeon AI PRO R9700, gfx1201), con encoder de audio en F16 y pesos del modelo de lenguaje Qwen3-8B cuantizados en Q8_0.

El repositorio en Hugging Face no contiene los pesos: solo incluye el código de las etapas compiladas (formato `.loom`), el launcher `loom-caption.exe`, el tokenizador y documentación. Los dos ficheros GGUF necesarios (9,72 GiB en total) se descargan desde un repositorio externo (`scragnog/MOSS-Music-8B-Instruct-GGUF`). El pipeline declarado es `audio-text-to-text` y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal audio-texto a texto: encoder de audio (F16) + LLM Qwen3-8B (Q8_0) con cache KV en F16 |
| Parametros totales | 8B (según el nombre del modelo base; no se detalla el desglose encoder/decoder) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens (incluye tokens de audio, prompt y presupuesto de salida) |
| Tipos de cuantizacion | Q8_0 para los pesos del LLM; F16 para el encoder de audio y la cache KV |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`moss-aud-f16.gguf`, `moss-lm-q8_0.gguf`), descargados de repositorio externo |

## Arquitectura y entrenamiento

El modelo base MOSS-Music-8B-Instruct combina un encoder de audio con un modelo de lenguaje Qwen3-8B. En esta variante, el encoder procesa ventanas independientes de 400 frames y el decoder genera texto autoregresivamente. La inferencia se divide entre GPU (encoder y decoder con pesos y KV en memoria local del dispositivo) y CPU (FFmpeg, extracción de características log-mel, tokenización y selección greedy de tokens). El audio se convierte a 16 kHz mono mediante FFmpeg y el CLI rechaza pistas de más de 420 segundos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Como innovación técnica destacable, el paquete implementa una decodificación greedy modificada que resta 0,3 al logit de cada token por cada uso previo (penalización de repetición por frecuencia). También incluye una opción de paridad (`--parity`) que vuelca la salida cruda del encoder en float32 y los logits del primer token para verificar la corrección numérica frente a la referencia PyTorch.

## Capacidades

- Generación de descripciones textuales de audio musical (género, estado de ánimo, instrumentación).
- Pipeline audio-texto a texto (`audio-text-to-text`).
- Procesamiento de pistas de hasta 420 segundos con contexto de 40.960 tokens.
- Decodificación greedy con penalización de repetición configurable (0,3 por uso previo).
- Presupuesto de salida configurable (por defecto 512 tokens).
- Ejecución nativa en Windows x64 sobre GPU AMD RDNA4.
- Verificación de paridad numérica frente a la implementación de referencia PyTorch.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Catalogación automática de bibliotecas musicales: el modelo genera descripciones de género, estado de ánimo e instrumentación para cada pista, lo que permite indexar y buscar colecciones grandes por atributos semánticos sin etiquetado manual.
- Generación de metadatos para plataformas de streaming: a partir de una pista de hasta 420 segundos, se obtiene un texto descriptivo que puede alimentar fichas de catálogo, recomendadores o sistemas de búsqueda.
- Accesibilidad y descripción de contenido musical: producción de descripciones en texto para personas con discapacidad auditiva o para transcripción de contexto en aplicaciones de accesibilidad.
- Análisis de contenido en pipelines de moderación o clasificación: el captioning musical sirve como paso previo para detectar contenido inapropiado o clasificar material por temática antes de su publicación.
- Prototipado de asistentes musicales: integración en herramientas que responden preguntas sobre una canción concreta, usando el caption como contexto para un LLM posterior.
- Investigación en modelos de audio-texto: el paquete incluye modo de paridad numérica que facilita la validación de implementaciones propias frente a la referencia PyTorch, útil para reproducir experimentos.
- Despliegue en estaciones de trabajo con GPU AMD: al estar compilado para RDNA4 (gfx1201) y Windows x64, permite ejecutar el modelo en entornos donde no hay GPUs NVIDIA, con un rendimiento medido de 12,5–14,1 s por pista de 171,8 s.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card para una GPU AMD Radeon AI PRO R9700 (32 GB), sobre una pista de 171,8 segundos, 2.386 tokens de prompt y 128 tokens de salida:

| Metrica | Loom | HOT-Step 1.7.0 Vulkan |
|---|---:|---:|
| Tiempo total (wall time) | 12,5–14,1 s | 14,1–15,2 s |
| Tiempo de decodificacion por token | 18,5 ms | 21,4 ms |
| Prefill | 2,0 s | ~1,1 s |

Resultados de corrección numérica frente a la referencia PyTorch (BF16, aritmética FP32, ventanas de encoder de 4 s):

| Metrica | Loom | HOT-Step |
|---|---:|---:|
| Error RMS relativo en salida del encoder | 2,3 × 10⁻⁶ | 5,6 × 10⁻³ |
| Error RMS relativo en logits del primer token | 0,37 % | no disponible |
| Coincidencia de siguiente token (127 de 128) | sí (el token discrepante tenía logits de referencia separados por 0,209) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos GGUF suman 9,72 GiB (encoder F16 + LLM Q8_0), más cache KV en F16 y buffers de activación; el paquete está diseñado para una GPU de 32 GB (Radeon AI PRO R9700), aunque el consumo real no se detalla.
- GPU recomendada: AMD Radeon AI PRO R9700 (RDNA4, gfx1201) en Windows x64; es la única configuración documentada y validada.
- GPU consumer: no se documenta compatibilidad con GPUs NVIDIA ni con otras generaciones de AMD; el tag `amd`, `rdna4`, `gfx1201` indica que las etapas compiladas son específicas de esa arquitectura.
- Opciones de despliegue: ejecutable nativo `loom-caption.exe` con etapas `.loom`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI. El repositorio incluye instrucciones para recompilar con Bazel y `loom-link`.
- Latencia y throughput: 18,5 ms por token de decodificación, 2,0 s de prefill y 12,5–14,1 s de tiempo total para una pista de 171,8 s con 128 tokens de salida en la R9700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Music-8B-Instruct-loom-r9700 | 8B | 40.960 tokens | 12,5–14,1 s por pista (R9700) | Apache 2.0 | Pesos en repo externo; ejecutable Windows x64 para RDNA4 |
| OpenMOSS-Team/MOSS-Music-8B-Instruct | 8B | no disponible | referencia PyTorch | Apache 2.0 | Hugging Face, formato PyTorch |
| HOT-Step 1.7.0 Vulkan | no disponible | no disponible | 14,1–15,2 s por pista (R9700) | no disponible | runtime Vulkan |

No se dispone de datos sobre otros modelos de captioning musical comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene los pesos: hay que descargar 9,72 GiB desde un repositorio externo (`scragnog/MOSS-Music-8B-Instruct-GGUF`) y verificar los SHA-256 indicados.
- Los dos GGUF declaran `general.file_type` igual a 0, lo que no refleja su precisión real; las herramientas que lean ese campo pueden interpretar mal el formato.
- El CLI rechaza audio de más de 420 segundos; pistas más largas requieren troceado previo.
- El contexto de 40.960 tokens es compartido entre tokens de audio, prompt y salida, por lo que pistas largas reducen el presupuesto de salida disponible.
- Loom y HOT-Step codifican ventanas independientes de 400 frames, mientras que el encoder de Transformers procesa los frames conjuntamente; en la pista de benchmark el resultado difiere del caption generado por la ruta oficial, y la paridad con el serving oficial no está verificada.
- La implementación está compilada específicamente para Windows x64 y AMD RDNA4 (gfx1201); no hay soporte documentado para Linux, macOS ni GPUs NVIDIA.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni idiomas soportados; al ser un modelo de captioning, las descripciones generadas pueden contener imprecisiones sobre instrumentos o géneros.
- La licencia Apache 2.0 cubre pesos y tokenizador; el aviso de terceros (`THIRD_PARTY_NOTICES.md`) aplica a la conversión, kernels compartidos y runtime, que deben revisarse para uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/prodbysimo/MOSS-Music-8B-Instruct-loom-r9700
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Music-8B-Instruct
- Pesos GGUF (repositorio externo): https://huggingface.co/scragnog/MOSS-Music-8B-Instruct-GGUF
- Encoder de referencia (upstream): https://huggingface.co/OpenMOSS-Team/MOSS-Music-8B-Instruct/blob/main/modeling_moss_music.py
