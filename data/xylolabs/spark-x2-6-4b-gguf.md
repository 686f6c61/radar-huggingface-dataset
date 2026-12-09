# Xylolabs/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B-GGUF es la colección de cuantizaciones GGUF del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs para su uso con llama.cpp. El modelo subyacente es un transformer de 4.112.079.360 parámetros (aproximadamente 4,1 mil millones), orientado a generación de texto conversacional, cuyo repositorio original pertenece al usuario XHToken. Esta ficha se centra en la versión cuantizada, que es la que el autor distribuye bajo licencia Apache 2.0.

La relevancia de esta publicación radica en que ofrece una escalera completa de cuantizaciones calibradas con imatrix, desde Q2_K (1,79 GB) hasta Q8_0 (4,38 GB), con métricas de divergencia KL y acuerdo top-1 frente a una referencia BF16 evaluada sobre WikiText-2 y prosa reservada. Esto permite a desarrolladores elegir el compromiso entre tamaño, calidad y requisitos de memoria con datos objetivos, algo poco habitual en cuantizaciones de modelos de este tamaño.

El modelo está pensado para despliegue local y en entornos con GPU de consumo: la cuantización Q8_0 cabe en una RTX 4090 o 3090 de 24 GB con contexto de 32K según la tabla de hardware del autor. La licencia Apache 2.0 facilita su integración en productos comerciales, aunque la información disponible sobre el modelo base (idiomas, datos de entrenamiento, benchmarks de tareas) es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base; detalles no disponibles) |
| Parametros totales | 4.112.079.360 (4,1 B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32K (según tabla de hardware del autor) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base XHToken/Spark-X2.6-4B más allá de su naturaleza de transformer para generación de texto. No se especifican el número de capas, la dimensión oculta, el mecanismo de atención (si es estándar o con variantes como atención lineal o decodificación especulativa), ni la composición del dataset de entrenamiento, el número de tokens o si se aplicaron técnicas de RLHF/DPO. Tampoco se documenta si emplea etiquetas think o modos de razonamiento extendido.

Lo que sí está documentado es el proceso de cuantización: Xylolabs genera las cuantizaciones con calibración imatrix para llama.cpp, partiendo del checkpoint BF16 del modelo base (commit `3460bfa8`). La evaluación de calidad se realiza calculando la divergencia KL media y el acuerdo top-1 frente a una referencia BF16 completa en GPU, sobre WikiText-2 y un conjunto de prosa reservada, con una actualización el 2026-12-09 que confirma una escalera estrictamente monótona de calidad frente al tamaño.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es text-generation y el tag "conversational" sugiere uso en diálogo multi-turno.
- Compatibilidad con llama.cpp: todas las cuantizaciones están pensadas para ejecutarse con llama-cli, llama-server y bindings derivados.
- Despliegue local: al ser GGUF, puede ejecutarse en CPU, GPU o configuraciones híbridas.
- Contexto de 32K tokens según la tabla de hardware del autor, lo que permite conversaciones y documentos de longitud media.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno con un contexto de 32K tokens, adecuado para chatbots de escritorio o integraciones en aplicaciones de productividad que requieran privacidad y ejecución sin conexión.
- Despliegue en estaciones de trabajo con GPU de consumo: con Q8_0 (4,38 GB) cabe en una RTX 4090 o 3090 de 24 GB con contexto completo de 32K, lo que permite servir un asistente interno sin infraestructura en la nube.
- Prototipado rápido con llama.cpp: la disponibilidad de cuantizaciones desde Q2_K hasta Q8_0 permite probar el modelo en portátiles o equipos sin GPU dedicada usando Q4_K_M (2,60 GB) antes de escalar a hardware mayor.
- Generación de texto en pipelines por lotes: al ser un modelo de 4B, puede procesar lotes de documentos para resumen, reescritura o clasificación textual en servidores con una sola GPU.
- Evaluación comparativa de cuantizaciones: los datos de divergencia KL y top-1 publicados permiten a equipos de investigación medir el impacto de la cuantización en sus propias tareas antes de fijar una versión en producción.
- Integración en aplicaciones de escritorio y edge: el tamaño reducido de Q3_K_M (2,17 GB) o IQ4_XS (2,38 GB) facilita empotrar el modelo en aplicaciones de escritorio o dispositivos con memoria limitada.
- Experimentación académica: al estar bajo Apache 2.0 y en formato GGUF, es adecuado para reproducir experimentos de cuantización y calibración imatrix.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad de cuantización frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,79 GB | 1,283776 | 54,22% | 0,666529 | 61,65% |
| Q3_K_M | 2,17 GB | 0,351744 | 74,03% | 0,166171 | 80,69% |
| IQ4_XS | 2,38 GB | 0,155348 | 82,22% | 0,081670 | 86,33% |
| Q4_K_S | 2,43 GB | 0,160067 | 82,23% | 0,073105 | 87,01% |
| Q4_K_M | 2,60 GB | 0,167080 | 81,93% | 0,065449 | 87,63% |
| Q5_K_M | 2,98 GB | 0,055326 | 89,72% | 0,022816 | 92,47% |
| Q6_K | 3,38 GB | 0,021935 | 93,67% | 0,008554 | 95,48% |
| Q8_0 | 4,38 GB | 0,005312 | 97,08% | 0,001999 | 97,79% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 2 GB (Q2_K) hasta 5 GB (Q8_0) solo para pesos; hay que sumar la memoria de la caché KV para el contexto deseado.
- GPU recomendadas según el autor: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090 y 5090 con Q8_0 y 32K de contexto; en GPUs con menos VRAM puede usarse Q4_K_M o Q5_K_M con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extensión bindings como Ollama o LM Studio que acepten GGUF; no se documenta soporte específico de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Spark-X2.6-4B-GGUF | 4,1 B | 32K | Apache 2.0 | GGUF | Escalera de cuantizaciones con KL y top-1 publicados |
| Modelos comparables de 4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas en la información proporcionada |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada, por lo que no es posible establecer una comparativa con datos verificables.

## Limitaciones y advertencias

- La información sobre el modelo base es escasa: no se documentan idiomas, datos de entrenamiento, sesgos conocidos ni comportamiento en tareas específicas.
- No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) que permitan evaluar su calidad frente a otros modelos; solo se publican métricas de fidelidad de cuantización.
- Las cuantizaciones agresivas (Q2_K, Q3_K_M) muestran una degradación notable: Q2_K baja a 54,22% de acuerdo top-1 en WikiText-2, lo que desaconseja su uso en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, es esperable en tareas de conocimiento factual.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base XHToken/Spark-X2.6-4B, ya que la información disponible no detalla posibles restricciones adicionales.
- El contexto de 32K está documentado en la tabla de hardware del autor, pero no se especifica si el modelo base fue entrenado con esa longitud o si es una extensión.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggerganov/llama.cpp
