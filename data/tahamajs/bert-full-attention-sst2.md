# tahamajs/bert-full-attention-sst2

## Resumen

`tahamajs/bert-full-attention-sst2` es un checkpoint de BERT-Base (110M parametros) en el que el autor, Taha Majlesi (proyecto NeuralOps), ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por un mecanismo denominado `full_attention`, con complejidad efectiva subcuadratica (O(N) u O(N log N)). El modelo se ha destilado y ajustado sobre la tarea SST-2 del benchmark GLUE para clasificacion binaria de sentimiento en ingles.

La relevancia del artefacto es doble. Por un lado, demuestra que es posible reemplazar la atencion cuadratica de un transformer preentrenado por una alternativa subcuadratica manteniendo la precision en una tarea concreta: el modelo alcanza 91,86 % de accuracy en el split de validacion de SST-2, frente al 91,63 % del profesor original. Por otro, introduce un formato de serializacion "attention-only" que reduce el peso descargable a unos 55 MB en FP16, apoyandose en el modelo base congelado para el resto de parametros.

No es un modelo generativo ni un LLM: es un clasificador de secuencias de proposito especifico, con contexto de 512 tokens heredado de BERT-Base y entrenado exclusivamente en ingles. Su interes es experimental y de investigacion sobre eficiencia de atencion, no de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `full_attention` subcuadratica en las 12 capas |
| Parametros totales | 110M (modelo base BERT-Base); checkpoint publicado: solo pesos de atencion y cabeza de clasificacion (~55 MB FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de BERT-Base) |
| Tipos de cuantizacion | FP16 en los pesos publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16), carga via `trust_remote_code` con `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

Se parte de `google-bert/bert-base-uncased` (12 capas, 768 de dimension oculta, 12 cabezas). Las capas de atencion multi-head estandar se reemplazan por el mecanismo `full_attention` de la libreria NeuralOps, que el autor describe como de complejidad operativa efectiva O(N) u O(N log N) frente a la O(N^2) de la atencion softmax clasica. El resto de la red (embeddings, feed-forward, normalizaciones) se inicializa congelado desde el modelo base y no se republica.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol", una destilacion en dos etapas: primero alineacion de representaciones ocultas en subespacio y despues KL sobre logits mas entropia cruzada de la tarea. El profesor se cachea offline, de modo que no ocupa VRAM durante el ajuste. La ejecucion fisica se realizo en una NVIDIA RTX 3090 (24 GB): 257 pasos de optimizacion, 47,2 segundos de entrenamiento, throughput efectivo de 44.578,5 tokens/s y pico de VRAM de 13.512 MB. El dataset de ajuste es SST-2 (GLUE), con 872 muestras en el split de validacion.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles sobre secuencias de hasta 512 tokens.
- Inferencia estandar via `AutoModelForSequenceClassification` de Transformers con `trust_remote_code=True`.
- Carga modular a traves de la API del zoo de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- No dispone de modo de razonamiento ni etiquetas think.
- Multilingue: no; solo ingles.

## Casos de uso

- Analisis de sentimiento de resenas de producto en ingles: clasificacion directa de frases o parrafos cortos con la cabeza SST-2, util como baseline rapido en pipelines de NLP.
- Moderacion de comentarios: filtrado binario de polaridad negativa en foros o secciones de comentarios en ingles, con latencia baja al ser un modelo de 110M.
- Investigacion sobre atencion eficiente: punto de comparacion reproducible para medir el impacto de mecanismos subcuadraticos frente a atencion cuadratica en una tarea GLUE estandar.
- Destilacion y experimentos de poda: el formato attention-only de 55 MB facilita iterar sobre variantes de atencion sin replicar el modelo completo.
- Clasificacion de tickets de soporte por tono: etiquetado automatico de urgencia o enfado en colas de atencion al cliente en ingles.
- Benchmark interno de infraestructura: modelo ligero para validar despliegues de Transformers con `trust_remote_code` y codigo remoto personalizado antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado |
|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 91,63 % | 91,86 % |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,3184 |

Delta de accuracy frente al profesor: +0,23 %. No se han publicado resultados en otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para el modelo completo (110M parametros); el checkpoint publicado ocupa unos 55 MB y el resto se inicializa desde el modelo base.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en una RTX 3090 de 24 GB, pero la inferencia cabe holgadamente en GPUs de consumo como GTX 1660, RTX 3060 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para lotes pequenos.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; la API de NeuralOps (`load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo).
- Latencia y throughput: no se publican cifras de inferencia; el dato de 44.578,5 tokens/s corresponde al entrenamiento, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-full-attention-sst2` | 110M | 512 | 91,86 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | 110M | 512 | 91,63 % (profesor del autor) | Apache 2.0 | Hugging Face, estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, estandar |

La comparativa con DistilBERT se incluye por categoria (clasificador BERT pequeno para SST-2), pero no se dispone de su cifra exacta en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proposito unico: solo clasificacion binaria de sentimiento en ingles; no genera texto ni responde instrucciones.
- Entrenado y evaluado unicamente en SST-2; el rendimiento en otros dominios o tareas no esta validado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del autor (`modeling_neuralops_bert.py`); revisar dicho codigo antes de usarlo en produccion.
- El checkpoint no incluye los pesos completos del modelo base: depende de la descarga de `bert-base-uncased` en tiempo de carga, lo que anade una dependencia externa.
- La entropia cruzada del estudiante (0,3184) es superior a la del profesor (0,2428), lo que sugiere menor calibracion de las probabilidades aunque la accuracy sea ligeramente superior.
- Sesgos: no se documenta analisis de sesgos; al heredar BERT-Base y entrenarse en SST-2, puede reproducir sesgos presentes en ese corpus.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la clasificacion puede ser erronea en frases ambiguas, ironicas o fuera de dominio.
- Licencia MIT permite uso comercial, pero la licencia del modelo base (Apache 2.0) y la del codigo remoto deben respetarse por separado.
- El proyecto NeuralOps y la fecha de creacion del repositorio (noviembre de 2026) sugieren un ecosistema muy reciente; la madurez y el mantenimiento de la libreria no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-full-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
