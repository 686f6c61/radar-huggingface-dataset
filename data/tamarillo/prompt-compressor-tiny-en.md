# Tamarillo/prompt-compressor-tiny-en

## Resumen

Tamarillo/prompt-compressor-tiny-en (v3) es un modelo de clasificación de tokens de 32,0M de parámetros, desarrollado por Tamarillo y publicado bajo licencia Apache 2.0, diseñado para compresión extractiva de prompts en inglés. Se construye sobre el encoder jhu-clsp/ettin-encoder-32m (arquitectura ModernBERT) y su tarea es decidir, token a token, qué fragmentos de un contexto largo deben conservarse antes de pasárselo a un LLM, reduciendo el coste y la latencia de inferencia en pipelines RAG y de agentes.

El modelo aborda dos problemas concretos: la pérdida de hechos críticos en salidas de herramientas de agentes (logs, diffs, trazas HTTP, tablas) cuando se comprime el contexto, y la corrupción de fronteras en ventanas de 512 tokens típica de compresores basados en encoders cortos. Con 32M de parámetros y una ventana arquitectónica de 7.999 tokens (entrenado hasta 3.584), ofrece una alternativa ligera que puede ejecutarse en CPU y en navegador vía ONNX/WASM.

Es relevante ahora porque la compresión de contexto se ha convertido en una capa estándar en sistemas RAG y de agentes, y este modelo demuestra que un encoder diminuto puede igualar o superar a compresores 5,6–17,5 veces más grandes en métricas de supervivencia de hechos y QA extractivo, con latencias de decenas de milisegundos en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (encoder transformer, base jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 7.999 tokens de ventana arquitectonica; entrenado hasta 3.584 tokens; paridad ONNX y latencia CPU verificadas hasta 2.048 tokens |
| Tipos de cuantizacion | FP32 (122,4 MB), FP16 ONNX para WASM en navegador (61,4 MB); no se detallan otras cuantizaciones |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32M de parámetros configurado como cabeza de clasificación de tokens (dos clases: mantener o descartar). La decisión de compresión es extractiva: se puntúa cada token del contexto y se conserva una fracción objetivo (por ejemplo 0,50× o 0,65×) seleccionando los tokens con mayor probabilidad de "mantener". La ventana arquitectónica de 7.999 tokens evita la corrupción de fronteras a 512 tokens que afecta a compresores basados en encoders cortos.

El entrenamiento de la v3 se realizó mediante destilación "warm-start born-again" con un ensemble de dos profesores: un 55% de un profesor multilingüe "small" v3 y un 45% del propio v2 tiny-en sobre prosa, y un 100% del profesor v3 sobre salidas de herramientas de agentes con etiquetas exactas. Los datos provienen del subconjunto en inglés de Tamarillo/prompt-compression-corpus-2026 v2, más 225 ejemplos de supervivencia de hechos de agentes (5 géneros × 45 documentos: logs de CI, hunks de git diff, trazas HTTP JSON, tablas contables y stack traces) y costura de prosa del mismo dominio hasta 2.100 palabras. No se menciona RLHF ni DPO; el paradigma es destilación supervisada con etiquetas exactas y destilación de profesores.

## Capacidades

- Compresión extractiva de prompts en inglés: selecciona tokens o palabras a conservar según una tasa objetivo (0,35×, 0,50×, 0,65×, etc.).
- Clasificación de tokens a nivel de palabra mediante agregación de probabilidades por offset.
- Preservación de hechos en salidas de herramientas de agentes (logs, diffs, trazas, tablas, stack traces): 100,0% de supervivencia a 0,50× y 99,6% a 0,35× en el conjunto de evaluación de 150 documentos.
- Manejo de contextos largos de RAG multi-documento (1.200–2.200 tokens) sin corrupción de fronteras a 512 tokens.
- Ejecución en CPU y en navegador (ONNX Runtime, transformers.js / @huggingface/transformers).
- Integración con el esquema de LLMLingua (etiquetas de compresión compatibles) y con guardrails de tipo tamarillo-guardrails.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento: es exclusivamente un compresor de contexto.

## Casos de uso

- Compresión de contexto en pipelines RAG: antes de enviar los documentos recuperados al LLM generador, el modelo reduce el contexto a una tasa objetivo (por ejemplo 0,65×) conservando las frases relevantes; en Long-RAG-2K obtiene 0,5945 de F1 a 0,65×, por encima del contexto sin comprimir (0,5776).
- Observabilidad de agentes: en la salida de herramientas (logs de Terraform/Helm, diffs de React/TypeScript, trazas GraphQL, tablas logísticas, crashes de Rust/JVM) el modelo conserva los hechos críticos con 100,0% de supervivencia a 0,50×, lo que permite reducir el coste de tokens sin perder la información que el agente necesita para decidir.
- Reducción de coste en atención al cliente automatizada: con contextos de conversación multi-turno e histórico de tickets, se comprime el prompt a 0,50× antes de la llamada al LLM, manteniendo las referencias a pedidos, fechas y códigos de error.
- Ejecución en el navegador: gracias al ONNX FP16 de 61,4 MB y a transformers.js, se puede comprimir el contexto en el cliente antes de enviarlo a una API, reduciendo ancho de banda y coste por token.
- Preprocesado en pipelines de CI/CD para análisis de fallos: el modelo extrae las líneas relevantes de logs de build y stack traces antes de pasarlos a un modelo de diagnóstico, con latencia de 31,0 ms en CPU de 4 hilos a 256 tokens.
- Filtrado de contexto en sistemas de búsqueda aumentada sobre documentación técnica: se elimina el boilerplate (encabezados, plantillas, texto repetido) y se conservan los pasajes con respuesta, como demuestra la mejora en GSM8K envuelto (0,7100 → 0,7400 a 0,50×).
- Servicio de compresión como microservicio: al ser un modelo de 32M con pesos de 122,4 MB en FP32, puede desplegarse en una CPU dedicada junto al orquestador de agentes sin ocupar GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| 3-Unmodified-Public-EN Mean @ rate=0,50 | 0,6451 | HotpotQA + SQuAD-v2 + Long-RAG-2K (n=350) |
| 3-Unmodified-Public-EN Mean @ rate=0,65 | 0,6806 | HotpotQA + SQuAD-v2 + Long-RAG-2K (n=350) |
| Long-RAG-2K QA F1 @ rate=0,65 | 0,5945 | Long-RAG-2K, 1.200–2.200 tokens (n=80) |
| Agent Fact-Survival @ rate=0,50 | 1,0000 | 5 géneros de salidas de herramientas (n=150) |
| Agent Fact-Survival @ rate=0,35 | 0,9960 | 5 géneros de salidas de herramientas (n=150) |

Datos adicionales declarados en la model card: 98,0% de los casos con los 5 hechos intactos a 0,35×; 0,0% de fronteras pegadas frente al 100,0% de llmlingua-2-mBERT; 31,0 ms en CPU de 4 hilos a 256 tokens (4,00× más rápido que llmlingua-2-mBERT) y 72,1 ms a 512 tokens (3,79× más rápido).

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en FP32 ocupa 122,4 MB de memoria (pesos) más activaciones. En GPU, el consumo es inferior a 1 GB para secuencias de hasta 2.048 tokens.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de VRAM, e incluso en CPU sin GPU.
- Opciones de despliegue: transformers (PyTorch, requiere transformers >= 4.48.0 por ModernBERT), ONNX Runtime, transformers.js / @huggingface/transformers en navegador y Node.js, y despliegue como microservicio HTTP con FastAPI o similar. No se menciona soporte de vLLM, llama.cpp ni Ollama (no son aplicables a un encoder de clasificación de tokens).
- Latencia y throughput estimados: 31,0 ms a 256 tokens y 72,1 ms a 512 tokens en CPU de 4 hilos en FP32; en GPU la latencia será menor, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (3-suite EN, 0,50×) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/prompt-compressor-tiny-en v3 | 32,0M | 7.999 (entrenado 3.584) | 0,6451 | Apache 2.0 | Hugging Face, ONNX, transformers.js |
| llmlingua-2-XLM-R-Large | 560M | no disponible | 0,6357 | no disponible en la informacion | Hugging Face |
| llmlingua-2-mBERT | 178M | no disponible | 0,6473 | no disponible en la informacion | Hugging Face |

El modelo de 32M iguala o supera a llmlingua-2-XLM-R-Large (560M) en las tres suites públicas en inglés a 0,50× y 0,65×, y queda a 0,22 puntos de llmlingua-2-mBERT (178M) a 0,50×. En supervivencia de hechos de agentes a 0,35× supera en 42,3 puntos porcentuales a llmlingua-2-XLM-R-Large (57,3%). En Long-RAG-2K a 0,65× ocupa el primer puesto entre los modelos evaluados, por delante del contexto sin comprimir (0,5776) y de llmlingua-2-mBERT (0,5760).

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado exclusivamente en inglés; su uso con otros idiomas no está validado y probablemente degrade la preservación de hechos.
- Compresión extractiva: no reescribe ni parafrasea; si un hecho está repartido entre tokens que no superan el umbral, se pierde. La tasa de compresión debe elegirse según el caso (0,50× para QA, 0,35× solo si se tolera pérdida).
- Riesgo de pérdida de hechos en dominios no vistos: los 100,0% de supervivencia se midieron en 5 géneros concretos de salidas de herramientas; otros formatos (por ejemplo XML, YAML anidado, logs binarios) no están cubiertos.
- Sesgos: no se han publicado análisis de sesgo; al ser un modelo entrenado sobre corpus en inglés, puede favorecer vocabulario y estilos de ese dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (jhu-clsp/ettin-encoder-32m) y el corpus de entrenamiento deben verificarse por separado si se redistribuye.
- Caveat de producción: los benchmarks están declarados por el autor y marcados como no verificados; conviene reproducirlos en el propio dominio antes de desplegar.
- No es un modelo generativo: no produce texto, solo etiquetas por token; no debe usarse como sustituto de un LLM.
- Ventana efectiva: aunque la arquitectura soporta 7.999 tokens, el entrenamiento llega a 3.584 y la paridad ONNX solo se verificó hasta 2.048; secuencias más largas pueden degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/prompt-compressor-tiny-en
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/prompt-compression-corpus-2026
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Referencias citadas en la model card: LLMLingua#267 y LLMLingua#270 (issues del proyecto LLMLingua; no se proporciona URL directa en la información disponible)
- No se han encontrado otros enlaces relevantes en la búsqueda web: los resultados devueltos corresponden a la planta Solanum betaceum y no guardan relación con el modelo.
