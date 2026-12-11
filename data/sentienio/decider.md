# SentienIO/decider

## Resumen

Decider v0.1 es un cross-encoder en ingles especializado en verificacion de afirmaciones (fact-verification) y deteccion de alucinaciones en respuestas generadas. Lo desarrolla SentienIO y se construye mediante fine-tuning del clasificador RoBERTa de seis capas y 768 dimensiones ocultas `cross-encoder/nli-MiniLM2-L6-H768`. Dado un par evidencia-afirmacion, devuelve tres probabilidades: soportada (entailment), contradicha (contradiction) e insuficiente evidencia (neutral). Es relevante porque ofrece un componente ligero (82,1 millones de parametros, 0,3 GB de repo) para auditar la fidelidad de respuestas de LLM en pipelines RAG.

El modelo no verifica hechos contra conocimiento externo: solo estima si la afirmacion se sigue del texto de evidencia suministrado. Su ventana combinada es de 256 tokens, incluyendo tokens especiales, y trunca primero la evidencia para preservar la afirmacion. Se distribuye bajo licencia Apache 2.0 con pesos FP32 en safetensors y un umbral de decision por defecto de 0,3873 sobre la probabilidad de soporte.

Aunque el modelo base es un NLI generico, este checkpoint se ha afinado sobre un corpus de 114.455 pares evidencia-afirmacion con objetivos suaves de tres clases, complementado con un pool de replay de 42.660 ejemplos. El checkpoint seleccionado corresponde a la epoca 5.5 (paso de optimizador 56.210).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa de 6 capas, 768 dimensiones ocultas) como cross-encoder de clasificacion |
| Parametros totales | 82.120.707 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens combinados (evidencia + afirmacion, incluyendo tokens especiales) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32), mas tokenizer, configuracion, thresholds.json y notebook |

## Arquitectura y entrenamiento

Se parte del cross-encoder `cross-encoder/nli-MiniLM2-L6-H768`, un RoBERTa de seis capas con 768 dimensiones ocultas configurado como clasificador de tres clases (0 = contradiction, 1 = entailment/supported, 2 = neutral/insufficient evidence). El ajuste fino se realizo sobre 114.455 pares evidencia-afirmacion con objetivos suaves de tres vias. Cada epoca completa mezclo esos pares con 49.052 extracciones de un pool de replay de 42.660 ejemplos (30% de las presentaciones de entrenamiento). El checkpoint elegido es de la epoca 5.5, paso de optimizador 56.210, momento en el que se habian presentado 629.503 ejemplos de tarea y 269.786 de replay, incluyendo repeticiones.

El preprocesado trunca primero la evidencia para conservar la afirmacion; si la afirmacion impide que el par quepa, aplica truncamiento longest-first. Esto implica que evidencia relevante al final de documentos largos puede perderse. El umbral de decision por defecto es 0,3873 sobre la probabilidad de soporte, aunque los benchmarks publicos usan 0,5 para comparabilidad con el leaderboard. El archivo `thresholds.json` contiene el corte global y cortes congelados por caso de uso. No se documenta uso de RLHF/DPO; se trata de un ajuste supervisado con etiquetas suaves.

## Capacidades

- Clasificacion de pares evidencia-afirmacion en tres categorias: soportada, contradicha e insuficiente evidencia.
- Deteccion de alucinaciones en respuestas generadas por LLM (RAGTruth), tratando el prompt de generacion como evidencia y la respuesta como afirmacion.
- Verificacion de afirmaciones fundamentadas en texto suministrado (HoVer) con evidencia de multiples articulos.
- Salida de probabilidades calibradas por clase, apta para umbralizacion configurable.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades de vision, audio ni generacion de texto.
- Multilingue: no; solo ingles.

## Casos de uso

- Auditoria de respuestas RAG: dado el contexto recuperado como evidencia y la respuesta generada como afirmacion, el modelo estima la probabilidad de soporte y permite marcar respuestas para revision humana cuando `1 - P(supported) >= 0.5`.
- Filtro previo a publicacion en asistentes documentales: cada frase de la respuesta se contrasta contra los fragmentos recuperados; las frases con baja probabilidad de soporte se eliminan o se marcan.
- Control de calidad en pipelines de generacion aumentada: integrado como paso de validacion tras el LLM, con umbral global 0,3873 o umbrales por caso de uso definidos en `thresholds.json`.
- Verificacion de resumenes y extractos: comprobar que cada afirmacion de un resumen se sigue del documento fuente, usando el documento como evidencia.
- Deteccion de contradicciones en bases de conocimiento: comparar afirmaciones nuevas contra evidencia existente para identificar pares contradictorios.
- Moderacion de contenido factual en foros o comentarios: contrastar afirmaciones de usuarios contra articulos de referencia y derivar a revision los casos con evidencia insuficiente.
- Evaluacion offline de modelos generativos: usar el clasificador como metrica automatica de fidelidad en conjuntos de validacion, dado su bajo coste de inferencia en CPU (8,20 ms de mediana para 26 tokens).

## Benchmarks y rendimiento

| Modelo | HoVer accuracy | RAGTruth hallucination F1 |
|---|---:|---:|
| Decider v0.1 | 57,98% | 53,39% |
| Jev 1.14 | 76,75% | 75,12% |
| Kev 4B r10 | 59,68% | 67,52% |
| Laya | 55,75% | 48,82% |

HoVer se evalua sobre el split de desarrollo completo (4.000 afirmaciones) con titulos e introducciones de los articulos anotados en orden de primera mencion. RAGTruth se evalua sobre el split de test completo (2.700 respuestas). Los resultados de Decider provienen de su checkpoint publicado, evaluado en BF16 en GPU, con el scorer del Decision Index fijado: soporte como `P(supported) >= 0.5` en HoVer y alucinacion como `1 - P(supported) >= 0.5` en RAGTruth. Los intervalos bootstrap del 95% por grupo de origen son 56,55-59,37% y 50,39-56,09% respectivamente. Las otras tres filas son puntuaciones publicadas del leaderboard fijado. Decider supera a Laya en ambas tareas y queda por detras de Kev y Jev en ambas. Estas dos tareas cubren solo parte del Decision Index.

Latencia en CPU (Intel Core i9-14900F, Windows, PyTorch 2.14.1, FP32, batch 1, cuatro hilos intra-op y uno inter-op, 20 calentamientos y 100 llamadas cronometradas, incluyendo tokenizacion, inferencia, softmax y decision de umbral):

| Longitud de entrada combinada | Mediana | p95 |
|---|---:|---:|
| 26 tokens | 8,20 ms | 13,09 ms |
| 124 tokens | 26,14 ms | 42,68 ms |
| 256 tokens | 56,66 ms | 88,97 ms |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (82,1 millones de parametros, ~0,33 GB de pesos); en BF16 aproximadamente 0,16 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: transformers (Python 3.11 o superior, `transformers>=5.24.1,<6` y `torch`), Text Embeddings Inference (el tag `text-embeddings-inference` esta presente) y endpoints compatibles. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia en CPU: mediana de 8,20 ms para 26 tokens y 56,66 ms para 256 tokens (p95 de 88,97 ms) segun la medicion del autor.
- Throughput en GPU: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HoVer accuracy | RAGTruth F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Decider v0.1 | 82,1 M | 256 tokens | 57,98% | 53,39% | Apache 2.0 | Hugging Face |
| Jev 1.14 | no disponible | no disponible | 76,75% | 75,12% | no disponible | leaderboard Decision Index |
| Kev 4B r10 | 4 B (indicado en el nombre) | no disponible | 59,68% | 67,52% | no disponible | leaderboard Decision Index |
| Laya | no disponible | no disponible | 55,75% | 48,82% | no disponible | leaderboard Decision Index |

Decider es el unico de los cuatro con licencia Apache 2.0 y pesos publicados verificables en Hugging Face. Kev, con 4.000 millones de parametros, obtiene mejor F1 en RAGTruth (67,52% frente a 53,39%) a costa de un tamano muy superior. Jev 1.14 lidera ambas metricas. Laya queda por debajo de Decider en ambas tareas.

## Limitaciones y advertencias

- Solo verifica contra la evidencia suministrada; no puede comprobar hechos externos al texto de entrada.
- Ventana de 256 tokens combinados: la evidencia se trunca primero, por lo que informacion relevante al final de documentos largos puede perderse y producir falsos negativos de soporte.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo de error en afirmaciones que requieren agregacion de evidencia distribuida o razonamiento numerico.
- El umbral por defecto (0,3873) difiere del usado en benchmarks (0,5); usar el valor inadecuado altera la tasa de falsos positivos y negativos.
- El modelo base y los datos de preentrenamiento del upstream son externos; la auditoria de solapamiento del proyecto encontro cero pares exactos o casi identicos en los corpus de tarea y replay, pero la exposicion del preentrenamiento y del teacher permanece desconocida.
- No apto para generacion de texto, tool calling ni agentes; es exclusivamente un clasificador.
- En produccion conviene combinarlo con revision humana en los casos de evidencia insuficiente, dado que la clase neutral no distingue entre evidencia irrelevante y evidencia ausente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos a HoVer y RAGTruth.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SentienIO/decider
- Modelo base: https://huggingface.co/cross-encoder/nli-MiniLM2-L6-H768
- Licencia: https://huggingface.co/SentienIO/decider/blob/v0.1/LICENSE
- Notebook de ejemplo: https://huggingface.co/SentienIO/decider/resolve/v0.1/decider.ipynb?download=true
- Google Colab: https://colab.research.google.com/
- Leaderboard Decision Index (snapshot): https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/ef514b2341041e31d20ac0515271d5b3582b3022/data/index.json
- Scorer Decision Index: https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
- Split HoVer: https://github.com/hover-nlp/hover/tree/39b84697f196308f398a251a7aea9b82ae0f0562
- Split RAGTruth: https://github.com/ParticleMedia/RAGTruth/tree/c103204b9ce28d6bbad859304bf30de72b8ed8fe
