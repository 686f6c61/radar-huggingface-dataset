# noMushroom/samrpo-table6_adaptive-focal_s44

## Resumen

samrpo-table6_adaptive-focal_s44 es un checkpoint de investigacion publicado por el usuario noMushroom, derivado mediante ajuste fino con aprendizaje por refuerzo del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. Se trata de uno de los modelos resultantes de los experimentos SA-MRPO (multi-reward RL), en concreto la variante con recompensa focal y semilla 44, entrenada bajo un esquema de razonamiento adaptativo que combina una recompensa de correccion con una penalizacion cuadratica de longitud acotada entre 1024 y 2048 tokens.

El modelo resuelve el problema de generar razonamientos matematicos excesivamente largos sin perder precision: en lugar de optimizar unicamente la respuesta final, el entrenamiento penaliza la verbosidad de forma no lineal, de modo que el modelo aprende a ajustar la longitud de su cadena de pensamiento segun la dificultad del problema. Su relevancia radica en que sirve como evidencia empirica reproducible de que el control de longitud mediante recompensas multiobjetivo reduce el coste de inferencia manteniendo una precision competitiva en benchmarks de matematicas de competicion.

Arquitectonicamente hereda la estructura Qwen2 del modelo base, con 7.615.616.512 parametros en float32 y una ventana de contexto no especificada en la informacion disponible. Es un modelo de proposito limitado, orientado a evaluacion academica y replicacion de experimentos, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (heredada del modelo base DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa un limite de respuesta de 4096 tokens) |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en float32 |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only de la familia Qwen2 destilado a partir de DeepSeek-R1. Sobre esa base se aplico un ajuste fino con aprendizaje por refuerzo durante una epoca, equivalente a 149 pasos de optimizacion, con 4 respuestas por prompt y 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de 4096 tokens por respuesta. El dataset de entrenamiento es DeepScaleR-Preview.

La innovacion tecnica principal es el esquema de recompensa SA-MRPO con recompensa focal: se combina una recompensa de correccion (exactitud de la respuesta matematica) con una recompensa cuadratica de longitud con cotas (L_min, L_max) = (1024, 2048) tokens. Esto induce un comportamiento de razonamiento adaptativo: el modelo tiende a razonar mas brevemente cuando el problema es sencillo y a extenderse cuando la dificultad lo exige, evitando tanto respuestas truncadas como cadenas de pensamiento innecesariamente largas. El checkpoint corresponde a la configuracion `samrpo/configs/table6_adaptive.yaml` del codigo de los autores y se utiliza en las Tablas 4 y 6 y las Figuras 2-3 del trabajo asociado.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, con cadenas de pensamiento acotadas de forma adaptativa.
- Resolucion de problemas de matematicas de competicion (AIME, AMC, MATH, Minerva).
- Control implicito de la longitud de la respuesta gracias a la recompensa cuadratica de longitud.
- Generacion en modo greedy con limite de 4096 tokens, tal y como se documenta en la evaluacion externa.
- Compatible con text-generation-inference y endpoints compatibles con la API de transformers.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking explicito con etiquetas think.
- Capacidades multilingues no documentadas; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Evaluacion academica de metodos de RL multi-recompensa: el checkpoint permite reproducir los resultados de las Tablas 4 y 6 y las Figuras 2-3 del trabajo SA-MRPO ejecutando `scripts/eval_math.py` sobre los conjuntos AIME24, AMC23, MATH500 y Minerva.
- Analisis de eficiencia de razonamiento: al comparar su media de 580 tokens de respuesta frente a otros checkpoints del mismo estudio, sirve para estudiar la relacion entre longitud de cadena de pensamiento y precision.
- Generacion de soluciones matematicas con presupuesto de tokens controlado: en pipelines donde el coste por consulta es critico, el modelo produce respuestas mas cortas en problemas faciles (394-419 tokens de media en Minerva y MATH500) y mas largas en problemas dificiles (888 tokens en AIME24).
- Linea base para ajuste fino posterior: al estar bajo licencia MIT y en formato safetensors compatible con transformers, puede usarse como punto de partida para experimentos propios de RL o SFT en dominios matematicos.
- Investigacion sobre recompensas de longitud: su configuracion concreta (L_min=1024, L_max=2048, recompensa focal, semilla 44) lo convierte en un punto de comparacion reproducible para estudiar el efecto de distintas funciones de recompensa.
- Docencia y formacion en RL para LLM: el checkpoint y su codigo asociado permiten ilustrar el ciclo completo de entrenamiento con multiples recompensas y evaluacion estandarizada.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4096 tokens, segun la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 33.33 | 888 |
| AMC23 | 83 | 59.04 | 619 |
| MATH500 | 500 | 74.00 | 419 |
| Minerva | 272 | 27.21 | 394 |
| Media | - | 48.39 | 580 |

No se han publicado en la informacion disponible resultados comparativos frente a otros checkpoints del mismo estudio ni frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere GPUs de 40 GB o superiores (A100 40GB/80GB, H100).
- Con cuantizacion a 8 bits el modelo rondaria los 8 GB de pesos; a 4 bits, unos 4 GB, aunque la model card no publica checkpoints cuantizados y habria que generarlos con herramientas externas.
- Cabe en GPU de consumo (RTX 4090 24GB) solo si se cuantiza a 8 o 4 bits; en float32 no cabe.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; el script de evaluacion usa tensor parallelism con `--tp` (4 GPUs por defecto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-focal_s44 | 7,6 B | No disponible | Media 48,39 % en AIME24/AMC23/MATH500/Minerva | MIT | Hugging Face (30 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (modelo base) | 7,6 B | No disponible en esta ficha | No disponible en la informacion proporcionada | MIT | Hugging Face |
| Otros checkpoints SA-MRPO del mismo autor | 7,6 B (presumible) | No disponible | No disponible en la informacion proporcionada | MIT | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas externas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 30 descargas y 0 likes; no hay evidencia de validacion en produccion.
- La evaluacion se limita a cuatro benchmarks de matematicas; no hay datos de rendimiento en codigo, razonamiento general, multilingue ni tareas conversacionales.
- Riesgo de alucinacion en problemas fuera del dominio matematico no cuantificado.
- Idiomas soportados no documentados; no se garantiza un comportamiento adecuado fuera del ingles.
- La ventana de contexto no se especifica; el entrenamiento limita las respuestas a 4096 tokens, por lo que respuestas mas largas pueden degradarse.
- Los pesos se publican en float32 (30,5 GB de repositorio), lo que encarece el despliegue sin cuantizacion.
- Licencia MIT heredada del modelo base: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El modelo esta especializado en matematicas; no se documenta soporte de tool calling, agentes, vision ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-focal_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio de codigo SA-MRPO: no disponible en la informacion proporcionada (la model card menciona `samrpo/configs/table6_adaptive.yaml` y los scripts `scripts/prepare_matheval.py` y `scripts/eval_math.py` sin URL).
- Paper asociado: no disponible en la informacion proporcionada.
