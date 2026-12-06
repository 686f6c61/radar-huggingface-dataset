# SaarAI/AfriqueQwen3.5-4B-zul-sft-v3

## Resumen

AfriqueQwen3.5-4B-zul-sft-v3 es un ajuste fino supervisado (SFT) de parametros completos del modelo McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, especializado en zulu (zu) y en ingles. Lo desarrolla SaarAI y esta pensado para mejorar el rendimiento del modelo base en tareas de procesamiento del lenguaje natural en zulu, un idioma de bajos recursos dentro del ecosistema de los grandes modelos de lenguaje. El modelo parte de la familia Qwen3.5, con 4.539 millones de parametros, y se entrena con LLaMA-Factory sobre el conjunto de datos SaarAI/zul-post-training-v2.

La relevancia de esta ficha radica en que documenta un caso de adaptacion linguistica de un modelo multilingue de tamano medio (4B) a un idioma africano concreto, con resultados medidos en AfroBench. El modelo sube al repositorio el checkpoint del paso 25.000 (epoca 0,93), que obtuvo la menor perdida de evaluacion (1,0067) de toda la ejecucion programada de 3 epocas, aunque la ejecucion completa llego hasta el paso 80.532.

Se distribuye bajo licencia CC-BY-4.0, con pesos en safetensors y compatibilidad con transformers, y esta orientado a generacion de texto conversacional y a tareas de traduccion, respuesta a preguntas, clasificacion y etiquetado linguistico en zulu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), no se detalla la variante exacta |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (longitud de corte usada en el entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (pesos subidos en bf16; no se listan cuantizaciones publicadas) |
| Idiomas soportados | zulu (zu), ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 |
| Tamano del repositorio | 9,1 GB |
| Metodo de entrenamiento | full fine-tuning, bf16, AdamW de 8 bits, kernels Liger |
| Plantilla de chat | qwen3_5_nothink |
| Descargas | 75 |
| Fecha de creacion | 2026-11-19 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parametros completos sobre el modelo base McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, que pertenece a la familia Qwen3.5. No se detalla en la model card la arquitectura interna exacta (atencion, capas, cabezas) mas alla de la familia y el tamano. El entrenamiento se realizo con LLaMA-Factory en una unica GPU H100 de 80 GB, con pesos en bf16 puro, optimizador AdamW de 8 bits, kernels Liger y sin DeepSpeed. Se uso la plantilla qwen3_5_nothink, longitud de corte de 4096 tokens, batches agrupados por longitud, tasa de aprendizaje de 1e-5 con decaimiento coseno sobre 3 epocas y un 3 % de warmup, con batch 16 x 2 de acumulacion de gradiente (batch efectivo de 32).

La ejecucion estaba programada para 3 epocas (80.532 pasos, 26.844 por epoca) y duro unas 38,3 horas, aunque se interrumpio por un reinicio de la maquina en el paso 26.155 y se reanudo desde el checkpoint del paso 25.000. El checkpoint subido es precisamente el del paso 25.000 (epoca 0,93), seleccionado por tener la menor perdida de evaluacion (1,0067) sobre 2.000 filas de validacion; la perdida de evaluacion en el ultimo paso (80.532) fue de 1,0549. La perdida de entrenamiento media en los primeros 500 pasos fue de 1,532 y en los pasos 24.501 a 25.000 de 0,909. Los datos de entrenamiento son el conjunto completo SaarAI/zul-post-training-v2: 858.985 filas de entrenamiento (sin muestreo) de 9 ficheros y 2.000 filas de validacion muestreadas de 6.645, con 24 tipos de tarea, entre ellas traduccion en<->zul (unas 284.000 filas), respuesta a preguntas, chat, seguimiento de instrucciones, chat de codigo, generacion y continuacion de texto, ademas de NLI, resumen, dialogo, simplificacion de texto, identificacion de parafrasis, enlace de eventos, clasificacion de intencion/tema/noticias, NER, POS tagging, deteccion de discurso de odio y generacion de titulares y articulos. No se filtraron las licencias de las fuentes (uso de investigacion).

## Capacidades

- Generacion de texto conversacional en zulu e ingles, con plantilla de chat qwen3_5_nothink.
- Traduccion bidireccional zulu-ingles, tarea con mayor volumen en el conjunto de entrenamiento (unas 284.000 filas).
- Respuesta a preguntas y comprension lectora en zulu (tareas belebele y afrimmlu).
- Razonamiento matematico basico en zulu (afrimgsm).
- Inferencia de lenguaje natural (NLI) en zulu (afrixnli).
- Clasificacion de intencion y de temas/noticias en zulu (injongointent).
- Etiquetado morfosintactico (POS tagging) en zulu (masakhapos).
- Tareas auxiliares: resumen, simplificacion de texto, identificacion de parafrasis, enlace de eventos, NER, deteccion de discurso de odio y generacion de titulares y articulos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: desactivado en la plantilla de entrenamiento y en la evaluacion (thinking disabled); no se documenta un modo thinking activo.
- Vision: las etiquetas del repositorio incluyen image-text-to-text, pero la model card no documenta capacidades de vision ni el pipeline declarado es de vision.

## Casos de uso

- Traduccion zulu-ingles en produccion: el modelo se entreno con unas 284.000 filas de traduccion en<->zul y obtiene 33,1 BLEU y 55,5 chrF en zul->eng y 12,8 BLEU y 52,7 chrF en eng->zul (NTREX), por lo que es adecuado para pipelines de localizacion de contenido hacia y desde zulu.
- Atencion al cliente en zulu: puede gestionar conversaciones multi-turno con la plantilla de chat y un contexto de hasta 4096 tokens, suficiente para historiales de conversacion moderados.
- Clasificacion de intenciones en asistentes conversacionales: con 87,3 de exactitud en injongointent, sirve para enrutar peticiones de usuarios en zulu hacia el flujo adecuado.
- Etiquetado linguistico y anotacion de corpus: con 88,8 de exactitud en masakhapos, es util para preanotar corpus en zulu y reducir el trabajo manual de anotadores.
- Deteccion de discurso de odio y moderacion de contenido: el conjunto de entrenamiento incluye esta tarea, lo que permite usarlo como clasificador de contenido en comunidades de habla zulu.
- Respuesta a preguntas sobre documentacion: con 59,8 de exactitud en belebele, puede emplearse en sistemas de QA extractiva sobre textos en zulu, combinado con recuperacion.
- Generacion de titulares y articulos: el entrenamiento cubre generacion de titulos y articulos, util para redaccion asistida en medios en zulu.
- Razonamiento matematico basico en contextos educativos: con 48,8 de exactitud en afrimgsm, puede apoyar ejercicios aritmeticos sencillos en zulu.

## Benchmarks y rendimiento

Resultados en tareas AfroBench de zulu con lm-eval (solo prompt 1, plantilla de chat, thinking desactivado, maximo 512 tokens nuevos, semilla 42). Acc y EM estan multiplicados por 100; chrF y BLEU en su escala propia. La columna base es el modelo del que se parte, v1 el ajuste anterior de 3 epocas sobre datos muestreados, v2 el de 1 epoca sobre los mismos datos y v3 este modelo.

| Tarea | Metrica | base | v1 | v2 | v3 | v3 - v2 | v3 - base |
|---|---|---:|---:|---:|---:|---:|---:|
| afrimgsm_zul_prompt_1 | EM | 46,0 | 44,4 | 44,8 | 48,8 | +4,0 | +2,8 |
| afrimmlu_direct_zul_prompt_1 | acc | 38,8 | 36,4 | 39,2 | 39,6 | +0,4 | +0,8 |
| afrixnli_zul_prompt_1 | acc | 47,3 | 64,8 | 80,5 | 81,0 | +0,5 | +33,7 |
| belebele_zul_prompt_1 | acc | 25,2 | 60,1 | 64,1 | 59,8 | -4,3 | +34,6 |
| injongointent_zul_prompt_1 | acc | 62,2 | 77,3 | 87,2 | 87,3 | +0,2 | +25,2 |
| masakhapos_zul_prompt_1 | acc | 64,7 | 47,8 | 88,3 | 88,8 | +0,5 | +24,0 |
| ntrex_eng_Latn-zul_Latn_prompt_1 | BLEU | 11,4 | 10,6 | 13,0 | 12,8 | -0,2 | +1,4 |
| ntrex_eng_Latn-zul_Latn_prompt_1 | chrF | 51,3 | 49,9 | 52,8 | 52,7 | +0,0 | +1,4 |
| ntrex_zul_Latn-eng_Latn_prompt_1 | BLEU | 27,6 | 21,9 | 33,4 | 33,1 | -0,2 | +5,6 |
| ntrex_zul_Latn-eng_Latn_prompt_1 | chrF | 50,5 | 42,7 | 55,7 | 55,5 | -0,2 | +5,1 |
| sib_zul_prompt_1 | acc | 70,6 | 88,7 | 89,2 | 91,7 | +2,5 | +21,1 |

Media de exactitud/EM sobre 7 tareas: base 50,7; v1 59,9; v2 70,5; v3 71,0. v3 esta 0,5 puntos por encima de v2 y 20,3 puntos por encima del modelo base. Solo se ejecuto el prompt 1, por lo que los numeros no son comparables con la tabla de liderazgo de AfroBench, que promedia cinco prompts. Posible solapamiento entre entrenamiento y benchmark no verificado.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.539 millones de parametros, en bf16 se necesitan aproximadamente 9,1 GB solo para los pesos, mas memoria para el contexto y el estado de inferencia; en cuantizacion de 8 bits, unos 4,5-5 GB, y en 4 bits, unos 2,5-3 GB (estimaciones a partir del tamano, no publicadas por el autor).
- GPU recomendadas: el entrenamiento se hizo en una H100 de 80 GB; para inferencia, una A100 40/80 GB, H100 o L40S dan holgura con contexto completo de 4096 tokens.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090) y en tarjetas de 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), ademas de vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF, aunque el repositorio no publica cuantizaciones.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento en AfroBench zulu (media 7 tareas) |
|---|---|---|---|---|---|
| AfriqueQwen3.5-4B-zul-sft-v3 | 4.539 M | 4096 (corte de entrenamiento) | zu, en | CC-BY-4.0 | 71,0 |
| AfriqueQwen3.5-4B-zul-sft-v2 | 4.539 M | 4096 | zu, en | CC-BY-4.0 | 70,5 |
| AfriqueQwen3.5-4B-zul-sft (v1) | 4.539 M | 4096 | zu, en | CC-BY-4.0 | 59,9 |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 (base) | 4.539 M | no disponible | 50 idiomas (incluye zu, en) | no disponible | 50,7 |

No se dispone de comparacion con otros modelos de la misma categoria fuera de la familia de ajustes de SaarAI y su base, por lo que la comparativa se limita a esas variantes.

## Limitaciones y advertencias

- El checkpoint subido corresponde al paso 25.000 (epoca 0,93), no al final de las 3 epocas; los pesos posteriores no se publican porque la perdida de evaluacion empeoro.
- La perdida de evaluacion subio al inicio de la epoca 2, se recupero parcialmente sin alcanzar el minimo de la epoca 1 y volvio a subir al inicio de la epoca 3, lo que indica sobreajuste en las epocas posteriores.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de veracidad; como modelo de 4B ajustado sobre datos diversos, puede generar contenido incorrecto, especialmente en tareas generativas abiertas.
- Sesgos conocidos: no documentados por el autor; el conjunto de entrenamiento incluye deteccion de discurso de odio y datos de fuentes diversas sin filtrar por licencia.
- Limitaciones de idioma: solo zulu e ingles; el rendimiento en otros idiomas no esta evaluado y el ajuste puede degradar capacidades del modelo base en idiomas distintos del zulu.
- Limitaciones de contexto: el entrenamiento uso una longitud de corte de 4096 tokens; no se garantiza un comportamiento correcto con contextos mas largos.
- Restricciones de licencia: el modelo se distribuye con CC-BY-4.0, pero las licencias de los conjuntos de datos de origen no se filtraron (uso de investigacion); es necesario revisar las licencias de las fuentes antes de cualquier uso comercial.
- Los resultados de AfroBench usan solo el prompt 1 y no son comparables con la tabla de liderazgo de AfroBench, que promedia cinco prompts.
- Posible solapamiento entre los datos de entrenamiento y el benchmark no verificado.
- El registro trainer_log.jsonl contiene pasos duplicados (25.010 a 26.150) por el reinicio, y los tiempos se reinician desde cero; train_results.json y all_results.json no reflejan la ejecucion completa.
- El repositorio incluye la etiqueta image-text-to-text, pero no se documentan capacidades de vision ni el pipeline declarado es de vision; conviene no asumirlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-zul-sft-v3
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- Version v2: https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-zul-sft-v2
- Version v1: https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-zul-sft
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
