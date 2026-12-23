# trec-ragtime/2026-nugget-matching-judges

## Resumen

`trec-ragtime/2026-nugget-matching-judges` es un conjunto de clasificadores de emparejamiento de "nuggets" (unidades atomicas de informacion) publicado por el equipo TREC RAGTIME. El modelo base es `castorini/monot5-base-msmarco-10k` (T5-base, aproximadamente 220 millones de parametros), afinado con PEFT/LoRA para decidir si una frase de un informe responde a una respuesta concreta de un banco de nuggets. Se distribuye como un unico repositorio con un clasificador global (all-topic) en la raiz y 49 adaptadores LoRA especificos por tema en `adapters/<topic>/`, mas un fichero `thresholds.json` con umbrales de decision calibrados.

El problema que resuelve es la evaluacion automatica de sistemas de generacion de informes aumentada por recuperacion (RAG): dado un par (frase del informe, respuesta candidata del nugget), el modelo emite una probabilidad de coincidencia. Estos clasificadores produjeron los juicios automaticos de nuggets de las evaluaciones TREC 2026 RAGTIME de generacion de informes y Autonuggetization. Su relevancia practica radica en que permite sustituir o complementar anotacion humana en pipelines de evaluacion de sistemas RAG a escala, con un modelo pequeno y desplegable en hardware modesto.

El entrenamiento se realizo sobre 552.998 pares (frase, respuesta) etiquetados por evaluadores de RAGTIME, procedentes de 29 ejecuciones de generacion de informes y 49 temas, durante 16.000 pasos. La entrada sigue el formato monoT5 (`Query: ... Document: ... Relevant:`) con un maximo de 512 tokens, y la salida se reduce a la probabilidad softmax sobre los tokens `▁false` y `▁true`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5-base (encoder-decoder transformer) con adaptadores LoRA (PEFT) |
| Parametros totales | No disponible (modelo base T5-base, ~220 M; no verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado; se conserva el sufijo ` Relevant:`) |
| Tipos de cuantizacion | No disponible (pesos safetensors en el repo; cuantizacion no documentada) |
| Idiomas soportados | No disponibles (entrenado sobre datos de TREC RAGTIME, presumiblemente en ingles; no confirmado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA sobre el modelo base) |
| Modelo base | castorini/monot5-base-msmarco-10k |
| Tamano del repositorio | 2.2 GB |
| Libreria | peft (compatible con transformers) |
| Numero de adaptadores | 49 (uno por tema) + clasificador all-topic en la raiz |
| Configuracion LoRA | rank 16, alpha 32 |
| Pasos de entrenamiento (all-topic) | 16.000 |
| Datos de entrenamiento | 552.998 pares (frase, respuesta), 29 ejecuciones, 49 temas |

## Arquitectura y entrenamiento

El modelo es un T5-base (encoder-decoder) inicializado desde `castorini/monot5-base-msmarco-10k`, un checkpoint monoT5 preentrenado para reordenamiento de pasajes en MS MARCO. Sobre esa base se aplica un ajuste fino con LoRA (rank 16, alpha 32) para la tarea binaria de emparejamiento de nuggets. La entrada se formatea como `Query: {question} (Reference answers) {answer} Document: {sentence} Relevant:` y se trunca a 512 tokens cortando el final de la parte query-document pero manteniendo el sufijo ` Relevant:`. La prediccion se obtiene del primer token decodificado, restringido a los tokens `▁false` y `▁true`, y la probabilidad de coincidencia es el softmax sobre esos dos logits.

El entrenamiento del clasificador global uso 552.998 pares etiquetados por evaluadores de RAGTIME (29 ejecuciones de generacion de informes, 49 temas) durante 16.000 pasos. Ademas, se entreno un adaptador LoRA por tema sobre el modelo all-topic, usando los pares de ese tema. Los umbrales de decision de cada adaptador y del modelo global se ajustaron mediante validacion cruzada de 5 pliegues agrupada por equipo. Cada tema fue vinculado por un unico evaluador. Las etiquetas publicadas se calcularon en bfloat16 sobre GPU; en float32 las probabilidades difieren ligeramente.

## Capacidades

- Clasificacion binaria de emparejamiento: decide si una frase de informe expresa una respuesta de un banco de nuggets.
- Salida probabilistica calibrada: devuelve P(true) mediante softmax sobre los logits `▁false` y `▁true`, con umbrales precalculados por tema y para el modelo global.
- Clasificador global (all-topic) para temas o bancos de nuggets no cubiertos por un adaptador especifico.
- 49 adaptadores LoRA por tema, conmutables en un mismo proceso mediante `set_adapter`.
- No soporta generacion de texto libre, tool calling, agentes, vision ni audio: es un clasificador de relevancia puntual.
- Multilingue: no documentado; el modelo base monoT5 y los datos de TREC RAGTIME son de dominio ingles, pero no se confirma el soporte de otros idiomas.

## Casos de uso

- Evaluacion automatica de sistemas RAG: dado un banco de nuggets y las frases de un informe generado, el modelo produce juicios de coincidencia por par (frase, respuesta) para calcular metricas de cobertura de nuggets sin anotacion humana.
- Anotacion asistida de conjuntos de evaluacion: prefiltrar pares candidatos con el adaptador del tema y revisar manualmente solo los casos cercanos al umbral, reduciendo el coste de anotacion.
- Control de calidad en pipelines de generacion de informes: integrar el clasificador como filtro para detectar afirmaciones del informe que no cubren ninguna respuesta esperada del banco de nuggets.
- Clasificacion por tema en produccion: cargar multiples adaptadores en un mismo proceso y conmutar segun el tema de la consulta, evitando desplegar 49 modelos separados.
- Investigacion en recuperacion de informacion: usar el modelo como juez de relevancia a nivel de frase para estudiar la cobertura de nuggets en salidas de LLM.
- Evaluacion comparativa de sistemas: aplicar el mismo juez y umbrales a distintas ejecuciones para obtener comparaciones consistentes entre sistemas.
- Clasificacion de temas nuevos: usar el modelo all-topic con el umbral `all_topics` cuando no exista adaptador para el tema o el banco de nuggets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es T5-base (~220 M de parametros) y los adaptadores LoRA son pequenos; en fp32 el modelo base ocupa del orden de 1 GB de VRAM, pero este dato es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponible. Por tamano del modelo base, cabe en GPUs consumer (por ejemplo, RTX 3090, RTX 4090) y en GPUs de datacenter (A100, H100), pero no hay recomendaciones del autor.
- Cabe en consumer GPU: probablemente si, dado el tamano de T5-base; no confirmado en la informacion disponible.
- Opciones de despliegue: la model card muestra uso con `transformers` y `peft` (carga de `AutoModelForSeq2SeqLM` y `PeftModel.from_pretrained` con subcarpetas de adaptadores). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota: el tamano del repositorio (2.2 GB) incluye el modelo base y los 49 adaptadores; no debe inferirse de el la VRAM necesaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trec-ragtime/2026-nugget-matching-judges | T5-base (~220 M, no verificado) + LoRA | 512 tokens | Emparejamiento de nuggets (clasificacion binaria) | Apache 2.0 | Hugging Face |
| castorini/monot5-base-msmarco-10k | T5-base (~220 M) | 512 tokens | Reordenamiento de pasajes | No disponible en la informacion | Hugging Face |
| castorini/monot5-large-msmarco-10k | T5-large (~770 M) | 512 tokens | Reordenamiento de pasajes | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Un adaptador por tema esta pensado solo para su propio tema; para otros temas o bancos de nuggets debe usarse el modelo all-topic con el umbral `all_topics`.
- Las etiquetas publicadas se calcularon en bfloat16 sobre GPU; en float32 las probabilidades difieren ligeramente, lo que puede afectar la comparacion con los umbrales.
- Cada tema fue vinculado por un unico evaluador, por lo que los umbrales y las etiquetas reflejan el criterio de una sola persona por tema.
- Es un clasificador binario de relevancia puntual: no genera texto, no razona de forma multi-paso y no soporta tool calling ni agentes.
- Longitud de contexto limitada a 512 tokens, con truncado del final de la parte query-document; frases o preguntas largas pueden perder informacion.
- Idiomas soportados no documentados; el dominio de entrenamiento es TREC RAGTIME (presumiblemente ingles).
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido habitual (no genera texto), pero si existe riesgo de falsos positivos y negativos en la clasificacion, especialmente cerca del umbral.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `castorini/monot5-base-msmarco-10k` tiene su propia licencia, no detallada en la informacion disponible; conviene verificarla antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente fuera del equipo TREC RAGTIME.

## Enlaces

- Hugging Face: https://huggingface.co/trec-ragtime/2026-nugget-matching-judges
- Modelo base: https://huggingface.co/castorini/monot5-base-msmarco-10k
- Resultado de busqueda web no relacionado con el modelo (TREC ecuestre): https://univers-cheval.fr/blogs/blog-cheval/trec
