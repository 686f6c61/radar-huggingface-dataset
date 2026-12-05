# tahamajs/bert-primal-attention-sst2

## Resumen

`tahamajs/bert-primal-attention-sst2` es un checkpoint de BERT-Base (110 M de parametros) en el que se han sustituido los bloques de atencion softmax cuadratica de sus 12 capas por el mecanismo `primal_attention` de la libreria NeuralOps, con complejidad operativa subcuadratica (O(N) u O(N log N) segun el autor). Lo desarrolla Taha Majlesi dentro del proyecto NeuralOps, un "attention zoo" que busca demostrar que mecanismos de atencion alternativos pueden igualar a la atencion estandar tras un proceso de destilacion.

El modelo esta afinado y evaluado exclusivamente en la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles), alcanzando un 91,86 % de accuracy en el split de validacion, solo 0,23 puntos por debajo del profesor `bert-base-uncased` (91,63 %). La relevancia practica no esta en la tarea en si, sino en el protocolo: demuestra que se puede reemplazar la atencion cuadratica por una variante subcuadratica y recuperar el rendimiento mediante destilacion de representaciones en cache, sin asignar VRAM al profesor durante el entrenamiento.

El repositorio no contiene los pesos completos de BERT, sino unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), que se aplican sobre los pesos congelados de `bert-base-uncased` descargados en tiempo de carga mediante codigo remoto. Es, por tanto, un artefacto de investigacion mas que un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `primal_attention` subcuadratica en las 12 capas |
| Parametros totales | 110 M (BERT-Base); el repo solo almacena los pesos de atencion y la cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT-Base estandar soporta 512 tokens; la model card no lo especifica) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16) + codigo remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

La arquitectura parte de `bert-base-uncased` (12 capas, 768 dimensiones ocultas, 12 cabezas, ~110 M de parametros) y reemplaza en todas las capas el mecanismo de multi-head attention estandar por `primal_attention`, que segun el autor reduce la complejidad de O(N^2) a O(N) u O(N log N). El resto de la red (embeddings, feed-forward, normalizacion) se mantiene congelado y se inicializa desde el checkpoint original de Google en el momento de la carga.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": una destilacion en dos etapas (alineamiento de subespacio oculto y luego KL sobre logits mas entropia cruzada de tarea) ejecutada en 4 pasos de optimizacion sobre una NVIDIA RTX 3090 de 24 GB, con una duracion total de 283 s, throughput de 115,8 tokens/s y un pico de VRAM de 8107 MB. La innovacion clave es que las representaciones del profesor se cachean offline, de modo que no ocupa VRAM durante el entrenamiento del alumno. No se documentan el volumen de tokens de entrenamiento, la composicion del dataset mas alla de GLUE/SST-2, ni si hubo RLHF o DPO (no aplica a una tarea de clasificacion).

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles, tarea SST-2 de GLUE.
- Clasificacion de secuencias de texto corto a medio (resenas, tweets, comentarios).
- Inferencia con atencion subcuadratica, lo que en teoria mejora el coste computacional en secuencias largas frente a BERT estandar.
- Carga modular: los pesos de atencion se aplican dinamicamente sobre BERT-Base congelado.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision, audio ni modo thinking.
- Capacidad multilingue: no (solo ingles).
- Generacion de texto: no (es un modelo encoder de clasificacion).

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica resenas en positivo/negativo con un 91,86 % de accuracy en SST-2, adecuado para pipelines de monitorizacion de opinion a escala moderada.
- Moderacion de comentarios en foros y redes: clasificacion rapida de tono negativo en textos cortos en ingles, con un footprint de descarga de ~55 MB mas el BERT base congelado.
- Investigacion sobre atencion eficiente: sirve como referencia reproducible para comparar `primal_attention` frente a atencion softmax en tareas de clasificacion, dado que el protocolo de destilacion esta documentado paso a paso.
- Benchmarking de mecanismos de atencion subcuadratica: util para validar implementaciones propias de atencion lineal o casi-lineal contra un resultado publicado en GLUE SST-2.
- Prototipado de destilacion con profesor en cache: el protocolo de representaciones offline permite reproducir el entrenamiento en una unica GPU de consumo (RTX 3090) sin necesidad de servir al profesor en paralelo.
- Docencia y experimentacion: ejemplo compacto de sustitucion de bloques de atencion y carga modular via `trust_remote_code` para cursos de arquitecturas transformer.
- No recomendado para clasificacion multilingue, textos largos (mas alla de 512 tokens) ni tareas generativas.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Alumno pre-KD (`primal_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 92,09 % | 91,86 % | -0,23 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,2649 | convergido |

Telemetria de entrenamiento (RTX 3090 24 GB): duracion 283,0 s, 4 pasos de optimizacion, throughput 115,8 tokens/s, pico de VRAM 8107 MB. No se publican resultados en otros benchmarks (MMLU, HumanEval, GSM8K) porque el modelo solo esta entrenado para clasificacion SST-2.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa ~55 MB, pero al cargar se instancia BERT-Base completo (~440 MB en FP32, ~220 MB en FP16) mas overhead de PyTorch; en la practica cabe en cualquier GPU con 2-4 GB libres.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; el autor uso una RTX 3090 para el entrenamiento.
- Cabe en GPU consumer: si, holgadamente, incluidas GTX 1650 o incluso CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el codigo remoto `modeling_neuralops_bert.py`); API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos en GGUF no es directamente compatible con llama.cpp.
- Latencia y throughput estimados: no se publican cifras de inferencia; el throughput de 115,8 tokens/s corresponde al entrenamiento, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-primal-attention-sst2` | 110 M (solo atencion + cabeza) | no disponible | 91,86 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face, `transformers` estandar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | ~92-93 % (referencia habitual) | Apache 2.0 | Hugging Face, `transformers` estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % | Apache 2.0 | Hugging Face, `transformers` estandar |

La comparativa con `textattack` y `distilbert` se ofrece como referencia de categoria; los valores exactos de esos checkpoints no se han verificado en la informacion proporcionada y pueden variar segun la evaluacion.

## Limitaciones y advertencias

- Entrenado exclusivamente en SST-2 en ingles: no generaliza a otras tareas de clasificacion ni a otros idiomas sin reentrenamiento.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si puede producir clasificaciones erroneas en dominios alejados de resenas (por ejemplo, texto tecnico o ironia).
- Sesgos: hereda los sesgos de `bert-base-uncased` y del corpus SST-2, que procede de resenas de peliculas y tiene dominios y registros limitados.
- Dependencia de codigo remoto: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar `modeling_neuralops_bert.py` antes de usarlo en produccion.
- Los pesos no son autonomos: necesitan descargar `bert-base-uncased` en tiempo de carga, con la dependencia de red y de version de `transformers` que ello conlleva.
- Sin soporte documentado para cuantizacion, GGUF, vLLM ni TGI: el despliegue en produccion a gran escala exigiria trabajo adicional de integracion.
- Trazabilidad limitada: 113 descargas y 0 likes en el momento de la consulta, sin publicacion revisada por pares asociada; conviene tratar los resultados como preliminares.
- Licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` esta bajo Apache 2.0, cuyos terminos tambien aplican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-primal-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
