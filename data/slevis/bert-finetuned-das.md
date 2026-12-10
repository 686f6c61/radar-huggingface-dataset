# slevis/bert-finetuned-das

## Resumen

`slevis/bert-finetuned-das` es un clasificador de texto basado en DistilBERT afinado para una tarea muy concreta: determinar si la declaracion de disponibilidad de datos (data availability statement) de un preprint es `Open`, `Closed` o `Not-Applicable`. Lo desarrolla el usuario de Hugging Face `slevis` y se publica como un fine-tune de `distilbert/distilbert-base-uncased`. No es un modelo generativo ni de proposito general: es un clasificador de tres clases entrenado sobre un corpus no documentado de declaraciones de disponibilidad de datos.

El modelo tiene 66.955.779 parametros y una arquitectura transformer encoder de 6 capas, 768 unidades ocultas y 12 cabezas de atencion, es decir, la configuracion estandar de DistilBERT-base. El checkpoint publicado corresponde al paso de evaluacion 820 (epoca 2) del entrenamiento `run-2`, con una precision agregada registrada del 90,86 %. Se distribuye en formato safetensors y es compatible con `transformers`, `text-embeddings-inference` y endpoints de Hugging Face.

Su relevancia es acotada pero practica: automatiza la clasificacion de politicas de acceso a datos en literatura cientifica, una tarea de triaje util para repositorios, revistas y pipelines de revision. Conviene tratarlo como un experimento de fine-tuning con documentacion limitada, no como un componente listo para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), 6 capas, 768 unidades ocultas, 12 cabezas de atencion |
| Parametros totales | 66.955.779 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT-base admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponibles (modelo base entrenado en ingles, no confirmado por el autor) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto multietiqueta de 3 clases: `Open`, `Closed`, `Not-Applicable` |
| Modelo base | distilbert/distilbert-base-uncased |
| Checkpoint publicado | run-2/checkpoint-820 (epoca 2) |
| Tamano del repo | 5,6 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune de DistilBERT-base-uncased, un transformer encoder destilado de BERT con 6 capas y 12 cabezas de atencion. La cabeza de clasificacion se ha reentrenado para producir tres etiquetas relacionadas con la disponibilidad de datos en preprints. No hay innovaciones arquitectonicas: se trata de un ajuste supervisado clasico sobre un encoder preentrenado.

La informacion de entrenamiento es escasa. La model card indica que los pesos publicados corresponden a `run-2/checkpoint-820`, en la epoca 2, y que el log de entrenamiento registra una precision agregada del 90,86 %. No se documenta el split de evaluacion, el tamano ni la composicion del dataset, el numero de tokens de entrenamiento, ni si hubo aumentacion de datos o balanceo de clases. Tampoco se especifica la funcion de perdida ni hiperparametros. El propio autor senala que el log no recoge el rendimiento por clase.

## Capacidades

- Clasificacion de declaraciones de disponibilidad de datos en tres categorias: `Open`, `Closed` y `Not-Applicable`.
- Inferencia via `pipeline("text-classification")` de `transformers`.
- Compatibilidad con `text-embeddings-inference` y endpoints de Hugging Face.
- Entrada de texto corto a medio (declaraciones de una o varias frases).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el modelo base es en ingles.

## Casos de uso

- Triaje de preprints en repositorios: clasificar automaticamente la declaracion de disponibilidad de datos de cada envio para enrutarlo a revision manual o marcarlo como `Open`, reduciendo el trabajo de curacion.
- Monitorizacion de politicas de acceso a datos: analizar lotes de articulos y agregar estadisticas sobre que proporcion declara datos abiertos frente a cerrados.
- Enriquecimiento de metadatos en bases bibliograficas: anadir un campo de disponibilidad de datos a registros existentes a partir del texto de la declaracion.
- Filtrado previo en pipelines de revision editorial: detectar declaraciones potencialmente problematicas (`Closed`) para que un editor las revise con prioridad.
- Investigacion sobre reproducibilidad: medir la prevalencia de datos abiertos en un corpus cientifico de forma automatizada.
- Prototipado rapido de clasificadores cientificos: servir como linea base para fine-tunes posteriores sobre tareas de politica editorial, dado su bajo coste de inferencia (66,9 M de parametros).

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Precision agregada (checkpoint 820, epoca 2) | 90,86 % | Registrada en el log de entrenamiento; split de evaluacion no documentado |
| Precision por clase | no disponible | El autor indica que el log no la recoge |
| MMLU, HumanEval, GSM8K | no aplica | El modelo no es generativo |

No se han publicado resultados de benchmarks estandar en la informacion disponible. El unico dato es la precision agregada del 90,86 %, sin desglose por clase ni descripcion del conjunto de evaluacion, por lo que no es directamente comparable con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 270 MB de pesos (66,9 M de parametros x 4 bytes), mas overhead de activaciones y runtime.
- VRAM estimada en fp16: en torno a 135 MB de pesos.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- GPU recomendadas: no requiere GPU dedicada; una T4 o superior ofrece latencia muy baja para lotes.
- Opciones de despliegue: `transformers` (pipeline), `text-embeddings-inference`, endpoints de Hugging Face. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| slevis/bert-finetuned-das | 66,9 M | no disponible | Clasificacion de disponibilidad de datos (3 clases) | no disponible | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base generico (masked LM) | Apache 2.0 (modelo base) | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base generico (masked LM) | Apache 2.0 (modelo base) | Hugging Face |

La comparacion directa con alternativas especificas para esta tarea no esta disponible: no se conocen otros clasificadores publicos de declaraciones de disponibilidad de datos con los que contrastar. Frente a su modelo base, la diferencia es la cabeza de clasificacion de tres clases; frente a BERT-base, menor tamano y mayor velocidad a costa de capacidad.

## Limitaciones y advertencias

- Documentacion insuficiente: no se describe el dataset, el split de evaluacion ni el rendimiento por clase, lo que impide estimar la fiabilidad real.
- El autor documenta un error concreto: ante la entrada sintetica "All data are publicly available in the Zenodo repository." el checkpoint devuelve `Closed`, cuando la declaracion describe acceso abierto. Esto sugiere fragilidad ante formulaciones no vistas.
- Riesgo de falsos negativos en declaraciones de datos abiertos, con impacto directo en la tarea para la que fue disenado.
- Precision agregada del 90,86 % sin desglose: puede ocultar un mal rendimiento en clases minoritarias (`Not-Applicable`).
- Idiomas no documentados; el modelo base es en ingles, por lo que el rendimiento en castellano es incierto.
- Licencia no disponible: no se puede confirmar el uso comercial sin contactar con el autor.
- Solo 1 descarga y 0 likes: sin validacion externa por parte de la comunidad.
- No apto para decisiones editoriales automatizadas sin revision humana, dado el error documentado y la falta de evaluacion por clase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slevis/bert-finetuned-das
- Configuracion del modelo: https://huggingface.co/slevis/bert-finetuned-das/blob/fa0373bd74712327d6d7de8386dd4772c231d37b/config.json
- Log de evaluacion: https://huggingface.co/slevis/bert-finetuned-das/blob/fa0373bd74712327d6d7de8386dd4772c231d37b/run-2/checkpoint-820/trainer_state.json
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
