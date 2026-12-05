# tahamajs/bert-galerkin-attention-sst2

## Resumen

bert-galerkin-attention-sst2 es un checkpoint de BERT-Base (110 millones de parametros) en el que el autor, Taha Majlesi, ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `galerkin_attention` de su libreria NeuralOps. El objetivo es demostrar que una atencion subcuadratica (complejidad efectiva O(N) u O(N log N) frente a O(N^2) de la MHA estandar) puede igualar un rendimiento razonable en una tarea de clasificacion de texto tras un proceso de destilacion de conocimiento desde el modelo profesor original.

El modelo se ha afinado y evaluado sobre la tarea SST-2 del benchmark GLUE (analisis de sentimiento binario en ingles), alcanzando un 84,63 % de accuracy en el split de validacion (872 muestras) frente al 91,63 % del BERT-Base profesor. La destilacion se ejecuto en una unica NVIDIA RTX 3090 (24 GB) en 50,9 segundos y 225 pasos de optimizacion, con un pico de VRAM de 13.512 MB.

Es relevante ahora porque forma parte de un zoo de atenciones subcuadraticas preentrenadas y destiladas que permite comparar empiricamente mecanismos de atencion alternativos sobre una base comun (BERT-Base) con un protocolo reproducible. No obstante, conviene subrayar que el repositorio solo contiene los pesos de atencion y la cabeza de clasificacion (~55 MB en FP16), no el modelo completo, y que la licencia MIT y el soporte limitado a ingles restringen su alcance practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas) con atencion `galerkin_attention` subcuadratica en todas las capas |
| Parametros totales | 110 M (base BERT-Base; el checkpoint distribuido contiene solo pesos de atencion y cabeza de clasificacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, tipicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos serializados en FP16; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) |
| Tamano del repo | 0,5 GB |
| Libreria | `neuralops` (requiere `trust_remote_code=True` en Transformers) |
| Modelo base | `google-bert/bert-base-uncased` |
| Tarea | Clasificacion de texto (analisis de sentimiento binario, SST-2) |
| Dataset | GLUE / SST-2 |
| Hardware de entrenamiento | NVIDIA RTX 3090 24 GB (Sharif HPC Cluster) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atencion multi-cabeza estandar por `galerkin_attention`, un mecanismo de la NeuralOps Library que, segun el autor, reduce la complejidad operativa efectiva a O(N) u O(N log N) en lugar de O(N^2). No se detallan en la model card la formulacion matematica concreta, el numero de cabezas, la dimension de las proyecciones ni si se mantiene la estructura de proyecciones Q/K/V estandar. Tampoco se especifica el numero de tokens de entrenamiento ni la composicion del corpus mas alla de la tarea SST-2 de GLUE.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol", una destilacion en dos etapas: primero una alineacion de representaciones ocultas en subespacio y despues una combinacion de KL sobre logits y entropia cruzada de la tarea. El profesor es el BERT-Base original y el alumno el modelo con atencion Galerkin. El protocolo cachea las representaciones del profesor de forma offline, de modo que no se reserva VRAM para el profesor durante el entrenamiento (pico de 13.512 MB). La ejecucion completa duro 50,9 segundos, con 225 pasos de optimizacion y un throughput efectivo de 36.208,7 tokens por segundo. No se indica si hubo RLHF, DPO ni tecnicas de decodificacion especulativa, ni se documentan hiperparametros de optimizacion (learning rate, batch size, scheduler).

## Capacidades

- Clasificacion de texto binaria: unica tarea soportada, etiquetas 0 (negativo) y 1 (positivo) para analisis de sentimiento en ingles.
- Razonamiento sobre secuencias cortas: hereda la capacidad de BERT-Base para representar frases y parrafos, limitada por la ventana de contexto del modelo base.
- No soporta generacion de texto: es un modelo encoder-only con cabeza de clasificacion, no un modelo causal.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no, solo ingles.
- No dispone de modo thinking, vision, audio ni otras modalidades.
- La carga requiere `trust_remote_code=True` o la API `neuralops.hub`, ya que el codigo remoto reconstruye los pesos base congelados de `bert-base-uncased` y aplica encima los pesos de atencion destilados.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo clasifica cada texto en positivo o negativo con un 84,63 % de accuracy en SST-2, suficiente para filtrado y priorizacion de grandes volumenes de feedback.
- Moderacion de contenido basada en polaridad: util como primera capa de triaje para detectar comentarios negativos que requieran revision humana, siempre con supervision adicional por la tasa de error del 15 % aproximada.
- Investigacion en mecanismos de atencion: el checkpoint sirve como referencia empirica para comparar `galerkin_attention` frente a otras atenciones subcuadraticas del zoo NeuralOps sobre la misma base y protocolo de destilacion.
- Reproduccion de experimentos de destilacion: el protocolo documentado (225 pasos, 50,9 s en RTX 3090, cache offline de representaciones) permite replicar el experimento con bajo coste computacional.
- Benchmarking de eficiencia: al reducir la complejidad de atencion, es adecuado para medir el impacto de la atencion subcuadratica en latencia y memoria en entornos con GPU de consumo.
- Prototipado rapido de clasificadores de texto: el tamano reducido del checkpoint (~55 MB) y la licencia MIT facilitan integrarlo en pipelines de experimentacion o demos academicas.
- Educacion y docencia: ejemplo practico de sustitucion modular de bloques de atencion y destilacion de conocimiento con presupuesto de hardware limitado.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Alumno pre-KD (`galerkin_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 43,58 % | 84,63 % | +41,06 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,4392 | convergida |

Telemetria de entrenamiento:

| Metrica | Valor |
|---|---|
| Duracion | 50,9 s |
| Pasos de optimizacion | 225 |
| Throughput efectivo | 36.208,7 tokens/s |
| Pico de VRAM | 13.512 MB |
| GPU | NVIDIA RTX 3090 24 GB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el checkpoint de atencion en FP16 (~55 MB) mas los pesos base de BERT-Base (~440 MB en FP32, ~220 MB en FP16) que se descargan aparte.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor uso una RTX 3090 para el entrenamiento, pero la inferencia es viable en GPUs mucho menores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3050, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, API `neuralops.hub.load_surgeried_model` o `neuralops.hub.bert_zoo.load_pretrained_bert`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el formato es safetensors de atencion, no GGUF).
- Latencia y throughput: no se publican mediciones de inferencia; el throughput de 36.208,7 tokens/s corresponde al entrenamiento, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-galerkin-attention-sst2 | 110 M (base) | no disponible | 84,63 % | MIT | Hugging Face (pesos de atencion, ~55 MB) |
| google-bert/bert-base-uncased (profesor) | 110 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face (modelo completo) |
| Otros modelos del NeuralOps attention zoo | no disponible | no disponible | no disponible | MIT (segun repo) | Hugging Face / GitHub NeuralOps |

La comparativa con alternativas fuera del zoo NeuralOps (por ejemplo, DistilBERT o RoBERTa-base en SST-2) no esta disponible en la informacion proporcionada; no se aportan numeros de esos modelos en la model card.

## Limitaciones y advertencias

- El checkpoint no incluye los pesos completos del modelo: solo contiene atencion y cabeza de clasificacion (~55 MB). Requiere descargar `bert-base-uncased` por separado y ejecutar codigo remoto (`trust_remote_code=True`), lo que implica riesgos de seguridad y de reproducibilidad.
- Rendimiento inferior al profesor: 84,63 % frente a 91,63 % en SST-2, una caida de 7 puntos porcentuales que se traduce en un error de clasificacion notable en produccion.
- Solo ingles: no soporta otros idiomas y no se documenta comportamiento multilingue.
- Solo clasificacion binaria de sentimiento: no es un modelo generativo ni un encoder de proposito general listo para otras tareas sin reentrenamiento.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de clasificaciones erroneas y sobreconfianza en textos fuera de dominio (ironia, sarcasmo, dominios especializados).
- Sesgos: no se documenta ninguna evaluacion de sesgos; al heredar el corpus de BERT-Base y SST-2, es probable que arrastre sesgos de esos datos, pero no hay analisis publicado.
- Licencia MIT: permite uso comercial, pero el codigo remoto y la dependencia de la libreria `neuralops` deben auditarse antes de un despliegue en produccion.
- No hay soporte documentado para cuantizacion (GGUF, INT8, INT4) ni para servidores de inferencia estandar como vLLM o TGI.
- El modelo tiene 0 likes y 127 descargas en el momento de la consulta, lo que sugiere poca validacion externa de la comunidad.
- Las fechas de creacion y actualizacion (noviembre de 2026) y el ano de la cita (2026) deben verificarse, ya que pueden ser inconsistentes con la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-galerkin-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia en el repositorio: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
