# ProprietaryLegal/Thomson-1.0-Small-NVFP4

## Resumen

Thomson-1.0-Small-NVFP4 es una cuantizacion NVFP4 del modelo Thomson-1.0-Small de Thomson Reuters, un MoE de la familia Thomson-1.0 construido sobre la arquitectura Qwen3.6-35B-A3B (`qwen3_5_moe`), con 262.144 tokens de contexto y capacidad de vision. El modelo original ha sido entrenado de forma continua por Thomson Reuters para tareas de ambito legal, fiscal y periodistico. Esta version cuantizada la publica PLI Labs, el brazo de investigacion abierta de Proprietary Legal Intelligence, y reduce el checkpoint de 70 GB en BF16 a 22 GB en FP4.

El problema que resuelve esta variante es el coste de despliegue: mantiene el comportamiento del modelo base pero permite servirlo en hardware Blackwell con soporte nativo de FP4 (DGX Spark, B100/B200, RTX 50-series), donde el BF16 original no cabria con comodidad. La cuantizacion se ha realizado con `llm-compressor` de vLLM, siguiendo la receta publicada por RedHat AI para la arquitectura base, y mantiene en BF16 el torre de vision, el `lm_head`, los embeddings, las puertas del router, las puertas de expertos compartidos y los bloques de atencion lineal.

Es relevante ahora porque demuestra un flujo reproducible de cuantizacion FP4 sobre un MoE de ~35B parametros totales con vision y contexto muy largo, orientado a cargas de trabajo legales reales (resumenes de jurisprudencia, borradores de escritos) y no solo a benchmarks sinteticos. La licencia Polyform Strict 1.0.0 limita seriamente el uso comercial, lo que condiciona su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (lineal + completa), familia `qwen3_5_moe` (Qwen3.6-35B-A3B) |
| Parametros totales | 20.840.056.496 (segun safetensors del repo cuantizado); el modelo base se describe como 35B-A3B |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones), con capas selectivas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Polyform Strict 1.0.0 (`polyform-strict-1-0-0`) |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen3.6-35B-A3B con arquitectura `qwen3_5_moe`, que combina bloques de atencion lineal con atencion completa y una capa de mezcla de expertos con aproximadamente 3B parametros activos por token. Incluye torre de vision, por lo que el pipeline es `image-text-to-text`. Thomson Reuters ha aplicado entrenamiento continuo sobre el modelo para especializarlo en dominios legal, fiscal y periodistico; no se detalla en la informacion disponible el volumen de tokens, la composicion del corpus ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta variante es la cuantizacion NVFP4 realizada con `llm-compressor` mediante `QuantizationModifier` con esquema NVFP4 sobre capas `Linear`, excluyendo explicitamente `lm_head`, `visual.*`, `model.visual.*`, `mlp.gate`, `embed_tokens`, `shared_expert_gate` y `linear_attn.*`. La calibracion usa 256 muestras de `HuggingFaceH4/ultrachat_200k` con longitud maxima de 4096 tokens y `moe_calibrate_all_experts=True`. Tambien se copian los tensores MTP (multi-token prediction) al checkpoint cuantizado cuando existen. El proceso se ejecuto en una NVIDIA DGX Spark (GB10 Grace-Blackwell).

## Capacidades

- Generacion de texto y razonamiento en dominios legal, fiscal y periodistico, con entrenamiento continuo especifico del modelo base.
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de vision se conserva en BF16, por lo que la entrada multimodal sigue operativa.
- Contexto muy largo de 262.144 tokens, adecuado para resumenes de expedientes y jurisprudencia extensa.
- Modo de razonamiento compatible con `--reasoning-parser qwen3` en vLLM (etiquetas think).
- Soporte de tool calling y function calling heredado de la familia Qwen3.6, aunque no se documenta explicitamente en la model card.
- Capacidades de agente y razonamiento multi-paso a traves del parser de razonamiento y prefix caching.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Decodificacion con MTP (multi-token prediction) si el checkpoint incluye los tensores correspondientes.

## Casos de uso

- Resumen de jurisprudencia extensa: el modelo puede procesar prompts de decenas de miles de tokens (la evaluacion del autor usa un prompt de 57.929 tokens con una encuesta de 36.000 palabras) y producir resumenes estructurados, gracias al contexto de 262.144 tokens.
- Redaccion de escritos procesales: borradores de declaraciones juradas y mociones (por ejemplo, motion to compel con autoridad SCRCP) con citas verificables, aprovechando el entrenamiento continuo en material legal.
- Revision documental multimodal: al conservar la torre de vision en BF16, puede extraer y razonar sobre texto en imagenes de contratos, formularios o expedientes escaneados.
- Asistencia fiscal interna: clasificacion y sintesis de normativa y documentacion tributaria en flujos de trabajo con recuperacion aumentada, combinando el contexto largo con el conocimiento del dominio.
- Apoyo a redaccion periodistica: resumen y contraste de fuentes extensas, con capacidad de mantener contexto de multiples articulos en una sola ventana.
- Despliegue en hardware de borde con FP4: servir el modelo en una DGX Spark o en RTX 50-series para prototipos y evaluaciones internas, con un checkpoint de 22 GB en lugar de 70 GB.
- Evaluacion comparativa de cuantizacion: usar esta variante como referencia reproducible para medir la perdida de calidad de NVFP4 frente al BF16 en tareas legales reales.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en NVIDIA DGX Spark (GB10, 128 GB unificada) con vLLM v0.25.1 y `--max-model-len 262144`:

| Metrica | Valor |
|---|---|
| Velocidad de generacion (single-stream) | ~41,5 tok/s |
| Prefill (prompt de 5.226 tokens) | 2,6 s |
| Contexto servido | 262.144 |
| Tamano del checkpoint | 22 GB (desde 70 GB en BF16) |

Evaluacion de competencia legal con juez LLM (Claude Haiku 4.5), escala 1-10 en precision, completitud y usabilidad:

| Tarea | Precision | Completitud | Usabilidad | tok/s |
|---|---|---|---|---|
| Resumen de encuesta de jurisprudencia de 36k palabras (prompt de 57,9K tokens) | 8 | 9 | 9 | 31,4 |
| Borrador de declaracion jurada (familia, Carolina del Sur) | no disponible (dato truncado en la informacion) | no disponible | no disponible | no disponible |
| Borrador de motion to compel con autoridad SCRCP | no disponible (dato truncado en la informacion) | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 22 GB; con cache KV para contexto completo de 262.144 tokens el requisito crece de forma significativa, por lo que se recomienda memoria unificada o GPU con 48 GB o mas para contextos largos.
- GPU recomendadas: hardware Blackwell con FP4 nativo, es decir, DGX Spark (GB10), B100/B200 y RTX 50-series. El autor indica que esta pensado para esa clase de hardware.
- Cabe en GPU de consumo: si, en RTX 50-series con suficiente VRAM para el checkpoint; el contexto completo requerira ajustar `--max-model-len` o usar offload.
- Opciones de despliegue: vLLM >= 0.19 (comando de ejemplo en la model card), con `--reasoning-parser qwen3 --enable-prefix-caching` y, en builds compatibles con MoE, `--moe_backend flashinfer_cutlass`. Compatible con transformers y con el formato compressed-tensors. No se documenta soporte de llama.cpp u Ollama para NVFP4.
- Latencia y throughput: ~41,5 tok/s en generacion single-stream y 2,6 s de prefill para 5.226 tokens en DGX Spark GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thomson-1.0-Small-NVFP4 (este) | 20,84B en safetensors (base 35B-A3B) | 262.144 | NVFP4 | Polyform Strict 1.0.0 | Hugging Face, 47 descargas |
| thomsonreuters/Thomson-1.0-Small (base) | 35B-A3B | 262.144 | BF16 | no disponible en la informacion | Hugging Face |
| RedHatAI/Qwen3.6-35B-A3B-NVFP4 | 35B-A3B | no disponible | NVFP4 | no disponible en la informacion | Hugging Face |

La comparativa con alternativas de la misma categoria (modelos legales abiertos de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia Polyform Strict 1.0.0: restringe el uso comercial; es imprescindible revisar los terminos antes de cualquier despliegue en produccion o distribucion.
- Riesgo de alucinacion en citas legales: aunque el modelo este especializado, cualquier autoridad, articulo o referencia jurisprudencial generada debe verificarse manualmente.
- Perdida de calidad por cuantizacion: NVFP4 puede degradar tareas sensibles; el autor no publica comparacion sistematica contra el BF16 en los mismos conjuntos.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles, idioma de las tareas evaluadas.
- Dependencia de hardware Blackwell: el formato NVFP4 no es portable a GPU sin soporte FP4 nativo, lo que limita el despliegue en A100 o H100 sin conversion adicional.
- Evaluacion limitada: el harness legal usa un juez LLM (Claude Haiku 4.5) y solo tres tareas, con datos parcialmente truncados en la informacion disponible; no sustituye una validacion con abogados.
- Sesgos: no se documentan sesgos conocidos ni analisis de robustez en la model card.
- Contexto completo costoso: servir 262.144 tokens exige memoria considerable para la cache KV, aunque el checkpoint sea de 22 GB.
- Procedencia: el repositorio tiene 47 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProprietaryLegal/Thomson-1.0-Small-NVFP4
- Modelo base: https://huggingface.co/thomsonreuters/Thomson-1.0-Small
- Receta de cuantizacion de referencia: https://huggingface.co/RedHatAI/Qwen3.6-35B-A3B-NVFP4
- Herramienta de cuantizacion: https://github.com/vllm-project/llm-compressor
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
- Licencia Polyform Strict 1.0.0: https://polyformproject.org/licenses/strict/1.0.0
- Repositorio de investigacion dsv41-offload: https://huggingface.co/ProprietaryLegal/dsv41-offload
- Codigo dsv41-offload en GitHub: https://github.com/ProprietaryLegal/dsv41-offload
- Harness de medida: https://huggingface.co/ProprietaryLegal/dsv41-window-harness
- Sampled drafting: https://huggingface.co/ProprietaryLegal/dsv41-sampled-drafting
- Post de estado 2026-10-27: https://github.com/ProprietaryLegal/pli-labs/blob/main/research/dgx-spark-offload/2026-10-27-status-and-code.md
