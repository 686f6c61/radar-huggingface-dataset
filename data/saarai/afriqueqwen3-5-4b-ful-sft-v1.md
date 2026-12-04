# SaarAI/AfriqueQwen3.5-4B-ful-sft-v1

## Resumen

AfriqueQwen3.5-4B-ful-sft-v1 es un ajuste fino supervisado de parametros completos (full fine-tuning) del modelo McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, desarrollado por SaarAI para mejorar el rendimiento en fula (pulaar, pular, fulfulde), una lengua africana de la familia atlantica. El modelo parte de una arquitectura Qwen3.5 de aproximadamente 4.540 millones de parametros y se entrena con LLaMA-Factory sobre el conjunto de datos SaarAI/ful-post-training, que reune 58.911 filas de entrenamiento en diversas variedades del fula.

La relevancia del modelo reside en su enfoque en una lengua de bajos recursos: el ajuste fino busca corregir la brecha de rendimiento del modelo base en tareas como comprension lectora (Belebele) y clasificacion tematica (SIB-200), donde pasa de 22,9 a 30,3 y de 36,8 a 73,5 respectivamente. Es un modelo multimodal (image-text-to-text) segun sus etiquetas, aunque el entrenamiento se centra en generacion de texto conversacional.

El checkpoint publicado corresponde al paso 3.500 de 5.523 (epoca 1,90), seleccionado por tener la menor perdida de validacion (1,3391). No se publican los pesos de la ultima epoca por sobreajuste. La licencia es CC BY 4.0, aunque las licencias de las fuentes de datos no se filtraron durante el entrenamiento, lo que introduce cautelas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), multimodal image-text-to-text segun etiquetas |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud de corte de entrenamiento: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bf16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | ff (fula), en (ingles), fr (frances) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 |
| Dataset de entrenamiento | SaarAI/ful-post-training |
| Tamano del repositorio | 9,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 del modelo base, un transformer denso de 4,54 mil millones de parametros con capacidades multimodales (image-text-to-text). El ajuste fino es de parametros completos en bf16 puro, usando AdamW de 8 bits y kernels Liger, sin DeepSpeed. Se emplea la plantilla `qwen3_5_nothink` con longitud de corte de 4096 tokens y lotes agrupados por longitud.

El entrenamiento se realizo sobre las 58.911 filas de entrenamiento y 380 de validacion de SaarAI/ful-post-training, siguiendo la receta Walia-LLM: las tareas se convierten en instrucciones mediante plantillas y se anaden conjuntos de chat existentes. La tasa de aprendizaje fue 1e-5 con decaimiento coseno durante 3 epocas (5.523 pasos), batch efectivo de 32 (16 x 2 de acumulacion), 3% de warmup y una duracion total de 3,5 horas. Se evaluo y guardo checkpoint cada 250 pasos. El checkpoint publicado (paso 3.500, epoca 1,90) tiene perdida de validacion de 1,3391, frente a 1,3629 en el ultimo paso, lo que indica sobreajuste en las epocas posteriores. La perdida de entrenamiento media fue 1,707 en la epoca 1, 1,315 en la epoca 2 y 1,188 en la epoca 3.

## Capacidades

- Generacion de texto conversacional multi-turno en fula, ingles y frances.
- Traduccion entre ingles y fula, arabe y fula, y frances y fula (segun las tareas del dataset).
- Generacion de articulos y titulos a partir de contenido (entrenado con la Wikipedia en fula).
- Continuacion de texto y clasificacion tematica.
- Generacion de codigo y respuesta a preguntas de programacion (tarea code_chat, aunque el corpus es traduccion automatica).
- Capacidades multimodales heredadas del modelo base (image-text-to-text), no verificadas en el ajuste fino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: la plantilla de entrenamiento es `qwen3_5_nothink`, por lo que no se entrena el modo de razonamiento explicito.

## Casos de uso

- Traduccion ingles-fula y frances-fula en entornos de documentacion: el modelo se entreno con 8.125 filas por direccion en ingles-fula y 1.709 en frances-fula, por lo que puede emplearse para traducir textos administrativos o educativos, aunque la calidad depende de la variedad.
- Generacion de articulos para la Wikipedia en fula: con 19.482 filas de wikipedia_ff, el modelo puede redactar borradores de articulos y titulos a partir de datos estructurados o resumenes.
- Clasificacion tematica de textos en fula: entrenado con la particion de entrenamiento de SIB-200 (674 filas), es adecuado para etiquetar documentos por tema en flujos de catalogacion.
- Atencion al cliente en fula: puede gestionar conversaciones multi-turno basicas (302 filas de WikiConversations y 302 de chat), aunque el soporte conversacional es limitado y conviene validar con hablantes nativos.
- Asistencia a la traduccion en ONG y organismos publicos: util para preprocesar y borrador de traducciones en pulaar y fulfulde nigeriano, con revision humana obligatoria por la mezcla de variedades.
- Generacion de preguntas y respuestas sobre codigo en fula: la tarea code_chat (11.940 filas) permite prototipar asistentes de programacion para comunidades fulanoparlantes, aunque el corpus es traduccion automatica y requiere verificacion.
- Investigacion linguistica: como punto de partida para experimentos de ajuste fino en lenguas de bajos recursos, dado que el modelo base y el dataset estan publicados.

## Benchmarks y rendimiento

| Benchmark | Modelo base | AfriqueQwen3.5-4B-ful-sft-v1 |
|---|---:|---:|
| Belebele (fulfulde nigeriano) | 22,9 | 30,3 |
| SIB-200 (fulfulde nigeriano) | 36,8 | 73,5 |

No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (MMLU, HumanEval, GSM8K) ni para variedades pulaar. La perdida de validacion del checkpoint publicado es 1,3391.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 16-24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5 GB de pesos; en 4 bits, alrededor de 3 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 (16-24 GB) para cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 con bf16 y en GPUs de 8-12 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers (libreria nativa), vLLM, TGI, llama.cpp y Ollama previa conversion a GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento fula |
|---|---:|---|---|---|---|
| AfriqueQwen3.5-4B-ful-sft-v1 | 4,54 B | no disponible | ff, en, fr | CC BY 4.0 | Belebele 30,3; SIB-200 73,5 |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 | 4,54 B | no disponible | 50 lenguas africanas | no disponible | Belebele 22,9; SIB-200 36,8 |
| SaarAI/AfriqueQwen3.5-4B-mlg-sft-v1 | 4,54 B | no disponible | mg, en, fr | no disponible | no disponible (perdida de validacion 0,90-0,93) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de fula de variedad mixta, no exclusivo de pulaar: solo el 14,9% de las filas de entrenamiento son pulaar; el 57,9% no declara variedad y el 23,4% es fulfulde nigeriano.
- Las plantillas de instrucciones estan solo en ingles y frances; no se entreno al modelo para seguir instrucciones escritas en fula en las tareas con plantilla.
- El corpus code170k_ful es traduccion automatica y wikipedia_ff no fue revisado por calidad, lo que puede propagar errores.
- No se filtraron las licencias de las fuentes de datos; mauricorpus es CC BY-NC-SA, por lo que debe revisarse antes de cualquier uso comercial.
- El checkpoint publicado corresponde a la epoca 1,90; las epocas posteriores muestran sobreajuste y no se publicaron.
- El conjunto de validacion tiene solo 380 filas y la diferencia entre el mejor checkpoint y el ultimo es de 0,024, por lo que la seleccion es menos fiable que en otros ajustes de la serie.
- Riesgo de alucinacion y sesgos presente como en cualquier modelo de lenguaje; no se documentan evaluaciones de sesgo.
- No se ejecuto ningun benchmark en pulaar; los resultados de Belebele y SIB-200 son en fulfulde nigeriano.
- El soporte de tool calling, agentes y modo thinking no esta documentado y no debe asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-ful-sft-v1
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/SaarAI/ful-post-training
- Modelo hermano (malgache): https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-mlg-sft-v1
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
