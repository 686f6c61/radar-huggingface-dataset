# tahamajs/bert-compressed-attention-sst2

## Resumen

`tahamajs/bert-compressed-attention-sst2` es un checkpoint de clasificacion de secuencias derivado de `bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `compressed_attention` de la libreria NeuralOps. Lo desarrolla Taha Majlesi (Hoosha AI) y se publica como parte del proyecto "Subquadratic Attention Zoo", un esfuerzo por ofrecer variantes de atencion subcuadratica ya destiladas y listas para evaluar sobre tareas estandar de GLUE.

El modelo resuelve un problema concreto de evaluacion: comparar mecanismos de atencion subcuadratica (complejidad efectiva O(N) u O(N log N) frente a O(N^2)) sin tener que reentrenar desde cero cada variante. Para ello aplica un protocolo de destilacion con cache offline de representaciones del profesor, que evita reservar VRAM para el modelo docente durante el entrenamiento. El resultado es un clasificador binario de sentimiento en ingles que alcanza 89,91 % de accuracy en la particion de validacion de SST-2, frente al 91,63 % del BERT-base original.

Su relevancia practica es doble: por un lado sirve como referencia reproducible de que la atencion comprimida puede recuperar casi todo el rendimiento del profesor tras destilacion; por otro, el repositorio pesa solo 0,4 GB porque serializa unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (unos 55 MB), reconstruyendo el resto del modelo base en tiempo de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (12 capas) con atencion `compressed_attention` subcuadratica en lugar de MHA softmax |
| Parametros totales | 110 M (heredados de `bert-base-uncased`; el repo solo almacena los pesos de atencion y la cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la documentacion (el modelo base BERT admite 512 tokens) |
| Tipos de cuantizacion | FP16 para los pesos de atencion serializados; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) mas pesos base descargados de `bert-base-uncased` |
| Libreria | `neuralops` (requiere `trust_remote_code=True` en Transformers) |
| Pipeline | `text-classification` (clasificacion binaria de sentimiento) |
| Tamano del repositorio | 0,4 GB |
| Dataset de evaluacion | GLUE / SST-2 (872 muestras de validacion) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parametros, encoder bidireccional) y reemplaza en todas las capas el bloque de multi-head attention estandar por el operador `compressed_attention` de NeuralOps, que reduce la complejidad operativa efectiva de O(N^2) a O(N) u O(N log N). El resto de la topologia (embeddings, capas feed-forward, normalizacion y cabeza de clasificacion) se mantiene.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": una destilacion en dos etapas (alineamiento de subespacios ocultos en la etapa 1 y KL sobre logits mas entropia cruzada de la tarea en la etapa 2) ejecutada con representaciones del profesor cacheadas offline, de modo que el docente no ocupa VRAM durante la optimizacion. Segun la model card, el proceso se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB, con 160 pasos de optimizacion, 49,9 s de duracion total, un throughput efectivo de 26.275 tokens/s y un pico de VRAM de 8.487 MB. No se detallan el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre textos de una sola frase o parrafo corto.
- Encoder bidireccional util para extraer representaciones contextuales de texto en ingles.
- Inferencia con atencion subcuadratica, lo que reduce el coste computacional en secuencias largas frente a BERT-base estandar.
- Carga modular: solo se descargan los pesos de atencion y la cabeza; el resto se inicializa desde `bert-base-uncased`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo discriminativo de clasificacion.
- Capacidad multilingue limitada al ingles, heredada del modelo base.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve directamente una etiqueta binaria con una sola pasada, adecuado para pipelines de moderacion o analitica de opinion a gran volumen.
- Filtrado previo de quejas en sistemas de atencion al cliente: clasificar tickets o mensajes entrantes como positivos o negativos antes de enrutarlos a un agente humano o a un flujo automatizado.
- Monitorizacion de marca en redes sociales: puntuar en lote menciones y publicaciones en ingles para detectar picos de sentimiento negativo y disparar alertas.
- Clasificacion de resenas en plataformas de comercio electronico: integrar el modelo como microservicio que etiqueta resenas nuevas conforme llegan, con un coste de inferencia bajo gracias a la atencion subcuadratica.
- Investigacion sobre mecanismos de atencion eficientes: usar el checkpoint como linea base reproducible para comparar `compressed_attention` con otras variantes del zoo (atencion lineal, sparse, etc.) sobre el mismo split de SST-2.
- Evaluacion de tecnicas de destilacion: servir de referencia para medir cuanto rendimiento se recupera con el protocolo de cache offline de representaciones frente al profesor original.
- Clasificacion de documentos cortos en pipelines de extraccion de informacion: como componente intermedio que puntua fragmentos de texto antes de pasarlos a un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la particion de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`compressed_attention`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 67,32 % | 89,91 % | +22,59 pp |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,2658 | No disponible |

Telemetria de entrenamiento declarada: RTX 3090 24 GB, 49,9 s, 160 pasos, 26.275 tokens/s, pico de 8.487 MB de VRAM. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ocupa aproximadamente 440 MB de pesos (110 M de parametros); en FP16, unos 220 MB. La cabeza de clasificacion y los buffers de activacion anaden poco para secuencias cortas.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el propio autor uso una RTX 3090 para el entrenamiento, pero la inferencia cabe en GPUs mucho menores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API `neuralops.hub.bert_zoo.load_pretrained_bert` o `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el modelo requiere codigo remoto personalizado y no esta en formato GGUF.
- Latencia y throughput: no se publican cifras de inferencia; el unico dato de throughput (26.275 tokens/s) corresponde al entrenamiento en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Notas |
|---|---:|---|---:|---|---|
| `tahamajs/bert-compressed-attention-sst2` | 110 M | No disponible (base BERT: 512) | 89,91 % | MIT | Atencion subcuadratica, pesos solo de atencion (~55 MB) |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Atencion softmax cuadratica estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % en SST-2 segun su model card | Apache 2.0 | Destilacion de BERT-base, atencion estandar |

La comparativa con `distilbert` se incluye como referencia de la categoria; los datos de ese modelo proceden de su propia model card y no de la informacion proporcionada para este modelo. No se dispone de comparativas con otras variantes del zoo de NeuralOps en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo clasifica sentimiento binario en ingles; no es un modelo generativo ni un encoder de proposito general.
- La accuracy en SST-2 (89,91 %) es 1,72 puntos inferior a la del profesor BERT-base, por lo que en produccion puede haber una tasa de error algo mayor en casos ambiguos.
- Requiere `trust_remote_code=True` y la libreria `neuralops`: ejecutar codigo remoto implica revisar `modeling_neuralops_bert.py` antes de desplegarlo en entornos sensibles.
- El repositorio no contiene los pesos completos: sin acceso a `bert-base-uncased` en el Hub o en cache local, la carga fallara.
- No se documentan sesgos especificos, pero al heredar el entrenamiento de BERT-base y SST-2 arrastra los sesgos conocidos de ese corpus (resenas de cine en ingles, dominio acotado).
- Riesgo de alucinacion no aplica en sentido estricto al ser un clasificador, pero si existe riesgo de predicciones mal calibradas fuera del dominio de SST-2; la entropia cruzada post-KD (0,2658) es ligeramente superior a la del profesor (0,2428).
- La licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` tiene su propia licencia Apache 2.0 que debe respetarse.
- No hay soporte documentado para cuantizacion GGUF ni para servidores de inferencia estandar, lo que limita las opciones de despliegue.
- El numero de descargas (37) y likes (0) indica que es un checkpoint de investigacion con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-compressed-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion de Hoosha AI: https://hooshaai.su
