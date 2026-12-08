# Thermostatic/neuraltranslate-nahuatl-byt5-large-preview

## Resumen

NeuralTranslate Nahuatl ByT5-Large (Preview) es un modelo de traduccion automatica neuronal especializado en lenguas nahuas (nahuatl y pipil) desarrollado por el usuario Thermostatic. Se trata de un fine-tuning del modelo byte-level google/byt5-large, un encoder-decoder de 1.228 millones de parametros que trabaja directamente sobre bytes UTF-8 en lugar de tokens subword, lo que le permite manejar la morfologia aglutinante y la ortografia variable de las lenguas nahuas sin depender de un vocabulario predefinido.

El modelo se presenta como una linea base compacta (4,6 GiB) dentro de una familia que incluye variantes basadas en Qwen de 4B y 35B-A3B. Resuelve el problema de la traduccion entre espanol/ingles y varias variedades vivas del nahuatl (nhe, nhw, azz, nlv, nhn, nci) y el pipil (ppl), un caso de bajos recursos donde los modelos multilingues genericos rinden mal. Su relevancia radica en que, segun la model card, supera al SOTA publicado en AmericasNLP 2023 (27,25 ChrF) con solo 1,23B de parametros y aventaja a MADLAD-400-10B-MT en el benchmark Meta BOUQuET.

La arquitectura es un transformer encoder-decoder estandar de T5 con tokenizacion byte-level (ByT5), contexto de 1.024 bytes y licencia Apache 2.0. Es un modelo en fase preview, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, variante ByT5 byte-level) |
| Parametros totales | 1.228.183.552 (1,23B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ByT5-large usa tipicamente 1.024 bytes de entrada/salida) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente BF16/FP32) |
| Idiomas soportados | nah, nhe, nhw, azz, nlv, nhn, nci (nahuatl), ppl (pipil), es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 4,9 GB |
| Modelo base | google/byt5-large |
| Pipeline | translation |
| Fecha de creacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo parte de google/byt5-large, un T5 encoder-decoder que opera sobre secuencias de bytes UTF-8 (vocabulario de 256 simbolos) en lugar de tokens SentencePiece. Esta eleccion elimina el problema de vocabulario fuera de dominio para lenguas con ortografia no estandarizada y captura morfologia aglutinante a nivel de byte. El entrenamiento se realizo en dos fases segun la model card: una fase de continued pre-training (CPT) con corrupcion de spans de byte siguiendo el esquema de Xue et al. (2022), con 15% de ruido y span medio de 20 bytes, sobre 484.000 documentos nahuas mas 126.000 documentos seculares de anneal, durante 2.400 pasos x 128 = 307.000 documentos.

La segunda fase fue un fine-tuning supervisado de traduccion (MT SFT) de 4,0 epocas sobre 143.258 pares paralelos vivos con etiquetas explicitas de variedad, usando pesos maestros FP32 con autocast BF16, label smoothing de 0,1 y restauracion del mejor checkpoint de validacion. El autor declara zero-leakage: todos los corpus y pares se deduplicaron contra las referencias de dev/test con claves normalizadas NFKD + INALI, y el 0% del texto nahuatl objetivo es generado por modelo. No se menciona RLHF ni DPO.

## Capacidades

- Traduccion bidireccional espanol/ingles <-> variedades nahuas (nhe, nhw, azz, nlv, nhn, nci) y pipil (ppl).
- Traduccion entre variedades nahuas y desde/hacia nahuatl.
- Manejo de ortografia variable y morfologia aglutinante gracias a la tokenizacion byte-level.
- Generacion de texto condicionada por etiquetas de variedad (variety tags) para dirigir la salida a una variante concreta.
- Decodificacion por beam search (beam=5) y greedy; el autor reporta resultados con ambas.
- No dispone de tool calling, function calling, modo thinking, vision ni audio: es un seq2seq de traduccion puro.
- Capacidad multilingue limitada a los 10 codigos de idioma listados.

## Casos de uso

- Traduccion de documentacion administrativa y sanitaria al nahuatl: el modelo puede traducir espanol a variedades como nhe o azz para servicios publicos en comunidades nahuablantes, con la ventaja de que su tokenizacion byte-level tolera ortografias inconsistentes en los textos de entrada.
- Localizacion de interfaces y contenido digital: integrable en pipelines de traduccion para aplicaciones moviles o webs dirigidas a hablantes de nahuatl, dado su tamano compacto (4,6 GiB) que permite despliegue en una sola GPU consumer.
- Preservacion y digitalizacion de patrimonio linguistico: traduccion de textos coloniales o contemporaneos entre nahuatl y espanol para proyectos de archivo, aprovechando el entrenamiento sobre corpus seculares vivos.
- Investigacion en traduccion de bajos recursos: linea base reproducible y ligera para comparar tecnicas de CPT byte-level frente a modelos multilingues grandes como MADLAD-400.
- Educacion bilingue: generacion de materiales de apoyo espanol-nahuatl para escuelas en regiones con hablantes de variedades como nlv o nhn.
- Traduccion pipil-espanol: cobertura de una lengua en peligro critico (ppl) donde pocos modelos comerciales ofrecen soporte, util para ONG y proyectos de revitalizacion.
- Evaluacion comparativa de decode strategies: al reportar resultados con beam=5 y greedy, sirve como referencia para estudiar el impacto de la decodificacion en lenguas de bajos recursos.

## Benchmarks y rendimiento

Datos extraidos de la model card. Las metricas son chrF++ salvo donde se indica ChrF oficial de AmericasNLP.

| Modelo | Parametros | Decoding | dev (14 splits) | BOUQuET test (12 splits) | AmericasNLP es->nah (ChrF) |
|---|---|---:|---:|---:|---:|
| NeuralTranslate Qwen4-35B-A3B | 35B (3B) | MBR@8 | 34,44 | 33,34 | 34,93 |
| NeuralTranslate Qwen4-35B-A3B | 35B (3B) | Greedy | 33,94 | 32,84 | 33,94 |
| NeuralTranslate Qwen3.5-4B | 4B | Greedy | 32,16 | 32,12 | no disponible |
| **NeuralTranslate ByT5-Large (este modelo)** | **1,23B** | **beam=5** | **29,36** | **29,07** | **28,80** |
| SOTA publicado AmericasNLP 2023 | no disponible | no disponible | no disponible | no disponible | 27,25 |
| Qwen4-35B-A3B base zero-shot | 35B (3B) | Greedy | 19,84 | no disponible | 21,11 |
| google/madlad400-3b-mt | 3B | beam=4 | 18,34 | 17,54 | 18,69 |
| google/madlad400-10b-mt | 10B | beam=4 | 17,75 | 17,18 | 17,95 |

Desglose por direccion (dev, beam=5): ->NAH raw 25,47 / INALI 27,90; NAH-> 33,25. En test BOUQuET: ->NAH raw 25,15 / INALI 27,42; NAH-> 32,99. En la variedad azz (Sierra de Puebla) el modelo alcanza 33,74 raw / 34,83 INALI en dev. No se han publicado resultados en MMLU, HumanEval ni GSM8K, ya que no son tareas relevantes para un modelo de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 2,5 GB de pesos mas overhead de activaciones; el repo ocupa 4,9 GB (probablemente FP32). En FP16/BF16 cabe en GPUs con 6-8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 con batch moderado; A100/H100 para evaluacion a gran escala o throughput alto.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: transformers (pipeline de translation), TGI, vLLM (soporte T5 limitado, verificar), llama.cpp/GGUF solo si existe conversion (no confirmada), ONNX Runtime. El autor ofrece un Space en ZeroGPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (test BOUQuET) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuralTranslate ByT5-Large (este) | 1,23B | no disponible | 29,07 | Apache 2.0 | Hugging Face |
| NeuralTranslate Qwen3.5-4B | 4B | no disponible | 32,12 | no disponible | Hugging Face |
| NeuralTranslate Qwen4-35B-A3B | 35B (3B) | no disponible | 33,34 | no disponible | Hugging Face |
| google/madlad400-10b-mt | 10B | no disponible | 17,18 | no disponible (verificar) | Hugging Face |
| google/madlad400-3b-mt | 3B | no disponible | 17,54 | no disponible (verificar) | Hugging Face |

Este modelo ofrece la mejor relacion calidad/tamano de la familia para traduccion nahuatl: con 1,23B supera a MADLAD-400-10B-MT en mas de 11 puntos chrF++ en el test BOUQuET, aunque queda por detras de las variantes Qwen de la misma familia.

## Limitaciones y advertencias

- Es una version preview: el autor no garantiza estabilidad ni calidad en produccion.
- Cero descargas y cero likes en el momento de la consulta; no hay validacion independiente de los resultados reportados.
- Los benchmarks son autoinformados por el autor; no se han replicado de forma externa.
- El contexto es limitado (ByT5-large opera tipicamente sobre 1.024 bytes), insuficiente para documentos largos sin segmentacion.
- Cobertura limitada a 10 codigos de idioma; no traduce a otras lenguas indigenas ni a idiomas mayoritarios distintos de es/en.
- Riesgo de alucinacion y de traducciones morfologicamente incorrectas en variedades con pocos datos (ppl, nci).
- Sesgos derivados del corpus: predominio de registros seculares vivos y posible infrarrepresentacion de variantes dialectales minoritarias.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base google/byt5-large y de los corpus de entrenamiento.
- No soporta tool calling, agentes ni razonamiento multi-paso; su uso esta acotado a traduccion.

## Enlaces

- Hugging Face: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-byt5-large-preview
- Modelo base: https://huggingface.co/google/byt5-large
- Variante Qwen4-35B-A3B: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen4-35b-a3b-preview
- Variante Qwen3.5-4B: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview
- Demo interactiva (Space): https://huggingface.co/spaces/Thermostatic/neuraltranslate-nahuatl-preview
- Paper de referencia ByT5 / span corruption: Xue et al. (2022), "ByT5: Towards a token-free future with pre-trained byte-to-byte models" (https://arxiv.org/abs/2105.13626)
- Benchmark Meta BOUQuET: no disponible enlace directo en la informacion proporcionada
- Shared task AmericasNLP: no disponible enlace directo en la informacion proporcionada
