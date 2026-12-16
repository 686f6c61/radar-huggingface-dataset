# noMushroom/samrpo-table6_adaptive-dvao_s44

## Resumen

samrpo-table6_adaptive-dvao_s44 es un checkpoint de investigacion publicado por el usuario noMushroom, derivado del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. Se trata de un ajuste fino mediante aprendizaje por refuerzo (RL) con la metodologia SA-MRPO (multi-reward), orientado a mejorar el razonamiento matematico y el control de la longitud de las respuestas. La variante concreta corresponde al metodo DVAO con semilla 44 y una configuracion de razonamiento adaptativo que combina una recompensa de correccion con una recompensa cuadratica de longitud, acotada entre 1024 y 2048 tokens.

El modelo conserva la arquitectura Qwen2 subyacente del modelo base, con 7.615.616.512 parametros (~7,6 mil millones) en precision float32, y se distribuye en formato safetensors compatible con transformers y text-generation-inference. Su relevancia es principalmente de investigacion: sirve como evidencia reproducible de los experimentos SA-MRPO (tablas 4 y 6, figuras 2 y 3 del articulo asociado) y permite comparar el efecto de distintas politicas de recompensa sobre el rendimiento en tareas matematicas.

Los resultados publicados en la model card muestran una precision media del 40,14 % en un conjunto de benchmarks matematicos (AIME24, AMC23, MATH500 y Minerva), con una longitud media de respuesta de 505 tokens, lo que refleja el objetivo de razonamiento adaptativo del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, heredada del modelo base DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el entrenamiento uso un limite de respuesta de 4096 tokens) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos en float32; al ser un modelo transformers estandar es convertible a GGUF/AWQ/GPTQ con herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only de la familia Qwen2 destilado por DeepSeek a partir de R1. Sobre esa base se aplico un ajuste fino con aprendizaje por refuerzo utilizando SA-MRPO con el metodo DVAO (semilla 44). La politica se entreno durante una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de respuesta de 4096 tokens.

La innovacion tecnica principal es la funcion de recompensa multi-objetivo: una recompensa de correccion combinada con una recompensa cuadratica de longitud con cotas (L_min, L_max) = (1024, 2048) tokens, disenada para fomentar razonamiento adaptativo (respuestas mas largas cuando la tarea lo requiere y mas cortas cuando no). El checkpoint corresponde a la configuracion `samrpo/configs/table6_adaptive.yaml` del codigo asociado. No se dispone de informacion sobre composicion detallada del dataset, uso de RLHF/DPO adicional o tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento matematico, con enfasis en problemas de competicion (AIME, AMC, MATH, Minerva).
- Razonamiento de multiples pasos con cadenas de pensamiento, heredado del modelo base DeepSeek-R1-Distill.
- Control adaptativo de la longitud de respuesta gracias a la recompensa de longitud del entrenamiento.
- Generacion de codigo y capacidades conversacionales basicas heredadas del modelo base (no evaluadas en la model card).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Evaluacion de investigacion en RL para razonamiento: el checkpoint permite reproducir los resultados de las tablas 4 y 6 del articulo SA-MRPO y comparar politicas de recompensa (correccion frente a longitud) sobre el mismo modelo base.
- Generacion de soluciones matematicas paso a paso: adecuado para resolver problemas de tipo AIME/AMC/MATH en entornos educativos o de evaluacion automatica, con respuestas de longitud controlada (media de 505 tokens).
- Benchmarking de tecnicas de razonamiento adaptativo: util para medir el efecto de limites de longitud (L_min, L_max) sobre la precision en tareas de matematicas.
- Experimentos de destilacion y ajuste fino posterior: al ser un modelo de 7,6 B en formato transformers estandar, sirve como punto de partida para nuevos ciclos de RL o SFT.
- Evaluacion comparativa de checkpoints: ideal para estudios que comparan semillas y configuraciones de SA-MRPO sobre DeepScaleR-Preview.
- Prototipado de asistentes de resolucion de problemas con presupuesto de tokens acotado, donde interesa un equilibrio entre precision y coste de inferencia.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4096 tokens, segun la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 10,00 | 652 |
| AMC23 | 83 | 53,01 | 540 |
| MATH500 | 500 | 71,80 | 421 |
| Minerva | 272 | 25,74 | 409 |
| Media | - | 40,14 | 505 |

No se han publicado en la informacion disponible resultados comparativos frente a otros checkpoints de la misma serie ni frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB en float16/bf16 (7,6 B parametros) y ~30 GB en float32, que es el formato publicado en el repositorio.
- En cuantizacion de 8 bits: ~8 GB de VRAM; en 4 bits (GGUF Q4): ~4-5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion en float32 y alto throughput; una RTX 4090 (24 GB) es suficiente para inferencia en bf16.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) en bf16, y en GPUs de 8-12 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers (uso indicado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y conversiones habituales a vLLM, llama.cpp u Ollama a partir de los pesos safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. El script de evaluacion usa por defecto 4 GPUs (`--tp` con valor 4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en matematicas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-dvao_s44 | ~7,6 B | no disponible | Media 40,14 % (AIME24/AMC23/MATH500/Minerva) | MIT | Hugging Face (44 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (modelo base) | ~7,6 B | no disponible | No disponible en esta ficha | MIT | Hugging Face |
| Otros checkpoints SA-MRPO de noMushroom | ~7,6 B | no disponible | No disponible | MIT | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con solo 44 descargas y 0 likes; no hay evidencia de validacion en produccion.
- La precision en AIME24 (10,00 %) y Minerva (25,74 %) es baja en terminos absolutos, por lo que no es adecuado para tareas matematicas de alta dificultad sin verificacion humana.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados; las cadenas de pensamiento pueden contener pasos incorrectos aunque la respuesta final sea correcta o viceversa.
- La model card no documenta sesgos conocidos, idiomas soportados ni evaluaciones de seguridad.
- El entrenamiento impone un limite de respuesta de 4096 tokens y una recompensa de longitud entre 1024 y 2048 tokens; respuestas fuera de ese rango pueden degradar la calidad.
- Los pesos se publican en float32 (~30,5 GB de repositorio), lo que requiere conversion a bf16 o cuantizacion para despliegue eficiente.
- La licencia MIT del modelo base se mantiene, por lo que el uso comercial esta permitido, pero no hay garantias ni soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-dvao_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio de codigo SA-MRPO: no disponible en la informacion proporcionada (la model card menciona `samrpo/configs/table6_adaptive.yaml` y `scripts/eval_math.py` sin URL)
- Articulo o paper asociado: no disponible en la informacion proporcionada
