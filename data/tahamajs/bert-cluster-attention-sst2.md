# tahamajs/bert-cluster-attention-sst2

## Resumen

`tahamajs/bert-cluster-attention-sst2` es un checkpoint de BERT-Base (110M parametros) en el que el autor, Taha Majlesi, ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por un mecanismo denominado `cluster_attention`, implementado en su libreria NeuralOps. El modelo se ha afinado y destilado especificamente para la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles), alcanzando un 91,74 % de accuracy en el split de validacion, ligeramente por encima del 91,63 % del profesor original `bert-base-uncased`.

La motivacion es doble: por un lado, explorar mecanismos de atencion subcuadraticos (complejidad efectiva O(N) u O(N log N) frente a O(N^2)) manteniendo la calidad del modelo base; por otro, demostrar un protocolo de destilacion con representaciones cacheadas fuera de linea ("Cached Representation Distillation") que evita mantener el profesor en VRAM durante el entrenamiento. El entrenamiento completo se ejecuto en una unica RTX 3090 de 24 GB en 47,7 segundos (194 pasos, ~33.300 tokens/s) con un pico de 8.487 MB de VRAM.

El repositorio no contiene los pesos completos del modelo, sino solo los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, ~55 MB). El codigo remoto (`modeling_neuralops_bert.py`) reconstruye el modelo cargando los pesos congelados de `bert-base-uncased` desde el Hub y aplicando encima los parametros destilados. La licencia es MIT y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `cluster_attention` subcuadratica en las 12 capas |
| Parametros totales | 110M (BERT-Base); pesos publicados: solo atencion + cabeza de clasificacion (~55 MB FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, 512 tokens por defecto; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) + codigo remoto Python (`modeling_neuralops_bert.py`) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 768 dimensiones ocultas, 12 cabezas, ~110M parametros) y reemplaza la atencion multi-cabeza estandar por `cluster_attention`, un mecanismo de la familia de atenciones subcuadraticas del "Attention Zoo" de NeuralOps. La model card declara complejidad operativa efectiva O(N) u O(N log N) frente a O(N^2), aunque no se detalla el algoritmo concreto de clustering ni el coste real por token. Los pesos base de BERT permanecen congelados; solo se entrenan los parametros de atencion y la cabeza de clasificacion.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": una primera etapa de alineamiento de representaciones ocultas en subespacio y una segunda etapa de KL sobre logits mas entropia cruzada de la tarea. Las representaciones del profesor se cachean fuera de linea, de modo que el profesor no ocupa VRAM durante la destilacion (pico de 8.487 MB en una RTX 3090). El proceso completo duro 47,7 segundos en 194 pasos optimizacion, con un throughput efectivo de 33.306,8 tokens/s. El dataset de evaluacion y ajuste es SST-2 (split de validacion de 872 muestras binarias). No se especifica el numero total de tokens de entrenamiento ni la composicion completa del corpus mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre texto de entrada.
- Clasificacion de secuencias cortas y medias dentro de la ventana de BERT-Base.
- Inferencia con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`.
- Carga modular via API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generacion de texto, razonamiento multi-paso, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step.
- Capacidades multilingues: no (solo ingles).
- No dispone de modo thinking ni etiquetas think.
- No dispone de capacidades de audio.

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica resenas cortas en positivo/negativo con un 91,74 % de accuracy en SST-2, adecuado para pipelines de monitorizacion de opinion a gran escala.
- Moderacion de comentarios en foros: filtrado preliminar de tono negativo en ingles antes de escalar a revision humana, con inferencia barata (~55 MB de pesos adicionales sobre BERT-Base).
- Enrutamiento de tickets de soporte: clasificacion de la polaridad del mensaje del cliente para priorizar casos con sentimiento negativo.
- Investigacion sobre atencion subcuadratica: el checkpoint sirve como referencia reproducible para comparar `cluster_attention` frente a MHA estandar en una tarea GLUE concreta.
- Benchmarking de destilacion: util para reproducir el protocolo de destilacion con representaciones cacheadas en hardware consumer (una sola RTX 3090).
- Experimentos de eficiencia en produccion: sustitucion de BERT-Base en tareas de clasificacion donde el coste cuadratico de atencion sea un cuello de botella con secuencias largas, siempre que se valide el comportamiento real.
- Prototipado rapido en entornos con VRAM limitada: la carga modular permite reconstruir el modelo sin descargar los 450 MB completos de BERT-Base.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 91,74 % | 91,74 % | +0,00 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,2575 | convergido |

Telemetria de entrenamiento (RTX 3090 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 47,7 s |
| Pasos de optimizacion | 194 |
| Throughput efectivo | 33.306,8 tokens/s |
| VRAM pico | 8.487 MB |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ocupa ~440 MB; en FP16 ~220 MB. Los pesos publicados son solo ~55 MB, pero requieren cargar BERT-Base congelado desde el Hub.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una RTX 3090 de 24 GB con un pico de 8.487 MB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6 GB en adelante, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: Transformers con `trust_remote_code=True`; API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo es de clasificacion, no generativo).
- Latencia y throughput: no se publican cifras de inferencia; el throughput de entrenamiento fue de 33.306,8 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-cluster-attention-sst2` | 110M (solo atencion publicada) | no disponible | 91,74 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 110M | 512 tokens | 91,63 % (segun model card) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110M | 512 tokens | ~92 % (referencia habitual en SST-2) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 tokens | ~91 % (referencia habitual en SST-2) | Apache 2.0 | Hugging Face |

Las cifras de los modelos alternativos son referencias habituales de la comunidad y no se han verificado en la informacion proporcionada; se incluyen solo como orientacion.

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado ni evaluado en otros idiomas.
- Solo clasificacion binaria de sentimiento: no es un modelo generativo ni un modelo de proposito general.
- Riesgo de alucinacion no aplicable en sentido estricto, pero si de clasificaciones erroneas en dominios alejados de SST-2 (resenas de cine); el rendimiento fuera de dominio no se ha medido.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al heredar BERT-Base, puede reproducir sesgos presentes en el corpus original.
- Requiere `trust_remote_code=True`: ejecuta codigo Python remoto del autor, lo que implica un riesgo de seguridad en entornos de produccion.
- Dependencia de `bert-base-uncased`: la reconstruccion carga pesos congelados desde el Hub, por lo que el modelo no es autocontenido.
- Pesos parciales: el repositorio no incluye los pesos completos; sin el codigo remoto y el modelo base no se puede ejecutar.
- No se documenta el comportamiento real del mecanismo `cluster_attention` en secuencias largas (mas alla de 512 tokens) ni su coste efectivo.
- Fecha de creacion futura (2026-11-09) en los metadatos del Hub: conviene verificar la procedencia y vigencia del repositorio.
- Licencia MIT permite uso comercial, pero el modelo base subyacente (`bert-base-uncased`) es Apache 2.0; conviene revisar ambas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-cluster-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/glue
- Paper de referencia BERT: https://arxiv.org/abs/1810.04805
- Paper de referencia DistilBERT: https://arxiv.org/abs/1910.01108
