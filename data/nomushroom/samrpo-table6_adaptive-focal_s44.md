# noMushroom/samrpo-table6_adaptive-focal_s44

## Resumen

samrpo-table6_adaptive-focal_s44 es un checkpoint de investigacion publicado por el usuario noMushroom, derivado del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B mediante tecnicas de aprendizaje por refuerzo con multiples recompensas (multi-reward RL). El modelo forma parte de los experimentos SA-MRPO y se corresponde con la configuracion denominada "adaptive reasoning", que combina una recompensa de correccion con una recompensa cuadratica de longitud acotada entre 1024 y 2048 tokens.

Arquitectonicamente hereda la estructura del Qwen2 de 7.615.616.512 parametros sobre el que se destila DeepSeek-R1, por lo que es un transformer denso de 7B orientado a generacion de texto y razonamiento matematico. El entrenamiento se realizo durante una sola epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de 4096 tokens por respuesta.

Su relevancia es fundamentalmente experimental: sirve como artefacto reproducible para estudiar el efecto de esquemas de recompensa adaptativos sobre la longitud de las cadenas de razonamiento en modelos matematicos. No esta pensado como modelo de produccion generalista, sino como evidencia empirica dentro de un paper sobre RL con multiples recompensas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, destilado de DeepSeek-R1) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (limite de respuesta entrenado: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 7B parametros que hereda la arquitectura Qwen2 del checkpoint DeepSeek-R1-Distill-Qwen-7B. Sobre esa base se aplico un proceso de aprendizaje por refuerzo con multiples recompensas en el marco SA-MRPO. La configuracion concreta de este checkpoint, etiquetada como "adaptive-focal", combina una recompensa de correccion (verificacion de la respuesta final) con una recompensa focal cuadratica sobre la longitud de la respuesta, con cotas (L_min, L_max) = (1024, 2048) tokens. La semilla de entrenamiento fue 44.

El entrenamiento se ejecuto durante una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, generando 4 respuestas por prompt con 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de 4096 tokens por respuesta. Los pesos finales se publican en float32. La model card no detalla innovaciones adicionales como decodificacion especulativa ni mecanismos de atencion alternativos; la contribucion tecnica reside en el esquema de recompensa adaptativo sobre la longitud del razonamiento.

## Capacidades

- Generacion de texto y razonamiento paso a paso, con enfasis en problemas matematicos (herencia del destilado de DeepSeek-R1).
- Razonamiento matematico de competicion: el modelo esta entrenado especificamente para resolver problemas tipo AIME, AMC y MATH.
- Control implicito de longitud de razonamiento: la recompensa adaptativa favorece respuestas dentro del rango de 1024 a 2048 tokens.
- Generacion de cadenas de razonamiento extensas (hasta 4096 tokens por respuesta).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponibles; se asume el comportamiento del modelo base DeepSeek-R1-Distill-Qwen-7B.

## Casos de uso

- Investigacion en RL con multiples recompensas: el checkpoint sirve como referencia reproducible para comparar el efecto de distintas funciones de recompensa (focal frente a otras variantes) sobre la precision matematica y la longitud de respuesta. Se usaria cargandolo con transformers y evaluandolo con el script `samrpo.evaluate`.
- Reproduccion de resultados de paper: al corresponder a la Tabla 6, Tabla 4 y Figuras 2-3 del trabajo SA-MRPO, permite verificar las cifras publicadas ejecutando la misma configuracion (`samrpo/configs/table6_adaptive.yaml`).
- Evaluacion de trade-off precision-longitud: util para estudiar como una recompensa cuadratica acotada entre 1024 y 2048 tokens afecta a la precision en AIME24, AMC23, MATH500 y Minerva frente a modelos sin ese control.
- Generacion de soluciones matematicas con presupuesto de tokens controlado: en pipelines donde el coste por respuesta importa, el modelo tiende a producir razonamientos de longitud moderada (media de 580 tokens en evaluacion externa) sin colapsar la precision.
- Baseline para ablaciones: sirve como punto de comparacion frente a otros checkpoints de la misma familia (distintas semillas o esquemas de recompensa) en estudios de sensibilidad.
- Docencia y experimentacion academica: adecuado para cursos o laboratorios sobre RLHF/RLVR y destilacion de modelos de razonamiento, dado su tamano manejable (7B) y su licencia permisiva.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4096 tokens, segun la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 33,33 | 888 |
| AMC23 | 83 | 59,04 | 619 |
| MATH500 | 500 | 74,00 | 419 |
| Minerva | 272 | 27,21 | 394 |
| Media | - | 48,39 | 580 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos (7.615.616.512 parametros x 4 bytes), mas overhead de activaciones y cache KV; en la practica requiere GPUs de 40 GB o superiores (A100 40GB, A100 80GB, H100).
- En bfloat16: alrededor de 15,2 GB para pesos; cabe en una RTX 4090 (24 GB) o A6000 (48 GB) con margen para contexto moderado.
- En cuantizacion de 8 bits: aproximadamente 7,6 GB; en 4 bits, alrededor de 3,8 GB, lo que permitiria ejecucion en GPUs consumer de 8-12 GB (RTX 3060 12GB, RTX 4070), aunque la model card no publica pesos cuantizados.
- Opciones de despliegue: transformers (soporte nativo indicado en la model card), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp/Ollama/vLLM previa conversion, aunque no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-focal_s44 | 7,6B | no disponible | MIT | Hugging Face | Checkpoint de investigacion SA-MRPO |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B | no disponible | MIT | Hugging Face | Modelo base del que deriva |
| Qwen2-7B | 7,6B | 32.768 tokens (segun especificacion Qwen2) | Apache 2.0 | Hugging Face | Arquitectura subyacente |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables en los mismos benchmarks para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de investigacion: es un checkpoint intermedio de un experimento academico, no un modelo pulido para produccion. No se han realizado evaluaciones de seguridad ni de alineamiento mas alla del proceso de RL descrito.
- Riesgo de alucinacion: como todo modelo de razonamiento destilado, puede generar cadenas de razonamiento plausibles pero incorrectas, especialmente fuera del dominio matematico.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base DeepSeek-R1-Distill-Qwen-7B, no evaluados aqui.
- Limitaciones de idioma: no se especifican idiomas soportados; el entrenamiento se realizo sobre DeepScaleR-Preview, un dataset eminentemente matematico en ingles, por lo que el rendimiento fuera del ingles y de las matematicas es incierto.
- Longitud de contexto: no documentada; el limite de 4096 tokens corresponde al entrenamiento de respuestas, no necesariamente a la ventana de contexto total del modelo.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificacion con atribucion; sin embargo, el uso comercial de un checkpoint de investigacion sin evaluacion adicional conlleva riesgo tecnico.
- Precision limitada fuera del rango entrenado: el esquema de recompensa acotado a 1024-2048 tokens puede degradar el rendimiento en problemas que requieran razonamientos mas largos.
- Sin datos de cuantizacion publicados: el repositorio solo contiene pesos en float32, lo que encarece el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-focal_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio del autor (noMushroom): https://huggingface.co/noMushroom
- Paper, blog o repositorio del proyecto SA-MRPO: no disponible en la informacion proporcionada
- Demo: no disponible
