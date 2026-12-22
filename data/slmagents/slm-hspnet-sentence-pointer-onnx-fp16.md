# slmagents/slm-hspnet-sentence-pointer-onnx-fp16

## Resumen

HSPNet (`SLMSentencePointer`) es un modelo de red neuronal de punteros jerárquica de 4 niveles desarrollado por `slmagents` para responder preguntas sobre corpus documentales sin generar texto de forma autorregresiva. En lugar de encadenar un reranker cross-encoder con un LLM generativo, el modelo localiza y ordena `sentence_ids` candidatas y extrae offsets de palabra y carácter, devolviendo respuestas con procedencia literal verificable. Se distribuye empaquetado dentro de SLMAgents 2.1 bajo el nombre `slm_sentence_pointer`.

La versión publicada en este repositorio es la variante ONNX FP16 de 4 grafos (705 MB), pensada para ejecución con ONNX Runtime en CUDA, TensorRT, CoreML o DirectML. El autor reporta 326,7 ms p50 sobre 629 frases candidatas (11.151 tokens) con 100,0 % de exactitud, y 698,6 ms p50 sobre 1.887 frases multi-banco (34.120 tokens) con 98,6 % de exactitud, medidos en CPU de 4 núcleos con coste de tokens cero.

Su relevancia radica en proponer una alternativa a la RAG generativa clásica para dominios de alta exigencia factual (banca, seguros, cumplimiento normativo), donde la alucinación numérica es inaceptable y el coste por token o el hardware GPU no son viables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de punteros jerárquica de 4 niveles (encoder de ventana de 24 capas + transformer de grafo de 4 capas + decoder de punteros de 2 capas + cabeza de offsets de palabra) |
| Parametros totales | No disponible (el repo ocupa 0,7 GB en FP16; el desglose por grafo se publica en tamaño de fichero, no en número de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de contexto de LLM; el diseño procesa ventanas multi-frase con memoria lineal O(N) y se han evaluado corpus de hasta 34.120 tokens en 1.887 frases |
| Tipos de cuantizacion | FP16 (esta variante); el proyecto publica además ONNX INT8, GGUF Q8_0/Q4_0/F16 y MLX 8-bit en repositorios separados |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (4 grafos dinámicos FP16); el modelo base está en SafeTensors FP16 |

## Arquitectura y entrenamiento

El modelo se organiza en cuatro grafos ONNX que cooperan de forma secuencial. El `level1_window_encoder` es un encoder de 24 capas inicializado desde `mixedbread-ai/mxbai-embed-large-v1` que empaqueta consulta y ventanas multi-frase en memoria lineal, incorporando embeddings de rol discursivo (`HEADER`, `BULLET`, `EXCEPTION`, `PRONOUN`) y de franja numérica (`IN_RANGE`, `BELOW_MIN`, `ABOVE_MAX`). El `level2_global_graph` es un transformer bidireccional de 4 capas sobre grafo de frases entre documentos, con sesgo de atención `same_doc_matrix` invariante al orden de troceado y una cabeza de veredicto de 6 clases (`DIRECT`, `YES`, `NO`, `CONDITIONAL`, `AMBIGUOUS`, `UNANSWERABLE`).

El `level3_pointer_decoder` es un decoder autorregresivo de 2 capas que predice el conjunto ordenado de `sentence_ids` hasta `[STOP]`, fusionando por Product-of-Experts la señal BM25F de subconsulta compuesta, los log-odds de nivel 1 y la cobertura de unigramas y bigramas de la consulta, con supresión de duplicados léxicos y numéricos. El `level4_word_offset_span` predice `(token_start_logits, token_end_logits, joiner_logits)` para delimitar el span exacto de palabra y carácter y coser los fragmentos con conectores discursivos; el autor reporta 96,39 % de IoU de span de palabra y 94,29 % de exactitud de joiner.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El modelo no genera texto libre: su salida es una selección de frases y spans, lo que elimina estructuralmente la generación autorregresiva y, según el autor, el coste por token y la alucinación factual.

## Capacidades

- Question answering extractivo sobre corpus documentales, con dos modos de salida: `offset` (respuestas cosidas con conectores y procedencia literal) y `sentence` (frases completas en orden cronológico o procedimental).
- Ordenación procedimental de `sentence_ids` dispersos entre documentos, respetando jerarquía de encabezados y listas.
- Clasificación de veredicto en 6 clases, incluyendo `CONDITIONAL`, `AMBIGUOUS` y `UNANSWERABLE`.
- Extracción de spans a nivel de palabra y de carácter (`word_start`, `word_end`, `start_offset`, `end_offset`).
- Supresión de duplicados léxicos y numéricos durante la decodificación de punteros.
- Cumplimiento de anclas anafóricas hacia atrás y de cláusulas de excepción legal (`However`, `Unless`, `No penalty`).
- Ejecución en CPU sin GPU, con memoria pico reportada de aproximadamente 1,29 a 1,89 GB RSS.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido; no es un modelo generativo y no produce texto libre.

## Casos de uso

- Atención al cliente bancaria sobre manuales de producto: el modelo responde consultas sobre condiciones de cuentas, depósitos o préstamos localizando la frase exacta del manual vigente, con la ventaja de que la respuesta es literal y auditable, sin riesgo de cifras inventadas.
- Cumplimiento normativo y auditoría documental: al devolver offsets de carácter y palabra, cada afirmación puede trazarse al párrafo fuente, lo que facilita la revisión por compliance y la generación de evidencias.
- Búsqueda en bases de conocimiento empresarial multi-documento: con 1.887 frases y 34.120 tokens evaluados en 698,6 ms p50 en CPU, es adecuado para corpus internos donde no se quiere desplegar GPU ni pagar APIs de tokens.
- Sistemas de FAQ y soporte de primer nivel en entornos sin GPU: el despliegue en CPU de 4 núcleos con latencias por debajo del segundo permite ejecutarlo en servidores modestos o en el borde.
- Extracción de cláusulas condicionales y excepciones en contratos y pólizas: la cabeza de veredicto `CONDITIONAL` y el manejo de roles `EXCEPTION` permiten recuperar la condición aplicable junto a la regla general.
- Asistentes de procedimientos operativos: el modo `sentence` con ordenación procedimental sirve para guiar checklists y flujos paso a paso a partir de manuales internos.
- Filtrado previo en pipelines RAG generativos: puede usarse como etapa de recuperación y verificación que alimenta a un LLM posterior con spans ya verificados, reduciendo el contexto enviado y el coste por token.
- Despliegue en Apple Silicon y entornos edge: la matriz de formatos incluye MLX 8-bit y GGUF, lo que permite ejecutar el mismo motor en portátiles y dispositivos con memoria unificada.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a mediciones en CPU Apple M5 con 4 hilos de rendimiento fijados y 0 capas en GPU.

| Escenario | Corpus | Latencia p50 | Exactitud |
|---|---|---|---|
| Suite de estrés multi-banco (6 manuales, 30 consultas) | 1.887 frases / 34.120 tokens | 698,6 ms | 98,6 % |
| Consulta sobre corpus reducido | 629 frases / 11.151 tokens | 326,7 ms | 100,0 % |

El autor afirma que estas cifras son entre 12,3 y 21,5 veces más rápidas que SLMs generativos locales en CPU puro con reranker. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni la tabla comparativa completa frente a los modelos de referencia citados (Kotak Mahindra, IDFC FIRST y otros manuales bancarios).

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; en GPU, el bundle FP16 ocupa 705 MB en disco y la memoria pico reportada en CPU es de aproximadamente 1,29 a 1,89 GB RSS.
- GPU recomendadas: el autor indica compatibilidad con ONNX Runtime CUDA, TensorRT, CoreML y DirectML, sin especificar modelos concretos de GPU.
- Cabe en GPU de consumo: sí, por tamaño de bundle (705 MB en FP16; 353 MB en la variante INT8), aunque no se publican mediciones en RTX 4090 u otras consumer.
- Opciones de despliegue: ONNX Runtime (CUDA, TensorRT, CoreML, DirectML), GGUF para ecosistemas llama.cpp-compatibles, MLX 8-bit en Apple Silicon, y SafeTensors FP16 para PyTorch.
- Latencia y throughput: 326,7 ms p50 para 629 frases y 698,6 ms p50 para 1.887 frases en CPU de 4 núcleos; no se publica throughput en tokens por segundo porque el modelo no genera tokens.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HSPNet ONNX FP16 (este) | Red de punteros jerárquica, sin generación | No disponible (705 MB FP16) | Corpus de hasta 34.120 tokens evaluados | 98,6–100 % exactitud; 326,7–698,6 ms p50 en CPU | MIT | Hugging Face, ONNX/GGUF/MLX/SafeTensors |
| Reranker cross-encoder + LLM generativo local | Pipeline de dos etapas | Depende del LLM elegido | Ventana del LLM | El autor reporta 12,3–21,5x más lento en CPU puro | Variable | Variable |
| `mixedbread-ai/mxbai-embed-large-v1` | Modelo de embeddings (base del nivel 1) | No disponible | No disponible | No comparable directamente (no responde preguntas) | No disponible | Hugging Face |

No se dispone de comparativas publicadas frente a otros motores de question answering extractivo (por ejemplo, modelos BERT extractivos) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- No es un modelo generativo: no puede redactar respuestas libres, resumir ni mantener conversaciones multi-turno; su salida es selección de frases y spans.
- Las cifras de exactitud y latencia proceden del propio autor y de un conjunto de pruebas concreto (manuales bancarios); no hay validación independiente publicada en la información disponible.
- La exactitud del 100,0 % corresponde a un corpus de 629 frases y 30 consultas; el rendimiento decrece al 98,6 % en el corpus ampliado, por lo que no debe asumirse exactitud perfecta en producción.
- El modo `offset` cose fragmentos con conectores generados por la cabeza de joiner (94,29 % de exactitud reportada), lo que introduce un punto de posible error gramatical o de coherencia.
- Riesgo de fallo en preguntas cuya respuesta no esté literalmente en el corpus: el modelo puede devolver `UNANSWERABLE`, pero no se publican tasas de falsos positivos ni de falsos negativos por clase de veredicto.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar las licencias de los modelos base citados (`mxbai-embed-large-v1`) si se redistribuye.
- El repositorio tiene 4 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a consultas adversarias.

## Enlaces

- Repositorio Hugging Face (esta variante): https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx-fp16
- Modelo base SafeTensors FP16: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer
- Variante ONNX INT8: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx
- Variante GGUF: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-gguf
- Variante MLX 8-bit: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-mlx-8bit
- Repositorio SLMAgents 2.1: https://github.com/t00114218-stack/SLMAgents
- Modelo de embeddings base del nivel 1: https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1
