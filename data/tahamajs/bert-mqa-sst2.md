# tahamajs/bert-mqa-sst2

## Resumen

`tahamajs/bert-mqa-sst2` es un checkpoint derivado de `bert-base-uncased` en el que el autor ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `mqa` de la libreria NeuralOps, con complejidad operativa subcuadratica (O(N) o O(N log N)) frente a la O(N^2) de la atencion multi-cabeza estandar. El modelo se ha entrenado y evaluado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) mediante un protocolo de destilacion de representaciones en cache (NeuralOps Cached Representation Distillation Protocol), ejecutado en una NVIDIA GeForce RTX 3090 de 24 GB.

La relevancia del checkpoint es mas experimental que de produccion: sirve como sonda para medir el efecto de sustituir la atencion cuadratica por una variante subcuadratica en un backbone BERT de 110 millones de parametros, no como un clasificador de sentimiento competitivo. De hecho, la exactitud reportada en la particion de validacion de SST-2 es del 50,92 %, practicamente equivalente a una prediccion aleatoria en una tarea binaria, frente al 91,63 % del modelo profesor `bert-base-uncased`.

El repositorio no almacena los pesos completos de BERT, sino unicamente los parametros de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), que se cargan sobre los pesos congelados de `bert-base-uncased` mediante codigo remoto (`trust_remote_code=True`). La licencia es MIT y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT-Base (12 capas) con atencion `mqa` subcuadratica en lugar de MHA softmax |
| Parametros totales | 110 M en el backbone base `bert-base-uncased`; el repositorio solo serializa los pesos de atencion y la cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el backbone base BERT admite 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16), carga mediante codigo remoto `modeling_neuralops_bert.py` y libreria `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parametros) y reemplaza en todas las capas el bloque de atencion multi-cabeza estandar por el mecanismo `mqa` de NeuralOps, que el autor describe como de escalado subcuadratico, con complejidad efectiva O(N) u O(N log N). El resto del backbone (embeddings, capas feed-forward, normalizacion) permanece congelado y se inicializa desde el checkpoint original de BERT en tiempo de carga, de modo que el repositorio solo distribuye los parametros de atencion entrenados y la cabeza de clasificacion binaria.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol, que segun la model card evita reservar VRAM para el modelo profesor mediante el almacenamiento en cache offline de las representaciones. Se ejecutaron 184 pasos de optimizacion en dos etapas (alineamiento de subespacio oculto en la etapa 1 y KL sobre logits mas entropia cruzada de la tarea en la etapa 2), con una duracion total de 149,8 segundos, un throughput efectivo de 10.060,9 tokens por segundo y un pico de VRAM de 5.825 MB en una RTX 3090. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset mas alla de GLUE/SST-2 ni el uso de RLHF o DPO (no aplicables a una tarea de clasificacion).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2 de GLUE.
- Extraccion de representaciones mediante el backbone BERT subyacente, aunque el checkpoint esta orientado a la cabeza de clasificacion.
- Atencion subcuadratica `mqa` como sustituto experimental de la atencion cuadratica, pensada para evaluar escalado en secuencias largas.
- Carga modular: los pesos de atencion se aplican sobre el backbone congelado de `bert-base-uncased` mediante codigo remoto.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue no disponible: solo ingles.

## Casos de uso

- Investigacion sobre atencion subcuadratica: usar el checkpoint como sonda para medir como afecta la sustitucion de MHA por `mqa` a la exactitud en una tarea de clasificacion estandar, comparando directamente contra el profesor `bert-base-uncased`.
- Reproduccion de experimentos de destilacion: el protocolo de cache offline de representaciones permite reproducir el entrenamiento en una unica GPU de consumo (RTX 3090, pico de 5,8 GB de VRAM) sin mantener el profesor en memoria.
- Banco de pruebas de codigo remoto en Hugging Face: el repositorio sirve para validar flujos de carga con `trust_remote_code=True` y la API `neuralops.hub.bert_zoo.load_pretrained_bert`.
- Evaluacion de eficiencia de memoria: al distribuir solo ~55 MB de pesos de atencion en lugar de los ~450 MB del backbone completo, es util para probar esquemas de serializacion modular y carga diferida en pipelines de investigacion.
- Docencia y formacion: ejemplo minimo y reproducible de como se sustituye un bloque de atencion en un transformer preentrenado y se evalua en GLUE.
- Punto de partida para fine-tuning adicional: el checkpoint puede servir como inicializacion para experimentos que busquen recuperar exactitud en SST-2 con atencion subcuadratica, aunque su rendimiento actual (50,92 %) no lo hace apto para uso productivo directo.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante `mqa` pre-KD | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Exactitud GLUE SST-2 | 91,63 % | 50,92 % | 50,92 % | +0,00 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,7432 | Convergida |

Telemetria de entrenamiento (cluster HPC Sharif, NVIDIA GeForce RTX 3090 24 GB):

| Parametro | Valor |
|---|---|
| Duracion del entrenamiento | 149,8 s |
| Pasos de optimizacion | 184 |
| Throughput efectivo | 10.060,9 tokens/s |
| Pico de VRAM | 5.825 MB |

La exactitud post-destilacion es identica a la del estudiante antes de la destilacion (50,92 %), lo que indica que el proceso no ha mejorado la tarea de clasificacion mas alla del azar en una tarea binaria.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio descarga ~55 MB de pesos de atencion en FP16, pero al cargar el backbone congelado `bert-base-uncased` (110 M de parametros) el consumo total ronda los 450 MB en FP32 o ~220 MB en FP16, mas activaciones; no se publica una cifra oficial de VRAM de inferencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia; el entrenamiento reportado se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 5.825 MB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 3090 o superiores; tambien en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`, o la API de NeuralOps (`neuralops.hub.bert_zoo.load_pretrained_bert` o `neuralops.hub.load_surgeried_model`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se publican cifras de inferencia; el unico dato de throughput es de entrenamiento (10.060,9 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-mqa-sst2` | 110 M (backbone) + ~55 MB de pesos de atencion | No disponible | 50,92 % | MIT | Hugging Face, requiere `trust_remote_code` y libreria `neuralops` |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens (estandar BERT) | 91,63 % en la evaluacion del autor | Apache 2.0 | Hugging Face, `transformers` estandar |
| Modelos BERT fine-tuneados en SST-2 (categoria generica) | ~110 M | 512 tokens | Habitualmente por encima del 90 % | Variable segun checkpoint | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con otros modelos de atencion subcuadratica de la misma categoria.

## Limitaciones y advertencias

- Rendimiento muy bajo en la tarea objetivo: 50,92 % de exactitud en SST-2 equivale practicamente a azar en una clasificacion binaria; no debe usarse en produccion para analisis de sentimiento.
- La destilacion no produjo mejora medible sobre el estudiante pre-KD (delta de +0,00 %).
- Requiere ejecutar codigo remoto (`trust_remote_code=True`) y la libreria `neuralops`; esto implica una dependencia externa y un riesgo de seguridad en entornos de produccion.
- Los pesos no son autocontenidos: dependen de la descarga del backbone `bert-base-uncased` para reconstruir el modelo completo.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La longitud de contexto efectiva con el mecanismo `mqa` no esta documentada en la informacion disponible.
- Existen dos bloques de citacion en la model card con URLs de repositorio distintas (`tahamajs/NeuralOps` y `Hooshaai/bert-mqa-sst2`), lo que puede generar confusion sobre la procedencia y el mantenimiento del proyecto.
- No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.
- Aunque la licencia es MIT, el uso comercial del checkpoint no esta recomendado dado su rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-mqa-sst2
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
