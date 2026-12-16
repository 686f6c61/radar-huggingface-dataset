# noMushroom/samrpo-table6_adaptive-samrpo_g0.75_s44

## Resumen

samrpo-table6_adaptive-samrpo_g0.75_s44 es un checkpoint experimental de investigacion publicado por el usuario noMushroom, derivado del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. Se trata de un ajuste fino mediante aprendizaje por refuerzo con multiples recompensas (SA-MRPO, con gamma = 0.75) orientado a tareas de razonamiento matematico, en el que se combina una recompensa de correccion con una recompensa cuadratica de longitud con ventana (L_min, L_max) = (1024, 2048) tokens.

El modelo tiene 7.615.616.512 parametros y hereda la arquitectura transformer Qwen2 del modelo base, con una ventana de contexto no especificada en la informacion disponible. Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto reproducible para evaluar el efecto de politicas de recompensa adaptativas sobre la longitud de las respuestas en modelos de razonamiento. El autor lo vincula explicitamente a las tablas 6 y 4 y a las figuras 2, 3 y 5 de su publicacion.

El entrenamiento consistio en una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y limite de respuesta de 4.096 tokens. Los pesos se publican en float32 bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (heredada de DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un transformer denso de la familia Qwen2 destilado a partir de DeepSeek-R1, y aplica sobre el un ajuste fino con aprendizaje por refuerzo. El algoritmo empleado es SA-MRPO (multi-reward policy optimization) con gamma = 0.75, configurado en el fichero `samrpo/configs/table6_adaptive.yaml` del codigo del autor. La funcion de recompensa combina una senal de correccion de la respuesta con una penalizacion cuadratica de longitud acotada entre 1.024 y 2.048 tokens, de modo que el modelo aprende a ajustar la extension de su razonamiento en funcion de la dificultad del problema.

El entrenamiento se realizo durante una sola epoca (149 pasos) sobre el conjunto DeepScaleR-Preview, generando 4 respuestas por prompt y procesando 256 prompts por paso, con tasa de aprendizaje 1e-6 y un limite de 4.096 tokens por respuesta. No se indica en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas adicionales de RLHF o DPO. La innovacion tecnica principal es la propia politica de recompensa adaptativa de longitud, no cambios arquitectonicos: el modelo mantiene la estructura y el tokenizador del modelo base.

## Capacidades

- Generacion de texto y razonamiento paso a paso con etiquetas think, heredadas del modelo base DeepSeek-R1-Distill-Qwen-7B.
- Resolucion de problemas matematicos de competicion y de nivel universitario, con control implicito de la longitud del razonamiento.
- Razonamiento multi-paso con cadenas de pensamiento acotadas por la recompensa de longitud.
- Generacion de codigo y matematicas basicas derivadas de la destilacion del modelo base, aunque no evaluadas de forma especifica en la model card.
- Soporte multilingue: no disponible; no se documentan idiomas soportados.
- Soporte de tool calling y function calling: no documentado.
- Capacidades de agente, vision o audio: no documentadas; el pipeline es exclusivamente text-generation.

## Casos de uso

- Evaluacion academica de politicas de recompensa: el checkpoint sirve para reproducir los resultados de las tablas 6 y 4 del trabajo del autor y comparar el efecto de gamma = 0.75 frente a otras configuraciones de SA-MRPO sobre la precision y la longitud media de las respuestas.
- Investigacion sobre eficiencia de razonamiento: permite medir cuanto se reduce la longitud media de respuesta (843 tokens de media en la evaluacion externa) manteniendo precision en MATH500 y AMC23, un punto de partida para estudiar el equilibrio entre coste de inferencia y exactitud.
- Generacion de soluciones matematicas con presupuesto de tokens: en escenarios donde el coste por consulta importa, el modelo produce respuestas mas cortas que el modelo base en problemas de dificultad media, lo que reduce el consumo de GPU por consulta.
- Banco de pruebas de pipelines de evaluacion matematica: el autor proporciona `scripts/prepare_matheval.py` y `scripts/eval_math.py`, de modo que el checkpoint puede integrarse directamente en un flujo de evaluacion reproducible en AIME24, AMC23, MATH500 y Minerva.
- Ajuste fino posterior como punto de partida: al estar liberado en float32 y bajo licencia MIT, puede usarse como inicializacion para experimentos propios de RL sobre dominios matematicos o cientificos.
- Estudio de destilacion y RL combinados: permite analizar como se comporta un modelo destilado de 7B cuando se le aplica RL con recompensas multiples, en contraste con el modelo base sin ajuste.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4.096 tokens, segun la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 23,33 | 1.351 |
| AMC23 | 83 | 62,65 | 938 |
| MATH500 | 500 | 77,80 | 566 |
| Minerva | 272 | 29,78 | 518 |
| Media | | 48,39 | 843 |

No se han publicado en la informacion disponible resultados comparativos frente al modelo base ni frente a otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, mas memoria para el contexto y las activaciones; no cabe en GPU de consumo.
- VRAM estimada en bfloat16 o float16: en torno a 15,2 GB para pesos, lo que requiere GPU de 24 GB o superior para un contexto razonable.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 7,6 GB; con 4 bits, en torno a 3,8 GB. Estos valores son estimaciones a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: A100 40 GB o 80 GB, H100, L40S o RTX 4090 de 24 GB para inferencia en bfloat16. El script de evaluacion del autor usa por defecto 4 GPU (`--tp`), lo que sugiere un despliegue multi-GPU para la evaluacion completa.
- Cabe en GPU de consumo en cuantizaciones de 4 u 8 bits, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub) y, previsiblemente, vLLM o llama.cpp tras conversion a GGUF, aunque no estan documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g0.75_s44 | 7,6B | no disponible | RL multi-recompensa sobre R1-Distill-Qwen-7B | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B | no disponible en esta ficha | Destilacion de DeepSeek-R1 sobre Qwen2-7B | MIT | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6B | no disponible en esta ficha | Ajuste instruccional generalista | Apache 2.0 (segun el modelo original) | Hugging Face |

La comparativa se limita a modelos de tamano equivalente; no se dispone de datos de rendimiento del modelo base ni de alternativas en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de precision.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 36 descargas y 0 likes; no hay evidencia de validacion en produccion ni de uso extendido.
- El ajuste se limita a un unico dominio (matematicas) y a un unico dataset (DeepScaleR-Preview); el rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en problemas matematicos: la precision media es del 48,39 %, con un 23,33 % en AIME24, por lo que no es fiable como sistema autonomo de resolucion sin verificacion.
- La recompensa de longitud puede inducir respuestas demasiado cortas en problemas que requieren razonamiento extenso; el limite inferior de 1.024 tokens no garantiza calidad en problemas muy dificiles.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integracion en pipelines que requieran llamadas a funciones.
- Licencia MIT: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales que conviene verificar antes de un despliegue comercial.
- Los pesos se publican en float32 (30,5 GB de repositorio), lo que complica su descarga y despliegue sin conversion previa.
- El contexto maximo no esta documentado, por lo que no se puede garantizar el comportamiento con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.75_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuracion de entrenamiento citada: `samrpo/configs/table6_adaptive.yaml` (en el repositorio de codigo del autor, no enlazado en la informacion disponible)
- Scripts de evaluacion citados: `scripts/prepare_matheval.py` y `scripts/eval_math.py` (en el repositorio de codigo del autor, no enlazados en la informacion disponible)
