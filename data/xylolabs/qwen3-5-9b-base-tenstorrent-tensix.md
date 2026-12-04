# Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix

## Resumen

Qwen3.5-9B-Base-Tenstorrent-Tensix es una versión cuantizada del modelo base Qwen3.5-9B-Base de Qwen Team, adaptada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent con arquitectura Tensix (Wormhole y Blackhole). El modelo original es un transformer multimodal de 9.000 millones de parámetros orientado a tareas de imagen-texto-a-texto, y esta variante redistribuye sus pesos en formatos de bloque de coma flotante (BFP4 y BFP8) compatibles con el stack `tt-metal`/`ttnn` de Tenstorrent.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: permite ejecutar un modelo de 9B en hardware NPU que no soporta de forma nativa los formatos estándar de Hugging Face. El repositorio incluye dos carpetas (`bfp4/` y `bfp8/`) con distintos niveles de compresión y fidelidad, además de scripts de empaquetado y verificación.

El modelo base conserva la plantilla de chat de Qwen, pero al ser una variante *base* (no instruction-tuned) su comportamiento es de continuación de texto, no de diálogo instruido. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B-Base), con módulos de atención, MLP y DeltaNet; cuantización en bloque de coma flotante (BFP) para Tensix |
| Parámetros totales | 9.000 millones (heredado del modelo base) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 (`bfloat4_b`) y BFP8 (`bfloat8_b`); referencia BF16 y Q4_K_M de llama.cpp |
| Idiomas soportados | no disponible (la evaluación KL usa texto en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantización (`quant4.json`, `model.safetensors.index.json`); compatible con `ttnn` |

Tamaños empaquetados por carpeta:

| Carpeta | Formatos | Tamaño (GB) | KL medio vs BF16 |
|---|---|---|---|
| `bfp4/` | Atención, MLP y DeltaNet en bfloat4_b (salvo a/b de DeltaNet en bfloat8_b); resto bf16/float32 | 7,965 | 0,02453 |
| `bfp8/` | Atención, DeltaNet y MLP en bfloat8_b; resto bf16/float32 | 11,422 | 0,00064 |
| BF16 (base) | — | 17,91 | 0 |
| Q4_K_M (llama.cpp) | — | 5,780 | 0,02644 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base es un transformer multimodal con módulos de atención, capas MLP y componentes DeltaNet, según se deduce de la descripción de los formatos cuantizados en la model card. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; la model card de esta variante no los detalla.

La innovación técnica de esta ficha es el pipeline de cuantización en bloque de coma flotante (BFP) implementado por Xylolabs mediante el repositorio `tensix-bfp-gptq`. Cada capa se empaqueta en el formato adecuado (`bfloat4_b` o `bfloat8_b`) y se verifica con los scripts `pack_tensix.py` y `verify_grid.py`, que permiten el *round-trip* de valores empaquetados en el dispositivo. La fidelidad se mide con divergencia KL sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de KL medio de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto por continuación (modelo *base*, sin ajuste por instrucciones).
- Procesamiento multimodal imagen-texto-a-texto, según el `pipeline_tag` del repositorio.
- Ejecución en NPU Tenstorrent Wormhole y Blackhole mediante `ttnn`/`tt-metal`.
- Empaquetado y verificación de pesos cuantizados en el dispositivo con scripts incluidos.
- Compatibilidad con la plantilla de chat del modelo base (aunque no está entrenado para seguir instrucciones).
- Idiomas: no confirmados; la evaluación de fidelidad cubre inglés y coreano.
- Tool calling, agentes y razonamiento multi-paso: no disponible (no es un modelo instruction-tuned).

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es ejecutar un modelo de 9B en NPUs Wormhole o Blackhole, donde los pesos estándar de Hugging Face no son directamente compatibles. La carpeta `bfp8/` ofrece la mayor fidelidad (KL 0,00064) para entornos con memoria suficiente.
- Investigación en cuantización BFP: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el pipeline y medir la degradación de cada capa, útil para estudiar el impacto de BFP4 frente a BFP8 en modelos multimodales.
- Prototipado de inferencia multimodal en el borde: con 7,965 GB en BFP4, el modelo puede caber en aceleradores con memoria limitada, adecuado para experimentos de imagen-texto en dispositivos dedicados.
- Evaluación de fidelidad de cuantización: la métrica KL sobre WikiText-2 y Wikipedia coreana sirve como referencia para comparar estrategias de cuantización en otros modelos.
- Generación de texto continuado en pipelines de investigación: al ser un modelo base, es útil para tareas de *completion* y *perplexity* en lugar de diálogo.
- Benchmarking de hardware: comparar throughput y latencia de BFP4 frente a BFP8 en el mismo NPU Tensix para dimensionar despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo proporciona métricas de fidelidad de cuantización:

| Formato | Tamaño (GB) | KL medio vs BF16 |
|---|---|---|
| BFP4 | 7,965 | 0,02453 |
| BFP8 | 11,422 | 0,00064 |
| BF16 | 17,91 | 0 |
| Q4_K_M | 5,780 | 0,02644 |

La evaluación KL cubre 8.188 posiciones de texto en inglés y coreano, con un límite de 1,5 veces la referencia Q4_K_M.

## Requisitos de hardware

- VRAM/memoria estimada: 7,965 GB para BFP4 y 11,422 GB para BFP8 (tamaños empaquetados).
- GPU/NPU recomendadas: NPUs Tenstorrent Wormhole y Blackhole con soporte `tt-metal`/`ttnn`; el modelo está diseñado específicamente para Tensix.
- ¿Cabe en GPU de consumo? No se indica compatibilidad con GPUs de consumo; el formato BFP es específico de Tensix. Para GPUs convencionales habría que usar el modelo base en BF16 o Q4_K_M.
- Opciones de despliegue: `ttnn`/`tt-metal` en Tensix; el código de ejemplo usa `transformers` con `dtype="bfloat16"` para carga, pero el empaquetado real requiere `ttnn`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Base (BF16) | 9B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-Base-Tenstorrent-Tensix (BFP4/BFP8) | 9B | no disponible | safetensors BFP | Apache 2.0 | Hugging Face |
| Q4_K_M (llama.cpp) | 9B | no disponible | GGUF | Apache 2.0 | llama.cpp |

No se dispone de datos de rendimiento de tareas para comparar; la comparación se limita a formato, tamaño y licencia.

## Limitaciones y advertencias

- Es un modelo *base*: no está ajustado por instrucciones, por lo que no sigue órdenes ni mantiene diálogos de forma fiable.
- La cuantización BFP4 introduce una degradación medible (KL 0,02453), superior a la de Q4_K_M (0,02644) en el mismo conjunto de evaluación; BFP8 es mucho más fiel (0,00064).
- El formato está atado al hardware Tensix; no es portable a GPUs convencionales sin reconvertir al modelo base.
- No se dispone de información sobre sesgos, alucinación o cobertura idiomática del modelo base en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el `NOTICE` por los cambios introducidos por Xylolabs.
- El repositorio pesa 33,2 GB y contiene ambas carpetas; descargar solo la necesaria con `--include`.
- La fecha de creación (2026-11-12) y actualización (2026-12-04) indican un artefacto reciente; el soporte de la comunidad es bajo (0 likes, 172 descargas).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
