# slmagents/slm-hspnet-sentence-pointer-gguf

## Resumen

HSPNet (Hierarchical Sentence Pointer) es un modelo de red neuronal de punteros jerárquica de 4 niveles, empaquetado como `SLMSentencePointer` dentro del framework SLMAgents 2.1. Lo desarrolla el usuario de Hugging Face `slmagents` y está orientado a una tarea muy concreta: responder preguntas sobre corpus documentales (RAG) sin recurrir a un LLM autoregresivo generativo ni a un reranker cross-encoder. En lugar de generar texto token a token, el modelo predice identificadores de frases ordenados y, opcionalmente, offsets de palabra y carácter dentro de esas frases, lo que elimina el coste por token y reduce drásticamente el riesgo de alucinación numérica o factual.

Con 369.188.399 parámetros en FP16, el modelo se distribuye en esta ficha en formato GGUF (cuantizaciones Q8_0, Q4_0 y F16) para inferencia en CPU mediante llama.cpp o ecosistemas compatibles. Su propuesta de valor es sustituir la pareja reranker + decoder generativo por un pipeline de punteros en cuatro etapas (encoder de ventana de 24 capas, grafo global bidireccional de 4 capas, decoder de punteros de 2 capas y cabecera de spans de palabra), con latencias declaradas de 326,7 ms p50 sobre 629 frases candidatas y 698,6 ms p50 sobre 1.887 frases en un CPU de 4 núcleos. Es relevante ahora porque ofrece una alternativa determinista y de coste cero por token para RAG empresarial en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de punteros jerárquica de 4 niveles (encoder de ventana de 24 capas + grafo global bidireccional de 4 capas + decoder de punteros de 2 capas + cabecera de spans de palabra) |
| Parametros totales | 369.188.399 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens fija; el diseño procesa ventanas multi-frase con memoria lineal O(N) y se han evaluado corpus de 34.120 tokens |
| Tipos de cuantizacion | Q8_0 (375 MB), Q4_0 (220 MB), F16 (705 MB) en este repo GGUF; también existen INT8 ONNX, 8-bit MLX y FP16 SafeTensors/ONNX en otros repos |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (este repo); SafeTensors, ONNX y MLX en repos hermanos |
| Tamano del repo | 1,4 GB |
| Pipeline | question-answering |
| Modelo base | slmagents/slm-hspnet-sentence-pointer |

## Arquitectura y entrenamiento

El modelo se organiza en cuatro grafos o etapas jerárquicas. El nivel 1 es un encoder de ventana de 24 capas inicializado desde `mixedbread-ai/mxbai-embed-large-v1`, que empaqueta consulta y ventanas multi-frase con memoria lineal O(N) e incorpora embeddings de rol discursivo (HEADER, BULLET, EXCEPTION, PRONOUN) y de slab numérico (IN_RANGE, BELOW_MIN, ABOVE_MAX). El nivel 2 es un transformer de grafo de frases bidireccional de 4 capas con sesgo de atención `same_doc_matrix` invariante al orden de chunks y una cabeza de veredicto de 6 clases (DIRECT, YES, NO, CONDITIONAL, AMBIGUOUS, UNANSWERABLE). El nivel 3 es un decoder autoregresivo de conjunto de punteros y orden procedural de 2 capas que predice `sentence_ids` ordenados hasta `[STOP]`, con fusión Product-of-Experts del nivel 1, cobertura de sub-consulta por unigramas/bigramas y supresión de duplicados léxicos y numéricos. El nivel 4 es una cabeza de span de offsets de palabra y joiner discursivo que predice `(token_start_logits, token_end_logits, joiner_logits)`.

El modelo dispone de dos modos de salida: modo offset (predice `sentence_ids` y offsets de palabra y carácter, y ensambla los spans con joiners gramaticales para producir prosa fluida con procedencia verbatim) y modo sentence (mapea los `sentence_ids` ordenados a frases completas del corpus, aplicando reglas de completitud de listas padre-hijo, anclas anafóricas y cláusulas de excepción legales). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Las innovaciones técnicas destacables son la decodificación por punteros sin generación autoregresiva de texto, la fusión Product-of-Experts entre niveles y el sesgo de atención invariante al orden de chunks.

## Capacidades

- Respuesta a preguntas extractiva sobre corpus documentales (pipeline question-answering) sin generación autoregresiva de texto.
- Predicción de frases ordenadas (`sentence_ids`) en orden lógico y procedural a través de documentos dispersos.
- Predicción de offsets de palabra y de carácter dentro de las frases seleccionadas (modo offset), con ensamblado de prosa mediante joiners discursivos.
- Modo sentence para devolución verbatim de frases completas con reglas de completitud de listas y cláusulas de excepción.
- Clasificación de veredicto en 6 clases (DIRECT, YES, NO, CONDITIONAL, AMBIGUOUS, UNANSWERABLE).
- Supresión de duplicados léxicos y numéricos en la salida.
- Inferencia en CPU pura (sin GPU) con coste cero por token.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el orden procedural de frases es la única forma de secuenciación documentada.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: ausencia declarada de alucinación numérica/factual (0,0 % en los benchmarks del autor) y cero coste por token.

## Casos de uso

- Atención al cliente sobre manuales bancarios: el modelo responde consultas sobre productos (préstamos hipotecarios, cuentas de ahorro, depósitos a plazo fijo) seleccionando y ordenando frases de los manuales sin generar texto libre, lo que evita inventar condiciones o cifras. Es adecuado porque su modo sentence devuelve fragmentos verbatim con procedencia verificable.
- Cumplimiento normativo y cláusulas de excepción: el nivel 2 incluye la clase CONDITIONAL y el modo sentence fuerza la inclusión de cláusulas "However / Unless / No penalty", lo que permite recuperar excepciones legales junto con la respuesta principal.
- RAG empresarial en entornos sin GPU: al ejecutarse en CPU de 4 núcleos con latencias de 326,7 ms p50 (629 frases) y 698,6 ms p50 (1.887 frases), es adecuado para despliegues on-premise donde no hay presupuesto de GPU ni de API por token.
- Sistemas de preguntas frecuentes con corpus cerrado: el modelo selecciona frases candidatas de hasta 34.120 tokens de contexto documental con memoria lineal O(N), lo que permite indexar manuales completos sin trocear agresivamente.
- Extracción de spans para resaltado en interfaz: el modo offset devuelve offsets de palabra y carácter (con 96,39 % de Word-Span IoU declarado), útil para subrayar la respuesta exacta dentro del documento fuente en visores o asistentes documentales.
- Clasificación de consultas no respondibles: la cabeza de veredicto con clase UNANSWERABLE permite descartar preguntas fuera del corpus antes de escalar a un humano o a un LLM generativo.
- Despliegue en edge o dispositivos con memoria limitada: las cuantizaciones Q4_0 (220 MB) y Q8_0 (375 MB) caben en equipos de escritorio y portátiles con pocos recursos.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y se declaran como ejecutados en vivo en un CPU Apple M5 con 4 hilos de rendimiento y `n_gpu_layers=0`.

| Escenario | Frases / tokens | Precision | Latencia p50 |
|---|---|---|---|
| Suite multi-banco (6 manuales, 30 consultas) | 1.887 frases / 34.120 tokens | 98,6 % | 698,6 ms |
| Consulta sobre 629 frases candidatas | 629 frases / 11.151 tokens | 100,0 % | 326,7 ms |

| Componente | Metrica declarada |
|---|---|
| Word-Span IoU (nivel 4) | 96,39 % |
| Joiner Accuracy (nivel 4) | 94,29 % |
| Alucinación numérica/factual | 0,0 % |
| Aceleración frente a SLMs generativos locales en CPU + rerankers | 12,3x–21,5x |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; el modelo está diseñado para inferencia en CPU. En los benchmarks del autor se declara un RSS pico de ~1,29–1,89 GB para la variante INT8 ONNX.
- GPU recomendadas: no se documentan; el autor ejecuta con `n_gpu_layers=0`. Cualquier GPU compatible con llama.cpp podría acelerar la carga, pero no hay datos de rendimiento en GPU.
- Cabe en consumer GPU: no hay datos; por tamaño (220–705 MB en GGUF) cabría en cualquier GPU consumer, pero no se ha medido.
- Opciones de despliegue: llama.cpp y ecosistemas GGUF; versiones hermanas en ONNX Runtime (INT8/FP16), MLX 8-bit para Apple Silicon y SafeTensors FP16 para PyTorch.
- Latencia y throughput estimados: 326,7 ms p50 sobre 629 frases y 698,6 ms p50 sobre 1.887 frases en CPU Apple M5 de 4 hilos; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSPNet (este modelo) | 369,2 M | Ventanas O(N); evaluado a 34.120 tokens | Punteros jerárquicos sin generación | MIT | GGUF, ONNX, MLX, SafeTensors |
| mxbai-embed-large-v1 (base del nivel 1) | No disponible | No disponible | Embeddings de texto | No disponible | Hugging Face |
| Rerankers cross-encoder (p. ej. bge-reranker) | No disponible | No disponible | Reranking de pasajes | No disponible | Hugging Face |
| SLMs generativos locales en CPU (p. ej. Qwen2.5-0.5B/1.5B) | 0,5–1,5 B | 32K típico | Generación autoregresiva | Variable | GGUF, llama.cpp |

La comparativa con modelos concretos no está respaldada por datos de benchmarks en la información proporcionada; la model card solo declara una aceleración de 12,3x–21,5x frente a SLMs generativos locales en CPU con rerankers, sin nombrar los modelos comparados.

## Limitaciones y advertencias

- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Sesgos conocidos: no disponibles; el modelo se ha evaluado sobre manuales bancarios de India (Kotak Mahindra Bank, IDFC FIRST Bank), por lo que su comportamiento en otros dominios no está validado.
- Riesgo de alucinación: el autor declara 0,0 % de alucinación numérica/factual, pero esta cifra procede de sus propios benchmarks y no de una evaluación independiente.
- Limitaciones de contexto: no hay una ventana de contexto fija documentada; el rendimiento puede degradarse con corpus muy grandes o consultas ambiguas.
- Restricciones de licencia: MIT, permite uso comercial con atribución y sin garantía.
- Caveats para producción: las cifras de rendimiento son del autor y se ejecutaron en un Apple M5; no hay datos en GPU ni en otros CPUs. El modelo no genera texto libre, por lo que no sirve para tareas conversacionales abiertas. La precisión del 98,6 % en la suite multi-banco implica un 1,4 % de respuestas incorrectas que conviene monitorizar.
- Dependencia del ecosistema SLMAgents 2.1 para el pipeline completo de dos modos de salida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-gguf
- Modelo base SafeTensors FP16: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer
- Variante ONNX INT8: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx
- Variante ONNX FP16: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx-fp16
- Variante MLX 8-bit: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-mlx-8bit
- Framework SLMAgents 2.1: https://github.com/t00114218-stack/SLMAgents
- Modelo de embeddings base del nivel 1: https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1
