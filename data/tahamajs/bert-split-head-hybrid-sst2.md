# tahamajs/bert-split-head-hybrid-sst2

## Resumen

`tahamajs/bert-split-head-hybrid-sst2` es un checkpoint de BERT-Base (110M parametros) en el que se han sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `split_head_hybrid` de la libreria NeuralOps. El objetivo es demostrar que es posible reemplazar la atencion cuadratica clasica por una variante subcuadratica (complejidad efectiva O(N) u O(N log N)) manteniendo un rendimiento util tras un proceso de destilacion de conocimiento. Lo desarrolla Taha Majlesi dentro del proyecto NeuralOps (attention zoo sobre BERT y GLUE).

El modelo esta ajustado y evaluado exclusivamente en la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) y se distribuye como pesos modulares de solo atencion mas la cabeza de clasificacion, en FP16 y unos 55 MB, que se aplican sobre los pesos congelados de `bert-base-uncased`. La relevancia actual es metodologica: documenta un protocolo de destilacion con cache offline de representaciones del profesor (sin asignar VRAM al profesor durante el entrenamiento) y publica la telemetria completa del proceso, lo que lo convierte en una referencia reproducible para experimentar con atencion subcuadratica en modelos pequenos.

No es un modelo de proposito general: es un artefacto de investigacion orientado a validar una arquitectura de atencion concreta sobre una unica tarea de clasificacion. Su utilidad practica esta acotada al analisis de sentimiento binario en ingles y a la experimentacion con la libreria NeuralOps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `split_head_hybrid` (subcuadratica) en las 12 capas |
| Parametros totales | 110M (base BERT-Base); pesos entrenados/distribuidos: solo atencion + cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hereda la configuracion de `bert-base-uncased`, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | pesos publicados en FP16 (`attention_only_fp16`); no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`), con codigo remoto (`modeling_neuralops_bert.py`, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (encoder transformer de 12 capas, 110M parametros) y reemplaza en todas las capas el mecanismo de multi-head attention softmax estandar (O(N^2)) por `split_head_hybrid`, una atencion hibrida con complejidad efectiva subcuadratica (O(N) u O(N log N)). Los pesos base de BERT permanecen congelados; solo se entrenan y serializan los parametros de atencion especializados y la cabeza de clasificacion de la tarea SST-2.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": una primera etapa de alineamiento de subespacio oculto y una segunda etapa con KL sobre logits mas entropia cruzada de la tarea. La destilacion usa representaciones del profesor cacheadas offline, de modo que el profesor no consume VRAM durante el ajuste. El proceso se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB), con 194 pasos de optimizacion, 58,2 s de duracion, un throughput efectivo de 27.318 tokens/s y un pico de VRAM de 9.199 MB. El profesor fue el propio `bert-base-uncased` ajustado a SST-2.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles sobre la tarea SST-2 de GLUE.
- Inferencia de secuencia corta a media con la tokenizer de BERT (`bert-base-uncased`).
- Ejecucion mediante `AutoModelForSequenceClassification` de Transformers con `trust_remote_code=True`.
- Carga modular a traves de la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`), que reconstruye la atencion sobre el BERT base.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.
- No dispone de modo thinking ni de capacidades de agente o razonamiento multi-paso.
- Multilingue: no; solo ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios en ingles: el modelo clasifica cada texto como positivo o negativo; adecuado por su tamano reducido y su coste de inferencia bajo, aunque con precision (80,50% en SST-2) inferior a la del BERT base ajustado (91,63%).
- Filtrado previo de opinion en pipelines de moderacion o analitica: como clasificador ligero de primera etapa para descartar o etiquetar grandes volumenes de texto en ingles antes de un modelo mayor.
- Experimentacion academica con atencion subcuadratica: sirve como checkpoint de referencia para comparar `split_head_hybrid` frente a atencion softmax estandar en tareas de clasificacion, reutilizando el protocolo de destilacion documentado.
- Validacion de la libreria NeuralOps: permite probar la API `load_pretrained_bert` y `load_surgeried_model` y verificar la reconstruccion de pesos modulares sobre BERT base.
- Reproduccion de resultados de destilacion: la telemetria publicada (pasos, throughput, VRAM) permite replicar el entrenamiento en hardware consumer similar (RTX 3090) y contrastar cifras.
- Benchmark interno de eficiencia de atencion: util para medir latencia y memoria de un encoder BERT con atencion subcuadratica frente al modelo base en secuencias largas dentro del limite de contexto de BERT.
- Docencia o demos de destilacion de conocimiento: ejemplo completo y de bajo coste (menos de un minuto de entrenamiento en una sola GPU) para ilustrar KD con cache offline de representaciones.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased` ajustado) | Estudiante pre-KD (`split_head_hybrid`) | Modelo destilado |
|---|---|---|---|
| Precision SST-2 | 91,63% | 54,59% | 80,50% |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,4556 |
| Delta de precision frente a pre-KD | — | — | +25,92% |

Telemetria de entrenamiento (RTX 3090 24 GB): 58,2 s, 194 pasos, 27.318 tokens/s, pico de VRAM 9.199 MB. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint distribuido son ~55 MB en FP16, pero requiere cargar los pesos congelados de `bert-base-uncased` (~440 MB en FP32, ~220 MB en FP16), por lo que el total en memoria ronda 1-2 GB incluyendo tokenizer y overhead de runtime.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; probado en NVIDIA GeForce RTX 3090 (24 GB) para el entrenamiento.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; API de NeuralOps (`load_surgeried_model`); no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos modular (solo atencion) complica su uso con servidores de inferencia estandar sin el shim de codigo remoto.
- Latencia y throughput: no se publican cifras de inferencia; en entrenamiento se reportan 27.318 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-split-head-hybrid-sst2` | 110M (base) | no disponible (heredado de BERT, 512) | 80,50% | MIT | Hugging Face (pesos modulares + codigo remoto) |
| `google-bert/bert-base-uncased` ajustado a SST-2 (profesor) | 110M | 512 | 91,63% | Apache 2.0 | Hugging Face / Transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face / Transformers |

La comparativa se limita a la tarea SST-2 y a encoders BERT de tamano similar; no se dispone de datos de otros modelos con atencion subcuadratica en la informacion proporcionada.

## Limitaciones y advertencias

- Precision notablemente inferior al profesor (80,50% frente a 91,63% en SST-2); no es apto para produccion donde se requiera la maxima calidad de clasificacion.
- Entrenado exclusivamente en SST-2 (ingles); no generaliza a otras tareas GLUE ni a otros idiomas sin reentrenamiento.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor (`modeling_neuralops_bert.py`); conviene auditar el codigo antes de usarlo en entornos sensibles.
- Los pesos distribuidos son solo de atencion y cabeza de clasificacion; es imprescindible descargar `bert-base-uncased` para reconstruir el modelo, lo que anade una dependencia externa.
- Riesgo de alucinacion no aplicable en sentido estricto (es un clasificador), pero si de clasificaciones erroneas o poco calibradas en entradas fuera de dominio; la entropia cruzada de validacion (0,4556) sugiere calibracion limitada.
- Sesgos: no se documentan analisis de sesgo; al derivar de `bert-base-uncased` y SST-2, hereda los sesgos de esos datos (dominio de resenas de peliculas, posibles sesgos de genero, raza o registro linguistico).
- Licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` esta bajo Apache 2.0; conviene verificar el cumplimiento de ambas.
- Proyecto de investigacion con muy poca traccion (133 descargas, 2 likes en el momento de la consulta); no hay garantias de mantenimiento ni de soporte.
- No hay datos publicados sobre comportamiento con secuencias cercanas al limite de contexto ni sobre estabilidad numerica de la atencion hibrida en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-split-head-hybrid-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Dataset GLUE / SST-2: https://gluebenchmark.com/
