# Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix

## Resumen

Sico-GUI-9B-Tenstorrent-Tensix es una cuantización comunitaria del modelo multimodal Sico-GUI-9B de Microsoft Research, empaquetada específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante el stack TT-Metal/TT-NN. El modelo base es un agente GUI para Android de 9B parámetros, derivado de Qwen3.5-9B, que observa la pantalla del dispositivo a través de capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta versión, publicada por Xylolabs, incluye tanto el codificador de visión como el modelo de lenguaje en carpetas de tiles Tensix empaquetadas, con formatos `bfloat4_b` y `bfloat8_b`.

La relevancia de esta ficha radica en que permite ejecutar un VLM de 9B con contexto de 262.144 tokens sobre hardware Tenstorrent de consumo profesional (TT-QuietBox 2 con Blackhole p300c), algo que hasta ahora requería GPUs NVIDIA. El repositorio ocupa 29,4 GB y ofrece tres variantes de cuantización empaquetada (BFP4 con observación, BFP4 estándar y BFP8) con métricas de rendimiento publicadas en chips Blackhole de 1, 2 y 4 unidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only multimodal (imagen + texto → texto), basada en Qwen3.5-9B |
| Parametros totales | 9B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | `bfloat4_b`, `bfloat8_b` (empaquetado Tensix); resto en `bf16` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Carpetas de tiles Tensix empaquetadas (`bfp4_obs_v2-packed/`, `bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-9B es un transformer decoder-only multimodal derivado de Qwen3.5-9B, entrenado por Microsoft Sico mediante un proceso de co-evolución datos-modelo en siete rondas entre octubre y noviembre de 2026, con 8 GPUs NVIDIA H20 durante 4,5 días en total. El modelo recibe como entrada la tarea del usuario (texto), la captura de pantalla actual y resúmenes de pasos previos, y produce un bloque de razonamiento seguido de una llamada a herramienta con una acción JSON etiquetada en XML.

La versión de Xylolabs aplica cuantización GPTQ con observación (en la variante `bfp4_obs_v2`) sobre las proyecciones 2D del transformer, las capas DeltaNet, el MLP y el codificador de visión, usando `bfloat4_b` para la mayoría de tensores y `bfloat8_b` para `in_proj_a`. Las tres carpetas empaquetadas difieren en qué componentes se cuantizan y a qué precisión: `bfp4_obs_v2-packed/` (8,634 GB) cuantiza atención, DeltaNet, MLP y visión; `bfp4-packed/` (8,631 GB) cuantiza solo proyecciones 2D del transformer; `bfp8-packed/` (12,182 GB) usa `bfloat8_b` en proyecciones 2D. La decodificación greedy-32 coincide con transformers en 32/32 casos para todas las variantes BFP8 y BFP4 en 4 chips, y 31+1/32 para BFP4 en 1 y 2 chips, con PCC mínimo por capa ≥ 0,999991.

## Capacidades

- Agente GUI para Android: interpreta capturas de pantalla y emite acciones estructuradas (tap, type, scroll, navigate, answer) en formato JSON con etiquetado XML.
- Razonamiento multimodal: genera un bloque de razonamiento y un resumen de paso antes de la llamada a herramienta.
- Soporte de tool calling / function calling mediante el bloque de acción JSON.
- Razonamiento multi-paso con resúmenes de pasos previos como contexto.
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interacción.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede ejecutar secuencias de interacción sobre capturas reales para validar flujos de UI, aprovechando su capacidad de emitir acciones tap/type/scroll y su contexto de 262.144 tokens para mantener el historial de la prueba.
- Asistentes de accesibilidad para usuarios con movilidad reducida: traduce instrucciones en lenguaje natural en acciones concretas sobre la pantalla del teléfono, con razonamiento intermedio que explica cada paso.
- RPA móvil en entornos empresariales: sustituye scripts frágiles basados en coordenadas por un agente que interpreta la pantalla y decide la siguiente acción, integrable en pipelines de automatización de back-office.
- Evaluación de interfaces de usuario: el modelo describe elementos de UI y detecta patrones de interacción, útil para auditorías de usabilidad y generación de informes automáticos.
- Investigación en agentes multimodales: sirve como banco de pruebas para estudiar co-evolución datos-modelo y comparar el rendimiento de cuantizaciones BFP4/BFP8 sobre hardware Tenstorrent.
- Despliegue en entornos con NPU Tenstorrent: organizaciones que ya operan TT-QuietBox 2 (Blackhole p300c) pueden ejecutar un VLM de 9B con 55-130 tokens/s según configuración, sin depender de GPUs NVIDIA.
- Generación de datos sintéticos de interacción: el modelo puede simular trayectorias de usuario sobre aplicaciones Android para entrenar o evaluar otros agentes.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c a 180 W TDP, batch 1, decodificación trazada sin MTP, TT-NN 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4_obs_v2-packed/` | 1 | 2.880,79 | 59,07 | 59,29 | 55,67 | 71,8 | 1,291 |
| `bfp4_obs_v2-packed/` | 2 | 4.504,34 | 87,80 | 85,89 | 94,37 | 131,4 | 1,392 |
| `bfp4_obs_v2-packed/` | 4 | 3.049,61 | 112,81 | 107,92 | 129,95 | 233,3 | 1,796 |
| `bfp4-packed/` | 1 | 1.266,78 | 27,24 | 26,97 | 31,04 | 61,3 | 1,975 |
| `bfp8-packed/` | 1 | 2.175,19 | 28,51 | 27,80 | 28,89 | 67,3 | 2,328 |
| `bfp8-packed/` | 2 | 3.518,18 | 47,83 | 47,45 | 49,43 | 126,5 | 2,560 |
| `bfp8-packed/` | 4 | 5.033,95 | 78,00 | 76,94 | 81,71 | 238,3 | 2,916 |

La variante `bfp4_obs_v2-packed/` en 1 chip ofrece la mejor eficiencia energética (1,291 J/tok) y un throughput de 59 tokens/s; en 4 chips alcanza 112,81 tokens/s en tg128. La fidelidad greedy-32 frente a transformers es 32/32 en todas las configuraciones BFP8 y BFP4 con 4 chips, y 31+1/32 en BFP4 con 1 y 2 chips, con PCC mínimo por capa ≥ 0,999991.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole); el modelo no está pensado para GPU NVIDIA/AMD en esta distribución.
- VRAM/espacio de memoria: 8,631 GB (`bfp4-packed/`), 8,634 GB (`bfp4_obs_v2-packed/`) y 12,182 GB (`bfp8-packed/`) empaquetados; el repo completo ocupa 29,4 GB.
- Configuraciones probadas: Blackhole p300c (180 W TDP) en 1, 2 y 4 chips (TT-QuietBox 2).
- No cabe en GPU de consumo en su formato actual: los pesos están en carpetas de tiles Tensix, no en safetensors estándar para CUDA.
- Despliegue: `tensix-runner` con `--kernels /path/to/tensix-kernels`; descarga vía `hf download` con `--include` por carpeta.
- Throughput: 27-113 tokens/s en tg128 según carpeta y número de chips; 1.267-5.034 tokens/s en pp512.
- Soporte de visión (`--image`) disponible a partir del commit `75a66da` de TT-NN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B-Tenstorrent-Tensix | 9B | 262.144 | MIT | Tenstorrent Wormhole/Blackhole | Hugging Face, repo comunitario Xylolabs |
| microsoft/Sico-GUI-9B (base) | 9B | 262.144 | MIT | GPU NVIDIA (transformers) | Hugging Face, Microsoft |
| microsoft/Sico-GUI-4B | 4B | No disponible | MIT | GPU NVIDIA | Hugging Face, Microsoft |
| microsoft/Sico-GUI-0.8B | 0,8B | No disponible | MIT | GPU NVIDIA | Hugging Face, Microsoft |

La diferencia clave frente a la familia Sico-GUI original es el backend de ejecución: esta versión cuantizada en BFP4/BFP8 está optimizada para NPU Tenstorrent, mientras que las versiones de Microsoft se distribuyen para GPUs NVIDIA con transformers. El contexto de 262.144 tokens es idéntico al del modelo base.

## Limitaciones y advertencias

- El modelo está especializado en GUI de Android; no es un asistente generalista ni un modelo de propósito general.
- La cuantización BFP4 introduce una pequeña divergencia en decodificación greedy (31+1/32 en configuraciones de 1 y 2 chips) frente al modelo en transformers; para tareas sensibles a la fidelidad exacta, usar BFP8 o 4 chips.
- Los pesos están en formato de tiles Tensix empaquetados: no son directamente cargables con vLLM, llama.cpp, Ollama o TGI; requieren `tensix-runner` y el stack TT-NN/TT-Metal.
- El rendimiento depende de la versión de TT-NN (probado con 0.83.0) y de los kernels específicos; cambios de versión pueden alterar las métricas.
- El soporte de visión requiere commits recientes de TT-NN (`75a66da` o posteriores).
- La licencia MIT permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada ni patrocinada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- No se han publicado datos sobre sesgos, idiomas soportados ni tasas de alucinación en la información disponible.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 5 de diciembre de 2026) sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
