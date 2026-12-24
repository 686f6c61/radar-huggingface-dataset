# tahamajs/bert-rpc-attention-sst2

## Resumen

`tahamajs/bert-rpc-attention-sst2` es un checkpoint de clasificacion de sentimiento derivado de `google-bert/bert-base-uncased` en el que se han sustituido los bloques de atencion softmax cuadraticos de las 12 capas del transformer por el mecanismo `rpc_attention` de la libreria NeuralOps. El autor es tahaMajs (Mohammad Taha Majlesi, vinculado a Hoosha AI) y el modelo se distribuye bajo licencia MIT con la etiqueta de libreria `neuralops`.

El objetivo del modelo es demostrar que una atencion subcuadratica (complejidad efectiva O(N) u O(N log N) frente a O(N²) de la MHA estandar) puede destilarse desde el profesor BERT-Base y recuperar rendimiento util para clasificacion binaria: tras una destilacion en dos etapas sobre SST-2 alcanza un 81,88 % de accuracy frente al 91,63 % del profesor, con una mejora de +30,62 puntos respecto al estudiante antes de la destilacion.

Su relevancia practica es acotada pero clara: el repositorio pesa unos 55 MB en FP16 porque solo serializa los pesos de atencion y la cabeza de clasificacion, reconstruyendo el resto del BERT congelado en tiempo de carga. Es decir, no es un modelo de proposito general, sino un artefacto de investigacion reproducible para evaluar mecanismos de atencion eficientes en tareas GLUE, con el coste adicional de requerir codigo remoto (`trust_remote_code=True`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas) con atencion `rpc_attention` en lugar de softmax cuadratica |
| Parametros totales | ~110 M (arquitectura base BERT-Base); el repositorio solo almacena los pesos de atencion y la cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT-Base usa 512 tokens, pero la model card no lo especifica para este checkpoint) |
| Tipos de cuantizacion | FP16 (`attention_weights.safetensors`); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (solo atencion y cabeza de clasificacion, FP16); requiere cargar los pesos base de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, ~110 M de parametros) y reemplaza en todas las capas el mecanismo de self-attention cuadratico por `rpc_attention`, una atencion con escalado subcuadratico declarado O(N) u O(N log N). Los pesos base de BERT permanecen congelados y se inicializan al vuelo mediante el shim de codigo remoto `modeling_neuralops_bert.py`, que aplica encima los parametros destilados de atencion.

El entrenamiento sigue el protocolo de destilacion con cache de representaciones de NeuralOps: una primera etapa de alineamiento de estados ocultos en subespacio y una segunda etapa que combina KL sobre logits con entropia cruzada de la tarea. La destilacion se ejecuto en una unica NVIDIA RTX 3090 de 24 GB: 230 pasos de optimizacion en 51,9 s, con un throughput efectivo de 36 338,1 tokens/s y un pico de VRAM de 7726 MB. El autor atribuye la ausencia de coste de VRAM del profesor al cacheo offline de representaciones. La evaluacion se realizo sobre el split de validacion de GLUE SST-2 (872 muestras binarias).

## Capacidades

- Clasificacion de sentimiento binaria en ingles (positivo/negativo) sobre texto corto, con la etiqueta 0 = negativo y 1 = positivo.
- Codificacion de secuencias mediante representaciones contextuales de BERT-Base, aprovechables para tareas derivadas de extraccion de caracteristicas.
- Inferencia con atencion subcuadratica declarada, pensada para reducir el coste asintotico en secuencias largas.
- Carga mediante `AutoModelForSequenceClassification` de Transformers con `trust_remote_code=True`, o mediante la API modular `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- Capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling y agentes: no disponibles en este checkpoint, que es exclusivamente un clasificador de secuencias.

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica texto corto en ingles con un 81,88 % de accuracy en SST-2; es adecuado para prototipos y para evaluar el impacto del mecanismo de atencion frente al baseline BERT.
- Investigacion sobre atencion eficiente: sirve como punto de comparacion reproducible para medir la perdida de calidad al sustituir MHA por `rpc_attention` en un benchmark estandar de GLUE.
- Destilacion y experimentos de eficiencia parametros: al serializar solo ~55 MB de pesos de atencion, permite replicar y extender el protocolo de destilacion en una unica GPU de 24 GB.
- Filtrado rapido de comentarios o feedback en ingles: integrable como paso previo de clasificacion en un pipeline de moderacion, aunque con precision inferior a la del profesor.
- Clasificacion de tweets y menciones: la tarea SST-2 es proxi natural de sentimiento en redes sociales; el modelo puede usarse como baseline interno antes de afinar con datos propios.
- Evaluacion de codigo remoto y seguridad de la cadena de suministro: el checkpoint requiere `trust_remote_code=True` y la carga de `bert-base-uncased`, por lo que es un caso de estudio realista para auditar la reconstruccion modular de pesos en produccion.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante antes de KD (`rpc_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 51,26 % | 81,88 % | +30,62 pp |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,5112 | convergido |

No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia: el repositorio descarga ~55 MB en FP16, pero hay que instanciar ademas el BERT-Base congelado (~110 M de parametros, unos 440 MB en FP32 y ~220 MB en FP16). Con cuantizacion a 8 bits se puede situar por debajo de los 500 MB de VRAM.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente para inferencia en FP16; el propio autor entreno en una NVIDIA RTX 3090 de 24 GB con un pico de 7726 MB.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta consumer moderna (RTX 3060, RTX 4060, RTX 4090) y tambien en CPU para lotes pequenos.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el hecho de requerir codigo remoto y pesos modulares de atencion complica su exportacion a GGUF.
- Latencia y throughput: durante el entrenamiento se registraron 36 338,1 tokens/s en una RTX 3090; no se documentan latencias de inferencia medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-rpc-attention-sst2` | ~110 M (55 MB de pesos de atencion) | no disponible | 81,88 % accuracy | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % accuracy en la misma evaluacion | Apache 2.0 | Hugging Face, estandar |
| BERT-Base afinado en SST-2 (p. ej. `textattack/bert-base-uncased-SST-2`) | 110 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 (tipicamente) | Hugging Face |

La comparativa directa esta limitada a los datos aportados por el autor: no se han publicado cifras de modelos competidores en la informacion disponible, y la unica referencia solida es el propio profesor BERT-Base, sobre el que se pierden 9,75 puntos de accuracy a cambio de una atencion subcuadratica declarada.

## Limitaciones y advertencias

- Solo clasificacion de sentimiento binaria en ingles; no es un modelo de proposito general ni soporta generacion, razonamiento o tool calling.
- Perdida de 9,75 puntos de accuracy respecto al profesor BERT-Base (81,88 % frente a 91,63 %), por lo que no es recomendable como sustituto directo en tareas sensibles a la precision.
- Riesgo de alucinacion y sesgo propio de un modelo de clasificacion entrenado sobre SST-2 (resenas de peliculas): el dominio y el registro estan muy acotados y pueden degradarse en otros generos textuales.
- La model card no documenta sesgos demograficos ni linguisticos; el unico idioma declarado es el ingles.
- Requiere `trust_remote_code=True` y la ejecucion de un shim remoto (`modeling_neuralops_bert.py`) que descarga e inicializa pesos congelados de `bert-base-uncased`, lo que implica riesgo de cadena de suministro y dependencia de la libreria `neuralops`.
- Los pesos no son autocontenidos: el repositorio almacena ~55 MB de atencion y cabeza, pero la inferencia no funciona sin el modelo base subyacente.
- El modelo fue entrenado en 230 pasos en una unica GPU; el autor no documenta evaluaciones fuera de SST-2 (ninguna otra tarea GLUE), por lo que la generalizacion mas alla del benchmark no esta verificada.
- Licencia MIT: permite uso comercial, pero al derivar de `bert-base-uncased` conviene revisar tambien las condiciones de la licencia del modelo base (Apache 2.0).
- El repo tiene 42 descargas y 0 likes, sin senales de validacion independiente de la comunidad; debe tratarse como artefacto de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-rpc-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio de la libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Repositorio citado en la model card (variante Hooshaai): https://huggingface.co/Hooshaai/bert-rpc-attention-sst2
