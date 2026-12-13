# noMushroom/samrpo-table6_adaptive-saw_s45

## Resumen

samrpo-table6_adaptive-saw_s45 es un checkpoint de investigacion publicado por el usuario noMushroom en Hugging Face, resultado de experimentos de aprendizaje por refuerzo con multiples recompensas (SA-MRPO, segun las etiquetas del repositorio). El modelo parte de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7.615.616.512 parametros derivado de la familia Qwen2, y se ha afinado para razonamiento matematico con un esquema de recompensa adaptativo que combina correccion y una penalizacion cuadratica de longitud con cotas de 1024 a 2048 tokens.

El interes del checkpoint es metodologico: no se presenta como un modelo de produccion, sino como evidencia reproducible de un experimento concreto (semilla 45, una epoca, 149 pasos) sobre el dataset DeepScaleR-Preview. El autor lo vincula a las tablas 6 y 4 y a las figuras 2-3 de una publicacion sobre SA-MRPO, y publica evaluaciones externas en AIME24, AMC23, MATH500 y Minerva con decodificacion greedy.

La relevancia actual es acotada pero clara para investigadores en RL para LLM: permite inspeccionar el efecto de una recompensa de longitud adaptativa sobre el comportamiento de razonamiento de un modelo de 7B, con pesos en float32 y licencia MIT. No hay datos de adopcion (0 descargas, 0 likes) ni de idiomas soportados declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, derivado de DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (limite de respuesta en entrenamiento y evaluacion: 4096 tokens) |
| Tipos de cuantizacion | no disponible; el repositorio contiene pesos en float32 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base DeepSeek-R1-Distill-Qwen-7B, un transformer denso de tipo decoder-only de la familia Qwen2 con 7,6 mil millones de parametros. El checkpoint no introduce cambios estructurales: el trabajo se concentra en el post-entrenamiento por refuerzo. Los pesos se publican en float32, lo que explica el tamano del repositorio (30,5 GB) muy por encima de lo habitual para un modelo de este tamano en bf16.

El entrenamiento consistio en una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de respuesta de 4096 tokens. El metodo SAW (segun la model card) aplica un esquema de recompensa adaptativo: recompensa por correccion mas una recompensa cuadratica de longitud con intervalo objetivo (L_min, L_max) = (1024, 2048) tokens. La configuracion exacta esta en el lanzamiento de codigo del autor, en `samrpo/configs/table6_adaptive.yaml`. No se detalla en la informacion disponible la composicion completa del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, heredado del modelo base destilado de DeepSeek-R1.
- Resolucion de problemas de competicion (AIME, AMC, MATH, Minerva) con cadenas de razonamiento de longitud variable.
- Control implicito de la longitud de respuesta gracias a la recompensa de longitud adaptativa del entrenamiento, con objetivo de 1024 a 2048 tokens.
- Generacion conversacional (etiqueta `conversational` en el repositorio).
- Compatibilidad con text-generation-inference y endpoints compatibles, segun las etiquetas del repositorio.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking explicito mas alla del razonamiento textual del modelo base.

## Casos de uso

- Investigacion en RL para LLM: reproducir el experimento SA-MRPO con la semilla 45 y la configuracion `table6_adaptive.yaml` para contrastar los resultados de las tablas 6 y 4 del trabajo del autor.
- Estudio del sesgo de longitud en razonamiento: comparar las longitudes medias de respuesta (807 tokens de media en la evaluacion externa) frente a checkpoints con otras recompensas de longitud para medir si el modelo razona de forma mas concisa sin perder precision.
- Evaluacion de destilados de R1 en matematicas: usar el checkpoint como linea base afinada para medir ganancias o perdidas frente al DeepSeek-R1-Distill-Qwen-7B original en MATH500 o AMC23.
- Analisis de robustez en decodificacion greedy: el autor publica resultados con greedy y limite de 4096 tokens, lo que permite replicar exactamente el protocolo en pipelines de evaluacion propios.
- Docencia y formacion: servir como ejemplo practico de como una recompensa multiobjetivo modifica el comportamiento de un modelo de 7B, con pesos y configuracion disponibles.
- Base para experimentos derivados: al estar bajo licencia MIT y en safetensors, se puede partir de este checkpoint para nuevos ciclos de RL o para comparaciones controladas de hiperparametros.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificacion greedy y limite de 4096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 26,67 | 1336 |
| AMC23 | 83 | 60,24 | 826 |
| MATH500 | 500 | 74,20 | 569 |
| Minerva | 272 | 27,21 | 499 |
| Media | | 47,08 | 807 |

No se han publicado en la informacion disponible resultados comparativos frente a otros checkpoints de la misma familia ni frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere GPU de 40 GB o superior (A100 40 GB, A100 80 GB, H100).
- En bf16 o fp16, los pesos ocuparian unos 15,2 GB, lo que permite ejecucion en una RTX 4090 (24 GB) o A6000 (48 GB) con margen limitado para contexto largo.
- En cuantizacion de 8 bits (si se genera con herramientas externas, no incluida en el repositorio) cabria en GPUs de 16-24 GB; en 4 bits, en torno a 5-6 GB, apto para RTX 3090, 4080 o 4090.
- Despliegue: transformers (soporte nativo, tal como indica la model card), text-generation-inference (etiqueta `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversion a GGUF, que no se distribuye en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-saw_s45 | 7,6 B | no disponible | MIT | Hugging Face, 0 descargas | Checkpoint de investigacion con RL multi-recompensa |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6 B | no disponible en esta ficha | MIT (modelo base) | Hugging Face, ampliamente usado | Modelo base sin el ajuste SA-MRPO |
| Qwen2.5-7B-Instruct | 7,6 B | 32 768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | Hugging Face | Alternativa generalista con instrucciones |
| Otros checkpoints SA-MRPO del mismo autor | 7,6 B | no disponible | MIT | Hugging Face | Variantes con otras semillas y configuraciones de recompensa |

La comparacion de rendimiento con estas alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion externa independiente.
- Entrenado exclusivamente sobre DeepScaleR-Preview y evaluado en matematicas; el rendimiento fuera de ese dominio no esta documentado.
- Precision media del 47,08 % en la bateria publicada, con AIME24 en 26,67 % y Minerva en 27,21 %, lo que limita su uso como sistema de resolucion fiable sin verificacion humana.
- Riesgo de alucinacion en razonamientos y resultados numericos, inherente a los modelos destilados de R1 y no mitigado en este checkpoint.
- Idiomas soportados no declarados; no hay garantias de calidad en castellano ni en otros idiomas distintos del ingles de los benchmarks.
- La recompensa de longitud puede inducir respuestas excesivamente cortas en problemas que requieren cadenas largas; el propio diseno con cotas (1024, 2048) busca mitigarlo, pero no hay analisis publicado en la informacion disponible.
- Pesos en float32: el repositorio de 30,5 GB complica el despliegue en hardware consumer sin conversion previa.
- Licencia MIT permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales que conviene revisar antes de un uso productivo.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-saw_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- No se han encontrado en la informacion proporcionada enlaces a paper, blog, repositorio de codigo o demo adicionales.
