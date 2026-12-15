# trinadin/DeepSeek-V4.1-Flash-TP3-3x-DGX-Spark

## Resumen

`trinadin/DeepSeek-V4.1-Flash-TP3-3x-DGX-Spark` no es un modelo nuevo, sino una **receta de despliegue (serving recipe)** publicada en Hugging Face para servir el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017` con tensor parallelism 3 (TP=3) sobre tres nodos NVIDIA DGX Spark conectados mediante un triángulo RoCE de 200 Gb/s. El repositorio contiene configuraciones de vLLM, parches y documentación de arquitectura, no pesos entrenados por el autor.

El modelo base es un MoE de 552B parámetros totales con pesos nativos FP4+FP8 y un bloque de memoria condicional "engram" de 196B parámetros. La receta está optimizada para mantener el servicio operativo e interactivo bajo carga con contexto de hasta 1M tokens (pool KV de ~5,1M tokens, ~4,8 GiB de KV), en lugar de maximizar el rendimiento bruto del pool.

Su relevancia radica en que documenta de forma cuantitativa el despliegue de un modelo frontera de más de 500B parámetros en hardware de escritorio/edge (tres DGX Spark), con cifras medidas de throughput (~105 tok/s en un stream, ~420 tok/s a 8 streams, ~470 tok/s a 16), latencia de prefill (~85 s para un prefill frío de ~350K tokens) y tiempos de arranque (~32 s de carga de pesos). Incluye además un experimento revertido (v1.20.0) que ilustra compromisos reales entre memoria y latencia en topologías de servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con bloque de memoria condicional "engram" de 196B parámetros; atención FP8 |
| Parametros totales | 552B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (soportado por la receta; pool KV de ~5,1M tokens, ~4,8 GiB) |
| Tipos de cuantizacion | Pesos nativos FP4+FP8 (modelo base); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (la receta usa imagen Docker con digest fijado; el modelo base no especifica formato en la información proporcionada) |

## Arquitectura y entrenamiento

El modelo base `DeepSeek-V4.1-Flash-1017` es un transformer MoE de 552B parámetros totales con pesos nativos en FP4 y FP8, e incorpora un bloque de memoria condicional denominado "engram" de 196B parámetros. La receta de despliegue distribuye el modelo en tensor parallelism sobre tres nodos DGX Spark comunicados por un triángulo RoCE de 200 Gb/s, con transporte NCCL por defecto y una opción de transporte "one-shot" documentada como opt-in.

La receta incorpora varias técnicas de optimización de servicio: decodificación especulativa DSpark con k=5, doble slot de prefill paralelo, umbral de prefill largo de 2048 tokens, capa de deep-prefill emparejada de 2048, "large-prefill boost" (v1.23.0), un kit de scheduler con corrección de raíz, omisión del búfer oculto MTP, caché de piezas del tokenizador y atención interna en FP8. El repositorio documenta también un experimento revertido (v1.20.0) que movía el front-end de chat a un worker: ganaba ~2,8 GiB de margen de memoria en el head pero penalizaba 3,7x el prefill de un prompt de 400K tokens (514,9 s frente a 138,1 s) y perdía streaming a nivel de token.

No se proporcionan datos sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO para el modelo base.

## Capacidades

- Generación de texto y razonamiento de largo contexto (hasta 1M tokens).
- Soporte de tool calling y function calling mediante los parsers `deepseek_v41` (`--enable-auto-tool-choice`, `--tool-call-parser deepseek_v41`, `--reasoning-parser deepseek_v41`).
- Modo de razonamiento con separación entre `content` y `reasoning_content` (etiquetas think gestionadas por el parser).
- Decodificación especulativa DSpark k=5 para acelerar la generación.
- Servicio concurrente: hasta 8 secuencias por defecto (configurable), con dos slots de prefill paralelos.
- Prefill largo optimizado (umbral de 2048 tokens, capa de deep-prefill de 2048, large-prefill boost).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- **Atención al cliente con contexto largo**: el modelo puede gestionar conversaciones multi-turno con historiales de hasta 1M tokens gracias al pool KV de ~5,1M tokens y al prefill largo optimizado, manteniendo tiempos de primer token de unos pocos segundos para chats que llegan junto a un prefill frío.
- **Agentes autónomos de múltiples pasos**: el soporte de tool calling con los parsers `deepseek_v41` y el modo de razonamiento permiten integrar el modelo en bucles de agente con llamadas a herramientas, separando el texto de razonamiento del contenido final.
- **Análisis de documentos extensos**: con 1M tokens de contexto y un prefill frío de ~85 s para ~350K tokens, es adecuado para resumir, extraer información o responder preguntas sobre corpus largos (contratos, informes, bases de código).
- **Generación de código asistida**: el modelo puede servir como backend de un asistente de código con tool calling para ejecutar comandos o consultar repositorios, desplegado en tres DGX Spark en lugar de un clúster de GPU de centro de datos.
- **Servicio de chat interactivo de baja concurrencia**: con ~105 tok/s en un stream y ~35-44 tok/s en prosa, es viable para equipos pequeños o entornos de desarrollo que necesitan un modelo frontera sin infraestructura de centro de datos.
- **Evaluación de modelos frontera en edge**: la receta sirve como referencia reproducible (imagen Docker con digest fijado) para medir el rendimiento de un MoE de 552B en hardware DGX Spark, incluyendo cifras de throughput a 8 y 16 streams (~420 y ~470 tok/s).
- **Procesamiento por lotes con concurrencia moderada**: los dos slots de prefill paralelos y el scheduler corregido permiten atender varias peticiones simultáneas manteniendo la interactividad, aunque el perfil está tuneado para "stay up", no para maximizar el pool.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de servicio de la receta, no benchmarks académicos (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor |
|---|---|
| Throughput single-stream (clase counting) | ~105 tok/s |
| Throughput single-stream (prosa) | ~35-44 tok/s |
| Throughput a 8 streams | ~420 tok/s |
| Throughput a 16 streams | ~470 tok/s |
| Prefill frío de ~350K tokens | ~85 s |
| Prefill de 400K tokens (stock chat) | 138,1 s |
| Prefill de 400K tokens (bridge v1.20.0, revertido) | 514,9 s (3,7x más lento) |
| Carga de pesos en arranque frío | ~32 s |
| Primer token para chat junto a prefill frío | unos pocos segundos |
| Memoria KV a 1M contexto | ~4,8 GiB (pool ~5,1M tokens) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **Hardware objetivo**: tres nodos NVIDIA DGX Spark con tensor parallelism 3, conectados por un triángulo RoCE de 200 Gb/s.
- **VRAM**: no se especifica la VRAM total por nodo en la información proporcionada; el modelo base tiene 552B parámetros en FP4+FP8, lo que implica cientos de GB distribuidos entre los tres nodos.
- **GPU recomendadas**: DGX Spark (la receta es específica para esta plataforma). No se documentan alternativas como A100, H100 o RTX 4090.
- **Consumer GPU**: no disponible; el despliegue documentado requiere tres DGX Spark.
- **Opciones de despliegue**: vLLM (librería declarada), con imagen Docker con digest fijado, transporte NCCL por defecto y transporte "one-shot" opcional; servidor de render y bridge OpenAI en el experimento v1.20.0.
- **Latencia y throughput**: ver tabla de benchmarks (~105 tok/s single-stream, ~420-470 tok/s a 8-16 streams, ~85 s de prefill frío de ~350K tokens, ~32 s de carga de pesos).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (MoE de ~500B parámetros con despliegue en edge). Como referencia interna, la propia receta compara dos posturas de servicio del mismo modelo (v1.19.0 stock chat frente al bridge v1.20.0 revertido: 138,1 s frente a 514,9 s en prefill de 400K tokens, y ~2,8 GiB de margen de memoria ganado en el head a costa de esa regresión).

## Limitaciones y advertencias

- **No es un modelo entrenado**: el repositorio es una receta de servicio; el modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1017` y su comportamiento depende de este.
- **Hardware muy específico**: la receta está diseñada para exactamente tres DGX Spark con RoCE de 200 Gb/s; no es portable a otras topologías sin trabajo adicional.
- **Perfil de servicio conservador**: el perfil está tuneado para mantenerse operativo e interactivo bajo carga, no para maximizar el rendimiento del pool; el throughput puede ser inferior al máximo teórico del hardware.
- **Experimento v1.20.0 revertido**: mover el front-end de chat a un worker provocó una regresión de 3,7x en prefill de prompts largos y pérdida de streaming a nivel de token; no debe adoptarse para cargas con prompts largos.
- **Riesgo de alucinación**: no se documenta en la información disponible; aplican las limitaciones generales de los modelos de lenguaje.
- **Sesgos conocidos**: no disponibles.
- **Idiomas**: no se especifican los idiomas soportados.
- **Licencia**: MIT para la receta; la licencia del modelo base no se detalla en la información proporcionada, por lo que conviene verificar la del repositorio `deepseek-ai/DeepSeek-V4.1-Flash-1017` antes de uso comercial.
- **Parsers obligatorios**: sin `--enable-auto-tool-choice`, `--tool-call-parser deepseek_v41` y `--reasoning-parser deepseek_v41`, el texto de razonamiento queda en `content`; el derender en streaming del render server no está implementado con parser (HTTP 501).
- **Crecimiento de memoria del front-end**: el API-server de chat del head crece durante sesiones de agente largas (~1,5 a 3,5 GB), lo que reduce el margen de memoria.
- **Versión documentada**: el README describe v1.19.0; las versiones v1.21.0, v1.22.0 y v1.23.0 añaden cambios (idle trim, dos slots de prefill, large-prefill boost) documentados en el changelog.

## Enlaces

- Repositorio de la receta: https://huggingface.co/trinadin/DeepSeek-V4.1-Flash-TP3-3x-DGX-Spark
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Documentación interna citada en la model card: `docs/BENCHMARKS.md#the-v1220-posture-and-what-it-moves` y `docs/ARCHITECTURE.md#transport-nccl-today-one-shot-optional` (rutas relativas al repositorio; no se proporcionan URL absolutas)
- Parches citados: `patches/ds41trim/` (ruta relativa al repositorio)
