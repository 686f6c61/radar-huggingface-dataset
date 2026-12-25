# slmagents/slm-hspnet-sentence-pointer-onnx-fp16

## Resumen

El modelo `slmagents/slm-hspnet-sentence-pointer-onnx-fp16` es la versión cuantizada a FP16 en formato ONNX de HSPNet (`HierarchicalSentencePointer`), una red neuronal de punteros jerárquica de cuatro niveles orientada a question-answering generativo sin decodificación autoregresiva. Lo desarrolla el proyecto SLMAgents y resuelve una tarea muy concreta: responder preguntas sobre grandes corpus documentales localizando y ensamblando oraciones y spans literales del contexto, en lugar de generar texto libre con un LLM autoregresivo. El paquete reúne cuatro grafos ONNX dinámicos (`level1_window_encoder`, `level2_global_graph`, `level3_pointer_decoder` y `level4_word_offset_span`) bajo una licencia MIT y un tamaño total de 1,5 GB en el repositorio.

La relevancia práctica del modelo radica en su propuesta de "RAG sin coste de tokens": según la model card, es capaz de seleccionar y componer respuestas sobre 629 oraciones candidatas (11.151 tokens) en 326,7 ms de mediana con un 100 % de precisión, y sobre 1.887 oraciones multibanco (34.120 tokens) en 698,6 ms con un 98,6 % de precisión, todo ello en CPU estándar de cuatro núcleos y sin reranker externo. Al devolver offsets de palabras y caracteres y spans recuperados de forma literal, elimina por diseño la alucinación factual o numérica, algo de especial valor en dominios regulados como banca y documentación empresarial.

Esta versión FP16 en ONNX está pensada para despliegue con ONNX Runtime sobre CUDA, TensorRT, CoreML o DirectML, así como en CPU, y sirve como puente entre el checkpoint SafeTensors de PyTorch y los formatos portables del ecosistema. El modelo base es `slmagents/slm-hspnet-sentence-pointer`, y su idioma soportado en la información disponible es exclusivamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal jerárquica de punteros y offsets en cuatro grafos ONNX: encoder de ventana de 24 capas (cross-window token/sentence gate encoder, inicializado desde `mixedbread-ai/mxbai-embed-large-v1`), grafo global de 4 capas bidireccional, decoder puntero de 2 capas y head de spans de offsets de palabra |
| Parámetros totales | No disponible en la información proporcionada; el bundle completo en FP16 ocupa 705 MB |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Hasta 34.120 tokens en 1.887 oraciones candidatas (según benchmarks de la model card); ventana interna no especificada |
| Tipos de cuantización | FP16 (esta release), INT8, GGUF Q8_0/Q4_0/F16 y MLX 8-bit en releases hermanas |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX FP16 con cuatro grafos dinámicos (`level1_window_encoder`, `level2_global_graph`, `level3_pointer_decoder`, `level4_word_offset_span`) |

## Arquitectura y entrenamiento

HSPNet no sigue el patrón de un transformer autoregresivo estándar: se trata de una red de punteros jerárquica que combina atención entre ventanas con decodificación de conjuntos de oraciones ordenadas. El nivel 1 es un encoder de 24 capas divergente del embedding `mixedbread-ai/mxbai-embed-large-v1` que codifica la consulta y múltiples oraciones en ventanas con memoria lineal O(N), integrando además embeddings de rol discursivo (HEADER, BULLET, EXCEPTION, PRONOUN) y de unidad numérica (IN_RANGE, BELOW_MIN, ABOVE_MAX). Sobre ese nivel, el nivel 2 ejecuta un transformer bidireccional de 4 capas entre documentos con sesgo de atención `same_doc_matrix` invariante al orden de fragmentos, y añade una cabeza de veredicto de seis clases (DIRECT, YES, NO, CONDITIONAL, AMBIGUOUS, UNANSWERABLE).

El nivel 3 es un decoder puntero autoregresivo de 2 capas que predice `sentence_ids` ordenados hasta la etiqueta STOP, con fusión Product-of-Experts del BM25F de subconsultas compuestas del Stage-0, los log-odds de ventana cruzada del nivel 1 y la cobertura léxica n-grama de la consulta, además de supresión de duplicados léxicos y numéricos. El nivel 4 (`WordOffsetSpanPointer`) predice `token_start_logits`, `token_end_logits` y `joiner_logits` para localizar spans intra-oración, con un 96,39 % de IoU en word-span y un 94,29 % de precisión en joiners según la model card. El modelo ofrece dos modos de salida: `mode="offset"`, que ensambla spans literales con conectores discursivos, y `mode="sentence"`, que devuelve oraciones completas en orden procedural.

No se especifican en la información disponible los detalles del dataset de entrenamiento, el número de tokens, la composición del corpus ni si se empleó RLHF o DPO. Sí se describe un benchmark empírico sobre manuales bancarios reales, lo que revela el dominio de evaluación empleado.

## Capacidades

- Selección y ranking de oraciones relevantes sobre grandes contextos (miles de oraciones, decenas de miles de tokens) sin LLM generativo.
- Extracción de spans de respuesta a nivel de palabra y de carácter mediante offsets precisos (`word_start`/`word_end`, `start_offset`/`end_offset`).
- Ensamblaje de respuestas en prosa fluida con conectores gramaticales respetando el orden discursivo entre documentos dispersos.
- Modo verbatim (`mode="sentence"`) que devuelve oraciones fuente íntegras en orden cronológico o procedural.
- Clasificación de veredictos de respuesta en seis categorías (directa, afirmativa, negativa, condicional, ambigua, no respondible).
- Manejo de estructuras documentales complejas: listas, encabezados, cláusulas de excepción ("However", "Unless"), anclas anafóricas ("as mentioned above") y rangos numéricos.
- Question-answering sobre corpus multi-documento y multibanco con atención invariante al orden de fragmentos.
- Inferencia pura en CPU con coste cero de tokens y sin dependencia de reranker externo.
- Despliegue en múltiples runtimes (ONNX Runtime, CUDA, TensorRT, CoreML, DirectML).

## Casos de uso

- Atención al cliente bancaria automatizada: el modelo responde sobre manuales de productos (cuentas de ahorro, depósitos a plazo, créditos hipotecarios) extrayendo la cláusula exacta en lugar de generar una respuesta, lo que garantiza fidelidad documental en un contexto regulatorio donde una cifra incorrecta implica riesgo legal.
- RAG empresarial sin coste de tokens: en vez de pagar por una etapa de cross-encoder reranker más un LLM generativo, el pipeline selecciona oraciones y spans directamente del corpus, reduciendo el coste operativo a cero en cuanto a tokens de API.
- Cumplimiento y auditoría documental: el modo verbatim devuelve la oración fuente con offsets exactos, lo que permite trazar cada respuesta hasta su párrafo y palabra en la documentación original, facilitando revisiones regulatorias y auditorías.
- Asistentes sobre bases de conocimiento técnicas: dado un corpus de documentación de producto o procedimientos internos, el modelo localiza el procedimiento en orden y respeta encabezados y listas hijas para respuestas paso a paso.
- Extracción de excepciones y condiciones contractuales: el veredicto CONDITIONAL y el manejo explícito de cláusulas "However"/"Unless" permiten responder consultas del tipo "¿cuándo se aplica recargo?" sin omitir la salvedad.
- Procesamiento de consultas numéricas sobre tablas o rangos: los embeddings de unidad numérica y la comprobación IN_RANGE/BELOW_MIN/ABOVE_MAX habilitan preguntas como "¿qué depósito me da el mejor interés en 12 meses?" con total exactitud numérica.
- Inferencia en edge o entornos sin GPU: con viñetas de despliegue ONNX Runtime en CPU, puede integrarse en intranets corporativas o equipos sin acelerador para preguntas sobre 34.000 tokens en menos de un segundo según la model card.

## Benchmarks y rendimiento

Los resultados publicados por el autor se obtienen sobre 6 manuales bancarios minoristas y 30 consultas. Las cifras corresponden a la ejecución en CPU Apple M5 con cuatro hilos fijados y `n_gpu_layers=0`.

| Escenario | Oraciones candidatas | Tokens | Precisión | Latencia p50 |
|---|---:|---:|---:|---:|
| Corpus corto | 629 | 11.151 | 100,0 % | 326,7 ms |
| Corpus multibanco | 1.887 | 34.120 | 98,6 % | 698,6 ms |
| Word-span IoU (level 4) | — | — | 96,39 % | — |
| Joiner accuracy (level 4) | — | — | 94,29 % | — |

La model card afirma también ser 12,3×–21,5× más rápida que SLMs generativos locales de CPU con reranker, aunque no se aportan en la información disponible las filas concretas de la comparación completa. No se han publicado otros resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el bundle FP16 ocupa 705 MB; en CPU la model card reporta un pico de RSS de ~1,29–1,89 GB para la versión INT8, por lo que en FP16 cabe en cualquier GPU con 2–4 GB disponibles.
- GPU recomendadas: orientado a ONNX Runtime CUDA/TensorRT/CoreML/DirectML; puede ejecutarse en RTX 4090, A100, H100 o incluso GPUs de gama de entrada, y también en Apple Silicon mediante CoreML.
- CPU: ejecución pura en CPU con cuatro núcleos funciona según la model card (326,7 ms y 698,6 ms p50 en los dos escenarios principales), lo que lo hace apto para portátiles y servidores sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU/CUDA/TensorRT/CoreML/DirectML), y ecosistema derivado con releases hermanas en GGUF (llama.cpp), MLX para Apple Silicon y SafeTensors para PyTorch.
- Latencia y throughput: 326,7 ms p50 para 11.151 tokens y 698,6 ms p50 para 34.120 tokens en Apple M5 de 4 hilos; el tamaño reducido de los grafos (level 3 y level 4 de 8,7 MB y 10,8 MB) contribuye a esta latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSPNet ONNX FP16 (este) | Red de punteros jerárquica 4 niveles | Hasta 34.120 tokens | 98,6–100 % precisión, 698,6 ms p50 en 1.887 oraciones | MIT | Hugging Face, ONNX |
| Cross-encoder reranker + LLM generativo (p. ej. bge-reranker + Phi-3-mini en CPU) | Pipeline de dos etapas | Limitado por el LLM (4k–8k típicos) | Menor rapidez y posible alucinación; la card reporta 12,3×–21,5× más lento | Variable | Variable |
| SLMs generativos locales (p. ej. Qwen2.5-0.5B/1.5B) | Transformer autoregresivo | 32k | Latencia superior en CPU y riesgo de alucinación factual | Apache-2.0 | Hugging Face, Ollama |
| BM25 + extractive QA (modelo BERT extractivo) | Recuperación clásica + span | Depende del recuperador | Buen recall pero requiere reranker y no compone prosa | Variable | Variable |

No se dispone de datos pormenorizados de las filas alternativas en la información proporcionada; se indica su naturaleza como referencia comparativa cualitativa.

## Limitaciones y advertencias

- Idiomas: el modelo está entrenado y validado en inglés exclusivamente; cualquier uso en castellano o en corpus multilingües no está soportado.
- Dominio: los benchmarks publicados provienen de manuales bancarios minoristas, por lo que el rendimiento en otros dominios (legal, médico, código) no está cuantificado.
- Fidelidad factual: al devolver fragmentos literales el riesgo de alucinación es mínimo, pero sí existe riesgo de seleccionar la oración o el span incorrecto cuando el corpus contiene ambigüedad o preguntas mal formuladas.
- Licencia MIT: permite uso comercial sin restricciones, pero no se ofrecen garantías de precisión ni soporte del autor.
- Modos de salida: el ensamblaje con conectores gramaticales puede producir prosa algo mecánica en respuestas muy largas; conviene revisar el modo `sentence` en aplicaciones críticas.
- Capacidades ausentes: no es un modelo conversacional ni de generación libre; no admite tool calling, agentes ni razonamiento multi-paso en el sentido habitual de un LLM.
- Contexto: aunque la card reporta 34.120 tokens en el benchmark, no se explicita el máximo de contexto soportado y puede requerir despliegue con memoria supervisada.
- Repositorio y adopción: 49 descargas y 0 likes en el momento de la consulta; el proyecto es reciente y con soporte comunitario limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx-fp16
- Modelo base: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer
- Variante ONNX INT8: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx
- Variante GGUF: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-gguf
- Variante MLX 8-bit: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-mlx-8bit
- Proyecto SLMAgents: https://github.com/SLMAgentsLab/SLMAgents
