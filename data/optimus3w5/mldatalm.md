# Optimus3w5/mldatalm

## Resumen

El modelo `Optimus3w5/mldatalm` es un adaptador LoRA (PEFT) publicado sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct`, desarrollado por el usuario Optimus3w5. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango (1.081.344 parametros entrenables sobre los 495.114.112 del modelo base, un 0,2184%) que se aplica sobre el transformer de Qwen para adaptarlo a dominios de machine learning, ingenieria de datos y generacion de SQL analitico.

El adaptador se entrena sobre dos conjuntos de datos publicos: `win-wang/Machine_Learning_QA_Collection` (600 muestras, licencia MIT) y `gretelai/synthetic_text_to_sql` (600 muestras, licencia Apache-2.0), con un total de 850 muestras de entrenamiento, 100 de validacion y 50 de evaluacion bloqueada. La arquitectura subyacente es un transformer decoder-only de 0,5B parametros con una ventana de contexto de 32.768 tokens (caracteristica de la familia Qwen2.5), aunque el entrenamiento del adaptador se limita a 512 tokens de longitud de secuencia.

Su relevancia es limitada y fundamentalmente experimental: el propio autor documenta que el resultado del benchmark bloqueado es "mixed", con 17 prompts mejorados, 6 equivalentes y 17 degradados sobre 40. La mejora agregada es de +0,013 puntos (+0,62%) en una escala de 1 a 5, lo que lo convierte en un artefacto de investigacion sobre adaptacion de dominio en modelos compactos, no en una mejora universal sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | 495.114.112 (modelo base) + 1.081.344 (adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; 512 tokens en entrenamiento del adaptador |
| Tipos de cuantizacion | no disponible (entrenado en bfloat16, sin cuantizacion publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango `r=8`, `lora_alpha=16`, `lora_dropout=0.05` y modulos objetivo `[q_proj, k_proj, v_proj, o_proj]`, sin sesgo (`bias=none`) y sin QLoRA (`use_qlora=False`). El modelo base es `Qwen/Qwen2.5-0.5B-Instruct` (revision `main`, digest SHA-256 `634fcd9e3447508412de7f42029573b328078cfe5649f505b1ae450fb380b59e`), un transformer decoder-only de 0,5B parametros con atencion causal estandar y contexto nativo de 32.768 tokens.

El entrenamiento se realizo durante 1 epoch con `batch_size=1`, acumulacion de gradiente de 8, learning rate `2e-4`, `max_seq_length=512`, weight decay `0.01`, warmup ratio `0.05` y semilla 42, totalizando 107 pasos. La perdida final de entrenamiento fue 1,9597 y la de validacion 1,7433. Los pesos del modelo base se preservaron (`base_weights_preserved=True`) y la delta L2 de los pesos entrenables fue 2,0935. No se documenta uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles orientada a preguntas y respuestas sobre machine learning e ingenieria de datos.
- Asistencia en generacion de SQL analitico (text-to-SQL) a partir de esquemas y consultas en lenguaje natural.
- Razonamiento basico sobre evaluacion de modelos ML, ingenieria de features, ETL y sistemas distribuidos, y MLOps.
- Soporte de conversacion multi-turno heredado del modelo base Instruct (chat template de Qwen2.5).
- Capacidad de tool calling y function calling heredada del modelo base, no reforzada por el adaptador.
- Capacidades multilingues limitadas al ingles segun la model card (aunque el base soporta mas idiomas, el adaptador solo declara `en`).
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Experimentacion local de bajo consumo de VRAM: el adaptador permite probar adaptacion de dominio en menos de 1 GB de VRAM en bfloat16, ideal para prototipos en portatiles o GPUs de gama baja.
- Comparativa base vs LoRA en CLI: util para reproducir la evaluacion del autor y estudiar el efecto de un ajuste fino compacto sobre un modelo de 0,5B.
- Generacion asistida de consultas SQL analiticas en entornos de prueba: el adaptador se entrena con `gretelai/synthetic_text_to_sql` y puede emplearse para borradores de consultas sobre esquemas sencillos, siempre con revision humana.
- Respuestas de referencia sobre conceptos de ML: para documentacion interna o FAQs tecnicas donde se acepte un modelo pequeno y se requiera bajo coste de despliegue.
- Investigacion sobre adaptacion de dominio: sirve como caso de estudio reproducible (semilla 42, run ID documentado) para analizar como un LoRA de rango 8 afecta a categorias concretas como `ml_evaluation` (+17,55%) o `feature_engineering` (-17,14%).
- Educacion y ensenanza de PEFT: ejemplo didactico de configuracion LoRA, contabilidad de parametros y evaluacion con rubrica hibrida sobre un conjunto bloqueado de 40 prompts.
- Prototipado de pipelines ETL asistidos: la categoria `etl_distributed_systems` mejora un +8,19% en el benchmark del autor, por lo que puede usarse para generar borradores de codigo o descripciones de pipelines en fase de diseno.

## Benchmarks y rendimiento

Los datos proceden del benchmark del propio autor (`qwen25_05b_base_vs_lora_s42`), con 40 prompts bloqueados, decodificacion greedy (`do_sample=False`), `max_new_tokens=256`, `dtype=bfloat16` y rubrica hibrida v1.0.0.

| Metrica | Base | Adaptado | Delta |
|---|---:|---:|---:|
| Puntuacion ponderada (1-5) | 2,021 | 2,034 | +0,013 (+0,62%) |
| Correctness | 1,700 | 1,800 | +0,100 (+5,88%) |
| Completeness | 1,825 | 1,675 | -0,150 (-8,22%) |
| Relevance | 3,000 | 3,225 | +0,225 (+7,50%) |
| Technical precision | 1,850 | 1,700 | -0,150 (-8,11%) |

| Categoria | Prompts | Base | Adaptado | Delta (%) | W/T/L |
|---|---:|---:|---:|---:|---|
| etl_distributed_systems | 8 | 2,138 | 2,312 | +8,19% | 3/2/3 |
| feature_engineering | 8 | 1,750 | 1,450 | -17,14% | 2/1/5 |
| ml_evaluation | 8 | 1,887 | 2,219 | +17,55% | 5/0/3 |
| mlops | 8 | 2,100 | 2,225 | +5,95% | 4/2/2 |
| sql_analytics | 8 | 2,231 | 1,962 | -12,04% | 3/1/4 |

| Dificultad | Prompts | Base | Adaptado | Delta (%) | W/T/L |
|---|---:|---:|---:|---:|---|
| easy | 10 | 2,530 | 2,550 | +0,79% | 5/1/4 |
| medium | 15 | 1,933 | 1,920 | -0,69% | 7/3/5 |
| hard | 15 | 1,770 | 1,803 | +1,88% | 5/2/8 |

Diagnostico automatico: predicciones exitosas 40/40 en ambos casos; respuestas probablemente truncadas 38 (95,0%) en base frente a 3 (7,5%) en adaptado. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en bfloat16 segun la model card, incluyendo modelo base y adaptador.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien cabe en CPU para inferencia lenta.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), llama.cpp/Ollama tras fusion y conversion a GGUF, vLLM con soporte de adaptadores LoRA, TGI con adaptadores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (0,5B) se espera decodificacion en tiempo real en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Optimus3w5/mldatalm | 0,5B + LoRA 1,08M | 32.768 (base) / 512 (entrenamiento) | Adaptacion de dominio ML/data/SQL | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Modelo instruct generalista | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Modelo instruct generalista | Apache-2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | Modelo instruct compacto | Apache-2.0 | Hugging Face |

La comparativa directa con alternativas de text-to-SQL especializadas no esta disponible en la informacion proporcionada. Frente al base Qwen2.5-0.5B-Instruct, el adaptador ofrece una mejora marginal agregada (+0,62%) con un patron desigual por categoria; frente a modelos mas grandes como Qwen2.5-1.5B, el base de 0,5B queda por debajo en capacidad general, aunque el adaptador no se ha evaluado contra ellos.

## Limitaciones y advertencias

- Resultado de benchmark "mixed": 17 prompts mejoran, 6 empatan y 17 empeoran; no es una mejora universal sobre el modelo base.
- Degradacion en categorias clave: `feature_engineering` (-17,14%) y `sql_analytics` (-12,04%), precisamente una de las areas objetivo del adaptador.
- Perdida de completitud y precision tecnica: -8,22% y -8,11% respectivamente, lo que sugiere respuestas mas breves o menos exactas en algunos casos.
- Solo idioma ingles declarado; no se garantiza comportamiento en castellano ni en otros idiomas.
- Entrenamiento muy corto (1 epoch, 107 pasos, 512 tokens de secuencia): el adaptador no explota la ventana de 32.768 tokens del modelo base.
- Riesgo de alucinacion heredado del modelo base de 0,5B, agravado en dominios tecnicos donde el modelo puede inventar APIs, funciones SQL o metricas.
- Sesgos conocidos: no documentados por el autor; se heredan los del modelo base Qwen2.5-0.5B-Instruct.
- Licencia Apache-2.0 permite uso comercial, pero se debe preservar la atribucion MIT de `win-wang/Machine_Learning_QA_Collection` y la Apache-2.0 del base y del adaptador.
- El autor lo describe explicitamente como artefacto experimental de adaptacion de dominio, no como sustituto listo para produccion del modelo base.
- No hay datos publicados sobre cuantizacion, latencia ni throughput; cualquier despliegue en produccion requiere validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Optimus3w5/mldatalm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset ML QA: https://huggingface.co/datasets/win-wang/Machine_Learning_QA_Collection
- Dataset text-to-SQL: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Libreria PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
