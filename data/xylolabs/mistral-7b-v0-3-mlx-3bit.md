# Xylolabs/Mistral-7B-v0.3-MLX-3bit

## Resumen

Mistral-7B-v0.3-MLX-3bit es una cuantizacion a 3 bits del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo original, desarrollado por Mistral AI, es un transformer decoder-only de 7.248 millones de parametros con una ventana de contexto de 32.768 tokens y un vocabulario extendido a 32.768 entradas respecto a la version v0.2. Esta version cuantizada reduce el peso del repositorio a 3,53 GB, lo que permite ejecutarlo en equipos con memoria unificada limitada.

La relevancia de esta ficha radica en que ofrece un punto de entrada de bajo coste de memoria para el modelo Mistral 7B en hardware Apple, a costa de una perdida de fidelidad medible frente a la referencia BF16. El autor publica metricas de divergencia KL y de acuerdo top-1 frente al modelo completo, lo que permite evaluar el compromiso entre tamano y calidad antes de desplegarlo. No es un modelo nuevo ni afinado: es una conversion de pesos del base, sin instrucciones ni mecanismos de moderacion.

El modelo se distribuye bajo licencia Apache 2.0, heredada del base, y esta pensado para generacion de texto en ingles principalmente. Al ser una cuantizacion agresiva (por debajo de 4,5 bits por peso), su uso recomendado es en escenarios con restricciones de memoria donde se acepte una degradacion controlada de la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 7B v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredado del base v0.3) |
| Tipos de cuantizacion | 3 bits (formato MLX); el autor publica tambien variantes de 4, 6 y 8 bits |
| Idiomas soportados | no disponible (el base esta orientado principalmente a ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 3,5 GB (3,53 GB para los pesos de 3 bits) |
| Libreria | mlx |
| Modelo base | mistralai/Mistral-7B-v0.3 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral 7B v0.3: un transformer decoder-only con atencion por ventana deslizante (sliding window attention), activacion SwiGLU, normalizacion RMSNorm y embeddings rotatorios (RoPE). El modelo base fue entrenado por Mistral AI sobre un corpus no detallado publicamente en la model card, y la v0.3 se diferencia de la v0.2 unicamente por la ampliacion del vocabulario a 32.768 tokens. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; el modelo es un base, no un instruct.

Esta version concreta no ha sido reentrenada: Xylolabs ha convertido y cuantizado los pesos del base a 3 bits en formato MLX. La model card reporta metricas de fidelidad frente a una referencia BF16 ejecutada en GPU completa, con un control de auto-KL de 0,000000. Para el archivo de 3 bits se reporta una divergencia KL de 0,057627 en WikiText-2 con un acuerdo top-1 del 89,64 %, una KL de 0,044853 en el conjunto de chat con top-1 del 90,94 %, y una KL de 0,040110 en held-out con top-1 del 90,55 %. Ademas, la comprobacion de respuesta (answer check) pasa 7 de 7. El autor advierte que esta por debajo de 4,5 bits por peso y lo recomienda para uso con memoria limitada.

## Capacidades

- Generacion de texto autoregresiva en ingles, con coherencia multi-turno dentro de la ventana de contexto.
- Razonamiento basico y respuesta a preguntas sobre conocimiento general, limitado por ser un modelo base sin afinado instructivo.
- Generacion de codigo y matematicas a nivel basico, sin garantias de correccion en tareas complejas.
- No soporta tool calling ni function calling de forma nativa (no es un modelo instruct ni ha sido entrenado para ello).
- No soporta modo thinking, vision, audio ni otras capacidades multimodales.
- Capacidades multilingues limitadas y no documentadas; el vocabulario ampliado a 32.768 tokens mejora la tokenizacion pero no implica soporte multilingue declarado.
- No dispone de mecanismos de moderacion ni guardrails, segun advierte la model card del base.

## Casos de uso

- Prototipado local en Mac con memoria unificada limitada: cargar el modelo en MLX permite experimentar con un 7B en equipos de 8-16 GB de RAM unificada, aceptando la perdida de fidelidad del 3 bits para pruebas rapidas de generacion.
- Generacion de texto offline en aplicaciones de escritorio: al caber en 3,53 GB, se puede empaquetar en una app macOS que genere borradores o resumentes sin conexion.
- Fine-tuning ligero sobre el base cuantizado: util para experimentar con adaptadores sobre un modelo de bajo coste de memoria antes de escalar a la version de 8 bits.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de 3 bits frente a 4, 6 y 8 bits usando las metricas KL y top-1 publicadas por el autor.
- Docencia y experimentacion con MLX: permite demostrar el flujo de cuantizacion y ejecucion en Apple Silicon con un modelo conocido y licencia permisiva.
- Generacion de codigo asistida en local para tareas simples: integrable en scripts de autocompletado o generacion de snippets donde la latencia y la memoria importan mas que la precision absoluta.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a la referencia BF16 (control de auto-KL 0,000000), no benchmarks estandar de tareas como MMLU o HumanEval.

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 3,53 GB | 0,057627 | 89,64 % | 0,044853 | 90,94 % | 0,040110 | 90,55 % | 7/7 |
| Xylolabs MLX 4-bit | 4,20 GB | 0,017594 | 93,20 % | 0,012895 | 94,82 % | 0,016213 | 93,12 % | no disponible |
| Xylolabs MLX 6-bit | 6,07 GB | 0,001082 | 98,26 % | 0,000843 | 98,76 % | 0,000899 | 98,35 % | 6/7 |
| Xylolabs MLX 8-bit | 7,70 GB | 0,000534 | 98,74 % | 0,000475 | 99,06 % | 0,000659 | 98,86 % | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 3,5 GB para los pesos en 3 bits, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 6-8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y posteriores) con memoria unificada, ya que el formato es MLX y no esta pensado para GPU CUDA.
- Cabe en GPU de consumidor Apple con 8 GB o mas de memoria unificada; no es directamente compatible con GPU NVIDIA sin conversion previa a otro formato.
- Opciones de despliegue: runtime MLX (libreria mlx), con posibilidad de conversion a otros formatos si se desea, aunque el repositorio solo publica pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip Apple y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs Mistral-7B-v0.3-MLX-3bit | 7,25 B | 32.768 | 3 bits MLX | apache-2.0 | Hugging Face |
| Xylolabs Mistral-7B-v0.3-MLX-4bit | 7,25 B | 32.768 | 4 bits MLX | apache-2.0 | Hugging Face |
| Xylolabs Mistral-7B-v0.3-MLX-8bit | 7,25 B | 32.768 | 8 bits MLX | apache-2.0 | Hugging Face |
| mistralai/Mistral-7B-v0.3 (base) | 7,25 B | 32.768 | BF16 | apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al base, ya que no se dispone de datos de otros modelos cuantizados en MLX en la informacion proporcionada. Frente al base BF16, la version de 3 bits reduce el tamano de 14,5 GB aproximadamente a 3,53 GB, con un acuerdo top-1 del 89,64 % en WikiText-2.

## Limitaciones y advertencias

- Perdida de fidelidad medible: la divergencia KL de 0,057627 en WikiText-2 y el acuerdo top-1 del 89,64 % implican que aproximadamente 1 de cada 10 tokens difiere del modelo completo; no apto para tareas que requieran alta precision.
- Es un modelo base, no instruct: no sigue instrucciones de forma fiable ni tiene mecanismos de moderacion, por lo que puede generar contenido inapropiado sin filtros.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion agresiva a 3 bits.
- Idiomas soportados no documentados; el rendimiento fuera del ingles no esta garantizado.
- Dependencia de hardware Apple Silicon: el formato MLX no es portable directamente a CUDA sin conversion.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte que esta pensado para uso con memoria limitada y no recomienda su uso en produccion de alta calidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: comunidad y soporte practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Variante 4 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Variante 6 bits: no disponible como enlace directo en la informacion (referenciada en la model card)
- Variante 8 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- mistral-inference: https://github.com/mistralai/mistral-inference
