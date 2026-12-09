# noMushroom/samrpo-table6_adaptive-gdpo_s43

## Resumen

samrpo-table6_adaptive-gdpo_s43 es un checkpoint de investigacion publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (un metodo de aprendizaje por refuerzo con multiples recompensas). Se construye sobre el modelo destilado deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de aproximadamente 7.600 millones de parametros con arquitectura Qwen2. El checkpoint corresponde a la semilla de entrenamiento 43 y se emplea como evidencia empirica en las tablas 4 y 6 y en las figuras 2 y 3 del trabajo asociado.

El objetivo del modelo es el razonamiento matematico con control adaptativo de la longitud de respuesta: la politica se optimiza con GDPO combinando una recompensa de correccion y una recompensa cuadratica de longitud con cotas (L_min, L_max) = (1024, 2048) tokens. El entrenamiento se realizo durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, learning rate de 1e-6 y un limite de 4096 tokens por respuesta.

Es relevante ahora porque documenta de forma reproducible el efecto de penalizaciones de longitud en modelos de razonamiento tipo R1 destilados, un area activa de investigacion sobre eficiencia de tokens de pensamiento. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe tratarse como un artefacto de investigacion, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), modelo base DeepSeek-R1-Distill-Qwen-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento limita la respuesta a 4096 tokens; el contexto del modelo base no se detalla) |
| Tipos de cuantizacion | No se publican cuantizaciones oficiales; pesos en float32 (compatibles con cuantizacion posterior via transformers/GGUF) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base: un transformer denso decoder-only de la familia Qwen2, con 7.615.616.512 parametros, destilado a partir de DeepSeek-R1. El checkpoint no introduce cambios estructurales; la innovacion reside en el procedimiento de ajuste por refuerzo.

El entrenamiento aplica GDPO (una variante de optimizacion de politica con multiples recompensas) durante una epoca de 149 pasos sobre el dataset DeepScaleR-Preview. Cada paso emplea 256 prompts con 4 respuestas muestreadas por prompt, learning rate de 1e-6 y un limite de 4096 tokens por respuesta. La funcion de recompensa combina una senal de correccion con una recompensa cuadratica de longitud acotada entre 1024 y 2048 tokens, lo que incentiva respuestas de razonamiento mas cortas sin sacrificar exactitud. El checkpoint publicado corresponde a la semilla 43 y se distribuye en float32.

## Capacidades

- Generacion de texto y razonamiento paso a paso en el estilo del modelo base DeepSeek-R1 (incluye etiquetas think en las respuestas de razonamiento).
- Resolucion de problemas matematicos de competicion (AIME, AMC, MATH, Minerva), que es el dominio objetivo del entrenamiento.
- Control implicito de la longitud de razonamiento gracias a la recompensa de longitud adaptativa.
- Generacion de codigo y texto general heredada del modelo base, aunque no es el foco del ajuste.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente; el modelo base soporta cadenas de razonamiento largas.
- Capacidades multilingues: no disponible.
- Modo thinking: si, heredado del modelo base destilado de R1.

## Casos de uso

- Evaluacion de investigacion en RL: reproducir los resultados de las tablas 4 y 6 del trabajo SA-MRPO ejecutando `python -m samrpo.evaluate --model noMushroom/samrpo-table6_adaptive-gdpo_s43`, lo que permite comparar el efecto de la recompensa de longitud entre semillas.
- Ablacion de funciones de recompensa: usar este checkpoint (semilla 43, GDPO adaptativo) como punto de comparacion frente a otras semillas y configuraciones del mismo estudio para aislar el impacto de la politica de longitud.
- Generacion de soluciones matematicas con presupuesto de tokens: en escenarios donde el coste por token importa, el modelo esta optimizado para producir respuestas de 1024-2048 tokens en lugar de cadenas de razonamiento muy largas.
- Benchmarking de eficiencia de razonamiento: medir exactitud frente a tokens medios de respuesta (por ejemplo, 416 tokens en MATH500) para estudiar la relacion coste-calidad en modelos destilados de R1.
- Fine-tuning posterior como punto de partida: al estar en float32 y con licencia MIT, sirve como base para experimentos propios de RL o SFT sobre razonamiento matematico.
- Docencia e investigacion academica: ilustrar como las penalizaciones de longitud afectan al comportamiento de un modelo de razonamiento de 7B en tareas de competicion.

## Benchmarks y rendimiento

Resultados de evaluacion externa con decodificacion greedy y limite de 4096 tokens, segun la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 16.67 | 570 |
| AMC23 | 83 | 53.01 | 547 |
| MATH500 | 500 | 72.20 | 416 |
| Minerva | 272 | 25.00 | 403 |
| Media | | 41.72 | 484 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 30,5 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 40 GB.
- VRAM estimada en bf16/fp16: unos 15,3 GB de pesos; viable en una GPU de 24 GB con margen ajustado.
- VRAM estimada en cuantizacion de 8 bits: unos 8 GB; en 4 bits, unos 4-5 GB (cuantizacion no oficial, generada por el usuario).
- GPU recomendadas: A100 40/80 GB o H100 para float32; RTX 4090 (24 GB) o L40S para bf16; RTX 3090/4080 para cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16 y en GPUs de 8-12 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-gdpo_s43 | 7,6B | no disponible | RL con recompensa de longitud adaptativa sobre R1-Distill-Qwen-7B | MIT | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (modelo base) | 7,6B | no disponible en esta ficha | Destilacion de razonamiento de R1 | MIT | Hugging Face (ampliamente usado) |
| Qwen2.5-Math-7B | ~7,6B | no disponible | Modelo matematico especializado de Qwen | Apache 2.0 (segun publicacion original) | Hugging Face |

La comparacion cuantitativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada; los benchmarks de la model card solo cubren este checkpoint.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion independiente.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados; las respuestas matematicas deben verificarse.
- Precision limitada: 16,67% en AIME24 y 25,00% en Minerva, insuficiente para uso autonomo en entornos de alta exigencia.
- El ajuste esta orientado a matematicas; el rendimiento en otros dominios puede degradarse respecto al modelo base.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Longitud de contexto no especificada en la model card; el limite de 4096 tokens afecta solo a la respuesta durante el entrenamiento y la evaluacion.
- Pesos en float32 (30,5 GB de repositorio): requiere conversion o cuantizacion para despliegue eficiente.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia del modelo base y del dataset DeepScaleR-Preview si se redistribuye.
- El nombre del repositorio y la ausencia de documentacion extendida dificultan la reproducibilidad fuera del codigo del proyecto SA-MRPO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-gdpo_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuracion de entrenamiento citada: `samrpo/configs/table6_adaptive.yaml` (en el codigo del proyecto SA-MRPO, no se proporciona URL)
- Comando de evaluacion: `python -m samrpo.evaluate --model noMushroom/samrpo-table6_adaptive-gdpo_s43`
