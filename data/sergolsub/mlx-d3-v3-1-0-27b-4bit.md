# sergolsub/mlx-d3-v3.1.0-27B-4bit

## Resumen

mlx-d3-v3.1.0-27B-4bit es una conversión a 4 bits en formato MLX del modelo vllm-sr/d3, publicada por el usuario sergolsub para su ejecución en Apple Silicon mediante la librería mlx_lm. No se trata de un modelo nuevo ni de un fine-tune: el autor indica explícitamente que no hay reentrenamiento ni cambios de arquitectura, sino una cuantización derivada de su propia conversión a 8 bits, que a su vez parte de los pesos bf16 originales de vllm-sr/d3. El modelo cuenta con 26.085.330.160 parámetros totales (unos 26B, comercializado como 27B) y se distribuye bajo licencia Apache 2.0 heredada del repositorio upstream.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo de ~26B parámetros en un Mac mini M4 Pro de 48 GB de memoria unificada, con un peso en disco de 14,87 GB y un pico de memoria residente de 15,52 GB. Por otro, el autor documenta de forma inusualmente rigurosa la pérdida de calidad introducida por la cuantización, comparando las versiones bf16, 8 bits y 4 bits sobre el mismo conjunto de evaluación y la misma máquina, con métricas de accuracy, PPL y divergencia KL a nivel de salida.

El modelo no es un generador de texto conversacional al uso: la model card lo presenta como un modelo de decisión con cabezas específicas (tipos noul, choice y score) que se invocan mediante un método `decide()`. Esa naturaleza condiciona por completo sus capacidades, casos de uso y benchmarks, que giran en torno a tareas de clasificación y decisión estructurada más que a generación libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabezas de decisión (custom_code, familia qwen3_5); detalles completos no disponibles |
| Parametros totales | 26.085.330.160 (~26B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín (MLX), derivada de una conversión previa a 8 bits; misma group size |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de vllm-sr/d3; prevalece la del repositorio upstream en caso de conflicto) |
| Formato de pesos | safetensors en layout MLX (25 shards), más readout.safetensors y glue de inferencia en Python |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo original más allá de las etiquetas de Hugging Face, que lo asocian a la familia qwen3_5 y a código personalizado (custom_code). El repositorio incluye `config.json`, `tokenizer.json`, `chat_template.jinja`, `decision_config.json` y `joint_config.json`, lo que sugiere una estructura con cabezas de decisión acopladas a un backbone transformer. El autor no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; todos esos datos deben considerarse no disponibles.

Lo que sí está documentado con precisión es el proceso de cuantización. La versión 4 bits se obtuvo desquantizando la conversión a 8 bits del autor y recuantizando en 4 bits afín con el mismo tamaño de grupo, sin reentrenamiento. El pipeline de conversión y evaluación se apoya en scripts propios (`output_kl.py`, `kl_weight_audit.py`) que calculan la divergencia KL entre las distribuciones de decisión del modelo original en bf16 y las de cada versión cuantizada. La auditoría KL a nivel de peso por tensor no se ejecutó para este repositorio, por lo que ese dato concreto no está disponible.

## Capacidades

- Toma de decisiones estructuradas: el modelo expone un método `decide()` que recibe un texto y un esquema de tareas, y devuelve una respuesta por cada tarea definida.
- Decisiones de tipo noul: preguntas de sí/no con instrucciones, evaluadas en el conjunto de evaluación con un 85,0% de acierto en 4 bits frente al 87,5% en bf16.
- Decisiones de tipo choice: selección entre criterios con etiqueta y descripción, con un 96,0% de acierto idéntico al bf16.
- Decisiones de tipo score: puntuación sobre una escala de criterios ordenados (por ejemplo, cosmetic, annoying, blocks), con un 84,0% idéntico al bf16.
- Procesamiento de texto de tickets y consultas: los ejemplos de la model card son incidencias de soporte (cobros duplicados, pedidos sin actualizar, errores de cuota de disco).
- Generación de texto libre, razonamiento abierto, código, matemáticas, visión o audio: no documentados en la información disponible.
- Tool calling, function calling y razonamiento multi-paso en agentes: no documentados.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Modo thinking: no documentado.

## Casos de uso

- Triaje de tickets de soporte: clasificar cada incidencia entrante en un equipo (billing, shipping, etc.) mediante una decisión de tipo choice, con un 96,0% de acierto medido en el conjunto de evaluación del autor y una latencia mediana de 2,1 segundos por decisión en un M4 Pro.
- Detección de solicitudes de reembolso: usar una decisión noul para responder si el cliente pide reembolso, integrándolo en un flujo previo a la gestión manual; el 85,0% de acierto en 4 bits lo hace viable como filtro de primera pasada, no como sustituto de revisión humana.
- Priorización por severidad: asignar un score (cosmetic, annoying, blocks) a cada error reportado para ordenar la cola de trabajo de un equipo de ingeniería, aprovechando que la métrica score se mantiene idéntica al bf16 tras la cuantización.
- Enrutado de correos o formularios: combinar varias decisiones independientes sobre el mismo texto (equipo, reembolso, severidad) en una sola llamada por tarea, tal como muestra la model card, para construir un clasificador multi-etiqueta ligero.
- Procesamiento local en estación de trabajo Apple: desplegar el modelo en un Mac mini M4 Pro de 48 GB para clasificación de datos sensibles sin enviar texto a la nube, con 15,52 GB de pico de memoria residente y 7,42 s de carga.
- Etiquetado y auditoría de datasets: usar el modelo como anotador automático de decisiones estructuradas sobre corpus internos, con la ventaja de que la pérdida de calidad frente al bf16 está cuantificada (KL media de 7,18e-03 nats por fila).
- Prototipado de sistemas de decisión: validar rápidamente esquemas de decisión (tipos noul, choice, score) antes de invertir en un modelo mayor o en un servicio gestionado, dado el reducido peso en disco de 14,87 GB.

## Benchmarks y rendimiento

Los datos disponibles son del conjunto de evaluación propio del autor, no de benchmarks públicos estándar (MMLU, HumanEval, GSM8K no aparecen). Se presentan las tres versiones medidas en la misma máquina (Mac mini M4 Pro 48 GB):

| Version | Accuracy | noul | choice | score | PPL | KL salida vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 88,9% | 87,5% | 96,0% | 84,0% | 1,977 | referencia | 52,17 GB | 212.108 ms |
| 8 bits (MLX) | 88,9% | 87,5% | 96,0% | 84,0% | 1,981 | 1,81e-04 | 28,15 GB | 2.141 ms |
| 4 bits (MLX) | 87,8% | 85,0% | 96,0% | 84,0% | 1,959 | 7,18e-03 | 14,87 GB | 2.114 ms |

Divergencia KL por fila sobre las filas respondidas por ambas versiones:

| Par | Filas | Media | p95 | Max |
|---|---|---|---|---|
| original → 8 bits | 100 | 1,81e-04 | 5,51e-04 | 6,26e-03 |
| 8 bits → 4 bits | 100 | 7,16e-03 | 3,36e-02 | 9,07e-02 |
| original → 4 bits | 100 | 7,18e-03 | 3,42e-02 | 9,45e-02 |

Rendimiento medido en Mac mini M4 Pro 48 GB con MLX 4 bits: latencia mediana de decisión de 2.114 ms y 0,71 decisiones cortas por segundo sostenidas. La latencia del bf16 original (212.108 ms) refleja una ejecución sin optimizar en esa misma máquina y no es comparable como referencia de producción.

## Requisitos de hardware

- VRAM o memoria unificada: 15,52 GB de pico residente medidos con MLX 4 bits; el peso en disco es de 14,87 GB.
- Hardware validado: Mac mini M4 Pro con 48 GB de memoria unificada, con 7,42 s de tiempo de carga.
- GPU NVIDIA: no hay datos de despliegue en CUDA para esta conversión; los pesos están en layout MLX y el glue de inferencia es Python específico (`d3_mlx.py`), por lo que no es directamente portable a vLLM, TGI o llama.cpp.
- GPU de consumo: cabe en equipos Apple Silicon con al menos 16 GB de memoria unificada según el pico medido, aunque no se documentan pruebas en configuraciones menores de 48 GB.
- Opciones de despliegue: `mlx_lm` y el cargador propio del repositorio (`from d3_mlx import D3`); no se documentan Ollama, llama.cpp, vLLM ni TGI para esta conversión.
- Throughput: 0,71 decisiones cortas por segundo sostenidas en el hardware medido; la latencia crece con la longitud de la decisión, por lo que las cifras aplican a decisiones cortas.

## Comparativa con modelos similares

La información disponible solo permite comparar con las otras versiones del mismo modelo, no con alternativas de otros autores:

| Modelo | Parametros | Contexto | Accuracy (eval del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sergolsub/mlx-d3-v3.1.0-27B-4bit | ~26B | no disponible | 87,8% | Apache 2.0 | Hugging Face, MLX |
| sergolsub/d3-v3.1.0-27B-MLX-8bit | ~26B | no disponible | 88,9% | Apache 2.0 | Hugging Face, MLX |
| vllm-sr/d3 (bf16) | ~26B | no disponible | 88,9% | Apache 2.0 | Hugging Face |

No se dispone de datos para comparar con modelos de decisión o clasificación de otros autores; esa comparativa figura como no disponible.

## Limitaciones y advertencias

- Naturaleza del artefacto: es una cuantización, no un modelo entrenado; cualquier limitación del modelo vllm-sr/d3 original se hereda sin cambios.
- Pérdida de calidad medible: la cuantización a 4 bits reduce el acierto global del 88,9% al 87,8% y el de las decisiones noul del 87,5% al 85,0%; la KL media de salida frente al bf16 es de 7,18e-03 nats, con un máximo por fila de 9,45e-02.
- Sesgos: no documentados en la información disponible; al no conocerse la composición del dataset de entrenamiento original, no es posible evaluar sesgos de género, idioma o dominio.
- Alucinación: el modelo está orientado a decisiones estructuradas con esquemas cerrados, lo que reduce el riesgo de texto inventado, pero no hay evaluación publicada de robustez ante entradas ambiguas o fuera de distribución.
- Idiomas: no se especifican los idiomas soportados; los ejemplos de la model card están en inglés y no hay garantía documentada para castellano.
- Contexto: la longitud de contexto no está disponible, lo que impide planificar despliegues con documentos largos.
- Portabilidad: los pesos en layout MLX y el cargador `d3_mlx.py` atan el uso a Apple Silicon; no hay ruta documentada a CUDA, vLLM, TGI o llama.cpp.
- Licencia: Apache 2.0 permite uso comercial, pero el autor advierte de que prevalece la licencia del repositorio upstream en caso de conflicto; conviene revisar el LICENSE de vllm-sr/d3 antes de producción.
- Madurez: el repositorio tiene 104 descargas, 0 likes y fue creado y actualizado el mismo día (22 de noviembre de 2026), sin pipeline declarado ni resultados de benchmarks públicos; debe tratarse como un artefacto experimental.
- Evaluación limitada: las métricas provienen de un conjunto propio de 100 filas, insuficiente para garantizar comportamiento en dominios distintos al de soporte al cliente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/mlx-d3-v3.1.0-27B-4bit
- Modelo original: https://huggingface.co/vllm-sr/d3
- Conversión a 8 bits del mismo autor: https://huggingface.co/sergolsub/d3-v3.1.0-27B-MLX-8bit
