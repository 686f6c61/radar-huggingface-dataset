# tahamajs/bert-spectraformer-attention-sst2

## Resumen

bert-spectraformer-attention-sst2 es un checkpoint de BERT-Base (110 millones de parametros) en el que el autor, Taha Majlesi, ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `spectraformer_attention` de la libreria NeuralOps. El modelo resultante se ha destilado y ajustado para clasificacion binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE, en ingles.

La propuesta es de investigacion aplicada: demostrar que un mecanismo de atencion subcuadratica (complejidad efectiva O(N) u O(N log N) frente a O(N^2)) puede recuperar buena parte del rendimiento de un transformer estandar mediante destilacion de representaciones en cache. El entrenamiento se ejecuto en una unica NVIDIA RTX 3090 de 24 GB durante 49,8 segundos y 201 pasos de optimizacion, con un pico de 10.074 MB de VRAM.

Es relevante ahora por dos motivos: la serializacion modular (solo se publican los pesos de atencion y la cabeza de clasificacion, unos 55 MB en FP16, en lugar de los 450 MB del BERT completo) y el protocolo de destilacion sin asignacion de VRAM al profesor. Aun asi, el resultado de 76,26 % de accuracy en SST-2 queda muy lejos del 91,63 % del modelo profesor, lo que lo situa como una prueba de concepto mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion `spectraformer_attention` (subcuadratica) en las 12 capas |
| Parametros totales | 110 M (base BERT-Base); checkpoint publicado de ~55 MB en FP16 (solo atencion y cabeza de tarea) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`), atencion y cabeza en FP16 |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` y reemplaza la atencion multi-cabeza estandar por `spectraformer_attention`, un mecanismo que el autor clasifica como subcuadratico con complejidad efectiva O(N) u O(N log N). Los pesos base de BERT permanecen congelados y se inicializan en tiempo de carga desde el repositorio original; el shim de codigo remoto (`modeling_neuralops_bert.py`) aplica encima los parametros de atencion destilados. Es, por tanto, un esquema de serializacion modular: el repositorio no reempaqueta el modelo completo.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol, en dos etapas: primero una alineacion de subespacio oculto y despues una combinacion de KL sobre logits y entropia cruzada de tarea. La destilacion se hace con representaciones del profesor cacheadas offline, de modo que el profesor no consume VRAM durante el ajuste. Se ejecutaron 201 pasos en 49,8 s sobre una RTX 3090, con un throughput efectivo de 33.096,7 tokens/s y un pico de 10.074 MB de VRAM. El dataset de evaluacion es la particion de validacion de SST-2 (872 muestras binarias).

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles sobre texto tipo SST-2.
- Clasificacion de secuencias cortas heredada de la cabeza de tarea de BERT.
- Ejecucion con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`.
- Carga a traves de la API de NeuralOps (`load_pretrained_bert` y `load_surgeried_model`).
- No documenta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No documenta soporte de tool calling ni de agentes.
- Capacidad multilingue: solo ingles.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Clasificacion de resenas de producto en ingles: el modelo devuelve una etiqueta binaria de sentimiento por secuencia, adecuado para volumen alto de textos cortos donde el coste por inferencia importa mas que la precision maxima.
- Filtrado de comentarios en plataformas: preetiquetado rapido de tono positivo/negativo para moderacion asistida, con revision humana en los casos dudosos.
- Investigacion sobre atencion subcuadratica: banco de pruebas reproducible para comparar `spectraformer_attention` con MHA estandar bajo el mismo protocolo de destilacion.
- Experimentos de destilacion con VRAM limitada: el protocolo de representaciones cacheadas permite reproducir el ajuste en una unica GPU de consumo (RTX 3090), util en laboratorios con hardware restringido.
- Docencia y divulgacion: ejemplo compacto (55 MB de pesos) para explicar serializacion modular de atencion y sustitucion de bloques en BERT.
- Baseline para pipelines de NLP ligero: punto de partida para comparar variantes de atencion en tareas de clasificacion de frases antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 52,75 % | 76,26 % | +23,51 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,5254 | convergida |

Telemetria de entrenamiento (RTX 3090, 24 GB): 49,8 s, 201 pasos, 33.096,7 tokens/s, pico de 10.074 MB de VRAM. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publicado ocupa unos 55 MB en FP16; sumando los pesos base de BERT-Base (~110 M de parametros, ~220 MB en FP16) el total ronda los 300 MB, por lo que cabe en cualquier GPU de consumo con 4 GB o mas.
- GPU recomendadas: RTX 3090 (la usada en el entrenamiento), cualquier RTX 20xx/30xx/40xx, A100 o H100 para lotes grandes.
- Cabe en GPU de consumo: si, practicamente en todas las actuales.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; el unico dato de throughput (33.096,7 tokens/s) corresponde al entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-spectraformer-attention-sst2 | 110 M (base) | no disponible | 76,26 % | MIT | Hugging Face |
| bert-base-uncased (profesor) | 110 M | 512 | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased-finetuned-sst-2 | 66 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparacion con DistilBERT no incluye cifras de rendimiento porque no se han proporcionado; se incluye solo como referencia de tamano y categoria (clasificacion de sentimiento en ingles sobre SST-2).

## Limitaciones y advertencias

- Precision muy inferior al profesor: 76,26 % frente a 91,63 % en SST-2, una diferencia de 15,37 puntos que lo descarta para produccion con requisitos de calidad altos.
- Solo ingles y solo clasificacion binaria de sentimiento; no es un modelo de proposito general.
- Requiere `trust_remote_code=True` y ejecuta codigo remoto del autor, lo que implica una revision de seguridad antes de usarlo en entornos sensibles.
- Depende de la libreria NeuralOps y de la inicializacion en linea de `bert-base-uncased`; cualquier cambio en el repositorio base o en la API puede romper la carga.
- Riesgo de sesgos heredados de BERT-Base y de los datos de SST-2, sin evaluacion de sesgo publicada.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de calibracion: la entropia cruzada de 0,5254 indica confianza moderada y posible sobreajuste a dominios de resenas.
- Licencia MIT permite uso comercial, pero el modelo base BERT-Base se distribuye bajo Apache 2.0; conviene verificar el cumplimiento de ambas.
- No se documentan limites de contexto, cuantizaciones alternativas ni pruebas fuera de SST-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-spectraformer-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Cita: Majlesi, T. (2026), NeuralOps: Pretrained BERT Subquadratic Attention Zoo on GLUE Benchmark.
