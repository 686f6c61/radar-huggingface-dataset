# Xylolabs/gemma-4-E2B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

Este repositorio contiene los pesos de `google/gemma-4-E2B-it-qat-q4_0-unquantized` reempaquetados y cuantizados por Xylolabs para su ejecución sobre las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo, sino de una distribución de pesos del modelo Gemma 4 E2B (variante instruction-tuned, cuantizada por el propio Google mediante QAT) adaptada a los formatos de bloque flotante que consumen las unidades Tensix a través de `tt-metal`/`ttnn` y `tt-forge`. El pipeline declarado es `any-to-any`, lo que indica un modelo multimodal con entradas y salidas de distinto tipo (texto, visión y audio, según los tensores bf16 que se conservan intactos).

La relevancia de esta ficha es acotada pero concreta: permite ejecutar un modelo Gemma 4 de la familia E2B sobre hardware de Tenstorrent sin recurrir a cuantizaciones genéricas tipo GGUF, usando formatos nativos `bfloat4_b` y `bfloat8_b`. El repositorio incluye dos carpetas de formato (`bfp4-mlp/` y `bfp8/`) con métricas de degradación medidas frente a BF16 (KL medio y top-1 sobre texto en inglés y coreano), además de scripts de empaquetado y verificación.

El tamaño total del repo es de 14,8 GB, aunque cada carpeta empaquetada ocupa bastante menos (6,758 GB para `bfp4-mlp/` y 7,536 GB para `bfp8/`). La licencia es Apache 2.0, heredada del modelo base. Creado el 29 de noviembre de 2026, cuenta con cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, variante E2B), con capas de atención y MLP; pesos cuantizados en block floating point para Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la nomenclatura E2B sugiere una variante eficiente, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (MLP gate/up/down), bfloat8_b (atención q/k/v/o y MLP en la carpeta bfp8), bf16 para LM head, embeddings, normas y torres de visión/audio; referencia Q4_0 (llama.cpp) |
| Idiomas soportados | no disponible (las métricas de evaluación cubren inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tensores empaquetados en BFP4/BFP8; incluye `quant4.json`, `model.safetensors.index.json`, `pack_tensix.py` y `verify_grid.py` |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B en su variante instruction-tuned, cuantizada por Google mediante quantización consciente del entrenamiento (QAT) en Q4_0. Sobre ese checkpoint, Xylolabs aplica una cuantización post-entrenamiento orientada a los formatos de bloque flotante de Tensix: en `bfp4-mlp/` las matrices del MLP (gate, up, down) se almacenan en `bfloat4_b`, mientras que las proyecciones de atención (q, k, v, o) se mantienen en `bfloat8_b`; en `bfp8/` todas esas matrices se guardan en `bfloat8_b`. El resto de tensores (LM head, embeddings, normas, torres de visión y audio) permanece en bf16.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al informe técnico de Gemma 4 (arXiv 2607.02770), que se cita pero no se reproduce. La innovación técnica destacable es el empaquetado en formatos nativos de Tenstorrent con verificación de ida y vuelta (`verify_grid.py` con `--device`) y métricas de degradación publicadas (KL medio y top-1) frente a BF16 y frente a Q4_0 de llama.cpp, lo que permite comparar la pérdida de calidad de cada formato.

## Capacidades

- Generación de texto y razonamiento conversacional en modo chat (la model card muestra el uso con `apply_chat_template`).
- Capacidades multimodales de tipo any-to-any: el pipeline declarado es `any-to-any` y se conservan en bf16 los tensores de visión y audio, lo que sugiere entrada de imagen y audio además de texto.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades multilingües: las métricas de evaluación incluyen inglés y coreano, aunque la lista oficial de idiomas no está disponible.
- Ejecución sobre NPU Tensix mediante `ttnn` (formatos `bfloat4_b` y `bfloat8_b`, layout TILE, memoria DRAM).
- Compatibilidad con `transformers` (`Gemma4ForConditionalGeneration`) para inferencia estándar en GPU/CPU con los pesos empaquetados.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Cargar `bfp4-mlp/` o `bfp8/` en una NPU Tensix mediante `ttnn.as_tensor` permite ejecutar Gemma 4 E2B sin GPU, aprovechando los formatos nativos de bloque flotante y reduciendo el peso en DRAM (6,758 GB frente a 9,26 GB en BF16).
- Evaluación de degradación por cuantización: las métricas de KL medio y top-1 publicadas permiten decidir entre `bfp4-mlp/` (top-1 88,34 %) y `bfp8/` (top-1 98,23 %) según la tolerancia a pérdida de calidad en una aplicación concreta.
- Investigación en formatos de bloque flotante: los scripts `pack_tensix.py` y `verify_grid.py` sirven para validar el empaquetado de matrices y estudiar el impacto de BFP4/BFP8 en modelos multimodales.
- Prototipado multimodal en entornos con NPU: al conservar visión y audio en bf16, el modelo puede usarse para tareas que combinen texto e imagen en pipelines que ya integren `tt-forge`.
- Comparación de backends de cuantización: disponer de Q4_0 (llama.cpp) y BFP4/BFP8 en el mismo repo facilita estudios comparativos de calidad y rendimiento entre ecosistemas.
- Inferencia en `transformers` con pesos ya cuantizados: la carpeta `bfp4-mlp/` puede cargarse con `device_map="auto"` en GPU para pruebas rápidas antes de portar a Tensix.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a BF16 sobre 7.968 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con plantilla de chat:

| Formato | Tamano empaquetado (GB) | KL medio vs BF16 | Top-1 (%) |
|---|---|---|---|
| `bfp4-mlp/` | 6,758 | 0,06007 | 88,34 |
| `bfp8/` | 7,536 | 0,00154 | 98,23 |
| BF16 (base) | 9,26 | 0 | 100 |
| Q4_0 (llama.cpp) | 3,350 | 0,04435 | 89,47 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 6,758 GB para `bfp4-mlp/` y 7,536 GB para `bfp8/` en pesos empaquetados; el repo completo ocupa 14,8 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent mediante `ttnn` (`bfloat4_b`, `bfloat8_b`, layout TILE, `DRAM_MEMORY_CONFIG`).
- GPU consumer: los pesos en safetensors pueden cargarse con `transformers` en `bfloat16` con `device_map="auto"`; una GPU con 10-12 GB de VRAM sería suficiente para los pesos empaquetados, aunque no se especifica en la información.
- Opciones de despliegue: `transformers` (GPU/CPU), `ttnn`/`tt-metal` y `tt-forge` (Tensix). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-qat-q4_0-unquantized-Tenstorrent-Tensix | no disponible | no disponible | BFP4/BFP8 safetensors | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E2B-it-qat-q4_0-unquantized (base) | no disponible | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face |
| Q4_0 (llama.cpp) del mismo checkpoint | no disponible | no disponible | GGUF Q4_0 | Apache 2.0 | Generado localmente |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: es una redistribución cuantizada de Gemma 4 E2B; cualquier limitación del modelo base (sesgos, alucinaciones, idiomas) se hereda.
- La model card no documenta sesgos conocidos ni tasas de alucinación.
- La cuantización BFP4 en el MLP degrada notablemente la fidelidad: top-1 del 88,34 % frente a BF16, lo que puede ser inaceptable en tareas sensibles a la precisión.
- Las métricas de evaluación solo cubren inglés y coreano; el rendimiento en castellano no está medido.
- La licencia Apache 2.0 se hereda del modelo base, pero la model card advierte que el repositorio del modelo base no incluye fichero LICENSE, por lo que se usa el texto estándar; conviene revisar los términos de Gemma 4 antes de uso comercial.
- El soporte está orientado a hardware Tenstorrent; fuera de ese ecosistema, la ventaja de los formatos BFP se pierde y el modelo se comporta como una cuantización de precisión mixta convencional.
- Repositorio con cero descargas y cero likes: sin validación comunitaria ni soporte documentado más allá de la propia model card.
- El nombre del repo contiene una errata ("Tenstorrent" en lugar de "Tenstorrent" en el ID original), lo que puede dificultar búsquedas.
- No se especifican longitud de contexto, número de parámetros ni idiomas oficiales, lo que limita la evaluación previa al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Repositorio de código (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/5c52065fffec88021a0703a1bfe5266e4c674711
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Informe técnico de Gemma 4 (arXiv): https://arxiv.org/abs/2607.02770
