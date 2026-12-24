# willyb23/Cascade-3-30B-A3B-NVFP4-MXFP8

## Resumen

Cascade-3-30B-A3B-NVFP4-MXFP8 es una cuantificación mixta del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, publicada por el usuario willyb23 en Hugging Face. El modelo base es un Mixture-of-Experts (MoE) orientado a coding agéntico, tool use y razonamiento, con arquitectura híbrida Mamba2 + atención. Esta build reduce el peso de 63 GB a 19,3 GB mediante NVFP4 en los expertos enrutados y MXFP8 en las capas densas, manteniendo los tensores de atención, router, embeddings y normas en BF16 sin cambios.

El objetivo es doble: por un lado, hacer que el modelo quepa en una única GPU de consumo NVIDIA Blackwell (RTX 5090 de 32 GB) y en estaciones DGX Spark; por otro, acelerar la inferencia. Según las mediciones del autor, pasa de no caber en una RTX 5090 a generar 387 tok/s con una petición, y en una DGX Spark sube de 29 tok/s a 72 tok/s. Los benchmarks reportados se mantienen dentro del margen estadístico de ruido: GSM8K 95,2% idéntico, MMLU-Pro 71,3% frente a 71,7%, y tareas de agente de código 84% frente a 85%.

Es relevante ahora porque permite desplegar en local un modelo de 30B con expertos en FP4 sobre hardware Blackwell, usando vLLM con backends específicos (b12x para MoE, flashinfer para Mamba) y una ventana de contexto de hasta 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Mamba2 + atención (nemotron_h), mixture-of-experts |
| Parametros totales | 30B (según nomenclatura del modelo base 30B-A3B; recuento sin verificar) |
| Parametros activos | ~3B (según nomenclatura A3B; no confirmado en la ficha) |
| Longitud de contexto | 262.144 tokens (configurado en los comandos del autor; el modelo base soporta ventanas de 31K y 104K según benchmarks) |
| Tipos de cuantizacion | NVFP4 (4 bits, solo pesos) en expertos enrutados; MXFP8 (8 bits) en proyecciones Mamba, expertos compartidos y capa de salida; BF16 sin cambios en atención, router, embeddings y normas |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (modelo base: license other) |
| Formato de pesos | safetensors (repo de 19,3 GB) |

## Arquitectura y entrenamiento

El modelo base Nemotron-Labs-Cascade-3-30B-A3B emplea una arquitectura híbrida que combina capas Mamba2 con mecanismos de atención y un bloque de mixture-of-experts con 128 expertos por capa, de los cuales 6 se activan por token. Esta build conserva íntegramente la arquitectura y solo aplica cuantización post-entrenamiento: los expertos enrutados, que representan el 93% de los pesos, se comprimen a NVFP4 con escalas por bloque de 16 pesos elegidas por mínima suma de error cuadrático; las proyecciones Mamba, expertos compartidos y capa de salida pasan a MXFP8 escalando las entradas en tiempo de ejecución. El resto de tensores se mantiene idéntico bit a bit al modelo original.

La cuantización no necesitó datos de calibración. Según el autor, tras el proceso se leyeron y compararon todos los tensores con los originales: 5.888 matrices en 4 bits, 93 en 8 bits y otros 262 tensores idénticos. El principal acierto técnico es cuantizar también las capas densas a 8 bits en lugar de limitarse a los expertos, lo que reduce la lectura por token de 6,4 GB (original) y 4,5 GB (solo expertos en 4 bits) a 2,8 GB. No se dispone de información detallada sobre los datos de entrenamiento del modelo base, número de tokens, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento con modo thinking (activado por defecto; el autor recomienda mantenerlo activo).
- Coding agéntico: tareas de lectura de módulos, corrección de código y ejecución de tests dentro de un repositorio (38.000 tokens de contexto por agente en las pruebas).
- Tool calling y function calling, con soporte de parser `qwen3_coder` y razonamiento `nemotron_v3` en vLLM.
- Razonamiento aritmético verificada al 95,2% en GSM8K.
- Manejo de contextos largos: el autor reporta la lectura de un prompt de 242.000 tokens en 23 segundos en una RTX 5090, y pruebas de búsqueda exacta en prompts de 31K y 104K tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Servidor compatible con la API OpenAI al desplegarse con vLLM.

## Casos de uso

- Coding agéntico local en hardware de consumo: con 19,3 GB de pesos cabe en una RTX 5090 de 32 GB y permite ejecutar agentes que clonan un repositorio, leen un módulo, aplican una corrección y corren los tests, con thinking activado y 288 tok/s por agente según el autor.
- Asistente de programación en estaciones de trabajo con DGX Spark: el modelo sube de 29 tok/s a 72 tok/s en una sola unidad y escala a 1.085 tok/s agregados con cuatro DGX Spark y 32 peticiones concurrentes.
- Atención al cliente automatizada multi-turno: la ventana de 262.144 tokens (configurada en los comandos del autor) permite mantener historiales extensos y usar prefijos cacheados con `--enable-prefix-caching` para reducir costes en conversaciones repetidas.
- Análisis de documentos largos: la capacidad medida de búsqueda exacta en prompts de 31K y 104K tokens y la lectura de 242K tokens en 23 segundos lo hacen adecuado para tareas de extracción y QA sobre documentos extensos.
- Servidor de inferencia autoalojado con API compatible OpenAI: el autor proporciona un Dockerfile para una imagen vLLM de nightly con soporte Blackwell y parámetros concretos para RTX 5090, RTX PRO 6000 y DGX Spark.
- Automatización de pipelines CI/CD con agentes: al soportar tool calling y modo razonamiento, puede integrarse como paso de revisión de código o generación de parches dentro de un flujo de integración continua, desplegado en una RTX PRO 6000 o en un servidor con dos de ellas (730 tok/s agregados con seis agentes).
- Prototipado de investigación en NLP local: permite experimentar con un MoE de 30B en una sola GPU de consumo sin depender de API externas ni de clústeres, manteniendo métricas cercanas al modelo original (GSM8K idéntico, MMLU-Pro dentro del margen estadístico).

## Benchmarks y rendimiento

Accuracy (temperature 0, thinking activado, mismas preguntas que el original):

| Benchmark | Original NVIDIA | Esta build |
|---|---|---|
| GSM8K (1.319 preguntas) | 95,2% | 95,2% (1.256 aciertos en cada uno) |
| MMLU-Pro (3.000 preguntas) | 71,7% | 71,3% (p = 0,61, dentro del azar) |
| Búsqueda exacta en prompts de 31K y 104K (260 preguntas, dos pasadas) | 83,7% | 81,5% (dentro del azar) |
| Tareas de agente de código resueltas | 17 de 20 (85%) | 83 de 99 (84%) |

Throughput (sin modelo draft, prompts de ~2.000 tokens, 512 tokens de salida, temperature 1.0, top_p 0.95):

| Setup | 1 petición | 8 peticiones | 32 peticiones | Original (1/8/32) |
|---|---|---|---|---|
| RTX 5090 | 387 tok/s | 1.261 tok/s | 2.239 tok/s | no cabe |
| 1x RTX PRO 6000 | 380 tok/s | 1.268 tok/s | 2.286 tok/s | 190 / 526 / 997 |
| 2x RTX PRO 6000 | 447 tok/s | 1.796 tok/s | 3.271 tok/s | no medido |
| 1x DGX Spark | 72 tok/s | 224 tok/s | 400 tok/s | 29 / 82 / 155 |
| 4x DGX Spark | 195 tok/s | 644 tok/s | 1.085 tok/s | 76 / 238 / 463 |

Como agente de código (38.000 tokens de repo por agente, thinking activado): RTX 5090 288 tok/s con un agente y 587 tok/s con seis; RTX PRO 6000 228 y 553; dos RTX PRO 6000 265 y 730; cuatro DGX Spark 157 y 323; una DGX Spark 62 tok/s con un agente y 91 tok/s con cuatro.

## Requisitos de hardware

- VRAM: el repo ocupa 19,3 GB, por lo que cabe en GPUs de 32 GB. La configuración del autor para RTX 5090 limita `--gpu-memory-utilization` y reserva `--kv-cache-memory-bytes 5368709120` (5 GB de KV cache); para DGX Spark usa `--kv-cache-memory-bytes 17179869184` (16 GB).
- GPU soportadas: exclusivamente NVIDIA Blackwell según el autor (RTX 5090, RTX PRO 6000, DGX Spark). El modelo base sin cuantizar necesita 63 GB y no cabe en una RTX 5090.
- Consumer GPU: sí, cabe en una RTX 5090 de 32 GB.
- Despliegue: vLLM (nightly con los backends `b12x` para MoE y `flashinfer` para Mamba, más `--use-replayssm`). No se mencionan llama.cpp, Ollama ni TGI.
- Throughput y latencia: 387 tok/s en RTX 5090 con una petición; lectura de un prompt de 242K tokens en 23 s; 2.286 tok/s agregados en RTX PRO 6000 con 32 peticiones.
- Advertencia: las cifras se midieron con un nightly de vLLM más pull requests abiertos; el autor publica un Dockerfile en su repo Mistral-5-Nano-95B para reproducir el entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K / MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cascade-3-30B-A3B (NVIDIA, original BF16) | 30B (A3B), expertos BF16 | hasta 104K en pruebas del autor | 95,2% / 71,7% | openmdw-1.1 | https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B |
| Este build (NVFP4 + MXFP8) | 30B (A3B), pesos ~19,3 GB | 262.144 tokens configurados | 95,2% / 71,3% | openmdw-1.1 | https://huggingface.co/willyb23/Cascade-3-30B-A3B-NVFP4-MXFP8 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otras builds ni de modelos de la misma categoría para comparar más allá del original.

## Limitaciones y advertencias

- Requiere GPU NVIDIA Blackwell: no funciona en Ampere, Ada ni Hopper según el autor. Esto limita su uso fuera de RTX 5090, RTX PRO 6000 y DGX Spark.
- Dependencia de vLLM nightly y pull requests abiertos: el despliegue establece backends concretos (`--moe-backend b12x`, `--mamba-backend flashinfer`) que pueden cambiar en versiones estables.
- Riesgo de alucinación: como todo modelo de lenguajes, no hay métrica de alucinación publicada; en búsqueda exacta en prompts largos pierde 2,2 puntos (81,5% frente a 83,7%), aunque el autor la considera dentro del margen estadístico.
- Idiomas: la ficha no lista idiomas soportados; conviene validar el rendimiento en castellano antes de producción.
- Licencia: openmdw-1.1 con etiqueta license:other; el usuario debe revisar los términos exactos del fichero LICENSE, especialmente para uso comercial en productos derivados.
- Recuento de parámetros sin verificar: el autor advierte de que no debe inferirse el tamaño de pesos ni la VRAM a partir de ese contador.
- El modo thinking está activado por defecto y el autor recomienda mantenerlo; desactivarlo puede degradar la fiabilidad.
- Sensibilidad a la configuración de motor: el autor indica que buena parte de la ganancia en RTX PRO 6000 depende de dos ajustes de vLLM (unos 10% adicional).
