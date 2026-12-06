# tahamajs/bert-performer-attention-sst2

## Resumen

`tahamajs/bert-performer-attention-sst2` es un checkpoint de BERT-Base (110M parametros) en el que se han sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `performer_attention` de la libreria NeuralOps. El modelo lo desarrolla Taha Majlesi dentro del proyecto NeuralOps (attention zoo) y su objetivo es demostrar que es posible reemplazar la atencion cuadratica por una aproximacion subcuadratica O(N) u O(N log N) manteniendo un rendimiento razonable en tareas de clasificacion de texto.

El checkpoint se ha afinado y destilado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) mediante el protocolo de destilacion por representaciones cacheadas de NeuralOps, con asignacion cero de VRAM para el modelo profesor. La evaluacion se realizo en una NVIDIA RTX 3090 de 24 GB y el entrenamiento completo duro 50,3 segundos en 221 pasos.

Es relevante ahora porque ejemplifica una linea de investigacion activa: la sustitucion modular de mecanismos de atencion en modelos preentrenados existentes, con serializacion eficiente (solo los pesos de atencion y la cabeza de clasificacion, unos 55 MB en FP16) en lugar de redistribuir el modelo completo. La precision final es modesta (79,01% en SST-2 frente al 91,63% del profesor), por lo que debe entenderse como una prueba de concepto mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion `performer_attention` (subcuadratica) en las 12 capas |
| Parametros totales | 110M (base BERT-Base); el repo solo almacena ~55 MB de pesos de atencion y cabeza de tarea en FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT-Base estandar: 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 para los pesos de atencion serializados; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` y reemplaza la atencion multi-cabeza estandar (complejidad O(N^2)) por `performer_attention`, un mecanismo de atencion aproximada con complejidad efectiva O(N) u O(N log N). Los pesos base de BERT permanecen congelados y solo se entrenan y serializan los parametros de atencion y la cabeza de clasificacion, lo que reduce el repositorio a unos 55 MB. La carga se realiza mediante un shim de codigo remoto (`modeling_neuralops_bert.py`) que reconstruye el modelo completo a partir de los pesos base y aplica los pesos destilados.

El entrenamiento sigue el Protocolo de Destilacion por Representaciones Cacheadas de NeuralOps en dos etapas: primero una alineacion de subespacio oculto y despues una combinacion de KL sobre logits y entropia cruzada de tarea. Se ejecuto en una RTX 3090 (24 GB) durante 50,3 segundos, con 221 pasos de optimizacion, un throughput efectivo de 35.998,9 tokens/s y un pico de VRAM de 8.409 MB. El conjunto de datos es la tarea SST-2 de GLUE (clasificacion binaria de sentimiento), y no se documenta el uso de RLHF ni DPO.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles sobre la tarea SST-2 de GLUE.
- Inferencia con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`.
- Carga modular mediante la API `load_pretrained_bert` y `load_surgeried_model` de NeuralOps Hub.
- Atencion subcuadratica que reduce el coste computacional frente a la atencion cuadratica estandar en secuencias largas.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni comportamiento agente.

## Casos de uso

- Clasificacion de sentimiento en resenas o comentarios en ingles: el modelo devuelve una etiqueta binaria directamente desde la cabeza de clasificacion, adecuado para pipelines de moderacion o analisis de opinion a pequena escala.
- Prueba de concepto de atencion subcuadratica: util como referencia para investigadores que quieran evaluar el impacto de sustituir la atencion softmax por `performer_attention` en un transformer preentrenado.
- Base para experimentos de destilacion modular: el formato de pesos de solo atencion (~55 MB) facilita iterar sobre variantes de atencion sin redistribuir el modelo completo.
- Evaluacion comparativa de mecanismos de atencion: sirve como punto de partida en el attention zoo de NeuralOps para contrastar precision y coste frente a otras variantes.
- Prototipado rapido en entornos con VRAM limitada: el checkpoint reducido y la carga modular permiten montar un clasificador funcional en una GPU de consumo.
- Docencia y formacion: ejemplo reproducible de sustitucion de atencion y destilacion con profesor offline en una sola GPU.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`performer_attention`) | Modelo destilado |
|---|---|---|---|
| Precision SST-2 | 91,63% | 75,11% | 79,01% |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,5698 |

La destilacion aporta una mejora de +3,90 puntos porcentuales sobre el estudiante pre-KD, pero el modelo final queda 12,62 puntos por debajo del profesor. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo completo BERT-Base en FP32 ocupa aproximadamente 440 MB y en FP16 unos 220 MB, mas los pesos de atencion destilados (~55 MB). El pico documentado de 8.409 MB corresponde al entrenamiento, no a la inferencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; se ha validado en una NVIDIA RTX 3090 (24 GB), pero el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, sin problema.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y la API de NeuralOps Hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el throughput de entrenamiento documentado es de 35.998,9 tokens/s en RTX 3090; no se proporcionan cifras de latencia o throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-performer-attention-sst2` | 110M (base) | no disponible | 79,01% | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 110M | 512 tokens | 91,63% | Apache 2.0 | Hugging Face |
| Otros modelos del attention zoo de NeuralOps | no disponible | no disponible | no disponible | MIT (repo) | Hugging Face |

No se dispone de datos de benchmarks de otras variantes del attention zoo en la informacion proporcionada, por lo que la comparativa se limita al profesor y a la referencia generica del proyecto.

## Limitaciones y advertencias

- Precision claramente inferior al profesor (79,01% frente a 91,63% en SST-2); no es adecuado para produccion sin una evaluacion adicional.
- Entropia cruzada de validacion elevada (0,5698), lo que sugiere una calibracion de probabilidades deficiente.
- Solo soporta ingles y una unica tarea de clasificacion binaria de sentimiento; no se documentan otras capacidades.
- Requiere `trust_remote_code=True` y la libreria NeuralOps, lo que anade dependencias y superficie de riesgo en la cadena de suministro.
- El checkpoint solo contiene pesos de atencion y cabeza de tarea; la carga depende de la disponibilidad de `bert-base-uncased` en el Hub.
- No se documentan sesgos especificos, pero al derivar de BERT-Base hereda los sesgos del corpus original (texto web en ingles).
- Riesgo de alucinacion no aplicable en sentido estricto al ser un clasificador, pero si de predicciones erroneas en dominios alejados de SST-2.
- Licencia MIT permite uso comercial, pero la ausencia de garantias y la baja precision desaconsejan su uso en produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-performer-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
