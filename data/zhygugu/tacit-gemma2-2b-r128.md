# zhyGuGu/Tacit-Gemma2-2B-r128

## Resumen

Tacit-Gemma2-2B-r128 es un conjunto de pesos "writer" publicados por zhyGuGu (Xiaohongshu y Georgia Institute of Technology) para el método Tacit, descrito en el artículo "Tacit: Learning to Learn from a Poor Gradient for Forward-Only Document Internalization" (arXiv:2612.23880). No es un modelo de lenguaje completo, sino un adaptador entrenado para compilar documentos dentro de un modelo anfitrión congelado, en este caso google/gemma-2-2b-it. La idea es internalizar el contenido de un documento en un estado compacto mediante pasadas solo hacia delante (sin retropropagación), de modo que después se pueda consultar sin conservar el texto original ni su caché KV.

El artefacto contiene 322,6 MB de parámetros TacitWriter en BF16, con rango de adaptador LoRA r=128 y K=4 pasadas internas blanqueadas. El estado por documento que se genera ocupa 15,3 MB en BF16 y permanece constante hasta más de 60 000 tokens, con un pico de memoria de compilación de 7,8 GiB en H800. En la evaluación del autor obtiene 55,66 de F1 en test in-domain y 26,39 de F1 en LongBench zero-shot.

Su relevancia radica en el enfoque: sustituye el coste de atención sobre contextos largos por un estado compilado de tamaño fijo, orientado a escenarios de memoria documental y meta-aprendizaje en tiempo de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador TacitWriter (LoRA, rango 128, K=4 pasadas internas) sobre google/gemma-2-2b-it congelado |
| Parametros totales | Pesos writer: 322,6 MB en BF16 (recuento de parámetros no verificado); modelo base no disponible en la información |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Estado por documento constante hasta 60 000+ tokens; longitud máxima del host no disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | MIT (el modelo base queda sujeto a los Gemma Terms of Use) |
| Formato de pesos | safetensors (BF16), más tacit_config.json con formato tacit_writer_v1 |

## Arquitectura y entrenamiento

El modelo implementa el compilador de documentos Tacit: un host congelado (Gemma 2 2B instruct) procesa el documento en K=4 pasadas hacia delante con estados internos blanqueados, y un módulo writer de rango 128 produce un estado por documento B de 15,3 MB que se inyecta como adaptador en la generación posterior. El proceso no requiere retropropagación en tiempo de inferencia ni retiene el documento ni su caché KV, y el artículo lo enmarca como meta-aprendizaje con "poor gradient" y entrenamiento en tiempo de prueba.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card indica que los pesos se distribuyen como archivo único model.safetensors y que las pesas del host deben cargarse aparte desde Hugging Face.

## Capacidades

- Compilación de documentos completos en un estado fijo mediante pasadas solo hacia delante, sin retropropagación.
- Respuesta a preguntas sobre el documento compilado (modo qa_compiled) sin conservar el texto ni la caché KV.
- Meta-aprendizaje y entrenamiento en tiempo de prueba: el writer se adapta al documento en el momento de la compilación.
- Despliegue sobre Gemma 2 2B instruct congelado, heredando sus capacidades de generación de texto, instrucciones y diálogo.
- Integración con la librería oficial tacit (TacitWriter, TacitCompiler, FrozenHost) y con transformers para cargar el host.
- Capacidades especiales: estado por documento de tamaño constante (15,3 MB) hasta 60 000+ tokens, y pico de memoria de compilación de 7,8 GiB en H800.

## Casos de uso

- Memoria documental persistente en agentes: compilar manuales, políticas o especificaciones en un estado de 15,3 MB y consultarlo repetidamente sin volver a cargar el texto ni reconstruir la caché KV.
- Question answering sobre contratos o normativa: la compilación permite responder preguntas concretas sobre documentos extensos con un coste de memoria fijo, útil cuando el contexto supera los 60 000 tokens.
- Indexación de base de conocimiento interna: mantener tantos estados compilados como documentos, con 15,3 MB por documento, en lugar de almacenar y reindexar el texto completo.
- Asistentes de atención al cliente con base documental cerrada: sustituir la recuperación por compilación previa de las políticas del producto, reduciendo la latencia de atención sobre documentos largos.
- Investigación en meta-aprendizaje y test-time training: reproducir los experimentos del artículo con configuraciones gemma2_2b_r128.yaml y comparar variantes de K y rango.
- Evaluación de métodos forward-only: servir como referencia para medir F1 y binding en benchmarks propios sin coste de entrenamiento en inferencia.
- Prototipado de compresión de contexto en entornos con VRAM limitada: el pico de 7,8 GiB permite compilar documentos largos en GPU de gama alta de un solo nodo.

## Benchmarks y rendimiento

| Benchmark | F1 | Binding |
|---|---|---|
| In-Domain Val | 58,97 | 42,71 |
| In-Domain Test | 55,66 | 42,50 |
| LongBench Zero-Shot | 26,39 | 13,96 |
| Cross-Domain Zero-Shot | 43,37 | 34,14 |
| Media de 4 benchmarks | 46,10 | 33,33 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM de inferencia: pesos writer de 322,6 MB en BF16 más el modelo base Gemma 2 2B (tamaño de pesos no disponible en la información) y el estado por documento de 15,3 MB.
- Memoria de compilación: pico de 7,8 GiB en H800 para documentos de hasta 60 000 tokens.
- GPU recomendadas: H800 según la model card; el modelo base de 2B cabe previsiblemente en GPU consumer, aunque no se proporcionan cifras de VRAM específicas.
- Despliegue: la librería oficial tacit sobre transformers; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de la misma categoría (compiladores forward-only de documentos sobre modelos congelados).

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar google/gemma-2-2b-it por separado y la librería tacit del repositorio oficial.
- El rendimiento zero-shot en LongBench (F1 26,39) y en cross-domain (F1 43,37) es inferior al in-domain (F1 55,66), lo que indica degradación fuera del dominio de entrenamiento.
- Las métricas "binding" son notablemente bajas en todos los escenarios (13,96 en LongBench), por lo que la fidelidad de la asociación entidad-relación puede ser limitada.
- El uso del modelo base está sujeto a los Gemma Terms of Use, que restringen determinados usos comerciales y exigen el cumplimiento de dichos términos aunque el adaptador sea MIT.
- Sin datos publicados sobre sesgos, idiomas soportados ni tasa de alucinación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es mínima.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/zhyGuGu/Tacit-Gemma2-2B-r128
- Paper: https://arxiv.org/abs/2612.23880
- PDF: https://arxiv.org/pdf/2612.23880
- Código: https://github.com/zhyGuGu/Tacit
- Modelo base: google/gemma-2-2b-it (en Hugging Face, no se proporciona URL directa en la información)
