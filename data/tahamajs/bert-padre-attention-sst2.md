# tahamajs/bert-padre-attention-sst2

## Resumen

`tahamajs/bert-padre-attention-sst2` es un checkpoint de BERT-Base (110 M de parametros) en el que el autor, Taha Majlesi, ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `padre_attention` de su libreria NeuralOps. El modelo resultante se ha afinado y destilado sobre la tarea SST-2 del benchmark GLUE para clasificacion binaria de sentimiento en ingles, alcanzando un 91,51 % de accuracy en el split de validacion (872 muestras), solo 0,23 puntos por debajo del profesor original `bert-base-uncased` (91,63 %).

La relevancia del modelo no esta en la tarea en si (clasificacion de sentimiento es un problema resuelto) sino en la demostracion empirica de que un mecanismo de atencion subcuadratico, con complejidad efectiva O(N) u O(N log N) frente a O(N^2), puede igualar practicamente el rendimiento de la atencion estandar tras un proceso de destilacion de representaciones en dos etapas. El entrenamiento completo se ejecuto en 49,4 segundos sobre una unica RTX 3090, con un pico de 8.615 MB de VRAM y un throughput de 34.854,9 tokens/s.

El repositorio sigue una especificacion de serializacion modular: solo se publican los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), mientras que los pesos congelados de BERT-Base se inicializan en tiempo de carga desde `bert-base-uncased` mediante un shim de codigo remoto. Esto reduce el footprint de descarga de ~450 MB a ~55 MB y facilita el intercambio de mecanismos de atencion sobre una misma base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `padre_attention` subcuadratica (sustituye MHA softmax en las 12 capas) |
| Parametros totales | 110 M (base BERT-Base; los pesos entrenados publicados son solo atencion + cabeza de clasificacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, 512 tokens como maximo posicional) |
| Tipos de cuantizacion | FP16 en los pesos de atencion publicados; el resto de pesos base en su formato original |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) + `trust_remote_code` para reconstruir la base |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 768 dimensiones ocultas, 12 cabezas) y reemplaza en cada capa el bloque de atencion multi-cabeza estandar por `padre_attention`, un mecanismo de la familia de atenciones subcuadraticas que reduce la complejidad operativa de O(N^2) a O(N) u O(N log N) segun la configuracion. El resto de la arquitectura (embeddings, feed-forward, normalizacion, pooler) se mantiene congelado y se carga dinamicamente desde el modelo base original.

El entrenamiento sigue el protocolo "NeuralOps Cached Representation Distillation", una destilacion en dos etapas: primero una alineacion de subespacio oculto (Stage 1 Subspace Hidden Alignment) y despues una combinacion de KL sobre logits y entropia cruzada de tarea (Stage 2 Logit KL + Task CE). La innovacion principal es que las representaciones del profesor se cachean offline, de modo que no se asigna VRAM al profesor durante el entrenamiento (zero teacher VRAM). El proceso completo consta de 210 pasos de optimizacion, dura 49,4 s en una RTX 3090 y alcanza 34.854,9 tokens/s con un pico de 8.615 MB de VRAM.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre texto de entrada.
- Razonamiento semantico de secuencia corta heredado de BERT-Base (comprension de frases y pares de frases en el rango de 512 tokens).
- Inferencia con footprint reducido: solo requiere cargar ~55 MB de pesos de atencion mas los pesos base de BERT-Base.
- Compatibilidad con `transformers` (`AutoModelForSequenceClassification` con `trust_remote_code=True`) y con la API de alto nivel de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- Intercambio modular de mecanismos de atencion sobre la misma base BERT-Base (attention zoo).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think). Es un clasificador, no un modelo generativo.
- Capacidad multilingue: limitada al ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo clasifica directamente frases cortas con un 91,51 % de accuracy en SST-2, adecuado para pipelines de moderacion o scoring de feedback a gran escala.
- Filtrado previo en pipelines de datos: al ser un clasificador ligero (~55 MB de pesos descargables), puede desplegarse como etapa de pre-filtrado para etiquetar grandes volumenes de texto antes de pasarlos a modelos mayores.
- Investigacion en mecanismos de atencion eficientes: sirve como checkpoint de referencia reproducible para comparar `padre_attention` con atencion softmax estandar bajo identico protocolo de destilacion y mismo hardware.
- Benchmarking de destilacion: el par profesor/alumno (91,63 % vs 91,51 %) permite evaluar tecnicas de knowledge distillation con un coste de entrenamiento de menos de un minuto en una GPU consumer.
- Despliegue en entornos con restricciones de memoria: la serializacion modular de solo atencion reduce el almacenamiento y permite cargar el modelo en GPUs de gama media o incluso CPU para inferencia por lotes.
- Educacion y prototipado: la API de NeuralOps (`load_surgeried_model`) permite cargar el modelo en una linea, util para demos y cuadernos docentes sobre atencion subcuadratica.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Alumno pre-KD (`padre_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 91,74 % | 91,51 % | -0,23 % |
| Cross-entropy de validacion | 0,2428 | no calibrado | 0,2791 | convergido |

Telemetria de entrenamiento (RTX 3090 24 GB, cluster Sharif HPC):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 49,4 s |
| Pasos de optimizacion | 210 |
| Throughput efectivo | 34.854,9 tokens/s |
| Pico de VRAM | 8.615 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es coherente con la naturaleza del modelo: es un clasificador de sentimiento, no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ocupa aproximadamente 220 MB (110 M parametros x 2 bytes) mas overhead de activaciones; en la practica cabe en cualquier GPU con 1-2 GB libres.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; el entrenamiento se realizo en una RTX 3090 con un pico de 8.615 MB, pero la inferencia requiere mucho menos.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos 10 anos, e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (soporte oficial documentado), API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el modelo depende de codigo remoto personalizado (`modeling_neuralops_bert.py`) y no es un modelo generativo.
- Latencia y throughput: no se publican cifras de latencia de inferencia; el throughput de 34.854,9 tokens/s corresponde al entrenamiento, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-padre-attention-sst2` | 110 M | no disponible (heredado BERT-Base, 512) | 91,51 % | MIT | Hugging Face, ~98 descargas |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face, ampliamente usado |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % (referencia habitual en la literatura) | Apache 2.0 | Hugging Face, muy extendido |
| `roberta-base` fine-tuned en SST-2 | 125 M | 512 | ~94-95 % (referencia habitual) | MIT | Hugging Face |

La comparativa con DistilBERT y RoBERTa se basa en cifras de referencia ampliamente citadas en la literatura, no en una evaluacion directa contra este checkpoint bajo el mismo protocolo. La ventaja diferencial del modelo de NeuralOps es la atencion subcuadratica y la serializacion modular de solo atencion, no la accuracy absoluta.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de `bert-base-uncased` y de los datos de SST-2 (resenas de pelicula en ingles); puede comportarse de forma inconsistente en dominios alejados del entrenamiento.
- Riesgo de alucinacion: bajo en el sentido generativo (no genera texto), pero puede producir clasificaciones erroneas con alta confianza en entradas fuera de distribucion o con negaciones complejas.
- Limitaciones de contexto e idioma: solo ingles y ventana posicional de BERT-Base (512 tokens); no apto para documentos largos ni para otros idiomas.
- Restricciones de licencia: licencia MIT, permite uso comercial, pero el modelo depende de `trust_remote_code=True` y de la libreria NeuralOps; conviene auditar el codigo remoto (`modeling_neuralops_bert.py`) antes de desplegarlo en produccion.
- Caveat de reproducibilidad: el repositorio solo publica los pesos de atencion (~55 MB); la reconstruccion depende de que `bert-base-uncased` siga disponible en el Hub y de que la version de NeuralOps sea compatible.
- Caveat de ecosistema: al no ser un modelo generativo ni estar soportado por vLLM, llama.cpp, Ollama o TGI, las opciones de despliegue en produccion son mas limitadas que las de un modelo estandar de `transformers`.
- Madurez: el modelo tiene muy pocas descargas (98) y cero likes en el momento de la ficha; no hay evidencia de validacion independiente por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-padre-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/glue
- Dataset SST-2: https://huggingface.co/datasets/sst2
