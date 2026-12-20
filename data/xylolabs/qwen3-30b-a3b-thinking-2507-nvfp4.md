# Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4

## Resumen

Qwen3-30B-A3B-Thinking-2507-NVFP4 es una cuantizacion en formato NVFP4 (W4A16, ModelOpt) del modelo Qwen/Qwen3-30B-A3B-Thinking-2507, publicada por Xylolabs. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, especializado en razonamiento con modo de pensamiento extendido ("thinking mode"), que el autor distribuye cuantizado para reducir el peso en disco de 61,07 GB en BF16 a 18,09 GB repartidos en 4 shards safetensors.

La cuantizacion convierte los 18.624 pesos lineales de atencion y expertos MoE a 4 bits en formato E2M1 con micro-escalas E4M3 (group_size=16), manteniendo en BF16 exacto los embeddings, la `lm_head`, las capas RMSNorm y las 48 puertas de enrutamiento MoE. El modelo esta pensado para servir con vLLM en GPUs NVIDIA Blackwell o Hopper/Ada mediante cuantizacion weight-only W4A16 NVFP4, y conserva la licencia Apache 2.0 del modelo base.

Su relevancia radica en que permite desplegar un modelo de razonamiento de 30B MoE con contexto largo en un huella de memoria mucho menor, con una degradacion medida muy baja frente al BF16 original (KL media de 0,0164 y 94,95% de acuerdo Top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), cuantizacion weight-only W4A16 NVFP4 (ModelOpt) |
| Parametros totales | 30B (modelo base Qwen3-30B-A3B) |
| Parametros activos | ~3B (A3B, MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (4-bit E2M1 con micro-escalas E4M3, group_size=16); pesos de atencion y expertos MoE cuantizados, embeddings/lm_head/RMSNorm/routers en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 18,09 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-30B-A3B-Thinking-2507, un transformer de tipo Mixture of Experts con 30B parametros totales y ~3B activos por token, disenado para tareas de razonamiento con modo thinking. Esta version concreta no reentrena el modelo: es una cuantizacion post-entrenamiento realizada con NVIDIA ModelOpt en formato NVFP4 W4A16. Los 18.624 pesos lineales de atencion y de expertos MoE se representan en 4 bits E2M1 con micro-escalas E4M3 y tamano de grupo 16, mientras que los componentes sensibles a la precision (embeddings, `lm_head`, RMSNorm y las 48 puertas de enrutamiento MoE) permanecen en BF16 exacto del modelo original.

La evaluacion publicada por el autor se realizo en una GPU NVIDIA H200 SXM comparando contra el BF16 upstream (commit `144afc2f379b`). No se dispone de detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si hubo RLHF/DPO, ya que la model card de esta cuantizacion no los incluye.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento extendido (etiquetas think gestionadas por `--reasoning-parser qwen3` en vLLM).
- Razonamiento matematico y resolucion de problemas complejos, heredado del modelo base Thinking-2507.
- Generacion y comprension de codigo (capacidad del modelo base Qwen3).
- Soporte de conversaciones multi-turno (tag `conversational`).
- Capacidades multilingues: no detalladas en la informacion disponible.
- Compatible con endpoints (tag `endpoints_compatible`) y servible mediante vLLM con `--quantization modelopt_fp4`.
- No se documentan capacidades de vision, audio ni tool calling en la informacion proporcionada para esta cuantizacion.

## Casos de uso

- Razonamiento y resolucion de problemas en produccion: el modelo mantiene el modo thinking del base y puede usarse para tareas de analisis, matematicas y planificacion donde se requiere una cadena de razonamiento antes de la respuesta final, con una huella de 18,09 GB en lugar de 61 GB.
- Asistente de codigo autoalojado: al ser un MoE con ~3B parametros activos, ofrece un coste de inferencia por token bajo y puede integrarse en entornos de desarrollo internos para generacion, explicacion y revision de codigo.
- Despliegue en GPUs Hopper/Ada con memoria limitada: la cuantizacion W4A16 NVFP4 permite servir el modelo en configuraciones donde el BF16 no cabe, manteniendo un acuerdo Top-1 del 94,95% frente al original.
- Servicio de chat multi-turno: el tag `conversational` y el parser de razonamiento de vLLM permiten exponerlo como endpoint de chat con separacion de la traza de pensamiento.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, utiles para estudiar el compromiso precision/tamano en modelos MoE de razonamiento.
- Pipelines de investigacion en IA: al conservar licencia Apache 2.0 y pesos en safetensors compatibles con transformers, puede integrarse en experimentos de evaluacion de modelos cuantizados sin restricciones de licencia comercial.

## Benchmarks y rendimiento

Evaluacion del autor en NVIDIA H200 SXM frente al BF16 upstream (`Qwen/Qwen3-30B-A3B-Thinking-2507` @ `144afc2f379b`):

| Precision | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Mean Top-1 | Greedy Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| W4A16_NVFP4 | 18,09 GB | 0,0164 | 0,0142 | 0,0186 | 0,0164 | 94,95% | 32/33 (BF16: 32/33) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 18,09 GB en pesos; con overhead de activaciones y KV cache, el modelo requiere aproximadamente 20-24 GB de VRAM para contexto moderado (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: NVIDIA H200 SXM (usada en la evaluacion del autor), Blackwell y Hopper/Ada segun la model card para W4A16 NVFP4.
- Cabe en GPUs consumer de gama alta con 24 GB (por ejemplo RTX 4090) en teoria por tamano de pesos, aunque el soporte de NVFP4 en consumer no esta confirmado en la informacion disponible.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --reasoning-parser qwen3`. No se documentan otras opciones (llama.cpp, Ollama, TGI) para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4 | 30B totales / ~3B activos | no disponible | NVFP4 W4A16, 18,09 GB | Apache 2.0 | Cuantizacion del Qwen3-30B-A3B-Thinking-2507, Mean Top-1 94,95% vs BF16 |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (BF16) | 30B totales / ~3B activos | no disponible | BF16, 61,07 GB | Apache 2.0 | Modelo base sin cuantizar; mayor huella de memoria |
| Otras cuantizaciones del mismo base (no disponibles en la informacion) | 30B / ~3B | no disponible | no disponible | Apache 2.0 | No se dispone de datos comparativos |

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia medible frente al BF16 (Mean KL 0,0164; acuerdo Top-1 94,95%), por lo que puede haber diferencias en respuestas concretas respecto al modelo original.
- El soporte de NVFP4 W4A16 depende de vLLM con `--quantization modelopt_fp4` y de GPUs Blackwell/Hopper/Ada; no hay evidencia de soporte en otros runtimes.
- Los embeddings, `lm_head`, RMSNorm y routers se mantienen en BF16, por lo que el ahorro de memoria no es proporcional en todos los componentes.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos en la informacion proporcionada; al ser un modelo de razonamiento con modo thinking, el riesgo de alucinacion persiste como en el base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-30B-A3B-Thinking-2507.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; no debe usarse para inferir VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4/blob/main/accuracy-by-size.csv
