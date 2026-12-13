# randomllama/DeepSeek-V4.1-Flash-1017-TensorFold-2x-DGX-Spark

## Resumen

DeepSeek-V4.1-Flash-1017-TensorFold-2x-DGX-Spark es una receta de despliegue y una colección de artefactos de inferencia publicada por el usuario randomllama, no un modelo de pesos nuevo. El repositorio empaqueta las instrucciones, parches de planificación, benchmarks y utilidades necesarias para ejecutar el checkpoint base deepseek-ai/DeepSeek-V4.1-Flash-1017 sobre dos nodos NVIDIA DGX Spark (GB10, sm121) usando el motor TensorFold, cuantización EXL3 EAQ v1 a 2,9 bits por peso y un pool de KV compartido de 786.432 posiciones.

El interés de esta publicación es operativo: documenta cómo servir un modelo de contexto largo (524.288 tokens por petición, 32.768 tokens de salida) en hardware de borde con dos aceleradores, incluyendo un pool de KV compartido entre ocho carriles, un parche de admisión de peticiones cortas durante el prefill de prompts largos y experimentos medidos de colocación de KV. Los resultados reportados por el autor muestran mejoras de latencia de cola (1,96 s frente a 10,52 s en una petición de 61 tokens) y de tiempo total de una ola de cinco trabajos (34,81 s frente a 41,32 s).

La relevancia actual radica en que demuestra un patrón de despliegue distribuido y de bajo ancho de banda para modelos grandes con cuantización agresiva, algo poco documentado fuera de entornos de centro de datos. La licencia declarada es Apache 2.0, pero los pesos, las Keys y los binarios se alojan en repositorios de terceros con sus propios términos, por lo que la licencia del repositorio no cubre necesariamente todos los artefactos referenciados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1017; motor de inferencia TensorFold) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens por petición; pool KV compartido de 786.432 posiciones entre 8 carriles |
| Salida maxima | 32.768 tokens |
| Tipos de cuantizacion | EXL3 EAQ v1 a 2,9 bits por peso (checkpoint de Mia's AI Lab) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (repositorio); pesos, Keys y kernels mantienen sus términos originales |
| Formato de pesos | EXL3 (checkpoint cuantizado); assets de kernel separados |
| Hardware objetivo | 2 x NVIDIA DGX Spark (GB10, sm121) |
| Paralelismo | tensor parallelism entre dos nodos; Engram local en cada nodo |
| Tamano del repo | 0,0 GB (solo receta y documentación) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1017 en la documentación proporcionada: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de parámetros, tokens de entrenamiento o composición del dataset. Tampoco se documentan fases de RLHF, DPO u otras etapas de alineamiento.

Lo que sí está documentado es la capa de despliegue. El motor TensorFold gestiona la inferencia sobre dos DGX Spark con paralelismo tensorial y mantiene el componente Engram (mecanismo de memoria o caché del motor) de forma local en cada nodo. La cuantización EXL3 EAQ v1 a 2,9 bits por peso, desarrollada por Mia's AI Lab sobre el formato EXL3 de turboderp, reduce la huella del modelo para que quepa en la memoria unificada de los dos nodos. El sistema emplea un pool de KV compartido con planificación de admisión: un parche permite que una petición corta se admita durante el rendimiento de prefill de un prompt largo si su reserva completa cabe en el pool. También se documenta un experimento de colocación de KV que redujo la espera de una petición bloqueada de 208,3 s a 57,0 s sin alterar los hashes de los tokens de respuesta.

## Capacidades

- Generación de texto en inglés con ventanas de contexto de hasta 524.288 tokens por petición.
- Salidas de hasta 32.768 tokens, adecuadas para generación de documentos largos y resúmenes extensos.
- Recuperación de información en contexto largo: el showcase incluye una prueba de recall a 128K tokens.
- Uso de herramientas (tool use): el showcase reporta dos casos de tool-use medidos.
- Carga concurrente: ocho carriles públicos que comparten el pool de KV de 786.432 posiciones.
- Streaming con heartbeat de 25 segundos para mantener vivas las conexiones en generaciones largas.
- Reutilización de caché entre peticiones: se documenta una replay que reutilizó 75.776 de 76.048 tokens de entrada con 473 ms hasta el primer token.
- Integración con agentes multi-paso: la actualización de Hermes Desktop describe un agente padre que consulta el estado de tres agentes hijos.
- No se documentan capacidades de visión, audio ni modos de razonamiento explícito (thinking) en la información disponible.

## Casos de uso

- Análisis de repositorios y documentación extensa: con 524.288 tokens de contexto por petición, el modelo puede ingerir bases de código o manuales completos en una sola pasada sin troceado, lo que simplifica pipelines de revisión y preguntas sobre el código.
- Agentes autónomos con memoria compartida: el pool de KV de 786.432 posiciones y los ocho carriles permiten mantener varios agentes concurrentes con historiales largos, reutilizando caché entre turnos y reduciendo el coste de prefill.
- Asistentes de investigación sobre corpus largos: la prueba de recall a 128K del showcase respalda su uso para localizar y citar fragmentos en colecciones de artículos o informes.
- Automatización de soporte técnico con contexto de cliente: el parche de admisión de peticiones cortas evita que una consulta breve quede bloqueada detrás de un prefill largo, lo que mejora la latencia percibida en colas mixtas.
- Generación de informes y resúmenes extensos: el límite de salida de 32.768 tokens permite producir documentos completos en una sola generación, con streaming para mantener la conexión activa.
- Orquestación multi-agente con verificación de estado: la integración de Hermes Desktop documenta la consulta del estado de agentes hijos y la reproducción de estados pendientes, útil en flujos de trabajo por lotes.
- Despliegue en entornos de borde o laboratorio: dos DGX Spark ofrecen una alternativa de bajo consumo frente a un nodo de centro de datos para servir un modelo de contexto largo con cuantización a 2,9 bits.

## Benchmarks y rendimiento

Los datos publicados son mediciones de sistema del autor, no benchmarks académicos de calidad del modelo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

| Prueba | Configuracion | Resultado |
|---|---|---|
| Admision de peticion corta (61 tokens, en frio) | 8 carriles, pool de 786.432 posiciones | 1,96 s de cola frente a 10,52 s sin parche; secuencia de salida idéntica |
| Ola de cinco trabajos | Con y sin parche de admision corta | 34,81 s frente a 41,32 s; 17% menos tokens de salida |
| Perfil de produccion | Pool de 786.432 frente a 655.360 posiciones | 37,86 s frente a 41,02 s en ola de cinco peticiones |
| Benchmark de admision (15 nov) | Pool compartido ampliado | 33,53 s frente a 42,44 s; cuatro peticiones largas admitidas frente a tres |
| Colocacion de KV (19 nov) | Peticion bloqueada | 57,0 s frente a 208,3 s; finalizo 145,3 s antes; hashes de respuesta coincidentes |
| Replay con cache (v0.3.0) | Reutilizacion de snapshot corto | 75.776 de 76.048 tokens reutilizados; 473 ms hasta el primer token |
| Recuperacion de claves (control 32K) | Native Quality | 16/16 claves recuperadas, cero valores obsoletos |

## Requisitos de hardware

- Dos nodos NVIDIA DGX Spark (GB10, sm121) como configuración de referencia; el despliegue no está pensado para una sola GPU.
- Memoria unificada de ambos nodos necesaria para alojar el checkpoint EXL3 EAQ v1 a 2,9 bits por peso; no se publica la huella exacta en GB.
- No se documenta compatibilidad con GPU de consumo (RTX 4090, RTX 5090) ni con A100/H100; el motor TensorFold y los kernels están orientados a sm121.
- Motor de inferencia: TensorFold, con parches propios de planificación y colocación de KV; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: los pesos, las Keys abliterated y los assets de kernel se descargan por separado desde sus repositorios de origen.
- Latencia observada: 473 ms hasta el primer token en una replay con caché; tiempos de ola de cinco peticiones entre 33,53 s y 42,44 s según configuración.
- Throughput: no disponible de forma agregada; las métricas publicadas son por ola y por petición.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría, y el repositorio es una receta de despliegue más que un modelo con benchmarks de calidad publicados. Como referencia de categoría, el propio modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017 sería el punto de comparación natural, pero no se dispone de sus especificaciones ni resultados en la documentación facilitada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una receta y documentación. Los pesos, las Keys y los kernels se alojan en repositorios de terceros con sus propios términos, que pueden ser más restrictivos que la licencia Apache 2.0 declarada.
- Solo se declara inglés como idioma soportado; no hay evidencia de calidad multilingüe.
- No se publican benchmarks de calidad (razonamiento, código, matemáticas); las métricas disponibles son de sistema y latencia.
- La cuantización a 2,9 bits por peso puede degradar la calidad frente al checkpoint original; no se documenta una evaluación de la pérdida de calidad.
- El despliegue depende de hardware específico (DGX Spark, sm121) y de un motor propietario del ecosistema (TensorFold); la portabilidad a otras plataformas no está documentada.
- Las Keys abliterated modifican el comportamiento del modelo y pueden alterar su alineamiento y sus rechazos; conviene evaluar el impacto antes de usarlas en producción.
- El proyecto tiene 0 descargas y 0 likes, y las mediciones provienen de un único autor; no hay validación independiente de los resultados.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- El parche de admisión de peticiones cortas y el experimento de colocación de KV conllevan compromisos (pausas de streaming mayores, mayor duración total del trabajo) que el autor documenta pero no cuantifica por completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-1017-TensorFold-2x-DGX-Spark
- Configuración del pool de KV: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-1017-TensorFold-2x-DGX-Spark/blob/main/KV-POOL-786432.md
- Parche de admisión de peticiones cortas: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-1017-TensorFold-2x-DGX-Spark/blob/main/BOUNDED-SHORT-ADMISSION.md
- Fuente canónica en GitHub: https://github.com/beastllama/deepseek-spark-recipe/tree/5903947e2d0b3b0b0731be1aed38c4ec4339bd0e
- Actualización de Hermes Desktop: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-1017-TensorFold-2x-DGX-Spark/blob/main/hermes/desktop-ready-results/README.md
- Fuente de Hermes en GitHub: https://github.com/beastllama/deepseek-spark-recipe/tree/187d602eb19c3a7a3fb066b5b8b3957fe8f57592/hermes/desktop-ready-results
- Experimento de colocación de KV: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-1017-TensorFold-2x-DGX-Spark/blob/main/KV-PLACEMENT-TRIAL.md
- Showcase SparkDash: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-1017-TensorFold-2x-DGX-Spark/blob/main/SHOWCASE.md
- Historial visual y gráficas: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-1017-TensorFold-2x-DGX-Spark/blob/main/EVOLUTION.md
- Créditos: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-1017-TensorFold-2x-DGX-Spark/blob/main/CREDITS.md
- Avisos de licencias upstream: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-1017-TensorFold-2x-DGX-Spark/tree/main/LICENSES
- Pesos EXL3 EAQ v1: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw
- Keys abliterated: https://huggingface.co/drowzeys/keys-DeepSeek-V4.1-Flash-1017-Abliterated
- Benchmark de admisión: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-1017-TensorFold-2x-DGX-Spark/blob/main/ADMISSION-BENCHMARK.md
- Evidencia de retención de caché: https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-1017-TensorFold-2x-DGX-Spark/blob/main/data/recency-results.json
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
