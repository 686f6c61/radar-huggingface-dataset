# tahamajs/bert-cross-attention-sst2

## Resumen

`tahamajs/bert-cross-attention-sst2` es un checkpoint de BERT-Base (110M parametros) en el que las 12 capas de atencion softmax cuadratica han sido sustituidas por un mecanismo `cross_attention` de la libreria NeuralOps, con complejidad operativa subcuadratica (O(N) u O(N log N)) frente a la O(N^2) de la multi-head attention estandar. Lo desarrolla Taha Majlesi (usuario `tahamajs`) como parte del proyecto NeuralOps Attention Zoo, un catalogo de variantes de atencion preentrenadas y destiladas sobre arquitecturas BERT.

El modelo resuelve una tarea concreta: clasificacion binaria de sentimiento sobre el split de validacion de GLUE SST-2 (872 muestras), alcanzando un 91,86 % de accuracy tras un proceso de destilacion de conocimiento en dos etapas desde el profesor `bert-base-uncased` (91,63 %). La relevancia practica esta en que demuestra que se puede sustituir la atencion cuadratica por una alternativa subcuadratica sin perdida de rendimiento en la tarea, y que el ajuste se puede hacer en 47,2 segundos sobre una unica RTX 3090.

El repositorio no redistribuye los pesos completos del modelo base: solo publica los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), que se recombinan en tiempo de carga con los pesos congelados de `bert-base-uncased`. La licencia es MIT y el idioma soportado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion `cross_attention` subcuadratica en las 12 capas |
| Parametros totales | 110M (heredados de bert-base-uncased) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BERT-Base estandar: 512 tokens) |
| Tipos de cuantizacion | Pesos publicados en FP16; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, solo atencion y cabeza de tarea, ~55 MB) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza el bloque de multi-head attention de cada una de las 12 capas por el mecanismo `cross_attention` de NeuralOps, que reduce la complejidad efectiva de O(N^2) a O(N) u O(N log N). Los pesos base de BERT permanecen congelados; solo se entrenan y serializan los parametros de atencion y el adaptador de clasificacion, lo que explica el tamano de descarga de 55 MB frente a los ~450 MB del modelo completo. La carga se realiza mediante un shim de codigo remoto (`modeling_neuralops_bert.py`) que inicializa los pesos congelados desde `bert-base-uncased` y aplica encima los pesos destilados.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol, con asignacion cero de VRAM para el profesor gracias a la cache offline de representaciones. Se ejecuto en dos etapas: primero alineacion de subespacio oculto y despues KL sobre logits combinada con entropia cruzada de la tarea. El proceso completo duro 47,2 segundos, 265 pasos de optimizacion, con un throughput efectivo de 45.991,4 tokens/segundo y un pico de VRAM de 13.512 MB en una NVIDIA GeForce RTX 3090 (24 GB) del cluster HPC de Sharif.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles, tarea SST-2 de GLUE.
- Extraccion de representaciones contextuales mediante el backbone BERT-Base subyacente.
- Inferencia con la API estandar de Hugging Face Transformers (`AutoModelForSequenceClassification` con `trust_remote_code=True`).
- Carga modular a traves de la API NeuralOps (`load_pretrained_bert` y `load_surgeried_model`).
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio: es un modelo exclusivamente de clasificacion.
- Multilingue: no; solo ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto: clasificacion binaria de opiniones en ingles con un modelo de 110M parametros que se puede servir en CPU o GPU de gama baja, adecuado para volumeres altos con latencia baja.
- Moderacion de comentarios: filtrado rapido de tono negativo en plataformas con contenido en ingles, aprovechando el bajo coste de inferencia del modelo destilado.
- Investigacion sobre atencion subcuadratica: banco de pruebas reproducible para comparar `cross_attention` frente a MHA estandar en una tarea GLUE con metrica bien definida (91,86 % frente a 91,63 %).
- Destilacion de conocimiento en entornos con recursos limitados: el protocolo de cache offline permite reproducir el ajuste en una sola RTX 3090 en menos de un minuto, util para experimentos academicos.
- Pipeline de etiquetado de datos: preetiquetado de sentimiento en corpus ingleses antes de una revision humana, con la cabeza de clasificacion cargada sobre el backbone BERT congelado.
- Benchmark interno de infraestructura: modelo pequeno y de carga rapida (55 MB) para validar despliegues de vLLM, TGI o endpoints de Hugging Face Inference antes de mover modelos mayores.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (bert-base-uncased) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 91,63 % | 91,86 % | +0,23 % |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,2626 | convergido |

Telemetria de entrenamiento (RTX 3090, 24 GB): 47,2 s de duracion, 265 pasos, 45.991,4 tokens/s de throughput efectivo, 13.512 MB de VRAM pico.

No se han publicado resultados de benchmarks en la informacion disponible para otras tareas GLUE distintas de SST-2 (MMLU, HumanEval, GSM8K no aplican a este modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP16 para los pesos de atencion mas el backbone BERT-Base (~450 MB), en torno a 1-2 GB con overhead de runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se valido en una RTX 3090 de 24 GB con 13,5 GB de pico.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, e incluso GPUs integradas con suficiente memoria compartida).
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`, API NeuralOps (`neuralops.hub`), y servidores de inferencia compatibles con Transformers. No se documenta soporte nativo de llama.cpp, Ollama ni vLLM para este checkpoint.
- Latencia y throughput: no se publican cifras de inferencia; el throughput de 45.991,4 tokens/s corresponde al entrenamiento, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-cross-attention-sst2 | 110M | 512 (BERT estandar) | 91,86 % | MIT | Hugging Face (pesos de atencion) |
| google-bert/bert-base-uncased (fine-tuned SST-2) | 110M | 512 | 91,63 % (profesor) | Apache 2.0 | Hugging Face |
| DistilBERT-base fine-tuned SST-2 | 66M | 512 | No disponible en esta informacion | Apache 2.0 | Hugging Face |
| RoBERTa-base fine-tuned SST-2 | 125M | 512 | No disponible en esta informacion | MIT | Hugging Face |

Las cifras de DistilBERT y RoBERTa no se han incluido porque no aparecen en la informacion proporcionada; no se inventan resultados.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion binaria de sentimiento: no genera texto ni soporta instrucciones, tool calling ni agentes.
- Entrenado y evaluado unicamente en ingles; el rendimiento en otros idiomas no esta caracterizado.
- El checkpoint solo contiene pesos de atencion y cabeza de tarea; requiere descargar `bert-base-uncased` (~450 MB) y ejecutar codigo remoto (`trust_remote_code=True`), lo que implica revisar el shim antes de usarlo en produccion.
- La evaluacion se limita al split de validacion de SST-2 (872 muestras); no hay resultados en test ni en otras tareas GLUE, por lo que la generalizacion no esta demostrada.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en dominios alejados de resenas (por ejemplo, texto tecnico o ironia).
- Sesgos: no se documenta ningun analisis de sesgo; al heredar el backbone de `bert-base-uncased`, puede arrastrar sesgos del corpus original.
- Licencia MIT permite uso comercial, pero la licencia del modelo base (`bert-base-uncased`, Apache 2.0) debe respetarse igualmente.
- La fecha de creacion del repositorio (noviembre de 2026) y el ecosistema NeuralOps son recientes; conviene verificar la estabilidad de la API y del codigo remoto antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-cross-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE / SST-2: https://huggingface.co/datasets/glue
