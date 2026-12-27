# XDE10/Qwen2.5-1.5B-Latent-MOPD-Step70

## Resumen

Qwen2.5-1.5B-Latent-MOPD-Step70 es un checkpoint de estudiante (paso 70) publicado por XDE10, inicializado a partir de `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`. Se ha entrenado con Latent-MOPD, una variante de destilacion con tres profesores (matematicas, codigo y logica) que combina ventaja de candidatos Top-16 con alineacion de estados ocultos de las tres ultimas capas.

El modelo conserva la arquitectura Qwen2.5 de 1.777.088.000 parametros y se distribuye en safetensors en precision `float32`, lo que explica los 7,1 GB del repositorio. Su relevancia practica radica en que demuestra una reproduccion de Latent-MOPD en una sola GPU y publica resultados cerrados en tareas de razonamiento (matematicas, BBH) y generacion de codigo (MBPP).

Es un checkpoint de investigacion con licencia MIT y trazas de uso muy bajas (16 descargas), por lo que debe evaluarse como material experimental reproducible antes que como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (familia Qwen2.5), base DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.777.088.000 (1,78 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | El checkpoint publicado esta en `float32`; no se documentan GGUF ni otras variantes |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-1.5B empleada como estudiante en DeepSeek-R1-Distill-Qwen-1.5B: un transformer denso con 1.777.088.000 parametros. El entrenamiento parte de ese checkpoint destilado de R1 y aplica Latent-MOPD con tres profesores especializados en matematicas, codigo y logica.

El metodo combina dos senales: una ventaja de candidatos Top-16 sobre las muestras generadas por el estudiante y una alineacion de estados ocultos en las tres ultimas capas entre estudiante y profesores. El autor documenta el proceso completo, los scripts y la configuracion de evaluacion en su repositorio de GitHub. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion disponible. El checkpoint publicado corresponde al paso 70 de un entrenamiento menor en una unica GPU.

## Capacidades

- Generacion de texto con modo de razonamiento en la linea del modelo R1 destilado del que parte.
- Resolucion de problemas matematicos, evaluada en Math Dev, AIME24 y AIME25.
- Generacion y completado de codigo, evaluada con MBPP mediante EvalPlus 0.3.1.
- Razonamiento logico y de sentido comun, evaluado con BBH.
- No se documentan capacidades de tool calling, function calling, uso de agentes ni vision en la informacion disponible.
- Capacidades multilingues no disponibles.

## Casos de uso

- Evaluacion comparativa de tecnicas de destilacion: util como checkpoint de referencia en el paso 70 para reproducir Latent-MOPD con tres profesores en una sola GPU y medir el efecto de la alineacion de ultimas capas.
- Ensenanza de matematicas de nivel de competicion: los resultados en AIME24 (50,42%) y AIME25 (36,88%) permiten usarlo como generador de soluciones paso a paso con verificacion posterior.
- Generacion de codigo en entornos de investigacion: el 70,90% en MBPP (EvalPlus, 378x2) lo hace adecuado para prototipos de autocompletado o tests unitarios, siempre con revision humana.
- Investigacion sobre razonamiento multi-paso: su rendimiento en BBH (68,15% sobre 1080 problemas) permite analizar cadenas de razonamiento largas en un modelo de 1,78 B ejecutable en GPU consumer.
- Docencia y desarrollo de pipelines de evaluacion: sirve para montar arneses de evaluacion (EvalPlus, benchmarks de matematicas) en torno a un modelo pequeno y de licencia permisiva.
- Clasificacion y resumen de problemas tecnico-cientificos: aprovechable como base para ajuste adicional en tareas de dominio reducido, dado el coste bajo de inferencia en GPU de gama media.

## Benchmarks y rendimiento

Resultados publicados por el autor para el paso 70, segun el README del repositorio:

| Benchmark | Configuracion | Resultado |
|---|---|---|
| Math Dev | 256 problemas | 87,50% (224/256) |
| AIME24 | 30x16 | 50,42% |
| AIME25 | 30x16 | 36,88% |
| BBH | 1080x1 | 68,15% |
| MBPP | EvalPlus 0.3.1, 378x2, prompt y extraccion ajustados | 70,90% |

No se publican comparaciones contra modelos similares en la informacion disponible.

## Requisitos de hardware

- El checkpoint se publica en `float32`: los pesos ocupan aproximadamente 7,1 GB, por lo que hacer inferencia completa en ese formato requiere en torno a 8-10 GB de VRAM contando overhead.
- En `float16`/`bfloat16` el modelo ronda los 3,6 GB de pesos, lo que cabe en una RTX 3060 12 GB, RTX 4070 o RTX 4090.
- Cuantizado a 8 bits (aproximadamente 2 GB) o 4 bits (aproximadamente 1 GB) puede ejecutarse en GPU de 8 GB o, con llama.cpp, en CPU.
- GPU recomendadas: cualquier aceleradora con 8 GB o mas (RTX 3060/4070/4090, A10, L4). En A100 o H100 es viable pero innecesario por tamano.
- Opciones de despliegue: transformers con safetensors en `float32` o `bfloat16`; no se documentan pesos GGUF ni disponibilidad de Ollama, vLLM o TGI en esta informacion, aunque es posible convertir el checkpoint.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Latent-MOPD-Step70 | 1,78 B | No disponible | Math Dev 87,50%; AIME24 50,42% | MIT | Hugging Face (16 descargas) |
| DeepSeek-R1-Distill-Qwen-1.5B (modelo base) | 1,78 B | No disponible | No disponible en esta informacion | MIT | Hugging Face |
| Qwen2.5-1.5B (modelo original) | 1,78 B | No disponible | No disponible en esta informacion | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos directamente relacionados por el autor; no se aportan cifras de los modelos de referencia en la informacion disponible.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 70) de una reproduccion experimental en una sola GPU: puede no representar el punto optimo del entrenamiento.
- El README indica que la evaluacion de MBPP usa prompt y extraccion ajustados, lo que dificulta la comparacion directa con cifras publicadas por otros modelos.
- No se documentan idiomas soportados ni longitud de contexto: conviene verificarlos antes de un uso multilingue o de conversaciones largas.
- Riesgo de alucinacion propio de modelos de 1,78 B en dominios fuera de matematicas, codigo y logica.
- La generacion de codigo debe verificarse con tests: el rendimiento en MBPP no garantiza correccion en codigo propietario o de larga extension.
- Licencia MIT permisiva, pero el autor no documenta una evaluacion de sesgos ni restricciones de uso adicionales.
- Trazas de uso minimas (16 descargas, 0 likes): no hay evidencia comunitaria de estabilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XDE10/Qwen2.5-1.5B-Latent-MOPD-Step70
- Repositorio de entrenamiento y evaluacion: https://github.com/XDE10/qwen-three-teacher-latent-mopd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- EvalPlus 0.3.1 (herramienta de evaluacion citada): https://github.com/evalplus/evalplus
