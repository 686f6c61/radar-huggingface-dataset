# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4 es una exportación cuantizada del modelo Qwen/Qwen3.6-35B-A3B de Alibaba, empaquetada en formato `bfloat4_b` (block floating point de 4 bits) y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo mantiene la arquitectura MoE del original (35B parámetros totales con 3B activos, de ahí el sufijo A3B) y está orientado a inferencia multimodal imagen-texto, ya que conserva el pipeline `image-text-to-text` del modelo base.

La relevancia de esta ficha radica en que es una de las pocas exportaciones cuantizadas de Qwen3.6 disponibles para hardware no-GPU de Tenstorrent, con benchmarks medidos en Blackhole p300c (hasta 4 chips en tensor parallel). El repo ocupa 23,6 GB y se distribuye bajo licencia Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según modelo base Qwen3.6-35B-A3B) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point 4 bits) en atención, DeltaNet y expertos enrutados/compartidos; resto en `bf16` |
| Idiomas soportados | no disponible (los benchmarks KL cubren inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, tile-packed para Tensix (`bfp4-packed/`) |
| Tamaño del repo | 23,6 GB |
| Pipeline | image-text-to-text |
| Hardware objetivo | Tenstorrent Tensix NPU (Blackhole p300c, Wormhole); requiere `tensix-runner` `e4361257` o posterior |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del Qwen3.6-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. La cuantización emplea `bfloat4_b`, un esquema de block floating point de 4 bits aplicado selectivamente a las capas de atención, DeltaNet (mecanismo de atención lineal del modelo base) y a los expertos enrutados y compartidos, mientras el resto de pesos permanece en `bf16`. Los pesos se empaquetan en tiles específicos para la arquitectura Tensix de Tenstorrent.

La calidad de la cuantización se mide con una divergencia KL media de 0,05013 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano). No se dispone de información sobre el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento (heredadas del modelo base Qwen3.6-35B-A3B).
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`; soporte `--image` en `tensix-runner` `75a66da`+).
- Mezcla de expertos con 3B parámetros activos, lo que reduce el coste computacional por token.
- Atención lineal mediante DeltaNet (según la nomenclatura de capas cuantizadas).
- Capacidades multilingües: no confirmadas explícitamente; los benchmarks KL cubren inglés y coreano.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: despliegue de un VLM de 35B en NPU Blackhole p300c (1 a 4 chips) para tareas de descripción de imágenes y VQA en entornos de bajo consumo (54,8 W en 1 chip).
- Servicio de chat de bajo consumo energético: con 80,31 tok/s en 1 chip a 0,606 J/tok, es adecuado para despliegues edge con restricciones térmicas o de potencia.
- Procesamiento por lotes en clústeres Tensix: con TP4 se alcanzan 2.947 tok/s en prefill (pp512) y 96 tok/s en decodificación a contexto 4096, útil para pipelines de generación masiva.
- Evaluación de cuantización block floating point: el modelo sirve como referencia para estudiar el impacto de `bfloat4_b` frente a `bf16` (KL de 0,05013 sobre 8.188 posiciones).
- Investigación en MoE eficiente: al activar solo 3B parámetros por token, permite experimentar con routing y DeltaNet en hardware no-GPU.
- Integración en flujos de trabajo con `tt-forge`/`ttnn`: el formato tile-packed y las herramientas `tensix-runner` y `tensix-bfp-gptq` facilitan su incorporación a stacks de inferencia de Tenstorrent.

## Benchmarks y rendimiento

Medidos en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, `--kernels`, batch 1, decodificación simple, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.947 | 97,86 | 96,02 | 167,2 | 1,712 |

Calidad de cuantización: KL media de 0,05013 sobre 8.188 posiciones de texto plano (WikiText-2, Wikipedia en coreano). Consistencia eager vs. traced: 32/32 en 1, 2 y 4 chips.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c, Wormhole). No está pensado para GPU.
- VRAM/VRAM equivalente: no aplica; el modelo se ejecuta en memoria de la NPU Tensix. El repo ocupa 23,6 GB en disco.
- Chips recomendados: 1 chip Blackhole p300c (80,31 tok/s, 54,8 W); 2 chips TP2 (97,85 tok/s); 4 chips TP4 (97,86 tok/s, 2.947 tok/s en prefill).
- Software: `tensix-runner` `e4361257` o posterior; `75a66da`+ para `--image`; `ttnn 0.83.0`; `tt-metal` y `tt-forge` como stack subyacente.
- Despliegue: `tensix-runner run <carpeta> --chips N "<prompt>"`. Para Transformers, descomprimir a `bf16` con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Latencia/throughput: ver tabla de benchmarks (pp512 y tg128 en d0 y d4096).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4 | 35B totales / 3B activos | no disponible | Apache 2.0 | Tenstorrent Tensix | Cuantizado `bfloat4_b`, KL 0,05013 |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | GPU/CPU (bf16) | Modelo original sin cuantizar |
| Alternativas cuantizadas de Qwen3.6 en formato GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | CPU/GPU (llama.cpp) | Depende del repositorio; no disponible en esta búsqueda |

No se dispone de datos de benchmarks comparativos con otras exportaciones de Qwen3.6-35B-A3B en la información proporcionada.

## Limitaciones y advertencias

- Cuantización agresiva a 4 bits (`bfloat4_b`): introduce una divergencia KL media de 0,05013 frente al modelo en `bf16`; puede degradar tareas sensibles a precisión.
- Hardware específico: requiere NPU Tensix y `tensix-runner`; no es directamente ejecutable en GPU sin descomprimir a `bf16`.
- Contexto máximo no documentado en la ficha; no se puede asumir la ventana del modelo base.
- Idiomas soportados no documentados; los benchmarks KL solo cubren inglés y coreano.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc. (marcas mencionadas en la model card).
- Riesgo de alucinación: inherente al modelo base; no hay datos específicos de evaluación en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` con los cambios de la cuantización.
- La model card incluye un comando de descarga que apunta a `Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix` (sin sufijo `-BFP4`); verificar el identificador real del repo antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `BENCHMARKS.md` en el repositorio del modelo
