# noMushroom/samrpo-table6_adaptive-focal_s43

## Resumen

samrpo-table6_adaptive-focal_s43 es un checkpoint de investigacion derivado por ajuste fino con aprendizaje por refuerzo (RL) a partir de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicado por el usuario noMushroom. No se trata de un modelo nuevo entrenado desde cero, sino del resultado de un experimento de RL con multiples recompensas (SA-MRPO, "Sampling-based Adaptive Multi-Reward Policy Optimization") cuyo objetivo es controlar la longitud de las cadenas de razonamiento sin degradar la correccion de las respuestas. Concretamente, este checkpoint combina una recompensa de correccion con una recompensa cuadratica de longitud que penaliza las respuestas fuera del intervalo de 1024 a 2048 tokens.

El modelo hereda la arquitectura transformer decoder-only de Qwen2 sobre la que se construye DeepSeek-R1-Distill-Qwen-7B, con 7.615.616.512 parametros en precision float32. Su interes es fundamentalmente metodologico: sirve para reproducir las tablas 4 y 6 y las figuras 2 y 3 de un articulo sobre RL con recompensas adaptativas, y permite estudiar como un ajuste de recompensa focal modifica el comportamiento de razonamiento de un modelo destilado de R1.

Por su naturaleza de checkpoint experimental, no es un modelo pensado para produccion generalista: su evaluacion publicada se limita a cuatro benchmarks de matematicas (AIME24, AMC23, MATH500 y Minerva) con decodificacion greedy y un limite de 4096 tokens de respuesta. La licencia MIT del modelo base se mantiene para estos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con RL sobre DeepSeek-R1-Distill-Qwen-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento usa respuestas de hasta 4096 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos publicados en float32 (compatibles con cuantizacion estandar de transformers/bitsandbytes, no confirmada por el autor) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-7B |
| Metodo de entrenamiento | SA-MRPO con Focal Reward, semilla 43 |
| Tamano del repositorio | 30.5 GB |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only de la familia Qwen2 con 7.6 mil millones de parametros, destilado a partir de DeepSeek-R1 y especializado en razonamiento paso a paso con cadenas de pensamiento. Sobre esa base, el autor aplica una fase de RL con multiples recompensas: una recompensa de correccion (verificacion de la respuesta final, tipica en tareas de matematicas) y una recompensa cuadratica de longitud con intervalo objetivo (L_min, L_max) = (1024, 2048) tokens. La variante "focal" de la recompensa concentra la senal en las respuestas que caen fuera de ese intervalo, de modo que el modelo aprenda a ajustar la extension del razonamiento de forma adaptativa segun la dificultad del problema.

El entrenamiento se realizo durante una sola epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas muestreadas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de 4096 tokens por respuesta. El checkpoint publicado corresponde al paso final de la politica en float32. La configuracion exacta esta disponible en el codigo del autor como `samrpo/configs/table6_adaptive.yaml`, lo que facilita la reproducibilidad del experimento. No se documentan en la informacion disponible detalles sobre el volumen total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de DPO o RLHF adicional.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, heredado del modelo destilado de DeepSeek-R1.
- Resolucion de problemas de competicion (AIME, AMC, MATH, Minerva) con cadenas de razonamiento de longitud controlada.
- Control adaptativo de la longitud del razonamiento: la recompensa focal empuja las respuestas hacia el intervalo de 1024 a 2048 tokens cuando el problema lo justifica.
- Generacion de codigo y matematicas basicas, como capacidad residual del modelo base (no evaluada especificamente en este checkpoint).
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este checkpoint.
- Capacidades multilingues: no documentadas en la informacion proporcionada.
- Formato conversacional: el pipeline declarado es text-generation y el modelo es compatible con text-generation-inference y endpoints.
- Modo de razonamiento: emplea las etiquetas think propias de la familia R1 en la generacion de cadenas de pensamiento.

## Casos de uso

- Reproduccion de resultados de investigacion: el checkpoint esta disenado para reproducir las tablas 4 y 6 y las figuras 2 y 3 del articulo de SA-MRPO, ejecutando `python -m samrpo.evaluate --model noMushroom/samrpo-table6_adaptive-focal_s43`.
- Estudio del efecto de recompensas de longitud en RL: permite comparar, frente a otros checkpoints de la misma familia, como una recompensa focal cuadratica altera el numero medio de tokens de razonamiento (576 de media en la evaluacion publicada) manteniendo la precision.
- Evaluacion de tecnicas de eficiencia en razonamiento: util para medir el compromiso entre precision y coste de inferencia en tareas de matematicas, ya que las respuestas se mantienen en torno a 458-725 tokens segun el benchmark.
- Generacion de soluciones matematicas con extension acotada: adecuado en escenarios donde se necesita un razonamiento verificable pero con un presupuesto de tokens controlado, como tutoria automatica de problemas de competicion.
- Base para nuevos experimentos de RL: al estar publicado con la configuracion y el codigo de evaluacion, sirve como punto de partida para probar otras funciones de recompensa o hiperparametros.
- Analisis de robustez de modelos destilados: permite estudiar como el ajuste fino con RL sobre un destilado de R1 afecta a su comportamiento en benchmarks de matematicas fuera del conjunto de entrenamiento.
- Prototipado en entornos de investigacion con transformers: su integracion via `AutoModelForCausalLM` con `device_map="auto"` facilita experimentos rapidos en una sola GPU.

## Benchmarks y rendimiento

Evaluacion externa publicada por el autor, con decodificacion greedy y limite de 4096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 23.33 | 725 |
| AMC23 | 83 | 51.81 | 661 |
| MATH500 | 500 | 71.60 | 458 |
| Minerva | 272 | 26.10 | 463 |
| Media | | 43.21 | 576 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos mismos benchmarks, ni datos de MMLU, HumanEval o GSM8K para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30.5 GB solo para los pesos, mas memoria para el contexto y las activaciones; requiere GPU de 40 GB o superior (A100 40/80 GB, H100).
- En bfloat16: unos 15.2 GB de pesos, viable en GPU de 24 GB (RTX 4090, L4, A10) con margen limitado para contexto largo.
- En cuantizacion de 8 bits: en torno a 7.6 GB; en 4 bits, en torno a 3.8-4.5 GB, lo que permitiria ejecucion en GPU de consumo como RTX 3060/4060 Ti de 8-16 GB, aunque el autor no confirma soporte de cuantizacion para este checkpoint.
- Despliegue: transformers con `device_map="auto"` es la via documentada; el modelo declara compatibilidad con text-generation-inference y endpoints. No se documenta soporte verificado de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia indirecta, la evaluacion publicada genera respuestas de 458-725 tokens de media con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-focal_s43 | 7.6 B | No disponible | RL con recompensas multiples sobre R1-Distill-Qwen-7B | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7.6 B | No disponible en esta ficha | Destilacion de razonamiento de R1 sobre Qwen2-7B | MIT | Hugging Face |
| Qwen2.5-7B-Instruct | 7.6 B | 32 768 tokens (segun documentacion publica de Qwen, no verificada en esta busqueda) | Instruccion generalista | Apache 2.0 | Hugging Face |

La comparacion de rendimiento frente a estos modelos en los mismos benchmarks no esta disponible en la informacion proporcionada; el checkpoint solo publica sus propios resultados en AIME24, AMC23, MATH500 y Minerva.

## Limitaciones y advertencias

- Checkpoint experimental de investigacion: no esta validado para uso en produccion ni para tareas fuera de matematicas y razonamiento.
- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar el modelo base, puede reproducir sesgos de los datos de destilacion de DeepSeek-R1.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; la evaluacion se limita a problemas con respuesta verificable, por lo que el comportamiento en preguntas abiertas no esta caracterizado.
- Idiomas: no se documenta que idiomas soporta; la evaluacion publicada es en ingles.
- Contexto: la longitud de contexto nativa no se especifica; el entrenamiento y la evaluacion usan un limite de 4096 tokens de respuesta, lo que sugiere que no se debe asumir un contexto largo.
- Licencia: MIT, heredada del modelo base, lo que permite uso comercial segun los terminos de dicha licencia, aunque el autor no ofrece garantias de calidad para ese fin.
- Reproducibilidad: depende de la configuracion `samrpo/configs/table6_adaptive.yaml` y del codigo de evaluacion del autor; sin ellos, los resultados pueden no replicarse.
- Metrica de precision limitada: AIME24 solo tiene 30 problemas, por lo que la precision de 23.33% tiene un intervalo de confianza amplio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-focal_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
