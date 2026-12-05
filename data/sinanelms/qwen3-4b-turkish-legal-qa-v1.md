# sinanelms/Qwen3-4B-Turkish-Legal-QA-v1

## Resumen

Qwen3-4B-Turkish-Legal-QA-v1 es un ajuste fino del modelo base Qwen/Qwen3-4B, desarrollado por el usuario sinanelms, especializado en respuesta a preguntas sobre derecho turco. El modelo parte de la arquitectura transformer densa de Qwen3 (36 capas, 4.022 millones de parametros, ventana de contexto de 40.960 tokens) y se ha entrenado mediante QLoRA de 4 bits sobre un corpus de 278.550 pares pregunta-respuesta juridicos en turco, verificados y depurados, procedentes del dataset sinanelms/hukukisorularV2.

La relevancia de este modelo radica en su enfoque en un dominio vertical muy concreto (derecho turco) y en un idioma de recursos limitados en el ambito juridico. El autor documenta un proceso de evaluacion con separacion estricta entre preguntas cuyas leyes aparecen en entrenamiento (in_domain) y preguntas sobre articulos nunca vistos (unseen_statute), con cero solapamiento declarado, lo que permite medir la capacidad de generalizacion normativa del modelo.

El modelo se distribuye con pesos completos en bfloat16, adaptadores LoRA originales (r=64, alpha=128) y versiones GGUF en cuatro cuantizaciones (Q4_K_M, Q4_K_M-imatrix, Q5_K_M, Q8_0), lo que facilita su despliegue tanto en GPU como en CPU. Esta publicado bajo licencia Apache 2.0 y esta pensado para inferencia directa sin bloque de razonamiento (enable_thinking=False).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 36 capas |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens (max_position_embeddings del modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q4_K_M-imatrix, Q5_K_M, Q8_0; base bfloat16 |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), adaptadores LoRA, GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer denso Qwen3-4B de 36 capas. El entrenamiento se realizo con QLoRA de 4 bits en formato NF4, con rango r=64, lora_alpha=128, lora_dropout=0.05 y computo en bf16, aplicado sobre los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, lo que supone 132.120.576 parametros entrenables. Se ejecuto una epoca completa (4.352 pasos) con batch efectivo de 64, learning rate de 1e-4 con decaimiento coseno, max_seq_len de 1024 y optimizador AdamW_fused, sin pasos con NaN. El entrenamiento se repartio entre una RTX 5070 (pasos 0 a 3500) y una NVIDIA L4 (pasos 3500 a 4352), con un tiempo total documentado de 8.664,19 segundos.

El corpus de entrenamiento consta de 278.550 ejemplos, con 2.000 de validacion (1.000 in_domain y 1.000 unseen_statute) y 1.000 de test. Tras el ajuste, los adaptadores LoRA se fusionaron en los pesos bfloat16 sin cuantizar, con un incremento de perdida de validacion medido de +0.0357 (de 0.9460 a 0.9817). Una decision tecnica destacable es el entrenamiento con enable_thinking=False, es decir, desactivando las etiquetas think del modelo base, para que genere directamente explicacion juridica y referencia a ley y articulo sin bloques de razonamiento intermedios.

## Capacidades

- Generacion de respuestas juridicas en turco con explicacion y cita de ley y numero de articulo.
- Respuesta directa a preguntas de derecho turco, incluyendo preguntas de tipo si/no.
- Referencia normativa: el autor reporta un Exact Article F1 de 0,574 en la version Q8_0 sobre GPU (0,712 en in_domain y 0,446 en unseen_statute).
- Generacion sin etiquetas think y sin filtraciones de caracteres CJK o cirilicos (0/100 en las pruebas del autor).
- Reduccion de bucles de repeticion: 0/100 en la version Q8_0 sobre GPU.
- Capacidad de generalizacion a articulos no vistos durante el entrenamiento (evaluacion unseen_statute).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al turco segun la model card.

## Casos de uso

- Consulta juridica preliminar en turco: el modelo responde preguntas sobre normativa turca citando ley y articulo, util como primera capa de orientacion antes de la revision por un profesional.
- Asistencia a estudiantes de derecho: generacion de explicaciones y referencias normativas para estudio de casos y memorizacion de articulos.
- Clasificacion y respuesta de preguntas de tipo si/no: el modelo esta evaluado especificamente en 18 preguntas de este tipo, con un 77,78% de acierto semantico en Q8_0, adecuado para triaje de consultas.
- Despliegue en CPU para entornos sin GPU: las versiones GGUF Q4_K_M permiten inferencia en CPU a unas 14,94 t/s segun las mediciones del autor, util para prototipos y estaciones de trabajo modestas.
- Despliegue en GPU de consumo: la version Q4_K_M alcanza 160,32 t/s en una RTX 5070, lo que permite atender consultas interactivas en tiempo real.
- Generacion de borradores de documentacion juridica interna: el modelo produce explicaciones con estructura de ley y articulo que pueden servir de base para plantillas revisadas posteriormente por expertos.
- Investigacion sobre adaptacion de dominio en idiomas de bajos recursos: el modelo y su informe tecnico sirven como referencia reproducible de un pipeline QLoRA sobre Qwen3 con evaluacion in_domain/unseen_statute.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de test de 100 preguntas (50 in_domain + 50 unseen_statute, 18 preguntas si/no, n_predict=384, temperature=0.0):

| Modelo / version | Tamano (MiB) | Velocidad (t/s) | Token F1 (global / in / unseen) | Law F1 | Exact Art F1 | Si/no (regex / semantico) | Repeticiones / cortes a 384 |
|---|---:|---:|---|---:|---:|---:|---:|
| Qwen3-0.6B (FT 278k, Q4_K_M CPU) | 461,8 | 78,36 | 0,238 (0,256 / 0,219) | 0,736 | 0,488 | 77,78% (14/18) | 14 / 8 |
| Qwen3-1.7B (FT 278k, Q4_K_M CPU) | 1.056,1 | 27,22 | 0,283 (0,311 / 0,255) | 0,821 | 0,535 | 88,89% (16/18) | 5 / 4 |
| Qwen3-1.7B (FT 278k, Q8_0 CPU) | 1.749,4 | 17,05 | 0,287 (0,324 / 0,251) | 0,842 | 0,539 | 94,44% (17/18) | 5 / 4 |
| Qwen3-4B-v1 (Q4_K_M CPU) | 2.381,6 | 14,94 | 0,304 (0,338 / 0,270) | 0,848 | 0,606 (0,564 unseen) | 61,11% / 72,22% | 2 / 1 |
| Qwen3-4B-v1 (Q4_K_M RTX 5070) | 2.381,6 | 160,32 | 0,305 (0,340 / 0,270) | 0,848 | 0,573 | 66,67% / 72,22% | 1 / 3 |
| Qwen3-4B-v1 (Q4_K_M-imatrix RTX 5070) | 2.381,6 | 153,95 | 0,306 (0,349 / 0,264) | 0,859 | 0,578 (0,718 in) | 66,67% / 66,67% | 1 / 1 |
| Qwen3-4B-v1 (Q5_K_M RTX 5070) | 2.755,7 | 143,47 | 0,299 (0,334 / 0,265) | 0,862 | 0,565 | 66,67% / 72,22% | 3 / 4 |
| Qwen3-4B-v1 (Q8_0 RTX 5070) | 4.082,1 | 112,60 | 0,311 (0,349 / 0,273) | 0,823 | 0,574 (0,712 in) | 72,22% / 77,78% | 0 / 0 |

Perdida de validacion durante el entrenamiento (2.000 preguntas): 2,5450 en el modelo base, 1,1503 en el paso 1.000, 0,9460 al final del QLoRA y 0,9817 tras fusionar en bf16. La perplejidad final del QLoRA es 2,58 (12,74 en el modelo base).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda una GPU con 16 GB o mas para contexto largo.
- Version Q8_0 GGUF: 4,28 GB de pesos; cabe en GPUs de consumo con 8 GB o mas (por ejemplo, RTX 5070, RTX 4060 Ti 16 GB).
- Version Q5_K_M GGUF: 2,89 GB; cabe en GPUs de 6-8 GB.
- Version Q4_K_M GGUF: 2,50 GB; viable en GPU de 4-6 GB y en CPU.
- GPU recomendadas: RTX 5070 (mediciones del autor: 160,32 t/s con Q4_K_M, 112,60 t/s con Q8_0), NVIDIA L4 (usada en entrenamiento), A100/H100 para despliegues concurrentes.
- Opciones de despliegue: transformers, llama.cpp (formatos GGUF), text-generation-inference (tag endpoints_compatible), Ollama mediante importacion de GGUF.
- Throughput medido en CPU: 14,94 t/s con Q4_K_M y 17,05 t/s con Q8_0 en el hardware del autor (modelo de 1.7B como referencia comparativa a 27,22 t/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Turkish-Legal-QA-v1 | ~4,02 B | 40.960 | QA juridica en turco | Apache 2.0 | Hugging Face (safetensors, LoRA, GGUF) |
| Qwen3-1.7B (FT 278k, mismo autor) | ~1,7 B | no disponible | QA juridica en turco | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (FT 278k, mismo autor) | ~0,6 B | no disponible | QA juridica en turco | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | ~4,02 B | 40.960 | Proposito general, multilingue | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de datos de otros modelos especializados en derecho turco en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo solo esta entrenado y evaluado para derecho turco; su uso fuera de ese ambito o idioma no esta validado.
- Riesgo de alucinacion normativa: aunque cita ley y articulo, el Exact Article F1 es de 0,574 en Q8_0 (0,446 en unseen_statute), por lo que una parte relevante de las referencias puede ser incorrecta.
- Rendimiento limitado en preguntas si/no: el mejor resultado semantico es del 77,78% (14/18), lo que implica errores en aproximadamente una de cada cuatro preguntas de este tipo.
- Diferencias entre cuantizaciones: la perdida de validacion sube de 0,9460 (QLoRA) a 0,9817 (bf16 fusionado), y el rendimiento varia entre Q4_K_M, Q5_K_M y Q8_0; conviene validar la cuantizacion elegida en el caso de uso concreto.
- Sesgos no documentados: la model card no incluye analisis de sesgos, por lo que no se puede descartar sesgo en el corpus juridico de origen.
- No se documenta soporte de tool calling, agentes ni multimodalidad; no debe asumirse su disponibilidad.
- Uso profesional: no sustituye el asesoramiento de un abogado; cualquier salida debe ser revisada por un profesional cualificado antes de su uso real.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido juridico generado recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v1
- Versiones GGUF: https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Informe tecnico: https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v1/blob/main/reports/TEKNIK_ANALIZ_RAPORU.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
