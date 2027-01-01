# prithivMLmods/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-2B-General-10in1-GGUF es la distribucion cuantizada en GGUF del checkpoint multimodal unificado Uni-Merge-Qwen3.5-2B-General-10in1, desarrollado por inclusionAI (publicado y empaquetado en GGUF por prithivMLmods) sobre la base de Qwen/Qwen3.5-2B. Se trata de un modelo de 1.942.653.248 parametros en precision completa (bfloat16) que fusiona diez especialistas generales de codigo abierto con licencia Apache-2.0 (cinco LLM y cinco MLLM) mediante la tecnica de fusion sin entrenamiento CADS-Flow, sin reentrenamiento ni sobrecoste de inferencia.

El modelo cubre matematicas, razonamiento, programacion, SQL, seguimiento de instrucciones, grounding de interfaz grafica, analisis de documentos y OCR en tailandes y turco, ademas de capacidades de vision y texto-a-imagen. Segun la model card, alcanza una retencion del 104,91 % en Common-8 y una absorcion global de especialistas del 93,39 % (94,76 % en LLM y 90,64 % en MLLM), con mejoras medias de +29,36 puntos en ocho benchmarks especializados.

Su relevancia actual radica en que empaqueta todo eso en ficheros GGUF con calibracion imatrix de entre 1,05 GB y 3,9 GB, con un encoder de vision `mmproj-F16.gguf` de 637,3 MiB, lo que permite ejecutar un modelo multimodal de 2B en equipos de consumo mediante llama.cpp, Ollama o LM Studio. La documentacion indica soporte de generacion especulativa mediante Multi-Token Prediction (MTP) y una ventana de contexto operativa de 20.480 tokens en vLLM (`--max-model-len 20480`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificado (MLLM) con cabezas adicionales de Multi-Token Prediction (MTP); fusion de 10 especialistas sobre Qwen3.5-2B mediante CADS-Flow |
| Parametros totales | 1.942.653.248 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 20.480 tokens (valor indicado para vLLM con `--max-model-len 20480`) |
| Tipos de cuantizacion | BF16, Q8_0 (1,94 GiB), Q4_K_M (1,32-1,35 GiB), Q4_K_S, Q4_K_XL, IQ4_XS (1,24 GB), IQ4_NL (1,28 GB), IQ3_M/IQ3_S (1,1 GB), Q3_K_L/M/S (1,05-1,21 GB); encoder de vision `mmproj-F16.gguf` (637,3 MiB) |
| Idiomas soportados | ingles (en) y chino (zh); la model card menciona ademas OCR en tailandes y turco |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp/Ollama/LM Studio) y BF16 completo para Transformers, vLLM y SGLang |
| Pipeline | image-text-to-text (multimodal texto-imagen) |
| Repositorio | 29,9 GB en el Hub |
| Cuantizacion con calibracion imatrix | Si (importance matrix) |
| Generacion especulativa | Si (MTP, decodificacion especulativa integrada en los pesos) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal unificado de 2B parametros derivado de Qwen/Qwen3.5-2B, con un encoder de vision separado que se distribuye como `mmproj-F16.gguf` (637,3 MiB). La innovacion principal no reside en el entrenamiento sino en la construccion: se parte de diez especialistas independientes con licencia Apache-2.0 (cinco LLM y cinco MLLM) y se fusionan con CADS-Flow, un metodo de merging sin entrenamiento ni ajuste adicional. Segun la model card, esta fusion no introduce sobrecoste en inferencia, es decir, el resultado mantiene el coste computacional de un modelo de 2B.

El paquete GGUF anade soporte de Multi-Token Prediction (MTP): una extension del formato que incorpora cabezas de prediccion adicionales dentro de la arquitectura del modelo para predecir varios tokens futuros en un unico pase forward. Esto permite decodificacion especulativa sin necesidad de un modelo borrador separado, lo que acelera la inferencia local. Las cuantizaciones GGUF emplean calibracion mediante matrices de importancia (imatrix, importance matrix), de modo que los pesos mas sensibles reciben mayor precision.

No se dispone de informacion sobre el volumen de tokens de entrenamiento de los especialistas originales, la composicion exacta de los datasets ni el uso de RLHF o DPO; esos datos no aparecen en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multiturno en ingles y chino.
- Razonamiento y matematicas: la model card reporta mejoras en GSM8K (20,70 a 79,76), MATH-500 con contexto de 16K (12,00 a 65,80) y GPQA-Diamond (4,55 a 38,89).
- Programacion y SQL: incluye especializacion en generacion de codigo, SQL y tareas de LiveCodeBench (de 1,71 a 15,43).
- Vision y comprension imagen-texto: pipeline image-text-to-text, con MMMU (36,00 a 48,56) y MMBench-EN (82,30 a 85,80).
- Analisis de documentos y OCR: olmOCR-Bench (46,96 a 49,15), ThaiOCRBench (28,33 a 49,73) y TurkishOCR-Bench (79,37 a 93,37).
- Grounding de interfaz grafica (GUI) y agentes encarnados (embodied-ai), segun los tags del modelo.
- Dominio sanitario y comercio electronico: los tags declaran especializacion en medical/healthcare y ecommerce.
- Traduccion multilingue: tags multilingual y translation, con soporte documentado de ingles, chino y OCR en tailandes y turco.
- Seguimiento de instrucciones y evaluacion de alucinacion: C-Eval (54,09 a 57,21) y HallusionBench (68,03 a 69,72).
- Decodificacion especulativa acelerada mediante MTP integrado en los ficheros GGUF.
- No se menciona tool calling, function calling ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en ingles o chino: el modelo gestiona conversaciones multiturno con una ventana operativa de 20.480 tokens, suficiente para historicos de sesion largos y politicas extensas, con un coste de inferencia de 2B.
- Digitalizacion de documentos y facturas con OCR multilingue: el encoder de vision `mmproj-F16.gguf` combinado con la especializacion en OCR tailandes y turco permite extraer texto de documentos en esos idiomas, un hueco poco cubierto en modelos pequenos.
- Automatizacion de tareas sobre interfaz grafica: los tags de grounding GUI e embodied-ai indican que puede localizar elementos en capturas de pantalla, util para agentes de escritorio o pruebas de UI.
- Asistente SQL para analitica interna: dado su entrenamiento especifico en SQL, se puede integrar en una capa de traduccion de lenguaje natural a consultas sobre bases de datos de solo lectura.
- Tutoria de matematicas en movil o portatil: con cuantizacion Q4_K_M de 1,32 GB y mejoras fuertes en GSM8K y MATH-500, cabe en cualquier portatil moderno y permite ejercicios paso a paso sin conexion.
- Revision preliminar de documentacion clinica: el tag medical/healthcare sugiere uso en extraccion y resumen de informes, siempre con supervision humana por las limitaciones de un modelo de 2B.
- Generacion de codigo en entornos de desarrollo locales: util en autocompletado y explicacion de fragmentos en maquinas sin GPU dedicada, gracias a los ficheros IQ4_XS y Q4_K_S de ~1,24-1,25 GB.
- Traduccion y extraccion de datos en comercio electronico: descripcion de productos e imagenes de catalogo, aprovechando las capacidades multimodales y los tags de ecommerce.

## Benchmarks y rendimiento

Resultados reportados en la model card (valores base frente a valores del modelo fusionado):

| Benchmark | Base | Uni-Merge 10in1 |
|---|---|---|
| MMMU | 36,00 | 48,56 |
| BBH | 37,78 | 42,96 |
| MMBench-EN | 82,30 | 85,80 |
| C-Eval | 54,09 | 57,21 |
| HallusionBench | 68,03 | 69,72 |
| ARC-Challenge | 80,46 | 81,57 |
| GSM8K | 20,70 | 79,76 |
| MATH-500 (16K) | 12,00 | 65,80 |
| MMLU | 33,47 | 69,82 |
| GPQA-Diamond | 4,55 | 38,89 |
| ThaiOCRBench | 28,33 | 49,73 |
| TurkishOCR-Bench | 79,37 | 93,37 |
| LiveCodeBench | 1,71 | 15,43 |
| olmOCR-Bench | 46,96 | 49,15 |

Metricas agregadas declaradas: retencion Common-8 del 104,91 % (media de +4,53 puntos en 6 benchmarks) y absorcion de especialistas del 93,39 % (94,76 % LLM, 90,64 % MLLM; media de +29,36 en 8 benchmarks especializados). No se proporcionan comparativas contra otros modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para los pesos: ~1,05-1,05 GB en Q3_K_S (el fichero mas pequeno), 1,32 GB en Q4_K_M, 1,94 GiB en Q8_0 y 3,9 GB en BF16. Hay que sumar el encoder de vision `mmproj-F16.gguf` (637,3 MiB) cuando se use la modalidad multimodal.
- Con contexto de 20.480 tokens la KV cache anade memoria adicional; su tamano exacto no esta disponible en la informacion proporcionada.
- Cabe en GPU de consumo de forma holgada: tarjetas con 4 GB o mas (RTX 3050, RTX 4060, GTX 1660 Super) pueden ejecutar Q4_K_M o Q8_0, y con 6-8 GB (RTX 3060, RTX 4060 Ti, RTX 4070) se puede usar BF16 con contexto amplio.
- En GPU de datacenter (A100, H100, L40S) puede desplegarse con vLLM o SGLang con el flag `--max-model-len 20480`.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama, LM Studio, Transformers con los pesos BF16, vLLM y SGLang.
- La decodificacion especulativa MTP esta pensada para mejorar latencia local; no se publican cifras de throughput ni latencia en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Modalidad | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-General-10in1-GGUF | 1,94 B | 20.480 tokens | Apache-2.0 | Texto y vision | Fusion de 10 especialistas, MTP, imatrix |
| Qwen3.5-2B (modelo base) | ~2 B | no disponible | no disponible en la informacion | Texto | Referencia base sobre la que se fusionan los especialistas |
| inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1 | 1,94 B | 20.480 tokens | Apache-2.0 | Texto y vision | Version BF16 sin cuantizar del mismo modelo |
| Alternativas comparables de 2B multimodales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La unica comparativa fiable con datos es frente al checkpoint BF16 del que deriva (mismas capacidades, sin compresion). El resto de alternativas de la categoria no aparece en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta un analisis de sesgos en la model card; al derivar de Qwen y de diez especialistas fusionados, hereda los sesgos de todos ellos.
- Riesgo de alucinacion: con una puntuacion de HallusionBench de 69,72 (frente a 68,03 base), el modelo sigue siendo vulnerable a alucinaciones visuales y factuales, especialmente en dominios especializados como salud.
- Limitaciones de idioma: los idiomas soportados oficialmente son ingles y chino; el OCR en tailandes y turco funciona a nivel de reconocimiento, no necesariamente de generacion libre.
- Contexto: 20.480 tokens es el valor configurado para vLLM; no se garantiza la calidad en el limite maximo ni en tareas que requieran razonamiento largo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la licencia del checkpoint original y de los diez especialistas fusionados debe verificarse por separado; la model card declara que todos son Apache-2.0.
- Rendimiento modesto en codigo y razonamiento avanzado: LiveCodeBench 15,43 y GPQA-Diamond 38,89 son resultados bajos en terminos absolutos pese a la mejora respecto a la base; no es adecuado para tareas competitivas sin verificacion.
- Cuantizaciones agresivas (Q3, IQ3) pueden degradar significativamente benchmarks de razonamiento y OCR; se recomienda Q4_K_M o superior para produccion.
- Un modelo de 2B no debe usarse en decisiones clinicas o financieras sin supervision humana, pese al tag medical.
- No se han publicado datos de throughput, latencia o consumo de KV cache; las estimaciones de produccion requeriran pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF
- Modelo base (BF16): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Paper citado en la model card: arXiv:2612.38977 (no se incluye URL directa en la informacion disponible)
- Fichero BF16: https://huggingface.co/prithivMLmods/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF/blob/main/Uni-Merge-Qwen3.5-2B-General-10in1.BF16.gguf
- Fichero Q4_K_M: https://huggingface.co/prithivMLmods/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF/blob/main/Uni-Merge-Qwen3.5-2B-General-10in1.Q4_K_M.gguf
- Fichero IQ4_XS: https://huggingface.co/prithivMLmods/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF/blob/main/Uni-Merge-Qwen3.5-2B-General-10in1.IQ4_XS.gguf
- Fichero IQ3_S: https://huggingface.co/prithivMLmods/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF/blob/main/Uni-Merge-Qwen3.5-2B-General-10in1.IQ3_S.gguf
- Fichero Q3_K_S: https://huggingface.co/prithivMLmods/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF/blob/main/Uni-Merge-Qwen3.5-2B-General-10in1.Q3_K_S.gguf
- Repositorio de llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
