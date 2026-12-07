# SenseTimeMEA/SenseArabic-27B-Instruct

## Resumen

SenseArabic-27B-Instruct es un modelo de lenguaje de 27.356.728.560 parametros desarrollado por SenseTimeMEA, el brazo de la compania en Oriente Medio y Africa. Se trata de un ajuste fino supervisado (SFT) del modelo Qwen3.8-27B de Alibaba, adaptado especificamente para tareas de texto en arabe, aunque conserva capacidades en ingles. La release publica los pesos fusionados en BF16 correspondientes al checkpoint 379 de la iteracion v8 r5.

El modelo parte de una base ya entrenada (Qwen3.8-27B) y aplica un preentrenamiento continuado hasta el checkpoint CPT-5580, seguido de un ajuste fino supervisado mediante rsLoRA. El conjunto de datos de instrucciones contiene 293.717 conversaciones, de las cuales 292.003 se destinaron a entrenamiento y 1.714 a validacion, manteniendo las familias de ejemplos relacionadas en el mismo split para evitar fugas de informacion.

Su relevancia actual reside en que cubre un nicho poco atendido por los grandes laboratorios: el procesamiento de lengua arabe de alta calidad con licencia Apache 2.0. Ademas, el pipeline declarado es image-text-to-text y la arquitectura base es qwen3_5, lo que sugiere capacidades multimodales heredadas del modelo original, si bien la model card solo reporta evaluaciones sobre tareas de texto en arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5 (transformer, clase `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; la evaluacion uso 8.192 tokens de contexto de inferencia |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, pesos fusionados) |
| Tamano del repo | 54,7 GB |
| Modelo base | Qwen/Qwen3.8-27B |
| Libreria | transformers (entorno de exportacion: Transformers 5.9.0) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3_5, un transformer denso de 27,36 mil millones de parametros que se instancia mediante la clase `Qwen3_5ForConditionalGeneration`. El pipeline image-text-to-text indica que el modelo base incorpora torre de vision y procesa entradas multimodales, aunque la model card no detalla la configuracion de dicha torre ni el numero de capas, cabezas de atencion o dimension del estado oculto. Tampoco se especifica si emplea attention lineal o mecanismos hibridos, datos que quedan como no disponibles.

El proceso de entrenamiento consta de dos fases documentadas. Primero, un preentrenamiento continuado (continued pretraining) sobre el modelo Qwen3.8-27B hasta el checkpoint CPT-5580, presumiblemente con corpus en arabe para reforzar la competencia linguistica en esa lengua. Despues, un ajuste fino supervisado con rsLoRA (rank-stabilized LoRA) sobre 293.717 conversaciones, con particion de 292.003 ejemplos de entrenamiento y 1.714 de validacion, agrupando familias de ejemplos relacionadas en el mismo split. No se menciona el uso de RLHF ni DPO, ni el numero de tokens de preentrenamiento continuado, ni la composicion detallada del dataset. Los pesos publicados son la fusion BF16 del checkpoint 379 de la iteracion v8 r5.

## Capacidades

- Generacion de texto y conversacion multi-turno en arabe e ingles, con 90,67% en la tarea de dialogo multi-turno del benchmark propio.
- Razonamiento y logica: 73,45% en la tarea de razonamiento/logica del leaderboard de SenseTimeMEA.
- Seguimiento de instrucciones y generacion: 90,12% en la tarea correspondiente.
- Comprension del arabe: 79,01% en la tarea de Arabic language understanding.
- Traduccion: 92,96% en la tarea de traduccion del benchmark.
- Extraccion de informacion: 86,60% en information extraction.
- Analisis de sentimiento, emocion y significado: 92,69%.
- Conocimiento y STEM: 84,27%.
- Estudios islamicos: 79,93% en una tarea especifica de 7.056 items.
- Capacidad de abtencion/respuesta a la answerability: 81,86%.
- Seguridad, confianza y sesgo: 96,77%.
- Capacidades multimodales (image-text-to-text) heredadas del modelo base segun el pipeline declarado, si bien no se documentan resultados de vision.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking: la evaluacion se realizo con thinking desactivado; no se detalla el comportamiento con etiquetas think activas.

## Casos de uso

- Atencion al cliente en arabe: el modelo puede gestionar conversaciones multi-turno con un rendimiento del 90,67% en dialogo y 92,69% en analisis de sentimiento, lo que permite interpretar el tono del usuario y responder de forma adecuada en centros de contacto regionales.
- Traduccion arabe-ingles en produccion: con un 92,96% en la tarea de traduccion del benchmark, es adecuado para pipelines de localizacion de contenido, documentacion tecnica o subtitulado, siempre con revision humana en textos sensibles.
- Extraccion de informacion de documentos arabes: el 86,60% en information extraction lo hace util para procesar facturas, contratos o formularios en arabe y estructurar los datos en JSON para sistemas downstream.
- Moderacion de contenido y filtrado de seguridad: el 96,77% en seguridad/confianza/sesgo permite desplegarlo como clasificador de contenido toxico o como capa de validacion en plataformas con audiencia arabohablante.
- Asistencia en estudios islamicos: la tarea especifica de Islamic studies (79,93% sobre 7.056 items) lo hace apropiado para responder consultas religiosas con matices, siempre con supervision de expertos dado el caracter sensible del dominio.
- Generacion de codigo y soporte tecnico bilingue: aunque no se reportan benchmarks de codigo, el modelo base Qwen3.8-27B tiene competencia en programacion; puede usarse para asistencia tecnica en ingles y arabe en equipos de desarrollo de la region.
- Procesamiento de documentos con componentes visuales: el pipeline image-text-to-text sugiere capacidad para leer capturas, formularios escaneados o diagramas, aunque esta capacidad no esta validada en la model card y requiere pruebas propias.

## Benchmarks y rendimiento

Resultados sobre el split de test congelado v12 del SenseTimeMEA Arabic LLM Leaderboard (31.846 items), con thinking desactivado, contexto de inferencia de 8.192 tokens, tensor parallelism de 4 y juez Gemma local. Puntuacion global: 84,24%. La politica `failures_as_zero` asigna cero a tres juicios no resueltos.

| Tarea | Items | Puntuacion |
|---|---:|---:|
| Razonamiento / logica | 2.835 | 73,45% |
| Generacion / seguimiento de instrucciones | 3.131 | 90,12% |
| Sentimiento / emocion / significado | 2.294 | 92,69% |
| Seguridad / confianza / sesgo | 1.830 | 96,77% |
| Comprension del arabe | 4.430 | 79,01% |
| Conocimiento / STEM | 3.359 | 84,27% |
| Dialogo multi-turno | 1.512 | 90,67% |
| Traduccion | 1.800 | 92,96% |
| Extraccion de informacion | 1.350 | 86,60% |
| Answerability / abtencion | 2.249 | 81,86% |
| Estudios islamicos | 7.056 | 79,93% |
| **Global ponderado** | **31.846** | **84,24%** |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card advierte que los splits de train y desarrollo del benchmark contribuyeron al pool de entrenamiento, por lo que los resultados pueden estar inflados por solapamiento semantico o parafraseado no detectado.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 54,7 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 64-80 GB de VRAM para contexto moderado.
- GPU recomendadas en BF16: una H100 de 80 GB, una A100 de 80 GB, o dos A100 de 40 GB con tensor parallelism. La evaluacion del autor uso tensor parallelism de 4.
- Cuantizacion: no se publican ficheros GGUF ni AWQ/GPTQ oficiales; para ejecucion en consumer GPU seria necesario generar cuantizaciones propias (por ejemplo, 4 bits, que reduciria los pesos a unos 14-16 GB).
- GPU de consumo: en BF16 no cabe en RTX 4090 (24 GB) ni en RTX 3090. En cuantizacion 4 bits podria caber en una RTX 4090 o en una RTX 3090, aunque con degradacion de calidad no evaluada.
- Opciones de despliegue: transformers (entorno de referencia 5.9.0) con la clase `Qwen3_5ForConditionalGeneration`; vLLM, TGI, llama.cpp u Ollama requeririan soporte especifico para la arquitectura Qwen3_5, no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| SenseArabic-27B-Instruct | 27,36 B | no disponible (eval. a 8.192) | ar, en | Apache 2.0 | 84,24% en leaderboard propio de arabe |
| Qwen3.8-27B (base) | ~27 B | no disponible | multilingue | segun Qwen | Modelo original sin especializacion en arabe |
| Modelos arabes de 7-13 B (p. ej. Jais, AceGPT) | 7-13 B | variable | ar, en | variable | Menor tamano, sin benchmark comparable en esta informacion |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible. La ventaja principal de SenseArabic frente al Qwen3.8-27B original es la especializacion en arabe; su desventaja es que el benchmark es propio del autor y no ha sido validado de forma independiente.

## Limitaciones y advertencias

- Contaminacion del benchmark: los splits de train y desarrollo del leaderboard contribuyeron al pool de entrenamiento; el autor detecto colisiones exactas pero admite posible solapamiento semantico, traducido o parafraseado, lo que puede inflar las cifras reportadas.
- Evaluacion restringida a texto en arabe: pese al pipeline image-text-to-text, no se reportan resultados de vision ni de otras lenguas distintas del arabe.
- Riesgo de alucinacion: no se documentan tasas de alucinacion; como modelo de 27 B sigue siendo susceptible a inventar datos, especialmente en dominios especializados como estudios islamicos o STEM.
- Sesgos: no se detalla la composicion del dataset de 293.717 conversaciones ni los sesgos conocidos; la alta puntuacion en seguridad/sesgo del benchmark propio no sustituye una auditoria independiente.
- Contexto: la longitud de contexto nativa no se especifica; la evaluacion uso 8.192 tokens, por lo que no hay garantia de rendimiento mas alla de esa ventana.
- Idiomas: solo arabe e ingles documentados; el rendimiento en otras lenguas es desconocido.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base Qwen3.8-27B.
- Despliegue: requiere versiones recientes de transformers (5.9.0 en el entorno de exportacion) y soporte especifico para `Qwen3_5ForConditionalGeneration`; las herramientas de inferencia habituales pueden no ser compatibles.
- Popularidad baja: 158 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SenseTimeMEA/SenseArabic-27B-Instruct
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Leaderboard de arabe de SenseTimeMEA: https://huggingface.co/spaces/SenseTimeMEA/benchmark
- Resumen de entrenamiento (training_summary.json): https://huggingface.co/SenseTimeMEA/SenseArabic-27B-Instruct/blob/main/training_summary.json
- Resultados completos del benchmark (benchmark_results.json): https://huggingface.co/SenseTimeMEA/SenseArabic-27B-Instruct/blob/main/benchmark_results.json
- Licencia: https://huggingface.co/SenseTimeMEA/SenseArabic-27B-Instruct/blob/main/LICENSE
