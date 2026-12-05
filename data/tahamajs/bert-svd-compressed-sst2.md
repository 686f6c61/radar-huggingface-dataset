# tahamajs/bert-svd-compressed-sst2

## Resumen

`tahamajs/bert-svd-compressed-sst2` es un checkpoint de BERT-Base (110 M de parametros) en el que las 12 capas de atencion softmax cuadratica estandar han sido sustituidas por el mecanismo `svd_compressed` de la libreria NeuralOps. El autor, Taha Majlesi, distribuye unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), que se aplican sobre los pesos congelados de `bert-base-uncased` descargados en tiempo de carga. El modelo esta especializado en clasificacion binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE.

La relevancia del checkpoint es fundamentalmente metodologica: demuestra que es posible destilar un mecanismo de atencion subcuadratico (complejidad efectiva O(N) u O(N log N) frente a O(N^2)) manteniendo una precision cercana al profesor. Segun la model card, el estudiante sin destilar cae al 72,48 % de accuracy en SST-2, mientras que tras el protocolo de destilacion en dos etapas alcanza el 90,25 %, frente al 91,63 % del BERT-Base profesor.

El entrenamiento se ejecuto en una unica NVIDIA RTX 3090 de 24 GB en 51,6 segundos (263 pasos, ~41 791 tokens/s) gracias al protocolo de destilacion con representaciones cacheadas offline, que elimina la necesidad de mantener el profesor en VRAM. El modelo esta pensado para investigadores que evaluan mecanismos de atencion eficientes, no como sustituto generalista de BERT en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base) con atencion `svd_compressed` subcuadratica en las 12 capas |
| Parametros totales | 110 M (base BERT-Base completo al cargar; el repo solo almacena atencion + cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-Base, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | Pesos distribuidos en FP16; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza el bloque de multi-head attention cuadratico por el mecanismo `svd_compressed` de NeuralOps, que proyecta las matrices de atencion sobre un subespacio de rango reducido mediante descomposicion en valores singulares. Esto reduce la complejidad operativa efectiva a O(N) u O(N log N) frente al O(N^2) del MHA estandar. El repositorio sigue la especificacion de serializacion modular de NeuralOps: solo se suben los parametros de atencion y la cabeza de clasificacion, y un shim de codigo remoto (`modeling_neuralops_bert.py`) inicializa los pesos base congelados de `bert-base-uncased` y aplica los pesos destilados en tiempo de carga.

El entrenamiento emplea el protocolo de destilacion con representaciones cacheadas de NeuralOps en dos etapas: primero una alineacion de estados ocultos en el subespacio y despues una combinacion de KL sobre logits y entropia cruzada de la tarea. Se ejecuto sobre la particion de entrenamiento de SST-2 con el profesor `bert-base-uncased` (sin asignacion de VRAM al profesor, ya que las representaciones se cachean offline). La model card reporta 263 pasos de optimizacion, 51,6 segundos de duracion, throughput de 41 791,5 tokens/s y un pico de VRAM de 7 376 MB en una RTX 3090. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de GLUE SST-2.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles sobre textos tipo SST-2.
- Clasificacion de secuencias cortas y medias heredando el tokenizador y el vocabulario de `bert-base-uncased`.
- Inferencia con complejidad subcuadratica en la atencion, lo que en teoria permite secuencias mas largas con menor coste que BERT-Base estandar (no validado en la model card mas alla de SST-2).
- Carga modular: solo se descargan ~55 MB de pesos de atencion y cabeza, con inicializacion automatica del base congelado.
- Integracion con la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) ademas de `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en atencion eficiente: banco de pruebas para comparar `svd_compressed` frente a MHA cuadratica en una tarea estandar (SST-2) con un profesor conocido, midiendo la brecha de precision y el coste computacional.
- Analisis de sentimiento en resenas de producto o comentarios en ingles: el modelo clasifica secuencias cortas con una precision reportada del 90,25 % en validacion SST-2, adecuada para prototipos y pipelines internos.
- Destilacion y compresion de modelos: sirve como referencia de un pipeline de destilacion en dos etapas con representaciones cacheadas que cabe en una sola GPU de consumo.
- Moderacion de contenido basica en ingles: clasificacion binaria de polaridad para filtrar comentarios negativos en foros o secciones de comentarios.
- Evaluacion de serializacion modular: caso practico para estudiar el esquema de pesos "attention-only" de NeuralOps y su reconstruccion en tiempo de carga.
- Experimentos academicos de eficiencia: medir latencia y throughput en RTX 3090 (41 791 tokens/s reportados en entrenamiento) para comparar con BERT-Base en tareas de clasificacion.
- Ensenanza y demos: ejemplo reproducible de sustitucion de atencion y destilacion en un modelo pequeno con licencia MIT.

## Benchmarks y rendimiento

Evaluacion reportada por el autor sobre la particion de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante sin KD (`svd_compressed`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 72,48 % | 90,25 % | +17,78 pp |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,2956 | No aplica |

Telemetria de entrenamiento (RTX 3090 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 51,6 s |
| Pasos de optimizacion | 263 |
| Throughput efectivo | 41 791,5 tokens/s |
| Pico de VRAM | 7 376 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint descargable ocupa ~55 MB, pero al cargar se instancian los pesos completos de BERT-Base (110 M de parametros). En FP32 son ~440 MB; en FP16 ~220 MB. Con activaciones y overhead de runtime, el consumo tipico en inferencia es de 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM. El autor entreno en una RTX 3090 (24 GB), aunque el pico de 7 376 MB corresponde al entrenamiento, no a inferencia.
- Cabe en GPU de consumo: si, en GTX 1660, RTX 2060, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el shim de codigo remoto), API de NeuralOps (`neuralops.hub.bert_zoo`), y en principio exportacion a ONNX o TorchScript (no documentada). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el unico dato publicado es el throughput de entrenamiento (41 791,5 tokens/s en RTX 3090). No se reportan latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-svd-compressed-sst2` | 110 M (base) | No disponible (heredado de BERT-Base) | 90,25 % | MIT | Hugging Face (pesos modulares ~55 MB) |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (reportado por el autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| `roberta-base` fine-tuned en SST-2 | 125 M | 512 tokens | No disponible en esta ficha | MIT | Hugging Face |

La comparativa se limita a parametros, contexto, licencia y disponibilidad porque la model card solo aporta cifras de SST-2 para el profesor y el propio modelo. No se dispone de datos de benchmarks para las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en clasificacion binaria de sentimiento en ingles; no es un modelo generativo ni sirve para tareas fuera de SST-2 sin reentrenamiento.
- La model card no documenta sesgos especificos, pero al derivar de `bert-base-uncased` hereda los sesgos de genero, raza y dominio presentes en su corpus de preentrenamiento.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si de calibracion: la entropia cruzada de validacion (0,2956) es superior a la del profesor (0,2428), lo que sugiere menor confianza calibrada.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar `modeling_neuralops_bert.py` antes de usarlo en produccion.
- Depende de la libreria NeuralOps y de su API de carga modular; la integracion con el ecosistema estandar de `transformers` esta mediada por el shim remoto.
- Solo se distribuyen pesos de atencion y cabeza; el modelo base debe descargarse por separado, lo que anade una dependencia de red en el primer uso.
- La licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` esta bajo Apache 2.0, cuyos terminos deben respetarse igualmente.
- No hay validacion independiente de los resultados reportados; las cifras proceden unicamente de la model card del autor.
- No se documenta el comportamiento con secuencias superiores a las vistas en SST-2, a pesar de la motivacion subcuadratica del mecanismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-svd-compressed-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del repositorio NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
