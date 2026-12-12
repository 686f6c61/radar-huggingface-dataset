# Xylolabs/Ling-3.0-tiny-MLX-3bit

## Resumen

Ling-3.0-tiny-MLX-3bit es una cuantización a 3 bits del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería MLX. El modelo base es un MoE híbrido de razonamiento con 7.900 millones de parámetros totales y solo 1.300 millones activos por token, diseñado por inclusionAI para despliegue local y en el borde con un coste de inferencia reducido. Esta versión concreta emplea una técnica de cuantización propia (Full-Hessian Block-OBS de dos pasadas combinada con GPTQ intra-bloque) que comprime los pesos hasta 4,06 GB manteniendo las proyecciones MLA críticas en BF16 sin pérdida.

La relevancia de esta ficha radica en que ofrece un punto de entrada práctico para ejecutar un modelo de razonamiento con capacidades agénticas en hardware de consumo Apple, algo poco habitual en modelos de esta categoría. El modelo base integra una arquitectura híbrida lineal con atención KDA y MLA en proporción 3:1, lo que le permite manejar contextos largos con menor coste computacional que un transformer denso equivalente.

La cuantización a 3 bits introduce una degradación medible pero acotada: la divergencia KL frente a la referencia BF16 se sitúa en 0,189 en WikiText-2 y el acuerdo top-1 baja al 81,98 %, frente al 95,44 % de la versión de 8 bits del mismo autor. Es, por tanto, una opción orientada a entornos con memoria limitada donde prima el ahorro de espacio sobre la fidelidad máxima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con atención lineal: 3 capas KDA + 1 capa MLA por bloque de 4, FFN MoE disperso con 128 expertos enrutados |
| Parametros totales | 7.893.392.800 (7,9B) |
| Parametros activos | 1,3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (esta versión); el modelo base ofrece BF16, FP8 e INT4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny emplea una arquitectura híbrida lineal que alterna capas de Kimi Delta Attention (KDA) y Multi-Head Latent Attention (MLA) en una proporción 3:1 dentro de cada bloque de cuatro capas. La FFN es un MoE disperso con 128 expertos enrutados, de los que se activan 8 por token más un experto compartido, lo que mantiene el coste computacional cerca de un modelo de 1,3B pese a almacenar 7,9B de parámetros. Esta combinación busca equilibrar modelado de contexto largo, eficiencia de parámetros y coste de cómputo.

Sobre el entrenamiento del modelo base no se proporcionan detalles en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO). La model card sí menciona razonamiento híbrido nativo con modo de pensamiento configurable por petición mediante el parámetro `enable_thinking`. La versión aquí descrita es una cuantización de Xylolabs que aplica Full-Hessian Block-OBS de dos pasadas con reconstrucción por bloques y GPTQ intra-bloque; las proyecciones `embed_q` y `unembed_out` de MLA y las normas/convoluciones se mantienen en BF16/FP32 sin pérdida para compatibilidad con `mlx-lm` estándar, mientras que las proyecciones de los 23 switch_mlp se cuantizan a 3 bits afines con group_size=64.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento híbrido: respuestas rápidas o razonamiento multi-paso, con modo de pensamiento activable por petición mediante `enable_thinking`.
- Capacidades agénticas y de seguimiento de instrucciones.
- Razonamiento matemático y científico.
- Generación y razonamiento sobre código.
- Soporte de tool calling / function calling (heredado del modelo base, según sus capacidades agénticas declaradas).
- Capacidades multilingües: no especificadas en la información disponible.
- Ejecución nativa en Apple Silicon vía MLX.

## Casos de uso

- Asistente de razonamiento en local sobre MacBook o Mac mini: el modelo base está validado en Apple Silicon y esta cuantización de 3 bits reduce el peso a 4,06 GB, lo que permite mantenerlo residente en memoria unificada de equipos de consumo y usarlo como asistente personal sin conexión.
- Automatización agéntica de tareas multi-paso: gracias a su soporte de razonamiento multi-paso y tool calling, puede orquestar flujos que consultan herramientas externas y encadenan decisiones, con el modo de pensamiento activado solo cuando la tarea lo requiere.
- Asistencia de programación en el editor: el modelo cubre razonamiento sobre código y puede integrarse en extensiones locales que generan, explican o revisan fragmentos sin enviar datos a la nube.
- Resolución de problemas matemáticos y científicos en entornos educativos o de investigación con requisitos de privacidad, aprovechando el modo de razonamiento para descomponer el problema.
- Prototipado rápido de aplicaciones conversacionales en macOS: al ejecutarse con `mlx_lm.generate` y ser compatible con `mlx-lm` estándar, sirve para validar prompts y flujos antes de desplegar una versión de mayor precisión (4, 6 u 8 bits del mismo autor).
- Procesamiento de documentos largos en el borde: la arquitectura híbrida KDA-MLA del modelo base está pensada para contexto largo con coste reducido, lo que lo hace adecuado para resumir o extraer información de textos extensos en un portátil.
- Despliegue en hardware con memoria muy limitada: cuando el presupuesto de memoria es el factor crítico, esta variante de 3 bits (4,06 GB) permite ejecutar el modelo donde las versiones de 4, 6 u 8 bits no cabrían.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización medidas en `mlx-lm 0.32.2` frente a la referencia BF16 exacta (control self-KL de 0,000000), sobre WikiText-2 (80x512), chat en texto plano (37x512) y prosa reservada (40x512). La comprobación de respuestas usa decodificación greedy con referencia BF16 de 6/7.

| Cuantización | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3 bits (esta versión) | 4,062 | 0,189333 | 81,98 % | 0,090432 | 87,89 % | 0,130691 | 83,74 % | 6/7 |
| MLX 8 bits | 8,868 | 0,011073 | 95,44 % | 0,005724 | 96,97 % | 0,008039 | 95,87 % | 6/7 |
| MLX 6 bits | 6,607 | 0,016817 | 94,14 % | 0,008599 | 96,29 % | 0,012662 | 94,72 % | 6/7 |
| MLX 4 bits | 5,521 | 0,061203 | 89,65 % | 0,027711 | 93,25 % | 0,038613 | 90,60 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta cuantización.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 4,1 GB y el fichero de pesos de 3 bits pesa 4,062 GB; se requiere memoria unificada suficiente para pesos más caché KV y activaciones.
- El modelo base reporta aproximadamente 8,34 GiB de memoria pico con contexto de 8K en FP8.
- GPU recomendadas: Apple Silicon (validado en MacBook con M4 Pro y Mac mini); el modelo base también se validó en NVIDIA DGX Spark.
- Cabe en GPU de consumo Apple con memoria unificada; para GPUs NVIDIA de consumo no hay validación de esta variante MLX, que está pensada para el stack MLX de Apple.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`); no es compatible directamente con vLLM, llama.cpp, Ollama o TGI al estar en formato MLX.
- Rendimiento del modelo base en FP8: aproximadamente 100-105 tokens/s en DGX Spark y 86-90 tokens/s en MacBook con M4 Pro; no se dispone de cifras de throughput específicas para esta cuantización de 3 bits.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.0-tiny-MLX-3bit (esta versión) | 7,9B / 1,3B | no disponible | MIT | safetensors MLX | 4,06 GB, top-1 WikiText-2 81,98 % |
| Ling-3.0-tiny-MLX-4bit | 7,9B / 1,3B | no disponible | MIT | safetensors MLX | 5,52 GB, top-1 89,65 % |
| Ling-3.0-tiny-MLX-6bit | 7,9B / 1,3B | no disponible | MIT | safetensors MLX | 6,61 GB, top-1 94,14 % |
| Ling-3.0-tiny-MLX-8bit | 7,9B / 1,3B | no disponible | MIT | safetensors MLX | 8,87 GB, top-1 95,44 % |

Las cuatro variantes comparten arquitectura y licencia; la elección depende del equilibrio entre memoria disponible y fidelidad. No se dispone de datos de benchmarks de tareas para comparar con modelos de otros autores de la misma categoría.

## Limitaciones y advertencias

- La cuantización a 3 bits degrada la fidelidad de forma notable: la divergencia KL en WikiText-2 (0,189) es más de diez veces superior a la de 8 bits (0,011) y el acuerdo top-1 cae al 81,98 %.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de factualidad en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados no especificados; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Longitud de contexto no disponible en la información proporcionada.
- Restricciones de licencia: MIT, permite uso comercial, pero se recomienda revisar los términos del modelo base inclusionAI/Ling-3.0-tiny del que deriva.
- Dependencia del stack MLX: no es portable a vLLM, llama.cpp u otros runners sin reconversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.
- Las proyecciones MLA críticas se mantienen en BF16, por lo que el ahorro de memoria respecto a 4 bits es menor de lo que sugeriría la reducción nominal de bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Versión MLX 8 bits: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Versión MLX 6 bits: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-6bit
- Versión MLX 4 bits: https://hughesface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Organización inclusionAI en ModelScope: https://modelscope.cn/organization/inclusionAI
- Demo en OpenRouter: https://openrouter.ai/inclusionai/ling-3.0-tiny:free
