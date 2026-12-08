# Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix

## Resumen

Qwen2.5-14B-Tenstorrent-Tensix es una redistribución cuantizada del modelo Qwen2.5-14B de Alibaba Qwen, publicada por Xylolabs y optimizada específicamente para su ejecución en las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo ni de un ajuste fino, sino de una conversión de los pesos originales a formatos de bloque en coma flotante (block floating point, BFP) que el hardware Tensix procesa de forma nativa: bfloat8_b y bfloat4_b, junto con capas que permanecen en bf16. El objetivo es reducir el espacio en memoria y acelerar la inferencia sobre aceleradores Tenstorrent (como Wormhole o Blackhole) usando la pila de software tt-metal y ttnn.

El modelo conserva la arquitectura transformer decoder-only del Qwen2.5-14B original, con 14.700 millones de parámetros, y se distribuye en dos carpetas con niveles de cuantización distintos: una variante BFP8 (17,154 GB empaquetados, con divergencia KL media de 0,00178 respecto a BF16) y una variante BFP4 más agresiva (13,756 GB, KL media de 0,08835). Ambas se empaquetan para el hardware mediante los scripts `pack_tensix.py` y `verify_grid.py` incluidos en el repositorio.

La relevancia de esta ficha radica en que muestra el patrón de despliegue de modelos abiertos en aceleradores no-GPU, un nicho creciente frente al dominio de NVIDIA y AMD. Es importante subrayar que se publica como modelo preentrenado (no instruction-tuned): continúa texto y conserva la plantilla de chat del tokenizer base, pero no ha recibido ajuste por instrucciones. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 14,7 mil millones (14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-14B soporta 32.768 tokens nativos, ampliables a 131.072; no confirmado para esta conversion) |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y MLP, resto bf16) y BFP4 (bfloat4_b en gate/up del MLP, bfloat8_b en atencion y down del MLP, resto bf16) |
| Idiomas soportados | en (segun la model card; el modelo base Qwen2.5 es multilingue, pero esta ficha declara solo ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con empaquetado para Tensix via ttnn) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-14B original: un transformer decoder-only denso con atención por ventana deslizante, normalización RMSNorm, activación SwiGLU y RoPE para posiciones. No se ha reentrenado ni ajustado el modelo; el trabajo de Xylolabs consiste exclusivamente en la cuantización de los pesos a formatos de bloque en coma flotante compatibles con el motor Tensix (tt-metal/ttnn). La cuantización se realiza capa a capa con una asignación de formato por módulo: en BFP8, atención y MLP pasan a bfloat8_b y el resto queda en bf16; en BFP4, las proyecciones gate y up del MLP usan bfloat4_b, atención y down_proj usan bfloat8_b, y el resto permanece en bf16.

La evaluación de la cuantización se mide mediante divergencia KL frente a BF16 sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). La variante BFP8 presenta una KL media de 0,00178, prácticamente indistinguible del modelo en bf16, mientras que BFP4 sube a 0,08835, un degradado apreciable que conviene validar por tarea. Los datos de entrenamiento originales (número de tokens, composición del dataset, fases de RLHF/DPO) corresponden al Qwen2.5-14B base y no se detallan en esta conversión; el modelo publicado es el checkpoint preentrenado, sin alineamiento por instrucciones.

## Capacidades

- Generación de texto autoregresiva y continuación de texto (modelo preentrenado, no instruction-tuned).
- Razonamiento y conocimiento general heredados del Qwen2.5-14B base.
- Generación de código y matemáticas a nivel del modelo base (no verificado en esta conversión).
- Capacidades multilingües del modelo base, aunque la model card declara únicamente inglés como idioma soportado.
- Soporte de tool calling / function calling: no disponible en esta conversión (el modelo no está ajustado por instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa al no ser instruction-tuned.
- Capacidad especial: ejecución nativa sobre NPU Tenstorrent Tensix mediante tt-metal/ttnn, con empaquetado de matrices en formatos BFP4/BFP8.
- No incluye visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal; permite ejecutar un modelo de 14B en NPU Tensix con pesos ya empaquetados en BFP8 o BFP4, reduciendo el uso de memoria frente a bf16.
- Investigación en cuantización de bloque: sirve como referencia reproducible para estudiar el impacto de BFP4/BFP8 en la calidad del modelo mediante la métrica KL incluida en la model card.
- Generación de texto por lotes en entornos con aceleradores Tenstorrent: al ser un modelo preentrenado, encaja en pipelines de continuación de texto, resumen extractivo o generación de borradores donde no se requiere seguir instrucciones.
- Base para ajuste fino posterior: al conservar la licencia Apache 2.0 y los pesos en safetensors, puede servir como punto de partida para SFT/DPO sobre hardware Tensix.
- Evaluación comparativa de hardware: útil para medir throughput y latencia de un 14B en NPU frente a GPU, con dos niveles de cuantización para balancear calidad y memoria.
- Prototipado de inferencia en el borde o en entornos con restricciones de memoria: la variante BFP4 (13,756 GB empaquetados) reduce el espacio frente a BFP8 (17,154 GB), aunque con mayor degradado de calidad.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media a BF16 | Posiciones evaluadas |
|---|---|---|---|
| Xylolabs BFP4 | 13,756 | 0,08835 | 8.184 (WikiText-2 test + Wikipedia coreano) |
| Xylolabs BFP8 | 17,154 | 0,00178 | 8.184 (WikiText-2 test + Wikipedia coreano) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card remite a BENCHMARKS.md para la comparación completa, no incluida en los datos proporcionados.

## Requisitos de hardware

- VRAM/DRAM estimada: 17,154 GB para la variante BFP8 y 13,756 GB para BFP4 (tamaños empaquetados; el modelo en bf16 completo ocuparía aproximadamente 28-30 GB).
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn; no está pensado para GPU convencional, aunque los pesos pueden cargarse en PyTorch con `dtype="bfloat16"` y `device_map="auto"`.
- GPU consumer: no aplica como destino principal; la variante BFP4 podría caber en GPU con 16 GB o más, pero sin la aceleración Tensix.
- Opciones de despliegue: tt-metal/ttnn (nativo), scripts `pack_tensix.py` y `verify_grid.py`, y carga vía `transformers` para inspección o inferencia en PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Destino |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix | 14B | no disponible | BFP4 / BFP8 | Apache 2.0 | NPU Tenstorrent |
| Qwen/Qwen2.5-14B (base) | 14B | 32.768 (hasta 131.072) | bf16 | Apache 2.0 | GPU/CPU |
| Qwen2.5-14B-Instruct | 14B | 32.768 (hasta 131.072) | bf16, GGUF, AWQ, GPTQ | Apache 2.0 | GPU/CPU |

La comparación con alternativas cuantizadas para GPU (AWQ, GPTQ, GGUF de la comunidad) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo preentrenado: no sigue instrucciones; responde continuando texto. No debe usarse como asistente conversacional sin ajuste previo.
- Idiomas: la model card declara solo inglés, aunque el modelo base es multilingüe; el soporte real de otros idiomas no está garantizado.
- Calidad en BFP4: la KL media de 0,08835 frente a BF16 indica un degradado apreciable; conviene validar por tarea antes de producción.
- Dependencia de hardware: el empaquetado y la aceleración están ligados a Tenstorrent Tensix (tt-metal/ttnn); fuera de ese hardware se pierde la ventaja principal.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para esta conversión.
- Sesgos: no se documentan análisis de sesgo para esta conversión; se heredan los del Qwen2.5-14B base.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de cambios (NOTICE) y la atribución al modelo base.
- Contexto: la longitud de contexto no se confirma en la información proporcionada; no asumir la ventana extendida del modelo base sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face (no incluido en los datos proporcionados)
