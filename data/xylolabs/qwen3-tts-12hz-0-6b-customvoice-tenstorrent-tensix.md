# Xylolabs/Qwen3-TTS-12Hz-0.6B-CustomVoice-Tenstorrent-Tensix

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-Tenstorrent-Tensix es una versión cuantizada del modelo de síntesis de voz Qwen3-TTS-12Hz-0.6B-CustomVoice, publicada por Xylolabs y optimizada para ejecutarse en aceleradores NPU de Tenstorrent basados en la arquitectura Tensix. El modelo original lo desarrolla Qwen y resuelve el problema de conversión de texto a voz (text-to-speech) con soporte de hablantes integrados y selección de idioma.

La relevancia de esta publicación radica en que traslada un modelo TTS de 0,6B de parámetros a hardware no convencional (Tenstorrent Blackhole y Wormhole) mediante cuantización en coma flotante por bloques (block-floating-point, formatos bfloat4_b y bfloat8_b) y empaquetado de tiles propietarios de TT-NN. El repositorio ocupa 1,9 GB e incluye dos variantes empaquetadas (`bfp4-packed` y `bfp8-packed`) que se cargan con la herramienta `tensix-runner` o se desempaquetan con `tensix-bfp-gptq`.

La licencia es Apache 2.0, lo que permite uso comercial, y el proyecto se presenta como una iniciativa comunitaria independiente, sin afiliación con Tenstorrent Inc. La publicación es reciente (diciembre de 2026) y aún no registra descargas ni valoraciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS basado en transformer (Talker, code predictor y decoder de voz); pesos empaquetados en tiles Tensix de TT-NN |
| Parametros totales | 0,6B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block-floating-point: bfloat4_b (Talker attention/MLP) y bfloat8_b (code predictor y decoder de voz); heads, proyección de texto y resto en bf16 |
| Idiomas soportados | No disponible (el parámetro `--language` se autodetecta por defecto; la calibración GPTQ de `bfp4-packed` usa texto en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`tensix_pack.json`, `quant4.json`), no estándar; requieren `tensix-runner` v0.2.0+ o `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice es un sistema de texto a voz de 0,6B de parámetros con una arquitectura que el repositorio desglosa en tres componentes principales: un Talker (atención y MLP), un code predictor y un decoder de voz. El sufijo "12Hz" hace referencia a la frecuencia de tokens de audio del modelo base.

La versión de Xylolabs no reentrena el modelo, sino que aplica cuantización post-entrenamiento mediante GPTQ con calibración en texto inglés y empaquetado en tiles Tensix propietarios. Los formatos disponibles son dos: `bfp4-packed` (Talker en bfloat4_b, code predictor y decoder en bfloat8_b, resto en bf16) y `bfp8-packed` (Talker, code predictor y decoder en bfloat8_b, resto en bf16). El repositorio no documenta detalles sobre la composición del dataset de entrenamiento original del modelo base, ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto de entrada, con salida en fichero WAV.
- Selección de hablante integrado mediante el parámetro `--speaker`.
- Detección automática de idioma o selección explícita con `--language`.
- Ejecución en aceleradores NPU de Tenstorrent (Blackhole y Wormhole) mediante `tensix-runner`.
- Dos variantes de precisión cuantizada (bfp4 y bfp8) para ajustar memoria y rendimiento.
- Decodificación codiciosa (greedy) y modo trazado (`--kernels`) con resultados bit-exactos frente al modo eager en equivalentes desempaquetados.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso, dado que se trata de un modelo TTS.

## Casos de uso

- Generación de audiolibros y narración: el modelo convierte texto en voz con hablantes predefinidos, adecuado para volúmenes de producción donde se ejecuta sobre hardware Tenstorrent de bajo consumo (34-47 W medidos).
- Asistentes de voz embebidos en dispositivos con NPU Tenstorrent: el modelo cabe en un chip Blackhole p300c y permite síntesis local sin depender de la nube.
- Prototipado de interfaces conversacionales: la selección de hablante y la detección automática de idioma facilitan la generación de respuestas de voz en aplicaciones de agentes conversacionales.
- Sistemas de accesibilidad (lectura de pantalla): el bajo consumo energético y la ejecución local resultan prácticos para dispositivos asistidos por NPU.
- Generación de avisos y locuciones automatizadas en entornos industriales o de kiosco: la latencia medida (2,37-2,47 s hasta el primer audio en modo trazado) permite respuestas casi en tiempo real.
- Evaluación e investigación en cuantización de modelos TTS: las dos variantes bfp4 y bfp8 con métricas RTF y potencia permiten comparar el impacto de la precisión en calidad y rendimiento.
- Integración en pipelines de CI/CD de audio: la herramienta de línea de comandos `tensix-runner speak` permite automatizar la generación de muestras para pruebas de regresión de voz.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor en un chip Blackhole p300c (4 frases en inglés, hablante Ryan, semilla 0):

| Variante | Modo | Warm RTF | Wall / Primer audio (s) | Audio (s) | Potencia del chip (W) |
|---|---|---:|---:|---:|---:|
| `bfp4` | traced `--kernels` | 0,312 | 2,37 | 7,60 | 47,2 |
| `bfp8` | traced `--kernels` | 0,325 | 2,47 | 7,60 | 43,4 |
| `bfp4-packed` | eager | 1,5170 | 9,97 | 26,32 | 34,1 |
| `bfp8-packed` | eager | 1,5383 | 10,17 | 26,48 | 34,1 |

No se han publicado resultados de benchmarks de calidad (MOS, WER, MMLU u otros) en la información disponible. Los únicos datos numéricos disponibles son las métricas de rendimiento anteriores y la verificación de decodificación bit-exacta (1520/1520 códigos) frente a los equivalentes desempaquetados.

## Requisitos de hardware

- VRAM/memoria: no se especifica RAM total requerida; el repo ocupa 1,9 GB y las variantes empaquetadas pesan 1368,13 MiB (`bfp4-packed`) y 1578,12 MiB (`bfp8-packed`).
- Hardware objetivo: NPU de Tenstorrent (Blackhole p300c y compatible con Wormhole). No se documenta soporte para GPU NVIDIA, AMD ni CPU.
- No cabe en consumer GPU convencionales porque los pesos están empaquetados en formato de tiles Tensix y no son cargables con vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: mediante `tensix-runner` (v0.2.0 o superior) o desempaquetado con `tensix-bfp-gptq`.
- Latencia y consumo: primer audio en 2,37 s (bfp4 traced) o 9,97 s (bfp4-packed eager); potencia del chip entre 34,1 W y 47,2 W según variante y modo.
- Throughput: RTF de 0,312 (bfp4 traced) y 0,325 (bfp8 traced), lo que indica generación más rápida que tiempo real en el modo trazado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice-Tenstorrent-Tensix | 0,6B | No disponible | RTF 0,312-1,538 (Blackhole p300c) | Apache 2.0 | NPU Tenstorrent |
| Qwen3-TTS-12Hz-0.6B-CustomVoice (base) | 0,6B | No disponible | No disponible | Apache 2.0 | GPU/CPU convencional |
| Modelos TTS alternativos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de comparativas con modelos TTS de terceros (por ejemplo, de Kokoro, XTTS o Piper), por lo que los resultados no se contrastan con alternativas.

## Limitaciones y advertencias

- El modelo es de texto a voz, no un LLM general: no debe esperarse capacidad de razonamiento, código ni tool calling.
- Los formatos de pesos son específicos de Tenstorrent (tiles Tensix); no hay versión GGUF ni safetensors estándar cacheable directamente en herramientas convencionales.
- La calibración GPTQ de `bfp4-packed` usa únicamente texto en inglés, lo que puede degradar la calidad en otros idiomas.
- No se publica la lista de idiomas soportados ni evaluaciones de calidad (MOS, naturalidad, fidelidad).
- Las métricas reportadas solo cubren un chip (Blackhole p300c) y un conjunto de 4 frases; no hay datos de generalización.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no está respaldado por Tenstorrent Inc.
- Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.; su uso debe respetarse.
- Riesgo de alucinación lingüística o prosódica no evaluado; en sistemas de producción de voz conviene validar las muestras generadas.
- Repositorio sin descargas ni validación comunitaria en el momento de la consulta (0 descargas, 0 likes).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-0.6B-CustomVoice-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-tts-12hz-0.6b-customvoice-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
