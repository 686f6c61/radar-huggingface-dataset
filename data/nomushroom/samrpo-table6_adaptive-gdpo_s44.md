# noMushroom/samrpo-table6_adaptive-gdpo_s44

## Resumen

samrpo-table6_adaptive-gdpo_s44 es un checkpoint de investigación publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (un marco de aprendizaje por refuerzo con múltiples recompensas). Se construye sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un modelo denso de 7.615.616.512 parámetros (7,6 mil millones) con arquitectura Qwen2, y aplica sobre él un ajuste fino mediante GDPO (una variante de optimización de política) orientado a razonamiento matemático.

El modelo no es un lanzamiento de producto, sino un artefacto reproducible de un estudio: corresponde a la configuración "adaptive reasoning" de la Tabla 6 del artículo asociado, con semilla 44, en la que la recompensa combina corrección de la respuesta con una penalización cuadrática de longitud entre 1024 y 2048 tokens. El entrenamiento se realizó durante una época (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un límite de 4096 tokens de respuesta.

Su relevancia es metodológica más que de producto: sirve para reproducir y auditar los resultados del estudio SA-MRPO en tareas de matemáticas (AIME24, AMC23, MATH500, Minerva) y como punto de partida para quien quiera experimentar con recompensas multiobjetivo sobre modelos de razonamiento destilados. El repositorio pesa 30,5 GB y los pesos se distribuyen en float32, lo que explica el tamaño desproporcionado respecto a los 7,6 mil millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen2 (heredada de DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2 soporta contextos largos, pero el autor no lo especifica) |
| Tipos de cuantizacion | No se publican cuantizaciones oficiales; los pesos estan en float32 y son convertibles a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | No disponible (el modelo base esta orientado principalmente a ingles y chino) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso decoder-only de la familia Qwen2, heredada íntegramente del modelo DeepSeek-R1-Distill-Qwen-7B. No se modifica la topología: el ajuste se aplica sobre los pesos existentes mediante aprendizaje por refuerzo. El modelo base es a su vez un destilado de DeepSeek-R1 sobre Qwen2-7B, por lo que incorpora el estilo de razonamiento con cadenas de pensamiento largas (etiquetas think) propio de R1.

El entrenamiento consiste en una época de GDPO (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas muestreadas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de generación de 4096 tokens. La innovación central es la función de recompensa: en la configuración "adaptive" se combina una recompensa de corrección con una recompensa cuadrática de longitud acotada al intervalo (L_min, L_max) = (1024, 2048) tokens, lo que incentiva respuestas de razonamiento de longitud controlada en lugar de cadenas arbitrariamente largas. El checkpoint corresponde a la semilla 44 y se referencia en las Tablas 4 y 6 y en las Figuras 2-3 del artículo asociado.

## Capacidades

- Generación de texto y razonamiento matemático multi-paso, con cadenas de pensamiento (etiquetas think) heredadas del destilado de DeepSeek-R1.
- Resolución de problemas de competición (AIME, AMC, MATH, Minerva) con respuestas de longitud moderada gracias a la recompensa de longitud adaptativa.
- Generación de código y matemáticas aplicadas, como capacidad heredada del modelo base, aunque no es el foco del ajuste.
- Conversación multi-turno (etiqueta conversational en el repo), aunque el entrenamiento RL se centró en matemáticas.
- No se documenta soporte de tool calling ni function calling en la información proporcionada.
- No se documenta modo de agentes ni multi-step tool use más allá del razonamiento interno.
- Capacidades multilingües: no especificadas por el autor; el modelo base está orientado a inglés y chino.
- No dispone de visión ni audio.

## Casos de uso

- Reproducción de experimentos de RL: cargar el checkpoint con `samrpo.evaluate` o con Transformers para verificar las cifras de la Tabla 6 del artículo y comparar variantes de recompensa (corrección sola frente a corrección + longitud).
- Investigación en recompensas multiobjetivo: usar este checkpoint como línea base para estudiar cómo la penalización cuadrática de longitud entre 1024 y 2048 tokens afecta a la precisión y a la verbosidad en MATH500 o AIME24.
- Tutoría matemática con respuestas acotadas: el modelo produce respuestas de unos 400-580 tokens de media, adecuadas para interfaces donde se quiere razonamiento visible sin cadenas excesivamente largas.
- Generación de soluciones paso a paso para datasets de entrenamiento: sirve para sintetizar trazas de razonamiento con longitud controlada que luego se filtran por corrección.
- Evaluación comparativa de destilados de R1: permite medir el efecto del ajuste RL sobre un destilado de 7B en benchmarks de competición, con un coste de inferencia moderado.
- Prototipado de pipelines de verificación matemática: integrar el modelo como generador de candidatos y un verificador simbólico como filtro, aprovechando que el modelo emite cadenas de pensamiento estructuradas.
- Estudio de estabilidad entre semillas: al existir checkpoints con distintas semillas (esta es la 44), se puede analizar la varianza de resultados del método GDPO.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificación greedy y límite de 4096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 23,33 | 581 |
| AMC23 | 83 | 50,60 | 526 |
| MATH500 | 500 | 69,40 | 407 |
| Minerva | 272 | 25,74 | 399 |
| Media | — | 42,27 | 478 |

No se proporcionan comparaciones directas con otros modelos en la información disponible; estas cifras deben interpretarse como resultados de un checkpoint de investigación con una sola semilla y una sola época de entrenamiento.

## Requisitos de hardware

- VRAM en float32: aproximadamente 30,5 GB solo para pesos, más overhead de activaciones; requiere GPU de 40 GB o superior (A100 40GB/80GB, H100).
- VRAM en bfloat16: unos 15,3 GB de pesos; cabe en una RTX 4090 (24 GB) o L40S con margen para el contexto.
- VRAM en cuantización de 8 bits: unos 8 GB; en 4 bits (GPTQ/AWQ/GGUF Q4): unos 4-5 GB, viable en RTX 3060 12GB, RTX 4060 Ti 16GB o incluso GPUs de 8 GB con contexto reducido.
- Despliegue: Transformers con `device_map="auto"`, vLLM o TGI para serving en fp16/bf16; llama.cpp u Ollama si se convierte a GGUF; el repo incluye la etiqueta text-generation-inference y endpoints_compatible.
- Throughput y latencia: no disponibles; al ser un modelo de 7B con generación de cadenas de razonamiento de ~400-600 tokens, la latencia dominará por el número de tokens generados más que por el tamaño del modelo.
- El repositorio de 30,5 GB implica descarga y almacenamiento considerables; conviene convertir a bf16 o cuantizar antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-gdpo_s44 | 7,6B | No disponible | RL multi-recompensa sobre destilado R1 | MIT | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B | 128K (según model card del base) | Destilado de razonamiento de R1 | MIT | Hugging Face, ampliamente usado |
| Qwen2.5-Math-7B | 7,6B | 4K-32K según variante | Especializado en matemáticas | Apache 2.0 (verificar) | Hugging Face |
| DeepSeek-R1-Distill-Llama-8B | 8B | 128K | Destilado de razonamiento de R1 sobre Llama 3 | MIT | Hugging Face |

La comparación de rendimiento frente a estos modelos no está disponible en la información proporcionada; las cifras del checkpoint (media 42,27% en los cuatro benchmarks) no vienen acompañadas de una tabla comparativa con el modelo base ni con alternativas.

## Limitaciones y advertencias

- Checkpoint de investigación con una sola semilla y una época de entrenamiento: la varianza entre ejecuciones puede ser significativa y no se reporta intervalo de confianza.
- Rendimiento moderado en benchmarks de competición (23,33% en AIME24, 25,74% en Minerva); no es adecuado como sistema de referencia para producción matemática de alta exigencia.
- Riesgo de alucinación inherente a los modelos de razonamiento destilados: las cadenas de pensamiento pueden contener pasos plausibles pero incorrectos.
- La recompensa de longitud puede inducir respuestas truncadas o excesivamente concisas en problemas que requieren razonamiento largo; el límite de 4096 tokens durante el entrenamiento acota el comportamiento aprendido.
- Idiomas soportados no documentados; el uso en castellano no está validado y probablemente degrade la calidad frente al inglés.
- No se documenta soporte de tool calling, agentes ni function calling; no debe asumirse en integraciones.
- Pesos en float32 (30,5 GB): el despliegue requiere conversión previa a bf16 o cuantización; no hay cuantizaciones oficiales publicadas.
- Licencia MIT declarada tanto para el base como para los pesos, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base original y de los datos DeepScaleR-Preview.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento conocido; el autor no garantiza soporte.
- El nombre del repositorio y la configuración hacen referencia a tablas y figuras de un artículo cuyo enlace no se incluye en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-gdpo_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuración de entrenamiento citada: `samrpo/configs/table6_adaptive.yaml` (en el release de código del autor, sin URL pública en la información disponible)
- Artículo, blog o repositorio del método SA-MRPO: no disponible en la información proporcionada
