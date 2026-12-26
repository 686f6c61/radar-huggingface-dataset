# tahamajs/bert-gqa-attention-sst2

## Resumen
`tahamajs/bert-gqa-attention-sst2` es un checkpoint derivado de `bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `gqa_attention` de la libreria NeuralOps, con una complejidad operativa subcuadratica declarada de O(N) o O(N log N) frente a O(N^2). Lo publica el autor tahamajs (vinculado a Hoosha AI) y esta especializado en clasificacion binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE.

El modelo no se distribuye como pesos completos: el repositorio almacena unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), y un shim de codigo remoto reconstruye sobre la marcha los pesos congelados de `bert-base-uncased`. El checkpoint se obtuvo mediante el protocolo de destilacion por representaciones en cache de NeuralOps, con alineacion de subespacios ocultos y KL sobre logits mas entropia cruzada de la tarea.

Su relevancia practica es doble: por un lado sirve como referencia reproducible de sustitucion de atencion cuadratica por atencion subcuadratica sobre un backbone BERT estandar; por otro, muestra una via de serializacion modular que reduce el peso de descarga de ~450 MB a ~55 MB. Es un modelo pequeno de investigacion (110 M parametros totales) con licencia MIT y soporte exclusivo de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (12 capas) con sustitucion de atencion por `gqa_attention` subcuadratica |
| Parametros totales | 110 M (base `bert-base-uncased`); solo los parametros de atencion y cabeza de clasificacion se almacenan en el repo (~55 MB en FP16) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada teoricamente de BERT-base, sin dato explicito en la model card) |
| Tipos de cuantizacion | FP16 (formato de serializacion `attention_only_fp16`); no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (safetensors, FP16, ~55 MB) mas pesos base de `bert-base-uncased` cargados en tiempo de ejecucion |

## Arquitectura y entrenamiento
El modelo parte de `bert-base-uncased` (110 M parametros, 12 capas) y reemplaza en todas ellas la atencion multi-cabeza softmax de coste O(N^2) por `gqa_attention`, un mecanismo de la libreria NeuralOps que el autor describe como subcuadratico, con complejidad efectiva O(N) o O(N log N). Los pesos base se mantienen congelados; solo se entrenan los parametros de atencion y la cabeza de clasificacion, que se serializan de forma modular.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol", una destilacion en dos etapas con el profesor `bert-base-uncased` y sin reservar VRAM para el profesor en el momento de la optimizacion (las representaciones se cachean offline). La etapa 1 alinea los estados ocultos en un subespacio y la etapa 2 combina divergencia KL sobre logits con entropia cruzada de la tarea. El proceso se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB (clúster HPC Sharif), con 206 pasos de optimizacion, 48,2 s de duracion total, 35.013,4 tokens/s de throughput efectivo y un pico de VRAM de 23.021 MB.

## Capacidades
- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre frases o secuencias cortas.
- Inferencia con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`, o mediante la API de alto nivel `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- Carga modular: reconstruye los pesos base congelados de `bert-base-uncased` y aplica encima los pesos de atencion destilados.
- Procesamiento eficiente en secuencias largas en teoria, gracias al escalado subcuadratico de `gqa_attention` (no se documentan mediciones de latencia o memoria en contextos largos).
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio: la cabeza es exclusivamente de clasificacion.
- Multilingue: no; entrenado y evaluado solo en ingles.

## Casos de uso
- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria por secuencia con una exactitud reportada del 91,40 % en SST-2, suficiente para tareas de moderacion o enrutado de opiniones.
- Filtrado previo de quejas o feedback negativo en pipelines de atencion al cliente: al ser un modelo de 110 M parametros cabe en cualquier GPU de consumo y puede procesar lotes grandes con latencia baja.
- Monitorizacion de reputacion de marca en redes sociales: clasificacion por lotes de menciones en ingles para agregar senales de polaridad antes de un analisis mas profundo.
- Investigacion sobre mecanismos de atencion subcuadratica: sirve como baseline reproducible para comparar `gqa_attention` con MHA softmax en igualdad de backbone y dataset.
- Destilacion y ajuste fino eficiente: al guardar solo ~55 MB de pesos de atencion y cabeza, el ciclo de iteracion en experimentos de destilacion es mas ligero en almacenamiento y en transferencia.
- Clasificacion de documentos cortos en entornos con recursos limitados: su huella de descarga reducida y su tamano permiten desplegarlo en contenedores pequenos o en CPU para inferencia por lotes no critica.
- Generacion de caracteristicas para modelos de mayor tamano: usar los logits o representaciones del checkpoint como senal auxiliar en un ensemble o en un clasificador de segunda etapa.

## Benchmarks y rendimiento
Evaluacion publicada en la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor `bert-base-uncased` | Estudiante pre-destilacion (`gqa_attention`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Exactitud GLUE SST-2 | 91,63 % | 91,63 % | 91,40 % | -0,23 pp |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,2868 | no aplica |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 110 M parametros en FP16 el modelo completo ocupa del orden de 220 MB de pesos, mas activaciones, por lo que cabe holgadamente en cualquier GPU de consumo actual.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una RTX 3090 de 24 GB con un pico de 23.021 MB, pero la inferencia no requiere ese margen.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1-2 GB de VRAM libre (GTX 1060, RTX 2060, RTX 3060, RTX 4090, etc.), y tambien en CPU para lotes pequenos.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se registraron 35.013,4 tokens/s de throughput efectivo en una RTX 3090; no hay mediciones de latencia de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (exactitud) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-gqa-attention-sst2` | 110 M | no disponible | 91,40 % (validacion) | MIT | Hugging Face, requiere `trust_remote_code` |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens (estandar BERT) | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, Transformers nativo |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens (estandar BERT) | no disponible en la informacion | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens (estandar DistilBERT) | no disponible en la informacion | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- El modelo solo realiza clasificacion binaria de sentimiento en ingles; no es un modelo de proposito general ni admite generacion.
- La exactitud reportada (91,40 %) procede de la particion de validacion de SST-2 con 872 muestras; no hay evaluacion en test ni en dominios fuera de resenas, por lo que la generalizacion a otros textos no esta verificada.
- La carga depende de `trust_remote_code=True` y del shim `modeling_neuralops_bert.py`, que descarga los pesos base de `bert-base-uncased` en tiempo de ejecucion: esto implica ejecucion de codigo remoto y una dependencia de red adicional en el primer despliegue.
- El prefijo `gqa_attention` en el nombre puede sugerir Grouped Query Attention clasica, pero en este repositorio designa el mecanismo propio de NeuralOps; no debe asumirse equivalencia con la GQA estandar de modelos como Llama 2 70B o Mistral.
- El uso comercial esta permitido por la licencia MIT, pero la licencia de los pesos base de `bert-base-uncased` (Apache 2.0) y las condiciones de la libreria NeuralOps deben respetarse por separado.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si el riesgo de clasificaciones erroneas en frases ambiguas, sarcasticas o con negaciones complejas, habitual en modelos de sentimiento de este tamano.
- No se documentan sesgos demograficos ni evaluaciones de robustez; con 32 descargas y 0 likes, la validacion por parte de la comunidad es practicamente nula.
- Los datos de rendimiento del entrenamiento (48,2 s, 206 pasos, 23.021 MB de pico) corresponden a un protocolo de destilacion muy corto; conviene reproducirlos antes de asumir esas cifras en otros entornos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-gqa-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset GLUE / SST-2: https://huggingface.co/datasets/glue
