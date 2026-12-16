# noMushroom/samrpo-table6_adaptive-samrpo_g1_s44

## Resumen

samrpo-table6_adaptive-samrpo_g1_s44 es un checkpoint de investigacion publicado por el usuario noMushroom en Hugging Face, resultado de un ajuste fino con RL (SA-MRPO, con gamma = 1, semilla 44) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. El objetivo experimental es el razonamiento matematico adaptativo: se entrena una politica que recibe una recompensa de correccion junto con una recompensa cuadratica de longitud, con ventana objetivo (L_min, L_max) = (1024, 2048) tokens, de modo que el modelo ajuste la extension de su cadena de razonamiento segun la dificultad del problema.

Se trata de un modelo de 7.615.616.512 parametros (aproximadamente 7,6 mil millones), con arquitectura Qwen2 (transformer decoder-only) heredada del modelo base, pesos en float32 y formato safetensors, bajo licencia MIT. El entrenamiento consistio en una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y limite de respuesta de 4.096 tokens.

Su relevancia es fundamentalmente academica: sirve como artefacto reproducible para la tabla 6 y la figura 2 (izquierda) del estudio de SA-MRPO, y permite evaluar el compromiso entre precision y coste de inferencia (tokens medios de respuesta) en tareas de matematicas competitivas. No es un modelo orientado a produccion generalista, sino un checkpoint de ablacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con destilacion de razonamiento del modelo base |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base DeepSeek-R1-Distill-Qwen-7B suele usar 128K, pero no se confirma aqui) |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos en float32; no se listan cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |
| Tamano del repositorio | 30,5 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-7B |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only de la familia Qwen2 ajustado por destilacion para generar cadenas de razonamiento (etiquetas think) antes de la respuesta final. Sobre esa base se aplica SA-MRPO, un metodo de aprendizaje por refuerzo con multiples recompensas: una recompensa de correccion (veracidad de la respuesta final) y una recompensa cuadratica de longitud que penaliza desviaciones respecto a un rango objetivo de (1024, 2048) tokens. La configuracion concreta de este checkpoint es gamma = 1 y semilla 44, correspondiente al escenario "adaptive reasoning" del estudio.

El entrenamiento se realizo durante una epoca (149 pasos) sobre el conjunto DeepScaleR-Preview, con 4 respuestas muestreadas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de generacion de 4.096 tokens. El repositorio contiene la politica final en float32. No se documentan en la informacion disponible detalles adicionales sobre el algoritmo de optimizacion, el uso de DPO/RLHF clasico ni innovaciones de decodificacion especulativa.

## Capacidades

- Generacion de texto con cadenas de razonamiento extensas (etiquetas think) heredadas del modelo base destilado de DeepSeek-R1.
- Razonamiento matematico: resolucion de problemas de competicion (AIME, AMC, MATH, Minerva) con precision medida en la model card.
- Razonamiento adaptativo en longitud: el entrenamiento con recompensa cuadratica de longitud busca ajustar el numero de tokens de respuesta al rango (1024, 2048) segun la dificultad.
- Generacion conversacional (etiqueta "conversational" en el Hub).
- Compatibilidad con text-generation-inference y endpoints compatibles, segun las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada (mas alla del razonamiento interno en cadena).
- Capacidades multilingues: no disponibles.
- Vision y audio: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Evaluacion academica de metodos de RL con multiples recompensas: el checkpoint permite reproducir la tabla 6 y la figura 2 (izquierda) del estudio SA-MRPO ejecutando `scripts/eval_math.py` con `--ckpt noMushroom/samrpo-table6_adaptive-samrpo_g1_s44`, comparando precision y tokens medios frente a otras configuraciones.
- Investigacion sobre control de longitud de razonamiento: sirve para estudiar como una recompensa cuadratica de longitud con (L_min, L_max) = (1024, 2048) afecta al equilibrio entre exactitud y coste computacional en modelos de 7B.
- Generacion de soluciones matematicas paso a paso en entornos de investigacion: el modelo produce cadenas de razonamiento con etiquetas think y una respuesta final, util para analizar trazas de razonamiento en problemas de MATH500 o AMC23.
- Banco de pruebas para pipelines de evaluacion matematica: se integra con el codigo de evaluacion del autor (`prepare_matheval.py`, `eval_math.py`) y el parametro `--tp` para repartir la inferencia entre varias GPU (4 por defecto).
- Estudio de destilacion de razonamiento: al derivar de DeepSeek-R1-Distill-Qwen-7B, permite analizar como el ajuste RL posterior modifica el comportamiento de un modelo destilado de un modelo mayor.
- Comparativa de semillas y configuraciones: al existir variantes con distintas semillas y valores de gamma del mismo experimento, este checkpoint actua como punto de referencia para medir varianza entre ejecuciones.
- Base para experimentos de ajuste fino posterior: su licencia MIT y su formato safetensors estandar permiten reutilizarlo como punto de partida en investigacion sobre razonamiento matematico.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4.096 tokens, segun la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 36,67 | 1318 |
| AMC23 | 83 | 62,65 | 890 |
| MATH500 | 500 | 75,40 | 596 |
| Minerva | 272 | 29,04 | 519 |
| Media | - | 50,94 | 831 |

No se han publicado en la informacion disponible resultados comparativos frente a otros checkpoints del mismo estudio ni frente a modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30 GB solo para pesos (7,6 mil millones de parametros x 4 bytes), mas memoria para el contexto y las cadenas de razonamiento de hasta 4.096 tokens; en la practica se recomienda repartir entre varias GPU.
- El script de evaluacion del autor usa `--tp` con 4 GPU por defecto, lo que indica que el flujo previsto es tensor parallelism sobre 4 aceleradores.
- GPU recomendadas: no se especifican en la informacion; por tamano, encajan A100 40/80 GB, H100 o L40S en configuracion multi-GPU. En una unica RTX 4090 (24 GB) no cabe en float32; seria necesario cuantizar (no se publican cuantizaciones).
- Opciones de despliegue: transformers (`AutoModelForCausalLM.from_pretrained` con `torch_dtype="auto"` y `device_map="auto"`), text-generation-inference y endpoints compatibles segun las etiquetas del Hub. No se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles. Como referencia indirecta, la evaluacion externa reporta entre 519 y 1318 tokens medios de respuesta por problema segun el benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento matematico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g1_s44 | 7,6B | No disponible | Media 50,94% en AIME24/AMC23/MATH500/Minerva | MIT | Hugging Face (36 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,6B | No disponible en esta ficha | No disponible en esta ficha | MIT | Hugging Face |
| Otros checkpoints SA-MRPO del mismo autor | 7,6B | No disponible | No disponible | MIT | Hugging Face |

La comparativa se limita al modelo base y a las variantes del mismo estudio; no se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer comparaciones cuantitativas con modelos como Qwen2.5-Math-7B u otros.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 36 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion fuera del conjunto de evaluacion del estudio.
- Riesgo de alucinacion: como todo modelo de razonamiento destilado, puede producir cadenas de razonamiento plausibles pero incorrectas; la precision media de 50,94% en los cuatro benchmarks matematicos indica una tasa de error sustancial.
- La precision mas baja se da en Minerva (29,04%) y AIME24 (36,67%), por lo que no es fiable en problemas de dificultad alta.
- El entrenamiento impone un rango objetivo de longitud (1024, 2048) tokens; respuestas fuera de ese rango pueden degradar la calidad, y el limite de evaluacion es de 4.096 tokens.
- Idiomas soportados no documentados: no hay garantia de comportamiento multilingue mas alla del modelo base.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Licencia MIT: permite uso comercial, pero el modelo base y este checkpoint no incluyen garantias ni soporte; el aviso de licencia del autor remite a la licencia MIT del modelo base.
- El repositorio ocupa 30,5 GB en float32, lo que complica el despliegue en entornos con almacenamiento o memoria limitados.
- No se publican cuantizaciones oficiales; cualquier cuantizacion seria responsabilidad del usuario y podria alterar el comportamiento de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g1_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- No se han encontrado en la informacion proporcionada enlaces a paper, blog, repositorio de codigo o demo adicionales.
