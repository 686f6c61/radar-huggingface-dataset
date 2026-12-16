# noMushroom/samrpo-table6_adaptive-samrpo_g1_s45

## Resumen

samrpo-table6_adaptive-samrpo_g1_s45 es un checkpoint de investigacion derivado de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicado por el usuario noMushroom. El modelo se ha obtenido aplicando SA-MRPO (un metodo de aprendizaje por refuerzo con multiples recompensas) sobre el modelo base destilado de DeepSeek-R1 en su variante Qwen2 de 7.615.616.512 parametros. Su proposito es servir como evidencia experimental de un esquema de razonamiento adaptativo que combina una recompensa de correccion con una recompensa cuadratica de longitud, acotada entre 1024 y 2048 tokens.

El entrenamiento se realizo durante una epoca (149 pasos) sobre el conjunto DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de 4096 tokens por respuesta. El checkpoint corresponde a la configuracion gamma = 1 con semilla 45, y se utiliza en la Tabla 6 y la Figura 2 (izquierda) del articulo asociado. El repositorio contiene los pesos finales en float32 y ocupa 30,5 GB.

Es relevante porque documenta de forma reproducible el efecto de una recompensa de longitud adaptativa sobre el razonamiento matematico en un modelo de 7B, con evaluacion externa publicada en cuatro benchmarks (AIME24, AMC23, MATH500 y Minerva) y una precision media del 46,96 %. No obstante, se trata de un artefacto de investigacion con 31 descargas y sin validacion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivado de DeepSeek-R1-Distill-Qwen-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el limite de respuesta usado en entrenamiento y evaluacion es de 4096 tokens) |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos en float32) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de DeepSeek-R1-Distill-Qwen-7B: un transformer decoder-only denso de 7.615.616.512 parametros, con atencion causal estandar y sin componentes MoE ni SSM. El checkpoint no introduce cambios estructurales respecto al modelo base; la innovacion reside en el procedimiento de optimizacion.

El entrenamiento aplica SA-MRPO con gamma = 1 y semilla 45. La senal de recompensa combina dos terminos: correccion de la respuesta y una recompensa cuadratica de longitud con cotas (L_min, L_max) = (1024, 2048) tokens, lo que configura un regimen de razonamiento adaptativo que penaliza respuestas demasiado largas o demasiado cortas. Se ejecuto una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y limite de 4096 tokens por respuesta. El resultado es el checkpoint final de la politica, almacenado en float32.

## Capacidades

- Generacion de texto autoregresiva con cadena de razonamiento (el modelo base es una destilacion de DeepSeek-R1, por lo que produce trazas de razonamiento antes de la respuesta final).
- Razonamiento matematico y resolucion de problemas de competicion, evaluado en AIME24, AMC23, MATH500 y Minerva.
- Razonamiento adaptativo: la recompensa de longitud ajusta el numero de tokens de respuesta segun la dificultad, con medias observadas entre 538 y 1847 tokens.
- Generacion de codigo: no evaluada de forma especifica en la informacion disponible, aunque el modelo base Qwen2 tiene competencia en codigo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el uso de trazas de razonamiento largas es compatible con pipelines multi-paso, pero no hay evidencia publicada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no se documentan vision, audio ni modo thinking explicito; el modelo base emplea etiquetas think en sus trazas de razonamiento.

## Casos de uso

- Evaluacion academica de metodos de RL: el checkpoint sirve como referencia reproducible para comparar SA-MRPO frente a otras variantes de recompensa multiple, usando el script `scripts/eval_math.py` del codigo de publicacion y la configuracion `samrpo/configs/table6_adaptive.yaml`.
- Resolucion de problemas matematicos de competicion: con una precision del 76,60 % en MATH500 y 56,63 % en AMC23, es adecuado para generar soluciones paso a paso en entornos educativos o de investigacion, siempre con verificacion humana.
- Estudio del efecto de la longitud de respuesta: la recompensa cuadratica acotada permite analizar la relacion entre tokens de razonamiento y precision; por ejemplo, AIME24 requiere 1847 tokens de media frente a 538 en Minerva.
- Generacion de trazas de razonamiento para destilacion: las respuestas con etiquetas think del modelo pueden usarse como datos de entrenamiento para modelos mas pequenos en tareas matematicas.
- Linea base en experimentos de RL: al estar publicado en float32 y con semilla fija, permite reproducir exactamente el punto de partida de la Tabla 6 y la Figura 2 del articulo.
- Prototipado de asistentes de matematicas en local: con 7,6B parametros puede ejecutarse en una unica GPU consumer de gama alta en cuantizacion de 16 bits, lo que facilita pruebas offline sin depender de APIs.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4096 tokens, segun la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 26,67 | 1847 |
| AMC23 | 83 | 56,63 | 956 |
| MATH500 | 500 | 76,60 | 650 |
| Minerva | 272 | 27,94 | 538 |
| Media | | 46,96 | 998 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, mas memoria para el KV cache y activaciones; se recomienda al menos 40 GB.
- VRAM estimada en bf16/fp16: unos 15,3 GB para pesos, con margen para KV cache; cabe en una GPU de 24 GB.
- VRAM estimada en cuantizacion de 8 bits: unos 7,6 GB; en 4 bits, unos 3,8 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para float32; RTX 4090 (24 GB) o RTX A6000 (48 GB) en bf16.
- Cabe en GPU consumer: si, en RTX 4090 o RTX 3090 con bf16; en GPUs de 8-12 GB seria necesario cuantizar a 8 o 4 bits.
- Opciones de despliegue: transformers con `device_map="auto"` (documentado), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), vLLM y llama.cpp si se generan pesos GGUF (no publicados en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada. El script de evaluacion usa por defecto 4 GPUs (`--tp 4`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision matematica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g1_s45 | 7,62B | No disponible (limite de respuesta 4096) | 46,96 % de media en AIME24/AMC23/MATH500/Minerva | MIT | Hugging Face, 31 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (modelo base) | 7,62B | No disponible en esta ficha | No disponible en la informacion proporcionada | MIT | Hugging Face, ampliamente descargado |
| Qwen2-7B | 7,62B | No disponible en esta ficha | No disponible en la informacion proporcionada | Apache 2.0 (segun el modelo original) | Hugging Face |

La comparativa se limita a estas referencias porque la informacion proporcionada no incluye resultados de benchmarks de los modelos alternativos. El checkpoint es una variante fina del primero, con la misma arquitectura y licencia.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 31 descargas y 0 likes; no hay evidencia de validacion en produccion ni de robustez fuera de los benchmarks matematicos.
- La evaluacion se limita a cuatro benchmarks de matematicas con decodificacion greedy; no hay datos de MMLU, codigo, multilingue ni tareas abiertas.
- El modelo base es una destilacion de DeepSeek-R1, por lo que hereda el riesgo de alucinacion en trazas de razonamiento largas y de sesgos del dataset original, no documentados en esta ficha.
- La recompensa de longitud acotada a (1024, 2048) tokens puede sesgar el estilo de respuesta hacia longitudes dentro de ese rango, incluso cuando una respuesta mas corta seria suficiente.
- Los idiomas soportados no estan documentados; no se garantiza un rendimiento equilibrado fuera del ingles.
- La licencia MIT cubre los pesos y el modelo base, pero el uso comercial no ha sido validado por el autor; conviene revisar la licencia del modelo base y del dataset DeepScaleR-Preview antes de desplegar.
- El repositorio ocupa 30,5 GB por almacenar los pesos en float32; no se publican versiones cuantizadas, lo que incrementa los requisitos de hardware y ancho de banda.
- La fecha de creacion indicada en el Hub (2026-12-13) es posterior a la fecha actual conocida; debe verificarse la procedencia del artefacto antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g1_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuracion de entrenamiento citada: `samrpo/configs/table6_adaptive.yaml` (en el repositorio de codigo del autor, no enlazado en la informacion proporcionada)
- Script de evaluacion citado: `scripts/eval_math.py` (en el repositorio de codigo del autor, no enlazado en la informacion proporcionada)
- Articulo, blog o demo: no disponibles en la informacion proporcionada
