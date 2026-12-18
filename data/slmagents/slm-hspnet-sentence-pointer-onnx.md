# slmagents/slm-hspnet-sentence-pointer-onnx

## Resumen

HSPNet (`SLMSentencePointer`) es un modelo de question-answering en formato ONNX INT8 desarrollado por slmagents, empaquetado dentro del proyecto SLMAgents 2.1. Propone un enfoque de RAG sin generacion autoregresiva: en lugar de combinar un reranker cross-encoder con un LLM decodificador, utiliza una red neuronal jerarquica de punteros de offset en cuatro niveles que selecciona frases candidatas y extrae spans de palabras y caracteres directamente del contexto. El modelo parte del backbone `mixedbread-ai/mxbai-embed-large-v1` y se distribuye cuantizado a INT8 para inferencia pura en CPU.

El problema que resuelve es el coste por token y la latencia de las pipelines RAG de dos etapas en entornos empresariales. Segun la model card, responde sobre 629 frases candidatas (11.151 tokens) en 326,7 ms p50 con una precision del 100%, y sobre 1.887 frases multi-banco (34.120 tokens) en 698,6 ms p50 con un 98,6% de precision, ejecutandose en un CPU de 4 nucleos con coste cero por token y sin reranker ni decodificacion autoregresiva.

Su relevancia actual radica en que ofrece una alternativa determinista y de bajo coste a las pipelines RAG basadas en LLM para dominios cerrados con documentacion estructurada (manuales bancarios, formularios, tablas de tarifas), donde la trazabilidad literal de la respuesta y la ausencia de alucinacion numerica son requisitos criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal jerarquica de punteros de offset en 4 niveles sobre backbone transformer (24 capas en nivel 1, inicializado desde `mixedbread-ai/mxbai-embed-large-v1`) |
| Parametros totales | no disponible (tamano de repo 0,4 GB; 353,2 MB en ONNX INT8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no especificada como ventana fija; la model card reporta evaluacion sobre pools de hasta 34.120 tokens de prompt por consulta |
| Tipos de cuantizacion | INT8 (todos los grafos ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (4 grafos: `level1_window_encoder_int8.onnx`, `level2_global_graph_int8.onnx`, `level3_pointer_decoder_int8.onnx`, `level4_word_offset_span_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo se organiza en cuatro grafos ONNX independientes. El nivel 1 (`level1_window_encoder_int8.onnx`, 321,1 MB) es un encoder de 24 capas de tipo cross-window que empaqueta la consulta junto con ventanas multi-frase en memoria lineal O(N), incorporando embeddings de rol discursivo (HEADER, BULLET, EXCEPTION, PRONOUN) y de slab numerico (IN_RANGE, BELOW_MIN, ABOVE_MAX). El nivel 2 (`level2_global_graph_int8.onnx`, 12,7 MB) es un transformer bidireccional de 4 capas sobre el grafo de frases entre documentos, con sesgo de atencion `same_doc_matrix` invariante al orden de los chunks y una cabeza de veredicto de 6 clases (DIRECT, YES, NO, CONDITIONAL, AMBIGUOUS, UNANSWERABLE). El nivel 3 (`level3_pointer_decoder_int8.onnx`, 8,7 MB) es un decodificador autoregresivo de conjunto de punteros y orden procedural de 2 capas que predice `sentence_ids` ordenados hasta `[STOP]`, con fusion Product-of-Experts del nivel 1, cobertura de sub-consultas por unigramas y bigramas y supresion de duplicados lexicos y numericos. El nivel 4 (`level4_word_offset_span_int8.onnx`, 10,8 MB) predice `(token_start_logits, token_end_logits, joiner_logits)` para extraer offsets de palabra y caracter y ensamblar la respuesta con conectores discursivos.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card indica que los benchmarks se ejecutaron sobre paginas web bancarias reales rastreadas y que el nivel 4 reporta un 96,39% de Word-Span IoU y un 94,29% de Joiner Accuracy. El modelo no realiza generacion autoregresiva de texto libre: la salida es un conjunto ordenado de frases o spans verbatim del contexto.

## Capacidades

- Question-answering extractivo sobre documentacion estructurada, con dos modos de salida: `mode="offset"` (spans de palabra y caracter ensamblados con conectores) y `mode="sentence"` (frases completas verbatim en orden cronologico o procedural).
- Prediccion de offsets exactos a nivel de palabra (`word_start -> word_end`) y caracter (`start_offset -> end_offset`, `passage_start_offset -> passage_end_offset`).
- Clasificacion de veredicto en 6 clases, incluyendo abstenccion ante consultas no respondibles (UNANSWERABLE) y manejo de condiciones (CONDITIONAL).
- Ordenacion procedural y de discurso: encadena frases de documentos dispersos respetando cabeceras de lista, escenarios hijos, anclas anafóricas y clausulas de excepcion legal.
- Supresion de duplicados lexicos y numericos en la seleccion de frases.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido segun la informacion disponible.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Atencion al cliente bancaria sobre manuales de producto: el modelo responde consultas como tarifas, penalizaciones o requisitos de un prestamo hipotecario extrayendo frases literales del manual con offsets exactos, lo que permite mostrar la fuente al usuario y evitar cifras inventadas.
- Cumplimiento normativo y auditoria documental: al devolver spans verbatim con offsets de caracter, facilita la trazabilidad de cada afirmacion hasta el documento original, requisito habitual en revisiones regulatorias.
- RAG empresarial sin coste por token: para volumenes altos de consultas internas sobre documentacion cerrada, sustituye la pipeline reranker + LLM por inferencia en CPU con coste cero por consulta, reduciendo el gasto en APIs.
- Despliegue en entornos sin GPU: al ejecutarse en CPU de 4 nucleos con pico de RSS de 1,29 a 1,89 GB, es adecuado para sucursales, intranets o dispositivos edge donde no hay aceleradores disponibles.
- Asistentes de formularios y tramites: el modo sentence con orden procedural encadena pasos de checklists y formularios (por ejemplo, secuencias de documentacion requerida) respetando el orden del manual.
- Deteccion de consultas no respondibles: la cabeza de veredicto con clase UNANSWERABLE y la evaluacion de abstenccion ante near-miss (100% en el benchmark reportado) permiten descartar preguntas fuera de dominio antes de escalar a un humano.
- Extraccion de clausulas de excepcion: el rol discursivo EXCEPTION y los conectores legales permiten recuperar condiciones como "However / Unless / No penalty" junto a la respuesta principal.

## Benchmarks y rendimiento

La model card reporta dos leaderboards ejecutados en vivo. El primero corresponde a un suite multi-banco de 1.887 frases (34.120 tokens por consulta, 6 manuales bancarios fusionados, 30 consultas):

| Modelo / pipeline | Hardware | Reranker | Decodificacion LLM | Precision (%) | Recall factual (%) | Abstenccion near-miss (%) | Alucinacion (%) | Latencia p50 (ms) | Latencia p95 (ms) | Coste / 1M consultas (USD) |
|---|---|---|---|---|---|---|---|---|---|---|
| HSPNet (modo offset) | CPU 4 nucleos, ONNX INT8 | No | No | 98,6 | 98,3 | 100,0 | 0,0 | 698,6 | 824,1 | 0,00 |
| HSPNet (modo sentence) | CPU 4 nucleos, ONNX INT8 | No | No | 98,6 | 98,3 | 100,0 | 0,0 | 712,0 | 785,3 | 0,00 |
| OpenAI GPT-6.2 Sol | GPU en nube | No | Si | 97,8 | 97,2 | 100,0 | 0,0 | 2.714,3 | no disponible | no disponible |

La model card menciona tambien un segundo benchmark sobre 629 frases (11.151 tokens) con 326,7 ms p50 y 100% de precision, descrito como 6,4x a 7,0x mas rapido que GPT-6 Luna y GPT-6.2 Sol, pero la tabla completa de ese benchmark no esta incluida en la informacion proporcionada. Los resultados proceden del propio autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada: no aplica para el modo previsto; el modelo esta disenado para inferencia en CPU con ONNX INT8 y un pico de RSS de 1,29 a 1,89 GB.
- GPU recomendadas: no se especifican; el benchmark se ejecuto con `n_gpu_layers=0` en un Apple M5 con 4 hilos de rendimiento fijados.
- Cabe en GPU consumer: si, dado el tamano de 353,2 MB en disco, aunque el autor no reporta metricas en GPU.
- Opciones de despliegue: runtime ONNX (libreria `onnx`), empaquetado dentro de SLMAgents 2.1 como `slm_sentence_pointer`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 326,7 ms p50 sobre 629 frases y 698,6 ms p50 (824,1 ms p95) sobre 1.887 frases en CPU de 4 nucleos. No se reporta throughput en consultas por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto evaluado | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSPNet (este modelo) | no disponible (353,2 MB INT8) | hasta 34.120 tokens por consulta | 98,6% en suite de 1.887 frases | MIT | Hugging Face, ONNX |
| OpenAI GPT-6.2 Sol | no disponible | 34.120 tokens por consulta | 97,8% en la misma suite | propietaria | API en nube |
| OpenAI GPT-6 Luna | no disponible | 34.120 tokens por consulta | 91,0% en la misma suite | propietaria | API en nube |

La comparativa se limita a los datos de la model card; no se dispone de resultados de modelos open source comparables en la misma suite. Para tareas de question-answering extractivo en CPU, alternativas como modelos de embedding con reranker cross-encoder no se evaluan en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion en castellano ni en otros idiomas.
- Esta disenado para question-answering extractivo sobre documentacion cerrada y estructurada; no genera texto libre ni mantiene conversaciones multi-turno.
- No soporta tool calling, agentes, vision ni audio.
- Los benchmarks proceden exclusivamente del autor del modelo y no se han verificado de forma independiente; el modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta.
- La evaluacion se realizo sobre manuales bancarios rastreados; el rendimiento en otros dominios o en texto no estructurado no esta documentado.
- La latencia escala con el tamano del pool de frases candidatas (de 326,7 ms a 698,6 ms al pasar de 629 a 1.887 frases); pools mayores podrian degradar el tiempo de respuesta.
- La licencia MIT permite uso comercial, pero el modelo base `mixedbread-ai/mxbai-embed-large-v1` tiene su propia licencia que conviene revisar antes de desplegar.
- La afirmacion de "0,0% de alucinacion" se refiere a alucinacion numerica o de hechos en el benchmark; no implica ausencia de errores de seleccion o de ensamblaje de spans.
- El repo ocupa 0,4 GB y requiere el runtime ONNX; no se distribuyen pesos en safetensors ni GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx
- Repositorio SLMAgents: https://github.com/t00114218-stack/SLMAgents
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1
