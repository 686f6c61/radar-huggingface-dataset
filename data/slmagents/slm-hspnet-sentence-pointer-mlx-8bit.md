# slmagents/slm-hspnet-sentence-pointer-mlx-8bit

## Resumen

HSPNet (`SLMSentencePointer`) es una red neuronal jerárquica de punteros con offsets de cuatro niveles desarrollada por slmagents y distribuida dentro del ecosistema SLMAgents 2.1 (`slm_sentence_pointer`). A diferencia de los pipelines RAG convencionales, que combinan un reranker cross-encoder con un LLM autoregresivo, este modelo resuelve la pregunta devolviendo identificadores de frase y offsets de palabra o carácter directamente sobre el corpus candidato, sin generar tokens.

La variante documentada aquí es la cuantización 8-bit en formato MLX, pensada para inferencia en CPU y memoria unificada de Apple Silicon (M1 a M5). El bundle ocupa 375 MB y, según la model card, responde sobre 629 frases candidatas (11 151 tokens) en 326,7 ms de p50 y sobre 1887 frases multibanco (34 120 tokens) en 698,6 ms de p50, con un coste de tokens nulo y sin necesidad de reranker.

Su relevancia actual radica en que propone una alternativa a la generación autoregresiva para casos de uso empresarial con alto requisito de fidelidad documental (banca, seguros, cumplimiento normativo), donde la alucinación de cifras o condiciones es inaceptable y el coste por token en la nube resulta prohibitivo a escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HSPNet: red jerárquica de punteros en 4 niveles (encoder de ventana cross-window, transformer de grafo de frases, decoder de punteros y cabeza de offsets de palabra) |
| Parametros totales | No disponible (el tamaño del repo es de 0,8 GB; la model card indica un bundle de 375 MB para la versión 8-bit) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; la model card reporta evaluación sobre 629 frases (11 151 tokens) y 1887 frases (34 120 tokens) en ventanas lineales O(N) |
| Tipos de cuantizacion | 8-bit affine con `group_size=64` en esta variante; el proyecto publica además ONNX INT8, GGUF (Q8_0, Q4_0, F16) y FP16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo se organiza en cuatro grafos secuenciales. El primer nivel (`level1_window_encoder`, 24 capas) es un encoder cross-window de tokens y frases inicializado desde `mixedbread-ai/mxbai-embed-large-v1`, que empaqueta la consulta junto con ventanas de varias frases en memoria lineal O(N) e incorpora embeddings de rol discursivo (`HEADER`, `BULLET`, `EXCEPTION`, `PRONOUN`) y de slab numérico (`IN_RANGE`, `BELOW_MIN`, `ABOVE_MAX`). El segundo nivel es un transformer bidireccional de grafo de frases de 4 capas con sesgo de atención invariante al orden de chunks (`same_doc_matrix`) y una cabeza de veredicto de 6 clases (`DIRECT`, `YES`, `NO`, `CONDITIONAL`, `AMBIGUOUS`, `UNANSWERABLE`). El tercer nivel es un decoder autoregresivo de conjuntos de punteros de 2 capas que predice `sentence_ids` ordenados hasta `[STOP]`, fusionando por Product-of-Experts la señal BM25F de subconsultas compuestas, los log-odds del nivel 1 y la cobertura de unigramas y bigramas. El cuarto nivel (`WordOffsetSpanPointer`) predice offsets de inicio y fin de palabra o carácter, más un logit de conector discursivo, con un 96,39 % de Word-Span IoU y un 94,29 % de precisión de joiner según el autor.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La model card describe entrenamiento supervisado sobre bancos de frases empresariales y menciona evaluación sobre manuales bancarios minoristas reales (Kotak Mahindra Bank, IDFC FIRST Bank y otros), pero no publica la receta de entrenamiento. El modo `offset` cose los spans extraídos con conectores gramaticales, auxiliares, preposiciones y conjunciones; el modo `sentence` devuelve las frases completas en orden cronológico o procedimental, con anclaje de referencias anafóricas y cláusulas de excepción.

## Capacidades

- Respuesta extractiva de preguntas (question answering) sin generación autoregresiva de tokens.
- Predicción de identificadores de frase ordenados por relevancia y orden discursivo.
- Localización de offsets a nivel de palabra y de carácter dentro de la frase (`word_start -> word_end`, `start_offset -> end_offset`).
- Clasificación de veredicto en 6 clases, incluyendo `UNANSWERABLE`, `CONDITIONAL` y `AMBIGUOUS`.
- Modo dual: `mode="offset"` (respuesta fluida cosida con conectores) y `mode="sentence"` (cumplimiento verbatim).
- Fusión Product-of-Experts con señal léxica BM25F y cobertura de subconsultas compuestas.
- Supresión de duplicados léxicos y numéricos.
- Inferencia en CPU y en Apple Silicon con MLX.
- Capacidades multilingües: no disponibles (solo inglés).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; el ordenamiento procedimental se resuelve internamente en el nivel 3.

## Casos de uso

- Atención al cliente bancaria sobre manuales de producto: el modelo identifica la frase exacta que responde a una consulta sobre condiciones de una hipoteca o depósito y devuelve la cláusula verbatim, lo que evita inventar tipos de interés o comisiones. El modo `sentence` permite mostrar la frase íntegra al cliente.
- Cumplimiento normativo y auditoría documental: al devolver offsets exactos (`start_offset -> end_offset`), el área legal puede enlazar cada afirmación con el párrafo fuente y verificar la trazabilidad sin intervención manual.
- Búsqueda empresarial multibanco: con capacidad de evaluar 1887 frases (34 120 tokens) en menos de un segundo en CPU, el modelo sirve para consultas cruzadas entre catálogos de varios productos y entidades.
- Automatización de procesos de contratación: el nivel 4 localiza sub-frases concretas (plazos, penalizaciones, mínimos) y el modo `offset` las integra con conectores para generar un extracto legible sin coste por token.
- Despliegue en dispositivos sin GPU: la cuantización 8-bit de 375 MB funciona en CPUs de 4 núcleos y en Apple Silicon con memoria unificada, lo que permite aplicaciones de escritorio o edge sin dependencia de la nube.
- Enrutamiento previo a un LLM generativo: al clasificar en `UNANSWERABLE` o `CONDITIONAL`, el modelo filtra consultas que no deben ir a un modelo generativo, reduciendo costes y riesgo de alucinación.
- Generación de resúmenes con trazabilidad: el modo `offset` produce textos factualmente verbatim que pueden servir como base para reescritura posterior con un LLM sin pérdida de procedencia.

## Benchmarks y rendimiento

La model card reporta resultados ejecutados en vivo sobre una CPU Apple M5 con 4 hilos de rendimiento y `n_gpu_layers=0`.

| Escenario | Frases candidatas | Tokens | Latencia p50 | Precisión |
|---|---|---|---|---|
| Conjunto único | 629 | 11 151 | 326,7 ms | 100,0 % |
| Suite multibanco (6 manuales, 30 consultas) | 1887 | 34 120 | 698,6 ms | 98,6 % |

| Métrica de nivel 4 | Valor |
|---|---|
| Word-Span IoU | 96,39 % |
| Precisión de joiner discursivo | 94,29 % |

El autor afirma una mejora de 12,3x a 21,5x en velocidad frente a SLMs generativos locales con reranker en CPU pura, sin coste de tokens y sin alucinación numérica o factual. No hay disponibles resultados comparativos en MMLU, HumanEval, GSM8K ni otros benchmarks estándar, dado que el modelo no es un LM generativo.

## Requisitos de hardware

- VRAM / memoria: bundle de 375 MB en disco (8-bit affine, `group_size=64`); la model card reporta ~1,29–1,89 GB de RSS pico para las variantes INT8 de 4 grafos.
- Objetivo principal: Apple Silicon M1, M2, M3, M4 y M5 con memoria unificada, mediante MLX.
- CPU: funciona en CPUs x86-64 y ARM64 de 4 núcleos o más.
- GPU dedicada: no necesaria; el proyecto no publica curvas de latencia para GPU NVIDIA o AMD en esta variante.
- Cabe en GPU de consumo: no aplica de forma directa (formato MLX); las alternativas cuantizadas GGUF Q4_0 (220 MB) y Q8_0 (375 MB) permiten despliegue en hardware de gama media sin VRAM dedicada.
- Opciones de despliegue: MLX en Apple Silicon; GGUF para llama.cpp / Ollama; ONNX Runtime para CPU x86-64 y ARM64, CUDA, TensorRT, CoreML o DirectML; SafeTensors FP16 para PyTorch.
- Latencia: 326,7 ms p50 sobre 629 frases y 698,6 ms p50 sobre 1887 frases en Apple M5 (4 hilos de rendimiento, sin GPU).
- Throughput: no disponible de forma explícita.

## Comparativa con modelos similares

| Modelo | Categoría | Parámetros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|---|
| HSPNet (este modelo) | Pointer network extractivo sin generación | No disponible (375 MB en 8-bit) | Ventana lineal O(N), evaluado hasta 34 120 tokens | MIT | MLX safetensors, GGUF, ONNX, SafeTensors FP16 | Respuesta por offsets, 0 coste de tokens, sin reranker |
| `slmagents/slm-hspnet-sentence-pointer` (FP16) | Mismo arquitectura, sin cuantizar | No disponible (704 MB) | Igual | MIT | SafeTensors FP16 | Para fine-tuning e investigación en PyTorch |
| `slmagents/slm-hspnet-sentence-pointer-gguf` | Misma arquitectura en GGUF | No disponible (220–705 MB) | Igual | MIT | GGUF Q8_0, Q4_0, F16 | Portabilidad single-file en CPU y edge |
| Reranker cross-encoder + LLM generativo pequeño (por ejemplo `mxbai-embed-large-v1` + SLM de 0,5–1,5B) | Pipeline RAG clásico | 0,5B–1,5B para el SLM | 4k–32k tokens | Variable | Variable | El autor reporta 12,3x–21,5x más lento en CPU pura; mayor riesgo de alucinación |

La información disponible no incluye comparaciones cuantitativas detalladas frente a modelos concretos de otras familias; las cifras de velocidad son las reportadas por el autor.

## Limitaciones y advertencias

- Solo inglés (`language: en`): no admite consultas ni corpus en castellano u otros idiomas.
- Diseñado para respuesta extractiva sobre corpus de frases; no genera texto libre ni mantiene diálogo multi-turno.
- No dispone de soporte documentado de tool calling ni de razonamiento multi-paso abierto.
- La precisión del 100 % y el 98,6 % procede de evaluación del autor sobre manuales bancarios propios; no hay verificación independiente publicada.
- La alucinación a nivel de cifras y hechos se reduce a un mínimo por construcción (extractiva), pero el error se traslada a errores de selección de frase u offset.
- Licencia MIT: permite uso comercial, modificación y redistribución siempre que se conserve el aviso de copyright.
- El modelo no procesa imágenes, audio ni vídeo.
- El cálculo de offsets en modo `offset` depende de la calidad de los joins gramaticales; la precisión del joiner es del 94,29 %, por lo que pueden aparecer conectores incorrectos en el 5,7 % restante.
- El pipeline declarado en Hugging Face es `question-answering`, no de generación; herramientas que esperan una interfaz de chat o de completion requieren adaptación específica.
- El recuento de parámetros no está verificado y el tamaño del repo (0,8 GB) incluye artefactos adicionales más allá del bundle de 375 MB.

## Enlaces

- Hugging Face: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-mlx-8bit
- Modelo base FP16: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer
- Variante ONNX INT8: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx
- Variante ONNX FP16: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx-fp16
- Variante GGUF: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-gguf
- Repositorio SLMAgents: https://github.com/SLMAgentsLab/SLMAgents
- Encoder de inicialización: `mixedbread-ai/mxbai-embed-large-v1`
