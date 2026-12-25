# tahamajs/bert-salt-attention-sst2

## Resumen

`tahamajs/bert-salt-attention-sst2` es un checkpoint de clasificacion de secuencias derivado de `google-bert/bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `salt_attention` de la libreria NeuralOps, de complejidad efectiva subcuadratica (O(N) o O(N log N)). El modelo se ha entrenado y evaluado sobre la tarea SST-2 del benchmark GLUE (analisis de sentimiento binario en ingles) mediante un protocolo de destilacion de representaciones en cache (NeuralOps Cached Representation Distillation Protocol), con asignacion cero de VRAM al modelo profesor.

El checkpoint almacena unicamente los pesos de atencion especializados y la cabeza de clasificacion (`attention_weights.safetensors`, FP16, unos 55 MB), y reconstruye los pesos base congelados de BERT-Base en tiempo de carga mediante codigo remoto. La relevancia practica es doble: sirve como referencia reproducible de destilacion de un mecanismo de atencion subcuadratica sobre un transformer estandar, y demuestra un formato de serializacion modular que reduce el peso descargable frente a los aproximadamente 450 MB del BERT-Base completo. El modelo alcanza un 80,73 % de accuracy en la particion de validacion de SST-2, frente al 91,63 % del profesor BERT-Base y al 53,67 % del estudiante antes de la destilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas) con atencion `salt_attention` subcuadratica en lugar de MHA softmax |
| Parametros totales | 110M (arquitectura base BERT-Base); el repo almacena solo los pesos de atencion y la cabeza de tarea (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT-Base estandar: 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 (formato de los pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, `attention_only_fp16`) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y sustituye en las 12 capas el mecanismo de multi-head attention cuadratico por `salt_attention`, que segun el autor reduce la complejidad operativa efectiva de O(N^2) a O(N) u O(N log N). La carga se realiza con codigo remoto (`modeling_neuralops_bert.py`, `trust_remote_code=True`): los pesos base congelados se inicializan desde `bert-base-uncased` y sobre ellos se aplican los parametros de atencion destilados.

El entrenamiento sigue un protocolo de destilacion en dos etapas: alineamiento de subespacio de estados ocultos (Stage 1) y KL de logits mas entropia cruzada de la tarea (Stage 2), con representaciones del profesor cacheadas offline para no reservar VRAM del profesor. Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB durante 58,0 segundos, en 248 pasos de optimizacion, con un throughput efectivo de 35.047,4 tokens/s y un pico de VRAM de 7.361 MB. El conjunto de datos es GLUE SST-2 (clasificacion binaria de sentimiento en ingles).

## Capacidades

- Clasificacion de texto binaria (sentimiento positivo/negativo) en ingles, con salida de logits para dos clases.
- Razonamiento de secuencia corta a media propio de un encoder BERT-Base; no es un modelo generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles (`language: en`).
- No dispone de modo thinking, vision ni audio.
- Inferencia acelerada en teoria por la atencion subcuadratica en secuencias largas, aunque el checkpoint esta ajustado especificamente a SST-2.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria directamente desde `AutoModelForSequenceClassification`, adecuado para pipelines de moderacion o monitorizacion de opinion a bajo coste de descarga (55 MB).
- Clasificacion de tickets de soporte por tono (cliente satisfecho frente a cliente molesto): la cabeza de clasificacion binaria permite enrutar conversaciones en un sistema de atencion al cliente y priorizar casos negativos.
- Filtrado previo en pipelines de datos: usar el modelo como clasificador rapido para etiquetar grandes volumenes de texto en ingles antes de pasarlos a un modelo mayor, aprovechando su huella de memoria reducida.
- Investigacion en mecanismos de atencion subcuadratica: el checkpoint sirve como referencia reproducible para comparar `salt_attention` frente a atencion softmax estandar en una tarea GLUE concreta, con metricas y telemetria de entrenamiento publicadas.
- Destilacion y ajuste fino de bajo coste: al cargar solo los pesos de atencion sobre BERT-Base congelado, es un punto de partida ligero para experimentos de adaptacion a otras tareas de clasificacion en ingles.
- Evaluacion de formatos de serializacion modular: util para probar el flujo de carga con `trust_remote_code=True` y el shim de reconstruccion de pesos base en entornos de investigacion.
- Clasificacion de sentimiento en lotes offline: con 110M de parametros y FP16, puede ejecutarse en GPU de consumo para procesar corpus en ingles sin infraestructura dedicada.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`salt_attention`) | Modelo destilado post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy GLUE SST-2 | 91,63 % | 53,67 % | 80,73 % | +27,06 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,4645 | convergido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ronda los 220 MB de pesos (110M parametros), mas activaciones; el pico registrado durante el entrenamiento fue de 7.361 MB en una RTX 3090.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia; el entrenamiento documentado se realizo en NVIDIA GeForce RTX 3090 (24 GB, Ampere).
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: Hugging Face Transformers con `AutoModelForSequenceClassification` y `trust_remote_code=True`; API de NeuralOps (`neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se registraron 35.047,4 tokens/s y 248 pasos en 58,0 segundos en RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-salt-attention-sst2` | 110M (solo atencion publicada, ~55 MB) | no disponible | 80,73 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| BERT-Base ajustado en SST-2 (referencia habitual) | 110M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita al profesor declarado en la model card; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El accuracy destilado (80,73 %) queda 10,9 puntos por debajo del profesor BERT-Base (91,63 %), por lo que no es adecuado para tareas donde se exija el rendimiento del modelo original.
- El estudiante pre-destilacion tenia un 53,67 % de accuracy, lo que indica que el mecanismo `salt_attention` no funciona sin el proceso de destilacion; no debe usarse sin los pesos destilados.
- Solo soporta ingles y una unica tarea (clasificacion binaria de sentimiento SST-2); no generaliza a otras tareas sin ajuste.
- Requiere `trust_remote_code=True` y la libreria NeuralOps, lo que implica ejecutar codigo remoto y anade una dependencia no estandar frente a Transformers.
- La reconstruccion de pesos base depende de `bert-base-uncased`; si ese repositorio cambia o no esta disponible, la carga puede fallar.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si hay riesgo de clasificaciones erroneas en textos fuera de dominio o con sarcasmo y negaciones complejas, habituales en SST-2.
- Licencia MIT: permite uso comercial, pero el codigo remoto y la libreria NeuralOps deben revisarse por separado.
- El modelo tiene 38 descargas y 0 likes en el momento de la consulta, con validacion limitada por parte de la comunidad.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de SST-2.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-salt-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset GLUE: https://huggingface.co/datasets/glue
