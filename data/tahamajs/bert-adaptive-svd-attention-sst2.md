# tahamajs/bert-adaptive-svd-attention-sst2

## Resumen

`tahamajs/bert-adaptive-svd-attention-sst2` es un checkpoint de `bert-base-uncased` (110 M de parametros) en el que los bloques de atencion softmax cuadraticos de sus 12 capas han sido sustituidos por el mecanismo `adaptive_svd_attention` de la libreria NeuralOps, con complejidad efectiva subcuadratica (O(N) o O(N log N)) frente al O(N^2) de la multi-head attention estandar. El modelo se ha destilado y evaluado para la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles), alcanzando un 82,45 % de accuracy en el split de validacion (872 muestras).

Lo relevante del artefacto no es solo el resultado, sino el protocolo de serializacion: el repositorio no contiene los 450 MB del BERT base congelado, sino unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, ~55 MB), que se reconstruyen sobre `bert-base-uncased` en tiempo de carga mediante el codigo remoto `modeling_neuralops_bert.py`. Es un ejemplo de distribucion modular y parametro-eficiente orientada a investigacion sobre mecanismos de atencion alternativos.

El desarrollo corre a cargo de Taha Majlesi (Hoosha AI) y se publica bajo licencia MIT, con tan solo 42 descargas y 0 likes en el momento de la consulta, lo que indica un modelo de nicho, experimental y no validado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `adaptive_svd_attention` (subcuadratica) en las 12 capas |
| Parametros totales | 110 M (base `bert-base-uncased`); el repo almacena solo los pesos de atencion y la cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de BERT-Base; no se especifica ampliacion) |
| Tipos de cuantizacion | FP16 en los pesos publicados; no se documentan otras variantes (GGUF, INT8, etc.) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16), con codigo remoto Python (`modeling_neuralops_bert.py`) |
| Libreria | `neuralops` (con compatibilidad via `transformers` y `trust_remote_code=True`) |
| Tarea | Clasificacion de texto (sentimiento binario, SST-2) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas de encoder, 768 de dimension oculta, 110 M de parametros) y reemplaza en todas las capas el bloque de self-attention cuadratico por `adaptive_svd_attention`, una atencion basada en descomposicion en subespacios de rango reducido que reduce la complejidad operativa a O(N) o O(N log N). El resto de la red (embeddings, feed-forward intermedios y normalizaciones) se mantiene congelado.

El entrenamiento emplea el protocolo NeuralOps Cached Representation Distillation: alineacion de representaciones ocultas en una primera etapa de subespacio y, en una segunda, combinacion de perdida CE de tarea con divergencia KL sobre logits respecto al profesor `bert-base-uncased`. La destilacion se ejecuta en una RTX 3090 (24 GB) con cacheado offline de las representaciones del profesor, de modo que este no consume VRAM durante la optimizacion. El presupuesto reportado es de 121 pasos de optimizacion, 54,9 s de duracion, un throughput efectivo de 18 061,7 tokens/s y un pico de VRAM de 7422 MB sobre el cluster HPC Sharif. No se detalla el volumen total de tokens de entrenamiento ni la composicion completa del dataset mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre frases de hasta 512 tokens.
- Eficiencia computacional en secuencias largas derivada de la atencion subcuadratica sustituida.
- Carga modular: reconstruye el BERT base congelado al vuelo y aplica solo los pesos de atencion entrenados.
- Inferencia tanto con `transformers` (`AutoModelForSequenceClassification` con `trust_remote_code=True`) como con la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, agentes, vision, audio ni modo de razonamiento (etiquetas think). No es un modelo multilingue.

## Casos de uso

- Analisis de sentimiento en resenas de producto o criticas: el modelo clasifica polaridad binaria en ingles con 82,45 % de accuracy en SST-2, y su cabecera y atencion pesan solo ~55 MB, lo que simplifica el despliegue en entornos de baja huella de almacenamiento.
- Filtrado de menciones en redes sociales o foros: al ser una atencion subcuadratica, puede procesar lotes de secuencias cercanas al limite de 512 tokens con menor coste de atencion que un BERT estandar.
- Investigacion sobre atenciones subcuadraticas: sirve como referencia reproducible para comparar `adaptive_svd_attention` frente a softmax con el mismo profesor (`bert-base-uncased`) y el mismo protocolo de destilacion.
- Prototipado rapido de pipelines de clasificacion: permite montar un clasificador funcional en una sola llamada con `load_surgeried_model` y una RTX 3090 o GPU inferior.
- Evaluacion de tecnicas de destilacion por representaciones cacheadas: el checkpoint documenta un caso de uso de distilacion sin VRAM de profesor, replicable con otros profesores y tareas GLUE.
- Base para extension a otras tareas de GLUE: al mantener la arquitectura BERT y solo cambiar la atencion, la misma receta puede reutilizarse para MNLI, QQP o QNLI como punto de partida experimental.
- Servicio interno de moderacion de comentarios: clasificacion rapida de tono negativo en contenido en ingles, con el caveat de que la accuracy del 82,45 % es notablemente inferior a la del BERT base (91,63 %), por lo que exigiria umbrales conservadores y revision humana.

## Benchmarks y rendimiento

Evaluacion reportada por el autor en el split de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`adaptive_svd_attention`) | Modelo destilado |
|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 51,03 % | 82,45 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,4462 |
| Delta de accuracy frente a pre-KD | no aplica | no aplica | +31,42 puntos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica comparacion cuantitativa documentada es frente a su propio profesor y a su version previa a la destilacion.

## Requisitos de hardware

- VRAM para inferencia: el repo almacena ~55 MB de pesos, pero la carga reconstruye el BERT base congelado (~440 MB en FP32, ~220 MB en FP16) mas la atencion distilada; con la cabeza de clasificacion y activaciones de 512 tokens, el consumo esperado en FP16 ronda 1-2 GB, aunque no se publica una medicion de inferencia.
- Entrenamiento/destilacion reportado: pico de 7422 MB en una NVIDIA GeForce RTX 3090 (24 GB), 54,9 s y 121 pasos.
- GPU recomendadas: cualquier GPU con >=8 GB para inferencia; la RTX 3090 es la unica plataforma documentada por el autor.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060/3070/4060/4090 y similares; no hay mediciones publicadas especificas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, libreria `neuralops` (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni exportacion a GGUF.
- Latencia y throughput: 18 061,7 tokens/s durante la destilacion en RTX 3090; no se publica throughput ni latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-adaptive-svd-attention-sst2 | 110 M (repo de ~55 MB) | 512 | 82,45 % (validacion) | MIT | Hugging Face |
| `bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (validacion, segun el autor) | Apache 2.0 | Hugging Face |
| Otros modelos BERT ajustados a SST-2 | ~110 M | 512 | no disponible en la informacion proporcionada | variable | Hugging Face |

La comparativa se limita al profesor porque la informacion proporcionada no incluye datos de desempeno de alternativas con atenciones subcuadraticas, ni de modelos tipo Mamba/S4, ni de variantes destiladas de BERT para SST-2.

## Limitaciones y advertencias

- Brecha de rendimiento frente al profesor: 82,45 % frente a 91,63 % de accuracy en SST-2, una diferencia de 9,18 puntos; no es un sustituto directo del BERT base en produccion.
- Entropia cruzada de validacion de 0,4462 frente a 0,2428 del profesor, lo que indica menor calibracion de probabilidades.
- Solo ingles y solo clasificacion binaria de sentimiento; no se ha evaluado en otras tareas ni idiomas.
- Carga dependiente de codigo remoto (`trust_remote_code=True` y `modeling_neuralops_bert.py`), con el riesgo de seguridad y reproducibilidad que implica ejecutar codigo Python del repositorio, mas la dependencia de la libreria `neuralops` y de la reconstruccion de pesos desde `bert-base-uncased`.
- Huella experimental: 42 descargas y 0 likes, sin evaluacion independiente; los resultados proceden unicamente del autor.
- Riesgo de alucinacion y sesgos: no hay analisis de sesgos publicado; al ser un clasificador de sentimiento, hereda los sesgos del corpus SST-2 (resenas de peliculas) y puede degradarse en dominios distintos.
- Longitud de contexto limitada a 512 tokens; no se documenta extension de contexto ni comportamiento fuera de ese limite.
- No se han publicado requisitos de VRAM, latencia ni opciones de cuantizacion para inferencia.
- Licencia MIT: permite uso comercial con atribucion, pero al cargarse sobre `bert-base-uncased` deben respetarse tambien los terminos de la licencia del modelo base (Apache 2.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-adaptive-svd-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Referencia a la licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
