# tahamajs/bert-lsh-attention-sst2

## Resumen

`tahamajs/bert-lsh-attention-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que las doce capas de atencion softmax cuadratica del transformer original han sido sustituidas por el mecanismo `lsh_attention` (Locality-Sensitive Hashing) de la libreria NeuralOps. El autor, Taha Majlesi, lo publica como parte de un "Attention Zoo" de BERT con mecanismos de atencion subcuadraticos, orientado a investigacion sobre eficiencia computacional en transformers. El modelo resuelve una tarea concreta: clasificacion binaria de sentimiento sobre el subconjunto SST-2 del benchmark GLUE, en ingles.

La relevancia del checkpoint no esta en su calidad predictiva (79,13 % de accuracy frente al 91,63 % del profesor BERT-base), sino en su formato de serializacion: solo se distribuyen los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), mientras que el resto de los 110 M de parametros de BERT-base se cargan en tiempo de ejecucion desde el repositorio original mediante un shim de codigo remoto (`trust_remote_code=True`). Esto lo convierte en una pieza de demostracion del protocolo de destilacion por representaciones en cache de NeuralOps, ejecutado en una unica RTX 3090.

El modelo esta pensado para desarrolladores e investigadores que quieran reproducir o comparar mecanismos de atencion subcuadraticos sobre una base estandar, no como un clasificador de sentimiento listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion LSH (subcuadratica, O(N) u O(N log N)) en las 12 capas |
| Parametros totales | ~110 M (BERT-base completo; el repo solo almacena ~55 MB de pesos de atencion + cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, tipicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | FP16 en los pesos de atencion serializados; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB); requiere `trust_remote_code=True` y carga los pesos base desde `bert-base-uncased` |

## Arquitectura y entrenamiento

Se parte de `bert-base-uncased` (12 capas, 768 de hidden, 12 cabezas, ~110 M de parametros) y se reemplazan los bloques de atencion softmax cuadratica por `lsh_attention`, un mecanismo basado en hashing sensible a la localidad que agrupa consultas y claves en cubos para reducir el coste de O(N^2) a O(N) u O(N log N) efectivo. El resto de la topologia (embeddings, FFN, normalizacion, cabeza de clasificacion) se mantiene. Los pesos base permanecen congelados y solo se entrenan y publican los parametros de atencion y la cabeza de tarea.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": destilacion en dos etapas (alineamiento de subespacio oculto y luego KL sobre logits mas entropia cruzada de tarea) con las representaciones del profesor cacheadas offline, de modo que el profesor no ocupa VRAM durante el entrenamiento. Segun la model card, el proceso se ejecuto en una RTX 3090 de 24 GB, duro 53,2 s, consumio 91 pasos de optimizacion y alcanzo 14.001,2 tokens/s con un pico de 23.021 MB de VRAM. El dataset de evaluacion y ajuste es SST-2 (GLUE); no se detalla el volumen de tokens de entrenamiento ni la composicion completa del corpus mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre texto corto, con salida de logits de dos clases.
- Razonamiento de secuencia a nivel de frase: el modelo es un encoder discriminativo, no genera texto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso; es un clasificador de una sola pasada.
- Capacidad multilingue limitada al ingles (tokenizador y corpus de `bert-base-uncased`).
- No dispone de modo thinking, vision ni audio.
- Sirve como banco de pruebas para comparar mecanismos de atencion subcuadraticos sobre una base BERT estandar.

## Casos de uso

- Investigacion sobre atencion eficiente: comparar `lsh_attention` con atencion softmax estandar en la misma base BERT para medir la perdida de accuracy (12,5 puntos en SST-2) frente al ahorro asintotico de complejidad.
- Docencia y reproduccion de destilacion: el protocolo de representaciones cacheadas permite reproducir el entrenamiento en una unica GPU de consumo (RTX 3090) en menos de un minuto, util para cursos de eficiencia en transformers.
- Prototipado de clasificadores de sentimiento de bajo coste de almacenamiento: con solo ~55 MB de pesos descargables, encaja en entornos con cuotas de disco o ancho de banda muy restrictivas.
- Baseline para ablaciones de mecanismos de atencion: sirve como punto de partida controlado (misma base, mismo dataset, mismo protocolo) al evaluar alternativas como atencion lineal, Performer o Reformer.
- Validacion de pipelines de `trust_remote_code`: util para probar el shim `modeling_neuralops_bert.py` y el cargador `neuralops.hub` en entornos controlados antes de adoptarlos en otros modelos.
- Analisis de degradacion por sustitucion de atencion: cuantificar como afecta el reemplazo de atencion a la calibracion (entropia cruzada de 0,4690 frente a 0,2428 del profesor) en tareas de clasificacion corta.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras binarias), segun la model card:

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`lsh_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 51,61 % | 79,13 % | +27,52 pp |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,4690 | no disponible |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ronda los 220 MB de pesos; en FP32, ~440 MB. Con activaciones y tokenizador, cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; el entrenamiento documentado se hizo en una RTX 3090 de 24 GB, pero el pico de 23 GB se debe al protocolo de destilacion, no a la inferencia.
- Cabe en GPU consumer: si, en practicamente todas las GPU con soporte CUDA y en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API `neuralops.hub.load_surgeried_model` o `neuralops.hub.bert_zoo.load_pretrained_bert`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo esas herramientas no aplican.
- Latencia y throughput: no se publican cifras de inferencia; solo se documenta throughput de entrenamiento (14.001,2 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-lsh-attention-sst2` | ~110 M (55 MB serializados) | no disponible | 79,13 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (referencia de la card) | Apache 2.0 | Hugging Face, `transformers` estandar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | ~92-93 % (referencia habitual en GLUE) | Apache 2.0 | Hugging Face, `transformers` estandar |

La comparativa se limita a variantes de BERT-base porque el modelo no compite en la misma liga que LLMs generativos: es un encoder de clasificacion. Frente al profesor y a los fine-tunes estandar de SST-2, pierde entre 12 y 14 puntos de accuracy a cambio de un footprint de pesos mucho menor y una complejidad asintotica inferior en secuencias largas.

## Limitaciones y advertencias

- Precision muy inferior al profesor: 79,13 % frente a 91,63 % en SST-2, insuficiente para la mayoria de aplicaciones de produccion de analisis de sentimiento.
- Entropia cruzada de validacion elevada (0,4690 frente a 0,2428), lo que indica peor calibracion de las probabilidades.
- Solo ingles; no se ha evaluado en otros idiomas ni en tareas distintas de SST-2.
- Requiere `trust_remote_code=True` y descarga codigo remoto (`modeling_neuralops_bert.py`) desde el repositorio; conviene auditar ese codigo antes de ejecutarlo en entornos sensibles.
- Depende de la disponibilidad de `bert-base-uncased` en el Hub para reconstruir los pesos base; si ese repositorio cambia o desaparece, el modelo deja de cargar.
- Sesgos heredados de `bert-base-uncased` (corpus BookCorpus/Wikipedia en ingles), no evaluados ni mitigados en esta ficha.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas en dominios alejados del corpus de SST-2 (criticas de cine).
- Licencia MIT permite uso comercial, pero la calidad del modelo y la dependencia de codigo remoto desaconsejan su uso en produccion sin validacion previa.
- El checkpoint tiene 145 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-lsh-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del proyecto NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
