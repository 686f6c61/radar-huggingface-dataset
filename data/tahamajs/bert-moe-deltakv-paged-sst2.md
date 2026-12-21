# tahamajs/bert-moe-deltakv-paged-sst2

## Resumen

`tahamajs/bert-moe-deltakv-paged-sst2` es un checkpoint derivado de `bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer han sido sustituidos por el mecanismo `moe_deltakv_paged`, perteneciente a la libreria NeuralOps (Attention Zoo). El modelo se ha entrenado y evaluado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) mediante un protocolo de destilacion de representaciones en cache (NeuralOps Cached Representation Distillation Protocol), sin asignar VRAM al modelo profesor durante el entrenamiento.

El modelo base es BERT-Base (110 millones de parametros, encoder transformer con atencion bidireccional), pero el repositorio solo distribuye los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB, `attention_weights.safetensors`), no el modelo completo. El codigo remoto (`modeling_neuralops_bert.py`) reconstruye los pesos congelados de `bert-base-uncased` al vuelo y aplica encima los parametros destilados. La motivacion tecnica es sustituir la atencion cuadratica O(N^2) por una variante subcuadratica O(N) u O(N log N) manteniendo una precision cercana al profesor (90,14 % frente a 91,63 % en SST-2).

Es relevante como ejemplo reproducible de atencion subcuadratica aplicada a un encoder estandar, con licencia MIT, aunque su alcance es limitado: es un modelo especifico para una unica tarea de clasificacion en ingles, con muy pocas descargas (45) y sin validacion independiente fuera de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (encoder transformer, 12 capas) con atencion `moe_deltakv_paged` subcuadratica |
| Parametros totales | 110 M (modelo base BERT-Base); pesos distribuidos: solo atencion + cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | no disponible (se desconoce si el componente MoE introduce parametros dispersos; la model card no lo detalla) |
| Longitud de contexto | no disponible (BERT-Base soporta hasta 512 tokens, pero la model card no lo especifica) |
| Tipos de cuantizacion | no disponible (pesos en FP16; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16) + codigo remoto (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y sustituye en las 12 capas la atencion multi-cabeza estandar por `moe_deltakv_paged`, un mecanismo con complejidad efectiva O(N) u O(N log N) segun la model card. El sufijo `moe` sugiere un componente de mezcla de expertos y `deltakv_paged` apunta a una variante de atencion con estado KV delta y paginado en memoria, pero la documentacion disponible no detalla el diseno interno, el numero de expertos ni el esquema de paginacion. La serializacion es modular: solo se almacenan los pesos de atencion y la cabeza de clasificacion, y el codigo remoto inicializa los pesos congelados del BERT base.

El entrenamiento se realizo con el protocolo NeuralOps Cached Representation Distillation en dos fases: alineacion de subespacio oculto (Stage 1) y destilacion por KL sobre logits mas entropia cruzada de la tarea (Stage 2). Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB, con 107 pasos de optimizacion, 55,5 segundos de duracion, 15.801,5 tokens/s de throughput efectivo y un pico de VRAM de 23.021 MB, sin asignar VRAM al profesor gracias al cache offline de representaciones. No se especifica el numero total de tokens de entrenamiento ni la composicion del dataset mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (tarea SST-2 de GLUE): devuelve 0 (negativo) o 1 (positivo).
- Razonamiento de secuencia limitado al encoder BERT-Base; no es un modelo generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue no disponible: solo ingles.
- No dispone de modo thinking, vision ni audio.
- Ejecucion mediante `AutoModelForSequenceClassification` con `trust_remote_code=True` o mediante la API `neuralops.hub.bert_zoo.load_pretrained_bert`.

## Casos de uso

- Analisis de sentimiento en resenas de producto en ingles: el modelo clasifica textos como positivos o negativos con una precision reportada del 90,14 % en SST-2, adecuado para filtrado automatico de opiniones en catalogos.
- Moderacion de comentarios en foros en ingles: permite etiquetar rapidamente mensajes con carga negativa para revision humana, con un coste de inferencia bajo al cargar solo 55 MB de pesos sobre BERT-Base congelado.
- Enrutamiento de tickets de soporte: clasificar quejas frente a mensajes neutrales o positivos antes de asignarlos a un agente, usando la salida binaria como primera senal de triaje.
- Monitorizacion de redes sociales: procesar en lote menciones en ingles y agregar la polaridad por franja temporal, aprovechando el throughput alto del encoder en GPU consumer.
- Investigacion en atencion subcuadratica: servir como punto de partida reproducible para comparar `moe_deltakv_paged` frente a atencion softmax estandar en tareas GLUE, gracias a la serializacion modular y al protocolo de destilacion documentado.
- Benchmark de destilacion: evaluar el impacto de la destilacion de representaciones en cache sobre un modelo base conocido (BERT-Base) y con una metrica publica (SST-2), util para calibrar pipelines de compresion.
- Prototipado de clasificadores de texto en entornos con VRAM limitada: al no requerir cargar el modelo profesor ni pesos redundantes, cabe en GPUs de gama media para inferencia.

## Benchmarks y rendimiento

Evaluacion en el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`moe_deltakv_paged`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Precision SST-2 | 91,63 % | 85,67 % | 90,14 % | +4,47 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,3309 | convergida |

Telemetria de entrenamiento (cluster Sharif HPC, RTX 3090 24 GB):

| Parametro | Valor |
|---|---|
| Duracion | 55,5 s |
| Pasos de optimizacion | 107 |
| Throughput efectivo | 15.801,5 tokens/s |
| Pico de VRAM | 23.021 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo reconstruye BERT-Base (110 M de parametros, ~450 MB en FP16) mas los ~55 MB de pesos de atencion, por lo que el consumo en FP16 ronda el orden de 1-2 GB incluyendo activaciones para secuencias cortas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizo en una RTX 3090 de 24 GB.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4070 o superiores; no se documentan pruebas en GPUs de gama baja.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API `neuralops.hub` (`load_pretrained_bert` o `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `attention_weights.safetensors` con codigo remoto no es compatible directamente con esos motores.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (15.801,5 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-moe-deltakv-paged-sst2` | 110 M (base) + atencion destilada | no disponible | 90,14 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (reportado en la model card) | Apache 2.0 | Hugging Face, `transformers` estandar |
| BERT-Base fine-tuned en SST-2 (referencia GLUE) | 110 M | 512 tokens | ~93 % en literatura GLUE | Apache 2.0 | Multiples checkpoints en Hugging Face |

La comparativa se limita a variantes de BERT-Base porque el modelo es especifico de SST-2 y no se dispone de datos de otros modelos con atencion subcuadratica comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de `bert-base-uncased` y entrenarse solo en SST-2, hereda los sesgos del corpus de resenas en ingles.
- Riesgo de alucinacion: no aplica como modelo generativo, pero la calibracion de confianza es limitada (entropia cruzada de validacion 0,3309 frente a 0,2428 del profesor).
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no se especifica y no se ha validado fuera de SST-2.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones adicionales conocidas, pero el codigo remoto (`modeling_neuralops_bert.py`) debe auditarse antes de produccion por ejecutarse con `trust_remote_code=True`.
- Caveats para produccion: el repositorio no contiene los pesos completos de BERT-Base, por lo que depende de la descarga de `bert-base-uncased` en tiempo de carga; la precision reportada (90,14 %) procede unicamente de la model card del autor, sin validacion independiente; el numero de descargas (45) y likes (0) indica adopcion muy baja; la fecha de creacion (2026) y el ecosistema `neuralops` son recientes y poco contrastados.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-moe-deltakv-paged-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com
- Checkpoint relacionado citado: https://huggingface.co/Hooshaai/bert-moe-deltakv-paged-sst2
