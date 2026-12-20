# pkrprem6380/ledgar-qwen3-8b-gguf

## Resumen

`pkrprem6380/ledgar-qwen3-8b-gguf` es un modelo derivado de `Qwen/Qwen3-8B-Base` afinado mediante un adaptador LoRA de 16 bits para clasificar clausulas de contratos legales en las 100 categorias del corpus LEDGAR (parte de LexGLUE). El autor, pkrprem6380, entrena el adaptador sobre 10.000 clausulas, lo fusiona con el modelo base y lo cuantiza a Q4_K_M en formato GGUF para su uso con Ollama o llama.cpp.

El modelo resuelve una tarea concreta de clasificacion de texto juridico: dada una clausula de contrato en ingles, devuelve una unica etiqueta entre 100 tipos predefinidos (por ejemplo, "Governing Laws" o "Tax Withholdings"). Su relevancia practica radica en que supera a un clasificador Legal-BERT entrenado con los mismos datos (macro-F1 0.744 frente a 0.675) y a Qwen3-8B instruct en zero-shot (0.486), manteniendo la licencia Apache-2.0 del modelo base.

El repositorio ocupa 5,0 GB y contiene los pesos GGUF, el Modelfile para Ollama y el prompt de sistema con las 100 etiquetas. Es un modelo de generacion de texto con comportamiento de clasificador, no un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B-Base) con adaptador LoRA fusionado |
| Parametros totales | 8B (heredados de Qwen3-8B-Base; no se detalla el desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien existe adaptador LoRA separado en safetensors) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-8B-Base` en fp16, sin cuantizacion durante el entrenamiento. Se aplica un LoRA con rango 64, alpha 128, dropout 0,05 sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento usa AdamW con learning rate 0,0001, scheduler coseno, warmup 0,03 y grad clip 1,0; batch efectivo de 16 clausulas (1 x 16 de acumulacion), 2 epocas y longitud de secuencia de 1024 tokens. Solo se calcula la perdida sobre los tokens de respuesta y el token de fin de turno.

Los datos proceden de LEDGAR (LexGLUE), deduplicados mediante coincidencia exacta y MinHash con Jaccard >= 0,9 (tambien entre splits), quedando 10.000 ejemplos de entrenamiento, 1.000 de validacion y 1.500 de test estratificados por etiqueta. Se entrenaron tambien los embeddings de los tokens especiales de chat y de las etiquetas think. El entrenamiento se ejecuto en Kaggle con 2 GPU T4 repartiendo el modelo entre ambas. El adaptador resultante se fusiono con el modelo base y se cuantizo a Q4_K_M.

## Capacidades

- Clasificacion de clausulas contractuales en 100 tipos LEDGAR, devolviendo una unica etiqueta por clausula.
- Generacion de texto condicionada por un prompt de sistema que incluye la instruccion y la lista completa de 100 etiquetas.
- Cumplimiento estricto del formato de etiqueta: solo el 0,2% de las respuestas en test no coincidian con una etiqueta valida antes de aplicar restricciones de decodificacion.
- Decodificacion greedy con parada en el token de fin de turno (`<|im_end|>`), configurada en el Modelfile de Ollama.
- Soporte de etiquetas think vacias en el prompt (formato ChatML de Qwen3), replicando el formato de entrenamiento.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso; el modelo esta especializado exclusivamente en la tarea de clasificacion.

## Casos de uso

- Clasificacion masiva de clausulas en revision de contratos: el modelo procesa cada clausula de forma independiente y devuelve una etiqueta LEDGAR, lo que permite etiquetar lotes grandes de contratos de forma automatica antes de la revision humana.
- Construccion de indices de busqueda juridica: al asignar una etiqueta a cada clausula, se puede filtrar y recuperar clausulas por tipo (por ejemplo, todas las clausulas de "Governing Laws" de un conjunto de contratos).
- Deteccion de clausulas de riesgo en pipelines de compliance: las etiquetas como "Tax Withholdings", "Indemnification" o "Termination" permiten marcar secciones que requieren revision legal prioritaria.
- Extraccion estructurada para analisis de carteras de contratos: combinado con un pipeline que divide contratos en clausulas, el modelo genera un inventario etiquetado por tipo que alimenta cuadros de mando y analisis agregados.
- Herramienta de apoyo en un entorno Ollama local: el Modelfile ya incluye el prompt de sistema, de modo que un desarrollador puede desplegar el modelo con `ollama create` y consultarlo desde scripts sin infraestructura adicional.
- Comparacion y auditoria de contratos: al clasificar clausulas de dos versiones de un contrato, se pueden identificar secciones nuevas, eliminadas o modificadas por tipo de clausula.
- Prototipado de clasificadores juridicos: el repo incluye el codigo y los resultados de todas las ejecuciones puntuadas en GitHub, lo que sirve como referencia reproducible para comparar con otros enfoques (Legal-BERT, zero-shot).

## Benchmarks y rendimiento

Evaluacion sobre 1.500 clausulas de test no usadas en entrenamiento ni seleccion de modelo. Macro-F1 con intervalos de confianza al 95% obtenidos por 1.000 remuestreos bootstrap.

| Modelo | Macro-F1 [IC 95%] | Precision (accuracy) | Respuestas no etiqueta (antes de restriccion) |
|---|---:|---:|---:|
| Qwen3-8B-Base + LoRA (este modelo, afinado) | 0,744 [0,712-0,758] | 80,3% | 0,2% |
| Legal-BERT, entrenado con las mismas 10.000 clausulas | 0,675 [0,650-0,692] | 77,7% | n/a (clasificador) |
| Qwen3-8B instruct (`qwen3:8b`), zero-shot | 0,486 [0,455-0,502] | 59,9% | 4,1% |
| Qwen3-8B-Base sin adaptador | 0,114 [0,097-0,126] | 15,5% | 99,3% |

Desglose detallado de ejecuciones publicadas:

| Conjunto | Ejecucion | n | Macro-F1 [IC 95%] | Micro-F1 [IC 95%] | Precision |
|---|---|---:|---:|---:|---:|
| test | hf-qwen3-8b-base-lora-test | 1500 | 0,744 [0,712-0,758] | 0,803 [0,781-0,824] | 0,803 |
| test | encoder-legal-bert-base-uncased-test | 1500 | 0,675 [0,650-0,692] | 0,777 [0,755-0,797] | 0,777 |
| test | ollama-qwen3-8b-test | 1500 | 0,486 [0,455-0,502] | 0,599 [0,575-0,625] | 0,599 |
| test | hf-qwen3-8b-base-base-test | 1500 | 0,114 [0,097-0,126] | 0,155 [0,138-0,174] | 0,155 |
| val | hf-qwen3-8b-base-lora-val | 1000 | 0,767 [0,727-0,787] | 0,833 [0,809-0,856] | 0,833 |
| val | ollama-ledgar-qwen3-8b-val-first100 | 100 | 0,736 [0,640-0,815] | 0,840 [0,760-0,910] | 0,840 |

No se han publicado benchmarks de proposito general (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 5,0 GB en cuantizacion Q4_K_M; la VRAM necesaria sera del orden de 5-6 GB para los pesos mas la cache KV, que depende de la longitud de contexto configurada (no disponible).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 y H100 son compatibles. El autor entreno con 2 T4 (entrenamiento, no inferencia).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion Q4_K_M.
- Opciones de despliegue: Ollama (el repo incluye Modelfile), llama.cpp (formato GGUF) y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI para esta cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 LEDGAR (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ledgar-qwen3-8b-gguf (este) | 8B | no disponible | 0,744 | Apache-2.0 | GGUF en HF, Modelfile para Ollama |
| Legal-BERT base uncased (clasificador) | ~110M | 512 tokens (BERT estandar) | 0,675 | Apache-2.0 (BERT base) | HF |
| Qwen3-8B instruct zero-shot | 8B | no disponible | 0,486 | Apache-2.0 | HF, Ollama |
| Qwen3-8B-Base sin adaptador | 8B | no disponible | 0,114 | Apache-2.0 | HF |

El modelo afinado supera a Legal-BERT en macro-F1 (+0,069) y en precision (+2,6 puntos), con la ventaja de no requerir un clasificador especifico por tarea sino un prompt de sistema con etiquetas. Frente a Qwen3-8B instruct en zero-shot, la mejora es de +0,258 en macro-F1.

## Limitaciones y advertencias

- Entrenado solo con clausulas de contratos de filings SEC en ingles; otros estilos contractuales y otros idiomas no han sido probados.
- Devuelve una unica etiqueta por clausula; si una clausula encaja en varios tipos, se elige la mas probable.
- La mayoria de los errores restantes se producen entre etiquetas LEDGAR casi sinonimas (Tax Withholdings vs Withholdings, Defined Terms vs Definitions, Applicable Laws vs Governing Laws), donde las propias etiquetas oro son inconsistentes.
- No es asesoramiento legal: debe usarse para ordenar y buscar clausulas, no para decidir el significado de un contrato.
- El modelo esta especializado en clasificacion; no debe esperarse un comportamiento de asistente generalista.
- La cuantizacion Q4_K_M puede introducir una ligera perdida de precision frente al adaptador en fp16; la evaluacion en Ollama con 100 ejemplos de validacion (macro-F1 0,736) es consistente con la del adaptador en fp16 sobre el conjunto completo (0,767), aunque con un intervalo de confianza mas amplio.
- La licencia Apache-2.0 es la del modelo base; LEDGAR forma parte de LexGLUE y sus terminos se recogen en la ficha del dataset.
- El recuento de parametros indicado en la ficha de HF no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pkrprem6380/ledgar-qwen3-8b-gguf
- Adaptador LoRA: https://huggingface.co/pkrprem6380/ledgar-qwen3-8b-lora
- Codigo, pipeline de datos y ejecuciones puntuadas: https://github.com/prem-ramamoorthy/qlora-llm-finetuning-benchmark
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset LEDGAR (LexGLUE): https://huggingface.co/datasets/coastalcph/lex_glue
