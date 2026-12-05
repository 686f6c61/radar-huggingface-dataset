# tahamajs/bert-nha-attention-sst2

## Resumen

`tahamajs/bert-nha-attention-sst2` es un checkpoint de BERT-Base (110M parametros) en el que el autor, Taha Majlesi, ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `nha_attention` de su libreria NeuralOps. El modelo se ha afinado y destilado sobre la tarea SST-2 del benchmark GLUE, que consiste en clasificacion binaria de sentimiento en resenas de cine en ingles. La relevancia del checkpoint radica en que demuestra empiricamente que una atencion subcuadratica (complejidad efectiva O(N) u O(N log N)) puede igualar o superar ligeramente a la atencion cuadratica estandar en una tarea de clasificacion de secuencias, con un coste de entrenamiento muy reducido.

El repositorio no contiene los pesos completos de BERT-Base, sino unicamente los pesos de atencion y la cabeza de clasificacion en FP16, con un tamano de descarga de aproximadamente 55 MB. El resto de los pesos congelados se inicializan en tiempo de carga desde `google-bert/bert-base-uncased` mediante un shim de codigo remoto (`modeling_neuralops_bert.py`). Esta serializacion modular reduce el footprint del repositorio a 0,5 GB.

El modelo se entreno en una unica NVIDIA RTX 3090 (24 GB) en 48,4 segundos (168 pasos de optimizacion) usando el protocolo de destilacion por representaciones cacheadas de NeuralOps, que evita mantener el modelo profesor en VRAM. La licencia es MIT y el modelo solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `nha_attention` (subcuadratica) en las 12 capas |
| Parametros totales | 110M (BERT-Base); pesos entrenados en el repo: ~55 MB en FP16 (atencion + cabeza de clasificacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, tipicamente 512 tokens) |
| Tipos de cuantizacion | FP16 para los pesos de atencion (`attention_weights.safetensors`); no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, solo atencion y cabeza de clasificacion); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 110M parametros, y reemplaza en todas las capas el mecanismo de atencion multi-cabeza estandar por `nha_attention`, un mecanismo de atencion subcuadratica con complejidad efectiva O(N) u O(N log N) frente a O(N^2) de la atencion cuadratica clasica. Los pesos base de BERT permanecen congelados; solo se entrenan los parametros de atencion y la cabeza de clasificacion, que se serializan en `attention_weights.safetensors` en FP16.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation, en dos etapas: una primera de alineamiento de subespacio oculto y una segunda de KL sobre logits mas entropia cruzada de la tarea. El profesor (BERT-Base original) se ejecuta offline y sus representaciones se cachean, de modo que no ocupa VRAM durante el entrenamiento del alumno. El proceso completo se ejecuto en una RTX 3090 durante 48,4 segundos, con 168 pasos de optimizacion y un throughput efectivo de 28.423,8 tokens por segundo, alcanzando un pico de 23.021 MB de VRAM. El conjunto de evaluacion es el split de validacion de SST-2 (872 muestras de clasificacion binaria).

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en textos en ingles, heredada y especializada para SST-2.
- Clasificacion de secuencias de texto generico dentro del esquema de `AutoModelForSequenceClassification`.
- Atencion subcuadratica que reduce el coste computacional en secuencias largas frente a la atencion cuadratica estandar.
- Inferencia compatible con la API estandar de Hugging Face Transformers mediante `trust_remote_code=True`.
- Carga modular a traves de la API NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta tool calling, function calling, agentes, vision, audio, modo thinking ni generacion de texto libre; es exclusivamente un clasificador.
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Analisis de sentimiento en resenas de productos o cine en ingles: el modelo clasifica directamente cada resena como positiva o negativa con una precision reportada del 92,66% en SST-2, suficiente para filtrado automatico en pipelines de moderacion o analitica.
- Moderacion de comentarios en plataformas angloparlantes: clasificacion rapida de polaridad para priorizar revision humana en funcion del tono del mensaje.
- Investigacion en atencion eficiente: sirve como checkpoint de referencia para comparar `nha_attention` frente a atencion cuadratica en tareas de clasificacion, con un coste de reproduccion de 48 segundos en una sola GPU consumer.
- Destilacion de modelos de clasificacion: el protocolo NeuralOps permite reutilizar el checkpoint como alumno destilado a partir de un profesor BERT-Base, util para experimentos de compresion.
- Clasificacion por lotes en entornos con VRAM limitada: al cargar solo ~55 MB de pesos de atencion mas el BERT-Base congelado, el modelo cabe en GPUs consumer modestas y permite procesar lotes grandes en tareas de sentimiento.
- Benchmarking de librerias de atencion: integrable en suites de evaluacion de mecanismos de atencion alternativos sobre GLUE, dado que el autor publica el protocolo y los resultados de referencia.
- Prototipado rapido de clasificadores de texto: la carga en una linea via `load_surgeried_model` facilita integrar el modelo en notebooks y scripts de experimentacion sin gestion manual de pesos.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Alumno pre-KD (`nha_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Precision SST-2 | 91,63% | 91,86% | 92,66% | +0,80% |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,2643 | convergido |

Telemetria de entrenamiento (RTX 3090 24 GB, cluster Sharif HPC):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 48,4 s |
| Pasos de optimizacion | 168 |
| Throughput efectivo | 28.423,8 tokens/s |
| VRAM pico | 23.021 MB |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ocupa aproximadamente 440 MB de pesos; en FP16, alrededor de 220 MB. La VRAM real necesaria depende del tamano de lote y de la longitud de secuencia, pero en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: RTX 3090 (usada en el entrenamiento), RTX 4090, A100, H100; tambien funciona en GPUs consumer de gama media como RTX 3060 o T4.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; API NeuralOps (`neuralops.hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que es un clasificador BERT y no un modelo generativo.
- Latencia y throughput estimados: el autor reporta 28.423,8 tokens/s durante el entrenamiento en una RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-nha-attention-sst2` | 110M (atencion entrenada ~55 MB) | no disponible (heredado de BERT-Base) | 92,66% | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor, segun el autor) | 110M | 512 tokens | 91,63% | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a la precision reportada por el autor para el profesor y el modelo destilado; no se dispone de resultados verificados de los otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado en otros idiomas.
- Es un clasificador binario de sentimiento, no un modelo generativo: no puede responder preguntas, generar texto ni razonar de forma multi-paso.
- La evaluacion se limita a SST-2 (872 muestras); no hay datos sobre su comportamiento en dominios distintos (redes sociales, opiniones tecnicas, sarcasmo).
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de clasificaciones erroneas en textos ambiguos o fuera de dominio.
- El modelo requiere `trust_remote_code=True` y ejecuta codigo remoto (`modeling_neuralops_bert.py`), lo que implica un riesgo de seguridad que debe evaluarse antes de usarlo en produccion.
- Los pesos publicados son solo de atencion y cabeza de clasificacion; la carga depende de que `bert-base-uncased` siga disponible en el Hub.
- La reproducibilidad depende de la libreria NeuralOps, cuyo soporte y mantenimiento no estan garantizados a largo plazo.
- La licencia MIT permite uso comercial, pero el modelo base BERT-Base tiene licencia Apache 2.0, cuyos terminos deben respetarse igualmente.
- No se documentan sesgos especificos, pero al derivar de BERT-Base entrenado con datos web en ingles, es probable que herede sesgos de genero, raza o dominio presentes en esos datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-nha-attention-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/glue
- Dataset SST-2: https://huggingface.co/datasets/sst2
