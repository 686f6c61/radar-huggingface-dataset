# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix

## Resumen

Qwen3.6-35B-A3B-Tenstorrent-Tensix es una cuantización del modelo Qwen/Qwen3.6-35B-A3B de Qwen Team, adaptada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base es un transformer híbrido con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a generación de texto, razonamiento y codificación agéntica.

La aportación de esta ficha no es un modelo nuevo, sino un formato de pesos específico para hardware NPU: cuantización en bloque de punto flotante (block-floating-point, BFP4) aplicada a atención, DeltaNet y expertos enrutados/compartidos, manteniendo el resto en bf16. El resultado empaquetado ocupa 20,991 GB frente a los 69,32 GB del modelo en BF16, con una divergencia KL media de 0,05013 respecto a BF16 sobre 8.188 posiciones de texto en inglés y coreano.

Es relevante para quienes despliegan modelos grandes en hardware Tenstorrent en lugar de GPU convencionales: ofrece una ruta de inferencia de un MoE de 35B con pesos de 4 bits empaquetados para tt-metal y ttnn, con scripts de empaquetado y verificación incluidos. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE), incluye capas de atención lineal DeltaNet |
| Parámetros totales | 35.000 millones (aproximado, según denominación del modelo base) |
| Parámetros activos | 3.000 millones (aproximado, según denominación del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 (bfloat4_b) en atención, DeltaNet y expertos enrutados/compartidos; resto en bf16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con índices `quant4.json` y `model.safetensors.index.json` |
| Tamaño empaquetado | 20,991 GB (BFP4) frente a 69,32 GB (BF16) |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Pipeline declarado | image-text-to-text |
| Descargas / likes | 305 / 1 |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con mezcla de expertos que combina capas de atención estándar con capas de atención lineal DeltaNet, según se deduce de los nombres de módulos presentes en los pesos (`linear_attn.in_proj_a`, entre otros). La cuantización de Xylolabs aplica BFP4 a los pesos de atención, DeltaNet y expertos (enrutados y compartidos), dejando el resto de tensores en bf16. El empaquetado se realiza con las herramientas `pack_tensix.py` y `verify_grid.py`, que convierten los tensores a `ttnn.bfloat4_b` con layout TILE y memoria DRAM del dispositivo.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones de decodificación específicas. La model card solo documenta el proceso de cuantización y su fidelidad: la divergencia KL media frente a BF16 es de 0,05013 sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano, frente a 0,0404 de la referencia Q4_K_M de llama.cpp, dentro del límite de 1,5 veces esa referencia.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo base Qwen3.6-35B-A3B.
- Codificación agéntica: el blog del modelo base se titula explícitamente "Agentic Coding Power, Now Open to All".
- Procesamiento image-text-to-text según el pipeline declarado en Hugging Face (a confirmar en el modelo base, ya que la model card no lo detalla).
- Soporte de plantilla de chat mediante `apply_chat_template` del tokenizador.
- Capacidades multilingües: la evaluación KL incluye inglés y coreano, pero no se documenta la lista completa de idiomas.
- Tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar un MoE de 35B sobre NPU Wormhole o Blackhole usando los pesos BFP4 y el stack tt-metal/ttnn, reduciendo la huella de memoria a 20,991 GB frente a 69,32 GB en BF16.
- Investigación en cuantización de bajo bit: comparar la fidelidad BFP4 (KL 0,05013) con Q4_K_M (KL 0,0404) sobre los mismos conjuntos de evaluación para estudiar el impacto del formato de bloque en modelos MoE.
- Prototipado de asistentes de código: aprovechar la orientación a codificación agéntica del modelo base dentro de entornos con aceleradores Tenstorrent.
- Evaluación de pipelines multimodales: el pipeline declarado es image-text-to-text, adecuado para probar entrada de imagen y texto en el stack ttnn.
- Benchmarking de infraestructura: usar los scripts `pack_tensix.py` y `verify_grid.py` para validar el empaquetado y la verificación de pesos en un clúster Tensix antes de producción.
- Docencia y experimentación con hardware alternativo: desplegar un modelo grande en un entorno NPU no-GPU para estudiar latencias, throughput y consumo frente a soluciones CUDA.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización (divergencia KL), no resultados de tareas estándar como MMLU, HumanEval o GSM8K.

| Métrica | BFP4 (este repo) | Q4_K_M (llama.cpp) | BF16 (base) |
|---|---|---|---|
| Tamaño empaquetado (GB) | 20,991 | 21,713 | 69,32 |
| KL media vs BF16 | 0,05013 | 0,0404 | 0 |
| Posiciones evaluadas | 8.188 (WikiText-2 test + Wikipedia coreano) | 8.188 | 8.188 |
| Límite de referencia | 1,5 × Q4_K_M | — | — |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Acelerador objetivo: Tenstorrent Tensix (Wormhole, Blackhole). No está pensado para GPU convencionales, aunque los pesos pueden cargarse en transformers con `dtype="bfloat16"` y `device_map="auto"` para inspección.
- Huella de pesos: 20,991 GB empaquetados en BFP4; 69,32 GB en BF16. Requiere memoria de dispositivo suficiente para el conjunto de pesos más activaciones y caché KV.
- GPU consumer: no aplica como destino principal; con 24 GB de VRAM no cabría el modelo completo en BFP4 sin offload.
- Stack de despliegue: tt-metal v0.81.1 (según el demo del repositorio), ttnn, tt-forge y transformers para carga en CPU/GPU.
- Comandos de referencia: `hf download ... --include "bfp4/*"`, `pack_tensix.py`, `verify_grid.py` y el test `pytest models/demos/blackhole/qwen36/demo/text_demo.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Tenstorrent-Tensix (este) | 35B totales / 3B activos | no disponible | BFP4 + bf16 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | GPU/CPU |
| Qwen3.6-35B-A3B Q4_K_M (llama.cpp) | 35B totales / 3B activos | no disponible | Q4_K_M | Apache 2.0 | CPU/GPU |

La comparativa se limita al mismo modelo base en distintos formatos, ya que no se dispone de datos de benchmarks frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda los sesgos, alucinaciones y limitaciones del modelo base Qwen3.6-35B-A3B.
- La fidelidad BFP4 es ligeramente inferior a Q4_K_M en KL media (0,05013 frente a 0,0404), aunque dentro del margen declarado por el autor.
- La evaluación KL solo cubre inglés y coreano sobre 8.188 posiciones; no hay garantía sobre otros idiomas ni sobre tareas de código o matemáticas.
- Dependencia fuerte del stack Tenstorrent: requiere tt-metal v0.81.1 y ttnn; no es portable directamente a vLLM, llama.cpp u Ollama sin reconversión.
- El pipeline declarado es image-text-to-text, pero la model card no documenta capacidades de visión; conviene verificar en el modelo base antes de usarlo en producción multimodal.
- La licencia Apache 2.0 permite uso comercial, pero el autor incluye un archivo NOTICE con los cambios; debe conservarse en redistribuciones.
- El repositorio pesa 71,9 GB en total (incluye BF16 y otros artefactos), por lo que la descarga selectiva con `--include "bfp4/*"` es imprescindible.
- No hay información sobre longitud de contexto efectiva, idiomas soportados formalmente ni latencias en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
