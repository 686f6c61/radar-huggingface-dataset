# Xylolabs/gemma-4-26B-A4B-Tensix-BFP8

## Resumen

Gemma 4 26B-A4B Tensix BFP8 es una cuantización del modelo multimodal `google/gemma-4-26B-A4B` realizada por Xylolabs, optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura original de Gemma 4 (probablemente Mixture of Experts, dado el sufijo A4B que indica 4.000 millones de parámetros activos sobre un total de 26.544 millones) y aplica cuantización en bloque de punto flotante (`bfloat8_b` y `bfloat4_b`) sobre las capas de atención, MLP y expertos enrutados, manteniendo el resto en bf16.

El problema que resuelve es la ejecución eficiente de un modelo de 26.000 millones de parámetros sobre hardware acelerador no-GPU, en concreto las NPU Tensix, que no disponen de soporte nativo para los formatos de cuantización habituales (GPTQ, AWQ, GGUF). Xylolabs publica dos variantes en carpetas separadas: BFP8 (27,5 GB empaquetado, KL media de 0,00268 frente a BF16) y BFP4 (15,3 GB, KL media de 0,04541), lo que permite elegir entre fidelidad y huella de memoria.

Es relevante porque demuestra un flujo de cuantización reproducible para hardware alternativo a NVIDIA/AMD, con scripts de empaquetado (`pack_tensix.py`) y verificación (`verify_grid.py`) incluidos, y porque el modelo base es multimodal (`image-text-to-text`) con licencia Apache 2.0, lo que facilita su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con expertos (MoE, inferido del sufijo A4B) del modelo base Gemma 4 |
| Parámetros totales | 26.544.133.710 |
| Parámetros activos | no disponible (el sufijo A4B sugiere ~4.000 millones, sin confirmación en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP8 (`bfloat8_b`) y BFP4 (`bfloat4_b`) en atención, MLP y expertos enrutados; resto en bf16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` e índice de pesos) |
| Pipeline | image-text-to-text |
| Tamaño del repo | 102,1 GB |
| Tamaño empaquetado BFP8 | 27,513 GB |
| Tamaño empaquetado BFP4 | 15,271 GB |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Gemma 4 26B-A4B de Google, cuya arquitectura exacta no se detalla en la información proporcionada más allá de que combina atención, MLP compartida y expertos enrutados (routed experts), lo que confirma un diseño Mixture of Experts. El proceso de cuantización de Xylolabs aplica formatos de punto flotante en bloque (`bfloat8_b` y `bfloat4_b`) nativos de la NPU Tensix sobre las matrices de atención, MLP y expertos, dejando el resto de pesos en bf16. No se ha realizado un reentrenamiento: es una cuantización post-entrenamiento.

La innovación técnica principal es el empaquetado directo a los formatos Tensix mediante `ttnn`, con verificación de ida y vuelta (`assert torch.equal(ttnn.to_torch(w_tt).float(), w.float())`) y scripts de validación de la rejilla de cuantización. La calidad se mide con divergencia KL sobre 8.184 posiciones de texto inglés (WikiText-2 test) y coreano (Wikipedia en coreano), con un límite de 1,5 veces la KL de la referencia Q4_K_M. No se detallan los datos de entrenamiento originales del modelo base (número de tokens, composición, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto autoregresiva (el modelo es la versión preentrenada, sin plantilla de chat).
- Procesamiento multimodal imagen-texto (`image-text-to-text`), heredado del modelo base.
- Razonamiento y matemáticas: capacidades del modelo base Gemma 4, no verificadas en esta cuantización.
- Generación de código: presumible del modelo base, no verificado.
- Soporte multilingüe: la evaluación KL incluye inglés y coreano; el resto de idiomas no está confirmado.
- Ejecución en NPU Tensix mediante `ttnn`/`tt-forge`, con formatos `bfloat8_b` y `bfloat4_b`.
- No se documenta soporte de tool calling, function calling ni modo thinking en la información proporcionada.

## Casos de uso

- Despliegue en clústeres con NPU Tenstorrent: el modelo está empaquetado para Wormhole y Blackhole, lo que permite servir un modelo de 26B en hardware no-GPU con la variante BFP8 (27,5 GB) o BFP4 (15,3 GB) según la memoria disponible por tarjeta.
- Investigación en cuantización de bajo nivel: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir y auditar el proceso de empaquetado BFP4/BFP8, útil para estudiar el impacto de la cuantización en bloque sobre la calidad.
- Evaluación de fidelidad de cuantización: la métrica de KL sobre 8.184 posiciones permite comparar la degradación de BFP4 frente a BFP8 y frente a Q4_K_M en un pipeline de validación propio.
- Prototipado multimodal en hardware Tensix: al conservar el pipeline `image-text-to-text`, sirve para experimentar con entrada de imágenes en NPU Tenstorrent antes de pasar a producción.
- Generación de texto en inglés y coreano: la evaluación KL cubre ambos idiomas, por lo que es adecuado para tareas de continuación de texto en esos idiomas sobre Tensix.
- Base para ajuste fino o destilación: al ser la versión preentrenada y con licencia Apache 2.0, puede servir como punto de partida para adaptaciones posteriores (aunque el ajuste fino sobre formatos BFP requiere herramientas específicas).

## Benchmarks y rendimiento

| Variante | Tamaño empaquetado (GB) | KL media vs BF16 | Posiciones evaluadas |
|---|---|---|---|
| Xylolabs BFP8 | 27,513 | 0,00268 | 8.184 (inglés + coreano) |
| Xylolabs BFP4 | 15,271 | 0,04541 | 8.184 (inglés + coreano) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La comparación completa con rivales se remite a `BENCHMARKS.md` del repositorio, no incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM/memoria: BFP8 requiere ~27,5 GB empaquetados; BFP4 ~15,3 GB. El repo completo ocupa 102,1 GB, pero solo se descarga la carpeta necesaria.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole). No es un modelo pensado para GPU convencional, aunque los pesos en safetensors pueden cargarse con `transformers` en bf16 (requiere ~53 GB en memoria).
- GPU de consumo: no aplicable de forma nativa; la carga en bf16 con `transformers` no cabe en GPUs de consumo típicas (RTX 4090, 24 GB) sin cuantización adicional.
- Opciones de despliegue: `ttnn`/`tt-forge` sobre Tensix; `transformers` con `device_map="auto"` para inspección o pruebas en CPU/GPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B-Tensix BFP8 | 26,5B (MoE) | no disponible | BFP8 / BFP4 | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| google/gemma-4-26B-A4B | 26,5B (MoE) | no disponible | bf16 | Apache 2.0 (según card) | GPU/TPU |
| Versión BFP4 del mismo repo | 26,5B (MoE) | no disponible | BFP4 | Apache 2.0 | Tensix |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoría; la información proporcionada solo incluye la KL frente a BF16 y la referencia Q4_K_M.

## Limitaciones y advertencias

- Es la versión preentrenada: no incluye plantilla de chat ni ajuste por instrucciones, por lo que no debe usarse directamente como asistente conversacional sin ajuste posterior.
- La cuantización BFP4 introduce una degradación medible (KL 0,04541 frente a 0,00268 en BFP8); para tareas sensibles a la fidelidad se recomienda BFP8.
- El soporte de idiomas no está documentado; la evaluación KL solo cubre inglés y coreano.
- No se han publicado benchmarks de tareas (razonamiento, código, matemáticas) para esta cuantización, por lo que el rendimiento real en producción es incierto.
- El modelo está atado a formatos y herramientas de Tenstorrent (`ttnn`, `tt-forge`); no es portable directamente a otros aceleradores sin reconversión.
- Riesgo de alucinación y sesgos: heredados del modelo base, no evaluados en esta cuantización.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso `NOTICE` con los cambios realizados.
- El repositorio mezcla dos variantes (BFP4 y BFP8) en carpetas; descargar la carpeta incorrecta o el repo completo consume 102,1 GB.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper (Gemma 4 Technical Report): https://arxiv.org/abs/2607.02770
- Benchmarks del repositorio: `BENCHMARKS.md` (no enlazado directamente en la información proporcionada)
- Licencia: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix/blob/main/LICENSE
