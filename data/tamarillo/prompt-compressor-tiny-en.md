# Tamarillo/prompt-compressor-tiny-en

## Resumen

Tamarillo/prompt-compressor-tiny-en es un modelo encoder de 32 millones de parámetros especializado en compresión extractiva de prompts en inglés. Desarrollado por Tamarillo, se construye sobre jhu-clsp/ettin-encoder-32m y emplea la arquitectura ModernBERT para token classification, asignando a cada token una probabilidad de conservación que permite recortar el contexto de entrada manteniendo la información relevante para el lector posterior.

El modelo resuelve un problema concreto de las pilas RAG y de agentes: el contexto que se envía al LLM crece hasta decenas de miles de tokens, lo que encarece la inferencia y degrada la atención. En lugar de reescribir el texto (compresión abstractiva), elimina tokens superfluos de forma extractiva, de modo que el texto resultante sigue siendo literal y verificable. Su relevancia actual radica en que ofrece una alternativa muy ligera (122,4 MB en FP32, 61,4 MB en ONNX FP16 para navegador) a compresores como LLMLingua-2, con resultados competitivos en QA de dominio público y una ventaja marcada en la preservación de hechos en salidas de herramientas de agentes.

La versión v3 se ha obtenido mediante destilación born-again con un ensemble de dos profesores, partiendo del propio modelo v2, e incorpora supervisión de etiquetas exactas sobre salidas de herramientas de agentes. La ventana arquitectónica es de 7.999 tokens, con entrenamiento hasta 3.584 tokens y paridad ONNX verificada hasta 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (ModernBertForTokenClassification) |
| Parametros totales | 32.031.746 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 7.999 tokens de ventana arquitectónica; entrenado hasta 3.584 tokens; paridad ONNX verificada hasta 2.048 tokens |
| Tipos de cuantizacion | FP32 (122,4 MB) y ONNX FP16 (61,4 MB); no se detallan otras cuantizaciones en la información disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 millones de parámetros configurado como clasificador de tokens con dos etiquetas (conservar o descartar). La inferencia produce, para cada token, una probabilidad p_keep calculada como la sigmoide de la diferencia entre los logits de la clase 1 y la clase 0; a partir de esas puntuaciones se selecciona un porcentaje objetivo de palabras (por ejemplo, 0,50× o 0,65× del texto original). Al ser un modelo extractivo, no genera texto nuevo: selecciona subconjuntos literales del prompt, lo que evita el riesgo de reescrituras que alteren hechos.

El entrenamiento de la versión v3 se realizó mediante destilación born-again con un ensemble de dos profesores, inicializado desde el propio modelo v2. El profesor combinado aplica un 0,55 de peso a un profesor multilingüe "small" de v3 y un 0,45 al v2 tiny-en en prosa, y un 1,0 al profesor v3 en salidas de herramientas de agentes con etiquetas exactas. Los datos provienen del subconjunto inglés del corpus Tamarillo/prompt-compression-corpus-2026 v2, más 225 ejemplos de fact-survival de agentes (5 géneros de entrenamiento × 45 documentos: agent_ci_build_log, agent_git_diff_hunk, agent_http_json_trace, agent_ledger_table, agent_stack_trace) y cosido de prosa del mismo dominio hasta 2.100 palabras. No se indica en la información disponible el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Compresión extractiva de prompts en inglés: selecciona tokens o palabras a conservar según una tasa objetivo (0,35×, 0,50×, 0,65×, etc.).
- Clasificación de tokens a nivel de palabra mediante agregación de puntuaciones p_keep por offset.
- Preservación de hechos en salidas de herramientas de agentes (logs de CI, diffs de Git, trazas HTTP/JSON, tablas contables, stack traces).
- Compresión de contexto largo en pipelines RAG (documentos de 1.200 a 2.200 tokens).
- Ejecución en navegador y Node.js mediante ONNX FP16 y @huggingface/transformers.
- Inferencia en CPU con latencia verificada (31,0 ms a 256 tokens y 72,1 ms a 512 tokens en CPU FP32 de 4 hilos).
- No dispone de generación de texto, razonamiento, tool calling, capacidades multimodales ni modo thinking: es exclusivamente un módulo de compresión.

## Casos de uso

- Reducción de contexto en pipelines RAG: antes de enviar documentos recuperados al LLM, el modelo recorta el texto a una tasa objetivo (por ejemplo, 0,65×) manteniendo las frases con mayor probabilidad de contener la respuesta. En Long-RAG-2K obtiene 0,5945 de F1 a 0,65×, por encima del texto sin comprimir (0,5776).
- Observabilidad de agentes: en la salida de herramientas (logs de Terraform/Helm, diffs de React/TS, trazas GraphQL, tablas logísticas, crash de Rust/JVM) el modelo conserva los hechos críticos con una tasa de supervivencia del 100% a 0,50× y del 99,6% a 0,35×, lo que permite reducir el coste de contexto sin perder información de diagnóstico.
- Compresión en el navegador: con ONNX FP16 (61,4 MB) y @huggingface/transformers, se puede ejecutar la compresión en cliente antes de enviar el prompt a un servicio remoto, reduciendo el ancho de banda y el coste por token.
- Preprocesado en servidores sin GPU: al ejecutarse en CPU a 31 ms por 256 tokens, encaja en servicios de backend que ya consumen CPU y no pueden reservar VRAM para un compresor.
- Ajuste de coste en atención al cliente automatizada: recortar el historial de conversación multi-turno a una tasa fija antes de pasarlo al LLM reduce el gasto por consulta manteniendo las referencias relevantes del diálogo.
- Compresión de prompts de evaluación o benchmarking: al ser extractivo, el texto comprimido sigue siendo literal y auditable, lo que facilita reproducir experimentos y comparar respuestas antes y después de la compresión.
- Integración en guardrails tipo LLMLingua: la model card menciona el esquema tamarillo-guardrails, lo que permite sustituir LLMLingua-2 por este modelo en pilas existentes con un cambio mínimo de API.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| 3-Unmodified-Public-EN Mean (n=350) | F1 @ rate=0,50 | 0,6451 |
| 3-Unmodified-Public-EN Mean (n=350) | F1 @ rate=0,65 | 0,6806 |
| Long-RAG-2K (1.200-2.200 tok, n=80) | QA F1 @ rate=0,65 | 0,5945 |
| Agent Fact-Survival (n=150) | Tasa @ rate=0,50 | 1,0000 |
| Agent Fact-Survival (n=150) | Tasa @ rate=0,35 | 0,9960 |

Comparaciones declaradas por el autor frente a LLMLingua-2:

| Modelo | Tamano | 3-Unmodified-Public-EN @ 0,50 | 3-Unmodified-Public-EN @ 0,65 | Agent Fact-Survival @ 0,35 |
|---|---|---|---|---|
| Tamarillo/prompt-compressor-tiny-en | 32M | 0,6451 | 0,6806 | 0,996 |
| llmlingua-2-XLM-R-Large | 560M | 0,6357 | 0,6798 | 0,573 |
| llmlingua-2-mBERT | 178M | 0,6473 | no disponible | no disponible |

Otras cifras declaradas: 4,00× más rápido que llmlingua-2-mBERT en CPU FP32 de 4 hilos a 256 tokens (31,0 ms) y 3,79× más rápido a 512 tokens (72,1 ms). En Long-RAG-2K a 0,50× iguala a llmlingua-2-mBERT (0,5468 frente a 0,5471) y elimina la corrupción de fronteras de 512 tokens (0,0% frente a 100,0% de fronteras pegadas y 23,8% de artefactos literales "##"). En GSM8K envuelto en plantilla, a 0,50× sube de 0,7100 a 0,7400.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 122,4 MB en FP32 (pesos) y 61,4 MB en ONNX FP16; con activaciones y overhead de runtime, el consumo real es inferior a 1 GB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; es plenamente funcional en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) o incluso iGPU puede ejecutarlo con margen amplio.
- Cabe en GPU consumer: sí, en todas las gamas, incluidas GPU integradas.
- Opciones de despliegue: transformers (>=4.48.0 para ModernBERT), ONNX Runtime, @huggingface/transformers en navegador y Node.js. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a un encoder de token classification.
- Latencia y throughput estimados: 31,0 ms a 256 tokens y 72,1 ms a 512 tokens en CPU FP32 de 4 hilos; 4,00× y 3,79× más rápido que llmlingua-2-mBERT en esos mismos puntos. No se reportan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/prompt-compressor-tiny-en | 32M | 7.999 (entrenado a 3.584) | Extractivo (token classification) | Apache-2.0 | Hugging Face, ONNX |
| llmlingua-2-mBERT | 178M | 512 | Extractivo | MIT (según proyecto LLMLingua) | Hugging Face |
| llmlingua-2-XLM-R-Large | 560M | 512 | Extractivo | MIT (según proyecto LLMLingua) | Hugging Face |

El modelo de Tamarillo es entre 5,6 y 17,5 veces más pequeño que los dos comparables, con ventana de contexto mucho mayor (7.999 frente a 512 tokens), lo que elimina la corrupción de fronteras en documentos largos. En QA de dominio público iguala o supera a llmlingua-2-XLM-R-Large y queda a 0,22 puntos de llmlingua-2-mBERT a 0,50×, mientras que en supervivencia de hechos de agentes a 0,35× supera a llmlingua-2-XLM-R-Large en 42,3 puntos porcentuales.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado únicamente en inglés; no se han publicado resultados en otros idiomas.
- Compresión extractiva: no reescribe ni resume; si el texto original contiene ruido redundante que no puede eliminarse sin romper la sintaxis, la tasa de compresión efectiva será menor.
- Riesgo de pérdida de información: aunque la supervivencia de hechos es alta en los conjuntos evaluados, cualquier compresor extractivo puede descartar tokens relevantes en dominios no vistos; conviene validar con una muestra del dominio propio.
- Los benchmarks declarados por el autor están marcados como no verificados en el model-index; no hay evaluación independiente publicada en la información disponible.
- Contexto de entrenamiento limitado a 3.584 tokens: por encima de esa longitud el comportamiento no está garantizado, aunque la ventana arquitectónica sea de 7.999.
- No es un modelo generativo: no puede usarse para responder preguntas, razonar ni invocar herramientas; solo comprime.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones de copyleft, pero conviene revisar las obligaciones de la licencia del modelo base (jhu-clsp/ettin-encoder-32m) si se redistribuye.
- El repositorio ocupa 1,0 GB pese a los 32M de parámetros, probablemente por artefactos de evaluación o assets; el tamaño de los pesos en sí es mucho menor (122,4 MB en FP32).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-compressor-tiny-en
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/prompt-compression-corpus-2026
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Repositorio LLMLingua (referencias #267 y #270 citadas en la model card): https://github.com/microsoft/LLMLingua
- @huggingface/transformers (ejecución en navegador): https://github.com/huggingface/transformers.js
