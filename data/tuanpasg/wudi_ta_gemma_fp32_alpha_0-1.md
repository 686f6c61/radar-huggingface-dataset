# tuanpasg/wudi_ta_gemma_fp32_alpha_0.1

## Resumen

`wudi_ta_gemma_fp32_alpha_0.1` es un checkpoint resultante de la fusión de tres modelos fine-tuned derivados de `google/gemma-2-2b` mediante un algoritmo propietario denominado `wudi_merge`. Lo publica el usuario `tuanpasg` en Hugging Face sin pipeline declarado, sin licencia especificada y sin métricas de evaluación. La operación combina los checkpoints `MergeBench/gemma-2-2b_instruction`, `MergeBench/gemma-2-2b_math` y `MergeBench/gemma-2-2b_coding`, con la intención de consolidar en un único modelo las capacidades de instrucción, matemáticas y código.

El modelo cuenta con 2.614.341.888 parámetros según los metadatos del Hub, lo que concuerda con la arquitectura Gemma 2 de 2B, y se almacena en safetensors con un tamaño de repositorio de 5,3 GB, coherente con pesos en fp32/bf16. La fusión se ejecutó en CPU con `device_map: "cpu"`, `dtype: "bfloat16"`, 300 iteraciones y una duración de 7.580,317 segundos (aproximadamente 2 horas y 6 minutos).

Su relevancia es limitada y experimental: se trata de un artefacto de investigación sobre técnicas de model merging (concretamente una variante de task arithmetic con regularización e iteraciones) más que de un modelo listo para producción. Al no publicarse benchmarks ni licencia, su uso queda restringido a experimentación y evaluación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 2 (transformer decoder-only), según tag `gemma2` |
| Parámetros totales | 2.614.341.888 (~2,6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Gemma 2 2B soporta 8K, pero no se indica en la ficha) |
| Tipos de cuantización | No disponible (pesos publicados en fp32/bf16; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-2-2b`, un transformer decoder-only con atención por ventanas deslizantes alternada y atención global, además de logits soft-capping. No se ha realizado entrenamiento desde cero: el checkpoint es el resultado de una fusión de pesos (model merging) entre tres adaptaciones del modelo base.

El algoritmo empleado, `wudi_merge`, combina la variante `wudi_all_linear` con esparcimiento `ties_sparsify`, un factor `wudi_K = 0.7`, `wudi_alpha = 0.1`, learning rate de 1e-5, weight decay 0 y `wudi_cfs_ridge = 0.0`. Se ejecutaron 300 iteraciones con `wudi_warm_start = false` y un fallback a `task_arithmetic` con `scaling = 1.0`. Los módulos de embeddings y `lm_head` se excluyeron del merge mediante los patrones `.*embed_tokens\.weight$` y `.*lm_head\.weight$`, de modo que permanecen con los valores del modelo base. El proceso se ejecutó en CPU con dtype bfloat16, aunque la configuración declara `wudi_device: "cuda"` para el bucle de fusión.

No se dispone de información sobre dataset de entrenamiento, número de tokens, uso de RLHF/DPO ni innovaciones adicionales más allá de la propia técnica de merge.

## Capacidades

- Generación de texto en inglés y otros idiomas del modelo base (no verificados en esta publicación).
- Razonamiento matemático: heredado del checkpoint `MergeBench/gemma-2-2b_math`, aunque sin evaluación que lo confirme.
- Generación de código: heredado de `MergeBench/gemma-2-2b_coding`, igualmente sin evaluación disponible.
- Seguimiento de instrucciones: heredado de `MergeBench/gemma-2-2b_instruction`.
- Capacidad conversacional multi-turno: previsible por la base Gemma 2, no verificada.
- Soporte de tool calling / function calling: no disponible de forma nativa en la arquitectura de Gemma 2 2B.
- Modo de razonamiento con etiquetas think: no disponible.
- Capacidades multimodales (visión, audio): no disponibles (Gemma 2 2B es solo texto).

## Casos de uso

- Evaluación de técnicas de merging: el checkpoint sirve como caso de estudio para comparar `wudi_merge` frente a Linear, Task Arithmetic, TIES-Merging o DARE realizados sobre el mismo trío de checkpoints.
- Reproducibilidad de experimentos de model merging: los parámetros completos (`wudi_K`, `wudi_alpha`, iteraciones, exclusión de `embed_tokens` y `lm_head`) están documentados y permiten reproducir la fusión en un entorno propio.
- Investigación sobre interferencia de tareas: permite analizar si la fusión degrada una capacidad al reforzar otra (por ejemplo, si el merge de math y coding perjudica el seguimiento de instrucciones).
- Base para cuantización y despliegue local experimental: al tener 2,6B parámetros, el modelo puede cuantizarse a 4 bits y ejecutarse en GPUs de consumo, aunque no se publican cuantizaciones oficiales.
- Prototipado de asistentes de código matemático: como punto de partida para pipelines internos donde se quiera comprobar si el merge proporciona capacidades combinadas de matemáticas y programación.
- Estudio de esparcimiento TIES: al usar `ties_sparsify` con `K = 0.7`, permite analizar el impacto de la tasa de retención de pesos en la calidad final del modelo fusionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de las tareas fusionadas, ni comparaciones con el modelo base o con los checkpoints individuales.

## Requisitos de hardware

- VRAM estimada en fp32/bf16: alrededor de 5,2 GB para pesos (2,6B × 2 bytes en fp16/bf16) más overhead de activaciones y KV cache; en fp32 serían unos 10,4 GB.
- VRAM estimada en 4-bit: aproximadamente 1,6-1,8 GB de pesos, con margen para activaciones en GPUs de 8 GB.
- GPUs recomendadas: RTX 4090, RTX 3090, A100 40/80 GB, H100 para despliegues de alto rendimiento.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070 y superiores con cuantización o bf16.
- Opciones de despliegue: llama.cpp (requiere conversión a GGUF), Ollama (tras cuantizar), vLLM, TGI, transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles; al no publicarse cuantizaciones oficiales, el rendimiento real dependerá del backend elegido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wudi_ta_gemma_fp32_alpha_0.1 | 2,6B | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) | Merge experimental sin evaluación |
| google/gemma-2-2b | 2,6B | 8K | Gemma Terms of Use | Ampliamente disponible | Modelo base oficial, evaluado y con cuantizaciones |
| MergeBench/gemma-2-2b_instruction | 2,6B | 8K | No disponible en la ficha | Hugging Face (origen del merge) | Checkpoint especializado en instrucciones |
| MergeBench/gemma-2-2b_math | 2,6B | 8K | No disponible en la ficha | Hugging Face (origen del merge) | Checkpoint especializado en matemáticas |

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia de que el merge produzca un modelo mejor que el base o que los checkpoints individuales.
- Licencia no declarada: no se puede asumir uso comercial sin verificar previamente la licencia de Gemma 2 y de los checkpoints de origen.
- Cero descargas y cero likes: indica que el modelo no ha sido validado por la comunidad.
- Riesgo de alucinación: inherente a los modelos de 2B y no evaluado en esta publicación.
- Interferencia de tareas: el merging puede degradar capacidades individuales al consolidar tres dominios; sin evaluación, no se puede descartar.
- Exclusión de embeddings y `lm_head`: estos módulos provienen del modelo base y pueden no estar alineados con los checkpoints fusionados.
- Ejecución en CPU del merge: puede haber diferencias numéricas respecto a una fusión en GPU.
- Idiomas soportados no declarados: el uso multilingüe queda sin garantías.
- No hay archivos GGUF ni cuantizaciones publicadas: cualquier despliegue eficiente exige conversión propia.

## Enlaces

- Hugging Face: https://huggingface.co/tuanpasg/wudi_ta_gemma_fp32_alpha_0.1
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Checkpoint de instrucción (origen): https://huggingface.co/MergeBench/gemma-2-2b_instruction
- Checkpoint de matemáticas (origen): https://huggingface.co/MergeBench/gemma-2-2b_math
- Checkpoint de código (origen): https://huggingface.co/MergeBench/gemma-2-2b_coding
