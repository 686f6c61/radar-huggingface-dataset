# slmagents/slm-hspnet-sentence-pointer-onnx

## Resumen

HSPNet (`HierarchicalSentencePointer`) es una red neuronal de punteros jerárquica de cuatro niveles desarrollada por slmagents, empaquetada dentro de SLMAgents 2.1 bajo el identificador `slm_sentence_pointer`. Resuelve un problema concreto de los pipelines RAG empresariales: evitar la generación autorregresiva con un LLM y el re-ranking con un cross-encoder, sustituyéndolos por un mecanismo de selección de oraciones candidatas y extracción de offsets de palabra. El resultado es una arquitectura de "RAG sin coste de tokens" que, según el autor, responde sobre 629 oraciones candidatas (11.151 tokens) en 326,7 ms p50 con un 100,0 % de precisión y sobre 1.887 oraciones multi-banco (34.120 tokens) en 698,6 ms p50 con un 98,6 % de precisión, todo en CPU de 4 núcleos.

Esta ficha corresponde a la variante ONNX INT8 del modelo, un bundle de 353 MB compuesto por cuatro grafos ONNX dinámicos (`level1` a `level4`) que se ejecuta íntegramente en CPU mediante ONNX Runtime, con un pico de RSS de aproximadamente 1,29–1,89 GB. El modelo base es `slmagents/slm-hspnet-sentence-pointer` en FP16 (PyTorch). Es relevante ahora porque propone una alternativa de coste cero en tokens y con trazabilidad literal de la respuesta para dominios regulados (banca, seguros, compliance), donde la alucinación de cifras o cláusulas es inaceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de punteros jerárquica de 4 niveles (encoder de ventana de 24 capas + transformer de grafo de 4 capas + decoder de punteros de 2 capas + cabeza de spans de palabra) |
| Parametros totales | No disponible (el bundle ONNX INT8 ocupa 353,2 MB en disco; el FP16 SafeTensors 704 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de contexto clásica; el sistema procesa lotes de hasta 1.887 oraciones / 34.120 tokens en modo multi-banco |
| Tipos de cuantizacion | INT8 dinámico (esta variante); el proyecto publica además GGUF Q8_0/Q4_0/F16, MLX 8-bit y ONNX FP16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (4 grafos dinámicos: `level1_window_encoder_int8.onnx`, `level2_global_graph_int8.onnx`, `level3_pointer_decoder_int8.onnx`, `level4_word_offset_span_int8.onnx`) |

## Arquitectura y entrenamiento

El sistema se organiza en cuatro grafos ONNX encadenados. `level1_window_encoder_int8.onnx` (321,1 MB) es un encoder de 24 capas inicializado desde `mixedbread-ai/mxbai-embed-large-v1` que empaqueta consulta y ventanas multi-oración en memoria lineal O(N), incorporando embeddings de rol discursivo (`HEADER`, `BULLET`, `EXCEPTION`, `PRONOUN`) y de franja numérica (`IN_RANGE`, `BELOW_MIN`, `ABOVE_MAX`). `level2_global_graph_int8.onnx` (12,7 MB) es un transformer de grafo bidireccional de 4 capas con sesgo de atención `same_doc_matrix` invariante al orden de los chunks y una cabeza de veredicto de 6 clases (`DIRECT`, `YES`, `NO`, `CONDITIONAL`, `AMBIGUOUS`, `UNANSWERABLE`). `level3_pointer_decoder_int8.onnx` (8,7 MB) es un decoder autorregresivo de conjunto de punteros y ordenación procedimental de 2 capas que predice `sentence_ids` ordenados hasta `[STOP]`, con fusión Product-of-Experts del nivel 1, cobertura de unigramas/bigramas de la subconsulta y supresión de duplicados léxicos y numéricos. `level4_word_offset_span_int8.onnx` (10,8 MB) predice `(token_start_logits, token_end_logits, joiner_logits)` para localizar el span exacto dentro de la oración y unir fragmentos con conectores gramaticales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor reporta métricas de la cabeza de offsets: 96,39 % de IoU en word-span y 94,29 % de precisión en joiner. La innovación técnica principal es la eliminación de la generación autorregresiva de texto libre: el modelo no redacta, sino que selecciona oraciones y extrae spans literales, lo que el autor denomina "zero-hallucination" en hechos y cifras.

## Capacidades

- Respuesta extractiva sobre corpus documental con dos modos de salida: `mode="offset"` (predice `sentence_ids` en orden discursivo y extrae offsets de palabra y carácter, uniendo spans con conectores) y `mode="sentence"` (devuelve oraciones completas literales en orden cronológico o procedimental).
- Localización de sub-spans a nivel de palabra y carácter (`word_start -> word_end`, `start_offset -> end_offset`, `passage_start_offset -> passage_end_offset`).
- Cabeza de veredicto de 6 clases que distingue respuestas directas, afirmativas, negativas, condicionales, ambiguas y no respondibles.
- Ordenación procedimental y respeto de jerarquía lista-cabecera -> escenario/checklist hijo.
- Anclaje de referencias anafóricas hacia atrás ("as mentioned above") y recuperación obligatoria de cláusulas de excepción legal (`However`, `Unless`, `No penalty`).
- Supresión de duplicados léxicos y numéricos durante la decodificación de punteros.
- Ejecución pura en CPU mediante ONNX Runtime, sin GPU ni coste de tokens de API.
- No soporta tool calling, function calling ni razonamiento multi-paso agéntico en el sentido de un LLM generativo; no hay capacidades de visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Atención al cliente bancaria sobre manuales de producto: el modelo selecciona y devuelve la cláusula exacta de un manual de hipotecas o cuentas de ahorro en menos de un segundo en CPU, con trazabilidad literal de la cifra o condición citada, lo que permite auditar cada respuesta.
- Cumplimiento normativo y extracción de excepciones legales: gracias a la cabeza de veredicto y a la recuperación obligatoria de cláusulas `However`/`Unless`, se usa para responder consultas del tipo "¿hay penalización por cancelación anticipada?" devolviendo la condición completa y no una respuesta parcial.
- Búsqueda documental multi-banco: con 1.887 oraciones y 34.120 tokens en 698,6 ms p50, es adecuado para un asistente interno que cruza varios manuales de producto (depósitos a plazo, préstamos de oro, cajas de seguridad) sin re-indexar ni re-ranquear.
- Despliegue en entornos sin GPU: al ejecutarse en CPU x86-64 o ARM64 con ONNX Runtime y un pico de RSS de 1,29–1,89 GB, encaja en servidores de oficina, contenedores sin acelerador o equipos de sucursal.
- Generación de respuestas con coste cero en tokens: en pipelines de soporte de alto volumen donde el coste por token de un LLM en la nube es prohibitivo, el modelo responde sin invocar ninguna API generativa.
- Verificación de respuestas de un LLM: como capa de grounding, se usa para comprobar que una respuesta generada está respaldada por un span literal del corpus antes de mostrarla al usuario.
- Sistemas de FAQ sobre documentación técnica o contractual: el modo `sentence` devuelve la oración completa en orden procedimental, útil para checklists y guiones de proceso.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a ejecuciones en CPU Apple M5 con 4 hilos de rendimiento fijados y `n_gpu_layers=0`. La información disponible no incluye la tabla completa de comparación con SLMs generativos en CPU (el extracto se corta antes de las filas comparativas), por lo que solo se reproducen las cifras del propio HSPNet.

| Escenario | Oraciones / tokens | Latencia p50 | Precisión |
|---|---|---|---|
| Suite de 629 oraciones candidatas | 629 / 11.151 | 326,7 ms | 100,0 % |
| Suite multi-banco de 1.887 oraciones (6 manuales, 30 consultas) | 1.887 / 34.120 | 698,6 ms | 98,6 % |

| Métrica de la cabeza de offsets | Valor |
|---|---|
| Word-Span IoU | 96,39 % |
| Joiner Accuracy | 94,29 % |

El autor afirma que el sistema es entre 12,3x y 21,5x más rápido que SLMs generativos locales en CPU con reranker. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM: no requiere GPU; el bundle ONNX INT8 ocupa 353,2 MB en disco y el pico de RSS en CPU es de aproximadamente 1,29–1,89 GB.
- GPU recomendadas: no aplica para esta variante; el proyecto publica una variante ONNX FP16 (`slmagents/slm-hspnet-sentence-pointer-onnx-fp16`) para ONNX Runtime CUDA, TensorRT, CoreML y DirectML.
- Cabe en cualquier CPU consumer multi-núcleo x86-64 o ARM64; las cifras publicadas se obtuvieron en un Apple M5 con 4 hilos.
- Opciones de despliegue: ONNX Runtime (esta variante), GGUF para ecosistemas llama.cpp/Ollama (`slmagents/slm-hspnet-sentence-pointer-gguf`), MLX 8-bit en Apple Silicon (`slmagents/slm-hspnet-sentence-pointer-mlx-8bit`) y PyTorch con SafeTensors FP16 (`slmagents/slm-hspnet-sentence-pointer`).
- Latencia y throughput: 326,7 ms p50 sobre 629 oraciones / 11.151 tokens y 698,6 ms p50 sobre 1.887 oraciones / 34.120 tokens en CPU Apple M5 de 4 hilos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSPNet (`slm-hspnet-sentence-pointer-onnx`) | Red de punteros jerárquica, extractiva | No disponible (353 MB INT8) | Hasta 1.887 oraciones / 34.120 tokens por lote | MIT | Hugging Face, ONNX Runtime |
| SLMs generativos en CPU con reranker (categoría comparada por el autor) | LLM autorregresivo + cross-encoder | No disponible | Ventana de contexto del LLM | Variable | Variable |
| `mixedbread-ai/mxbai-embed-large-v1` | Modelo de embeddings (base del nivel 1) | No disponible | Embeddings de oración | No disponible en la información | Hugging Face |

La comparación cuantitativa con SLMs generativos en CPU no está completa en la información proporcionada; el autor solo reporta el rango de 12,3x–21,5x de mejora en latencia.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- El modelo es extractivo: no genera texto nuevo, por lo que no sirve para tareas de redacción libre, resumen abstractivo ni diálogo abierto.
- Las métricas de precisión (100,0 % y 98,6 %) proceden de suites internas del autor sobre manuales bancarios; no hay validación independiente publicada en la información disponible.
- El bundle está pensado para dominios documentales estructurados (manuales, checklists, contratos); su comportamiento fuera de ese formato no está documentado.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los modelos base (por ejemplo, el modelo de embeddings del que se inicializa el nivel 1) antes de producción.
- El repositorio tiene 3 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy temprana y poca validación comunitaria.
- El pico de RSS de 1,29–1,89 GB debe tenerse en cuenta en contenedores con límites de memoria ajustados.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento con consultas ambiguas más allá de la clase de veredicto `AMBIGUOUS`/`UNANSWERABLE`.

## Enlaces

- Hugging Face (esta variante ONNX INT8): https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx
- Modelo base SafeTensors FP16: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer
- Variante GGUF: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-gguf
- Variante MLX 8-bit: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-mlx-8bit
- Variante ONNX FP16: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx-fp16
- Repositorio SLMAgents 2.1: https://github.com/t00114218-stack/SLMAgents
