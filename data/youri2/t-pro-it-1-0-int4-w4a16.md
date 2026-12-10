# Youri2/T-pro-it-1.0-int4-W4A16

## Resumen

T-pro-it-1.0-int4-W4A16 es una versión cuantizada a 4 bits del modelo T-pro-it-1.0 de la empresa rusa T-Bank (t-tech), publicada por el usuario independiente Youri2. La cuantización emplea el esquema W4A16 (pesos a 4 bits, activaciones a 16 bits) mediante la librería compressed-tensors y el algoritmo GPTQ, con un conjunto de calibración compuesto por aproximadamente 782.000 caracteres de prosa clásica rusa de Aleksandr Pushkin. El resultado reduce el peso del modelo de 62 GB en bf16 a 18 GB, lo que permite alojarlo en una única GPU de 32 GB de VRAM.

El modelo base es un transformer denso de tipo Qwen2 con 32.759.790.592 parámetros (unos 32,8 mil millones), especializado en ruso. La ficha del autor documenta con detalle el proceso de cuantización y las métricas de perplejidad, e incluye una corrección relevante: una publicación anterior afirmaba tener calibración pero en realidad no la aplicaba, porque la receta usaba QuantizationModifier, que en llm-compressor 0.12 opera con un pipeline sin datos y descarta silenciosamente el conjunto de calibración. La versión actual, fechada el 27 de septiembre de 2026, sí aplica GPTQModifier con calibración real.

La relevancia de esta ficha reside en dos aspectos: por un lado, ofrece un caso práctico de cuantización GPTQ con calibración específica de dominio (ruso) y una metodología de evaluación reproducible mediante perplejidad medida con vLLM; por otro, advierte de una trampa frecuente en el ecosistema de compresión de modelos, como es la diferencia entre recetas que aplican calibración y recetas que la ignoran. El modelo está pensado para tareas de resumen y reescritura de noticias en ruso en hardware de consumo o de gama profesional con una sola GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen2 (según tag `qwen2` del repo) |
| Parámetros totales | 32.759.790.592 (32,8 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int4 W4A16 (pesos 4 bits, activaciones 16 bits), GPTQ con compressed-tensors |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base T-pro-it-1.0 es un transformer denso de la familia Qwen2 con aproximadamente 32,8 mil millones de parámetros, orientado al idioma ruso. La información disponible no detalla la composición del dataset de preentrenamiento, el número de tokens, ni si se aplicaron etapas de ajuste supervisado, RLHF o DPO; estos datos corresponden a la model card del modelo original de t-tech, que no se incluye en la información proporcionada.

La innovación técnica de esta publicación es la propia cuantización. Se aplicó GPTQModifier de llm-compressor con 125 fragmentos de texto de Pushkin como conjunto de calibración, en un proceso que tardó 591 minutos. El autor documenta explícitamente que la versión anterior usaba QuantizationModifier, que en llm-compressor 0.12 ejecuta DataFreePipeline e ignora los datos de calibración, con un tiempo de compilación de aproximadamente un minuto como evidencia indirecta. La evaluación se realizó con vLLM mediante `prompt_logprobs` sobre 60 ventanas de 256 tokens (19.124 tokens en total) de Wikipedia en ruso fuera del conjunto de calibración, con resultados reproducibles entre máquinas (RTX 5090 y DGX Spark, con una diferencia del 0,02 %).

## Capacidades

- Generación de texto en ruso: el modelo está especializado en ruso y su caso de uso declarado es el resumen y la reescritura de noticias.
- Razonamiento y comprensión lectora: el autor reporta una batería de cien tareas con verificación automática, superada al 100 % por ambas compilaciones (con y sin calibración) a temperatura 0.
- Generación de texto numérico y morfológicamente correcto: se mencionan "numerales incorrectos" (3 frente a 2) como métrica cualitativa, lo que sugiere evaluación de la corrección gramatical de numerales en ruso.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al ruso según los metadatos del repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Resumen de noticias en ruso: el modelo se compiló específicamente para el proyecto TruckerNews, un digesto de voz que resume noticias en ruso; con 32,8 mil millones de parámetros y cuantización int4, cabe en una GPU de 32 GB y permite generar resúmenes de artículos periodísticos con calidad cercana al modelo en bf16 (2,06 % de aumento de perplejidad).
- Generación de guiones para síntesis de voz: el flujo de TruckerNews implica transformar noticias en texto hablado; el modelo puede reescribir y adaptar el registro del texto antes de pasarlo a un motor TTS, manteniendo coherencia en párrafos largos.
- Despliegue en hardware de gama profesional con una sola GPU: al ocupar 18 GB, el modelo se puede servir en una RTX 5090 (32 GB), una A100 de 40 GB o una DGX Spark, lo que reduce costes frente a la versión bf16 de 62 GB.
- Procesamiento por lotes de corpus rusos: la cuantización W4A16 con compressed-tensors es compatible con vLLM, lo que permite procesar grandes volúmenes de texto ruso con mayor throughput que la versión bf16.
- Evaluación de técnicas de cuantización: la ficha y la model card sirven como referencia metodológica para comparar recetas GPTQ con y sin calibración, con métricas de perplejidad reproducibles y una advertencia sobre QuantizationModifier.
- Prototipado de asistentes conversacionales en ruso: para equipos que necesitan un modelo de 32B en ruso con licencia Apache 2.0 y sin restricciones de uso comercial, esta compilación permite iterar en una sola GPU sin depender de infraestructura multinodo.

## Benchmarks y rendimiento

La información proporcionada incluye únicamente métricas de perplejidad y una prueba de cien tareas con verificación automática. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Métrica | bf16 original | int4 + Pushkin (GPTQ) | int4 sin calibración |
|---|---|---|---|
| Tamaño | 62 GB | 18 GB | 18 GB |
| Perplejidad (Wikipedia rusa, 19.124 tokens, ventana 256) | 4,1584 | 4,2439 (+2,06 %) | 4,3468 (+4,53 %) |
| Tareas con verificación automática (100, temperatura 0) | No disponible | 100/100 | 100/100 |
| Numerales incorrectos (sobre 100 tareas) | No disponible | 2 | 3 |

La calibración recupera el 54 % de la pérdida de perplejidad causada por la cuantización. El autor advierte que los valores 3,64 y 3,83 de la model card anterior no son comparables, porque usan otro texto, otra ventana y otro método de medición.

## Requisitos de hardware

- VRAM estimada para inferencia: 18 GB de pesos en int4 W4A16, más overhead de activaciones y caché KV; el autor indica que cabe en una GPU de 32 GB.
- GPU recomendadas: RTX 5090 (32 GB), A100 de 40 GB, DGX Spark; el autor verificó el funcionamiento en RTX 5090 y DGX Spark.
- GPU de consumo: sí, en tarjetas con al menos 24-32 GB de VRAM (RTX 4090, RTX 5090). No cabe en GPUs de 16 GB o menos con esta cuantización.
- Opciones de despliegue: vLLM (utilizado por el autor para medir perplejidad mediante `prompt_logprobs`); compatibilidad con llama.cpp, Ollama o TGI no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-pro-it-1.0-int4-W4A16 (esta ficha) | 32,8 B | No disponible | int4 W4A16 GPTQ con calibración rusa | Apache 2.0 | Hugging Face |
| T-pro-it-1.0 (base, bf16) | 32,8 B | No disponible | bf16 | Apache 2.0 | Hugging Face (t-tech) |
| Versión int4 sin calibración (retirada) | 32,8 B | No disponible | int4 W4A16 sin calibración efectiva | Apache 2.0 | Retirada por el autor |

No se dispone de información sobre otros modelos comparables de la misma categoría (32B especializados en ruso) en la documentación proporcionada.

## Limitaciones y advertencias

- Especialización monolingüe: el modelo está entrenado y calibrado para ruso; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Pérdida por cuantización: la perplejidad aumenta un 2,06 % respecto a bf16 incluso con calibración; en tareas sensibles a matices léxicos o numéricos puede haber degradación no capturada por la prueba de cien tareas.
- Evaluación insuficiente: el propio autor reconoce que la batería de cien tareas es demasiado fácil y no distingue entre compilaciones; no hay benchmarks estándar publicados.
- Riesgo de alucinación: no evaluado en la información disponible; es un riesgo inherente a los modelos generativos de este tamaño.
- Sesgos: no documentados; el corpus de calibración es prosa clásica rusa del siglo XIX, lo que puede introducir un sesgo de registro literario en la generación.
- Contexto: la longitud máxima de contexto no se especifica en la información disponible, lo que impide planificar despliegues con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base T-pro-it-1.0 en su repositorio original, ya que esta ficha solo cubre la compilación cuantizada.
- Mantenimiento: el repositorio tiene 10 descargas y 0 likes, y ya ha sufrido una corrección por una calibración no aplicada; la fiabilidad del publicador debe contrastarse antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/Youri2/T-pro-it-1.0-int4-W4A16
- Modelo base T-pro-it-1.0: https://huggingface.co/t-tech/T-pro-it-1.0
- Proyecto TruckerNews: https://github.com/Youri2026/TruckerNews
