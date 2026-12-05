# tahamajs/bert-routing-attention-sst2

## Resumen

`tahamajs/bert-routing-attention-sst2` es un checkpoint de BERT-Base (110M parametros) en el que el autor, Taha Majlesi, ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `routing_attention` de su libreria NeuralOps, con complejidad efectiva subcuadratica (O(N) u O(N log N)). El modelo se ha afinado y destilado para clasificacion binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE, partiendo de `google-bert/bert-base-uncased` como profesor.

La relevancia del artefacto no esta en su rendimiento absoluto (76,15 % de accuracy en SST-2, muy por debajo del 91,63 % del profesor), sino en su caracter de demostracion tecnica: valida un protocolo de destilacion con representaciones cacheadas en disco ("Cached Representation Distillation Protocol") que evita mantener el profesor en VRAM, y una serializacion modular que publica unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), reconstruyendo el resto desde el BERT base congelado mediante codigo remoto.

El repositorio es de noviembre de 2026, tiene licencia MIT, soporta solo ingles y esta pensado como pieza del "Attention Zoo" de NeuralOps, una coleccion de variantes de atencion subcuadratica sobre arquitecturas BERT. No es un modelo listo para produccion: es un punto de partida reproducible para investigar mecanismos de atencion eficientes y destilacion de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion `routing_attention` (subcuadratica, O(N) u O(N log N)) en las 12 capas |
| Parametros totales | 110M (BERT-Base); se publican ~55 MB de pesos de atencion y cabeza en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (hereda la de BERT-Base, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 en los pesos publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) mas inicializacion remota de los pesos base congelados |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110M parametros, encoder bidireccional) y reemplaza la atencion multi-cabeza estandar por `routing_attention`, un mecanismo de la libreria NeuralOps que reduce la complejidad operativa de O(N^2) a O(N) u O(N log N) segun la model card. Los pesos base de BERT permanecen congelados; solo se entrenan y serializan los parametros de atencion y la cabeza de clasificacion, lo que explica el tamano de descarga de ~55 MB frente a los ~450 MB del checkpoint completo. La carga se realiza con `trust_remote_code=True` o mediante la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps, que reconstruye el modelo aplicando los pesos destilados sobre el BERT base.

El entrenamiento sigue un protocolo de destilacion en dos etapas: primero una alineacion de subespacio oculto (Stage 1 Subspace Hidden Alignment) y despues una combinacion de KL sobre logits y entropia cruzada de la tarea (Stage 2 Logit KL + Task CE). La destilacion usa representaciones cacheadas offline del profesor, de modo que este no ocupa VRAM durante el entrenamiento. Se ejecuto en una NVIDIA RTX 3090 (24 GB) del cluster HPC de Sharif: 55 segundos, 83 pasos de optimizacion, throughput efectivo de 12.352,9 tokens/s y pico de VRAM de 8.657 MB. El dataset de evaluacion es el split de validacion de SST-2 (872 muestras binarias).

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles, tarea SST-2.
- Clasificacion de secuencias cortas de texto con la cabeza `AutoModelForSequenceClassification`.
- Atencion subcuadratica: en teoria escala mejor que la atencion cuadratica en secuencias largas, aunque no se documentan resultados con contextos superiores a los de BERT-Base.
- Carga modular: reconstruccion del modelo completo a partir de pesos de atencion y base congelado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta vision, audio ni modo thinking.
- Multilingue: no, solo ingles.

## Casos de uso

- Investigacion en atencion eficiente: banco de pruebas reproducible para comparar `routing_attention` frente a atencion softmax estandar en BERT-Base con un presupuesto de computo minimo (55 segundos en una RTX 3090).
- Analisis de sentimiento en ingles para prototipos: clasificacion binaria de resenas o comentarios con un checkpoint de 55 MB, adecuado cuando el objetivo es validar un pipeline y no maximizar precision.
- Destilacion de bajo coste: referencia practica del protocolo de representaciones cacheadas de NeuralOps, reutilizable para destilar otros modelos sin mantener el profesor en VRAM.
- Evaluacion comparativa de mecanismos de atencion: al compartir base y dataset con otras entradas del Attention Zoo, permite aislar el efecto del mecanismo de atencion sobre la accuracy en GLUE.
- Docencia y experimentacion: ejemplo compacto de sustitucion de bloques de atencion y serializacion modular de pesos para cursos de NLP o talleres de eficiencia.
- Filtrado de sentimiento a gran escala en entornos con poca GPU: el checkpoint reducido y la atencion subcuadratica abaratan el despliegue en CPU o GPU de gama baja, siempre que se acepte la perdida de precision frente a BERT-Base.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 50,92 % | 76,15 % | +25,23 pp |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,5551 | no disponible |

Telemetria de entrenamiento (RTX 3090, 24 GB): 55,0 s, 83 pasos, 12.352,9 tokens/s, pico de VRAM 8.657 MB.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint descargable es de ~55 MB, pero la carga completa requiere los pesos de BERT-Base (~440 MB en FP32, ~220 MB en FP16) mas activaciones; en la practica cabe en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para lotes pequenos; el entrenamiento de referencia se hizo en una RTX 3090.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo la telemetria de entrenamiento (12.352,9 tokens/s en una RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-routing-attention-sst2` | 110M (55 MB publicados) | no disponible | 76,15 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 110M | 512 | 91,63 % (referencia de la model card) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada; las filas correspondientes se dejan como "no disponible" para no inventar cifras.

## Limitaciones y advertencias

- Precision muy inferior al profesor: 76,15 % frente a 91,63 % en SST-2, una caida de 15,5 puntos porcentuales; no es apto para produccion sin validacion adicional.
- Entropia cruzada de validacion de 0,5551 frente a 0,2428 del profesor: las probabilidades estan peor calibradas.
- Solo ingles y solo clasificacion binaria de sentimiento; no generaliza a otras tareas sin reentrenamiento.
- Requiere `trust_remote_code=True` y ejecuta codigo remoto (`modeling_neuralops_bert.py`), lo que implica una superficie de riesgo de seguridad en entornos no controlados.
- Dependencia de la libreria NeuralOps y de la disponibilidad de `bert-base-uncased` en el Hub para reconstruir el modelo.
- El estudiante pre-KD estaba practicamente sin entrenar (50,92 %, cercano al azar), lo que sugiere que el mecanismo de atencion por si solo no aprende bien en este regimen y depende fuertemente de la destilacion.
- Riesgo de alucinacion no aplica directamente (es un clasificador), pero si de clasificaciones erroneas con confianza alta por la calibracion deficiente.
- Sin datos publicados sobre sesgos demograficos o de dominio; al entrenarse solo en SST-2, hereda los sesgos de ese corpus (resenas de peliculas).
- Licencia MIT permisiva para uso comercial, pero el codigo remoto y la libreria NeuralOps deben auditarse antes de integrarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-routing-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Dataset GLUE / SST-2: https://huggingface.co/datasets/glue
