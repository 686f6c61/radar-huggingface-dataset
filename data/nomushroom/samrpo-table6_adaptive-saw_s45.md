# noMushroom/samrpo-table6_adaptive-saw_s45

## Resumen

samrpo-table6_adaptive-saw_s45 es un checkpoint de investigacion publicado por el usuario noMushroom, derivado del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (arquitectura Qwen2 con 7.615.616.512 parametros). El modelo se ha entrenado con refuerzo por aprendizaje (reinforcement learning) mediante una variante denominada SA-MRPO (multi-reward), concretamente con el metodo SAW y semilla 45, dentro de un experimento de razonamiento adaptativo en el que se combina una recompensa de correccion con una recompensa cuadratica de longitud con limites (L_min, L_max) = (1024, 2048) tokens.

Su relevancia es fundamentalmente academica: forma parte de los resultados de la Tabla 6, Tabla 4 y Figuras 2-3 de un estudio sobre recompensas de longitud en razonamiento matematico, y se publica junto al codigo de evaluacion (config `samrpo/configs/table6_adaptive.yaml`). No es un modelo de proposito general ni un lanzamiento de producto: es un artefacto reproducible para investigar el equilibrio entre precision y verbosidad en cadenas de razonamiento. El entrenamiento se realizo durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y limite de respuesta de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base: DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limite de respuesta en entrenamiento y evaluacion: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7.615.616.512 parametros. El ajuste se realiza por aprendizaje por refuerzo con multiples recompensas (multi-reward RL): una recompensa de correccion y una recompensa cuadratica de longitud que penaliza las respuestas fuera del intervalo (1024, 2048) tokens. El metodo de entrenamiento es SAW (variante de SA-MRPO) con semilla 45.

El entrenamiento consistio en una epoca (149 pasos) sobre el conjunto DeepScaleR-Preview, con 4 respuestas muestreadas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un limite de generacion de 4096 tokens. El objetivo del experimento es el razonamiento adaptativo: forzar al modelo a producir cadenas de razonamiento mas cortas cuando el problema lo permite, sin degradar la precision. Los pesos finales se publican en float32.

## Capacidades

- Generacion de texto y razonamiento matematico de varios pasos, con cadenas de razonamiento (etiquetas think heredadas del modelo base).
- Resolucion de problemas de competicion (AIME, AMC, MATH, Minerva), con evaluacion greedy y limite de 4096 tokens.
- Razonamiento adaptativo: el entrenamiento con recompensa de longitud induce respuestas mas breves en problemas sencillos (media de 807 tokens en el conjunto de evaluacion).
- Generacion de codigo y matematicas basicas, heredadas del modelo base Qwen2 destilado.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo esta orientado a problemas de un solo turno.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Capacidades especiales: modo de razonamiento con etiquetas think (heredado del modelo base), sin vision ni audio.

## Casos de uso

- Evaluacion academica de metodos de RL con recompensa de longitud: el checkpoint sirve como referencia reproducible para comparar SAW frente a otras variantes de SA-MRPO en la Tabla 6 y la Tabla 4 del estudio.
- Investigacion sobre eficiencia en cadenas de razonamiento: permite medir el compromiso entre precision y numero medio de tokens generados (807 tokens de media frente a modelos de razonamiento sin penalizacion de longitud).
- Generacion de soluciones matematicas en entornos de investigacion: el modelo resuelve problemas de MATH500 con un 74,20 % de precision en decodificacion greedy, adecuado para pipelines de evaluacion offline.
- Reproduccion de experimentos: el repositorio incluye instrucciones para ejecutar `scripts/eval_math.py` con el checkpoint y comparar resultados en `matheval.csv`.
- Fine-tuning posterior como punto de partida: al estar bajo licencia MIT y en formato transformers, puede usarse como inicializacion para experimentos de RL en dominios matematicos.
- Analisis de sesgos de verbosidad: util para estudiar como la recompensa cuadratica de longitud afecta a la distribucion de longitudes de respuesta en problemas de distinta dificultad.
- Docencia y prototipado de tecnicas de RLHF/RLVR: el modelo ilustra de forma concreta el uso de recompensas compuestas (correccion + longitud) en un modelo de 7.600 millones de parametros.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4096 tokens (datos de la model card):

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 26,67 | 1336 |
| AMC23 | 83 | 60,24 | 826 |
| MATH500 | 500 | 74,20 | 569 |
| Minerva | 272 | 27,21 | 499 |
| Media | | 47,08 | 807 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB de pesos (7.615.616.512 parametros x 4 bytes), mas memoria para activaciones y KV cache; el repo ocupa 30,5 GB.
- Con cuantizacion a 8 bits: en torno a 8 GB; a 4 bits: en torno a 4-5 GB (estimacion, no confirmada en la model card).
- GPU recomendadas: A100 40 GB o H100 para inferencia en float32 sin cuantizar; RTX 4090 (24 GB) solo con cuantizacion.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) unicamente con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (metodo indicado en la model card, con `device_map="auto"`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles. El script de evaluacion usa `--tp` con 4 GPUs por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| samrpo-table6_adaptive-saw_s45 | 7.615.616.512 | no disponible | MIT | Hugging Face (35 descargas, 0 likes) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7.615.616.512 | no disponible | MIT | Hugging Face (modelo base) |
| Qwen2-7B | 7.615.616.512 | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base y a la familia Qwen2-7B, ya que la informacion proporcionada no incluye datos de rendimiento de terceros. No se dispone de resultados de benchmarks comparativos entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de un modelo destilado de razonamiento matematico, es previsible un sesgo hacia dominios STEM.
- Riesgo de alucinacion: presente, como en cualquier modelo de 7.600 millones de parametros; la precision media del 47,08 % en el conjunto de evaluacion indica que no es fiable como oraculo sin verificacion.
- Limitaciones de contexto o idioma: no se declara longitud de contexto ni idiomas soportados; el entrenamiento y la evaluacion usan un limite de 4096 tokens por respuesta.
- Restricciones de licencia: MIT, tanto para el modelo base como para estos pesos; permite uso comercial con atribucion.
- Caveats para produccion: es un checkpoint de investigacion con 35 descargas y 0 likes, sin garantia de mantenimiento; los pesos se publican en float32 (30,5 GB), lo que exige cuantizacion para hardware de consumo; no se documenta soporte de tool calling, agentes ni despliegue en vLLM/Ollama; el rendimiento en tareas fuera del dominio matematico no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-saw_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Config de entrenamiento citada: `samrpo/configs/table6_adaptive.yaml` (en el repositorio de codigo del autor; no se proporciona URL)
- Script de evaluacion citado: `scripts/eval_math.py` (en el repositorio de codigo del autor; no se proporciona URL)
