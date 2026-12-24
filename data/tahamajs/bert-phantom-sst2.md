# tahamajs/bert-phantom-sst2

## Resumen

`tahamajs/bert-phantom-sst2` es un checkpoint de clasificacion de secuencias en ingles obtenido a partir de `google-bert/bert-base-uncased`, en el que los bloques de atencion softmax cuadraticos de las 12 capas del transformer se han sustituido por el mecanismo `phantom` de la libreria NeuralOps. El autor, Taha Majlesi (Hoosha AI), lo publica como parte de un "Attention Zoo" de atencion subcuadratica evaluado sobre GLUE; en concreto, la tarea SST-2 (analisis de sentimiento binario).

El modelo se ha destilado mediante el protocolo de destilacion por representaciones cacheadas de NeuralOps: el profesor (`bert-base-uncased` afinado para SST-2, con 91,63 % de accuracy) se ejecuta de forma offline y solo se almacenan las representaciones, de modo que el entrenamiento del estudiante no requiere asignar VRAM al profesor. El resultado es un estudiante `phantom` que alcanza 78,78 % de accuracy en el split de validacion de SST-2, frente a 50,92 % antes de la destilacion (delta de +27,87 puntos).

Su relevancia practica es doble: por un lado, demuestra que un mecanismo de atencion de complejidad O(N) o O(N log N) puede recuperar una fraccion sustancial del rendimiento de un BERT estandar mediante destilacion; por otro, propone un formato de serializacion modular que solo sube a Hugging Face los pesos de atencion y la cabeza de clasificacion (unos 55 MB en FP16), reconstruyendo el resto del BERT base en tiempo de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (12 capas) con atencion `phantom` subcuadratica (O(N) u O(N log N)) en lugar de MHA softmax cuadratico |
| Parametros totales | No disponible de forma explicita; el modelo base `bert-base-uncased` tiene 110M de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-base, 512 tokens, segun el modelo base) |
| Tipos de cuantizacion | No disponible; los pesos de atencion se publican en FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) mas codigo remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110M de parametros) y sustituye la atencion multi-cabeza estandar, de complejidad cuadratica O(N^2), por el mecanismo `phantom` de NeuralOps, cuya complejidad operativa efectiva es O(N) u O(N log N). El resto de la red (embeddings, capas feed-forward, normalizacion y cabeza de clasificacion) se mantiene de la arquitectura BERT original. Los pesos base congelados no se almacenan en el repositorio: el shim de codigo remoto los inicializa desde `bert-base-uncased` y aplica encima los pesos de atencion destilados y la cabeza de tarea.

El entrenamiento se ejecuto sobre el split de entrenamiento de GLUE SST-2 con el protocolo de destilacion por representaciones cacheadas de NeuralOps, en dos etapas: alineamiento de subespacios ocultos (Stage 1) y KL sobre logits mas entropia cruzada de la tarea (Stage 2). El profesor (`bert-base-uncased` afinado para SST-2) se ejecuto offline, por lo que el entrenamiento no reservo VRAM para el; el pico de GPU fue de 6870 MB. Se realizaron 276 pasos de optimizacion en 51,8 s sobre una NVIDIA GeForce RTX 3090 (24 GB, Ampere), con un throughput efectivo de 43677,2 tokens/s.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (SST-2): dos clases, 0 = negativo y 1 = positivo.
- Inferencia con atencion subcuadratica: menor coste computacional y de memoria frente a MHA cuadratico para secuencias largas dentro del presupuesto de tokens del modelo.
- Integracion con la API de `transformers` (`AutoModelForSequenceClassification` con `trust_remote_code=True`) y con la API modular de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- Reconstruccion modular de pesos: aplica los pesos de atencion destilados sobre la base BERT congelada en tiempo de carga.
- No incluye generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento explicito, al ser un modelo de clasificacion de secuencias.

## Casos de uso

- Analisis de sentimiento de resenas y feedback de usuarios en ingles: el modelo devuelve una etiqueta binaria directamente sobre el texto, util en pipelines de monitorizacion de opinion con gran volumen de entradas cortas.
- Clasificacion de tickets de soporte: separar mensajes con tono negativo de los neutros o positivos para priorizar escalado; el coste por inferencia es bajo al tratarse de un modelo de 110M de parametros.
- Moderacion y deteccion de toxicidad como senal auxiliar: usar la polaridad del mensaje como una variable mas en un sistema de moderacion, combinada con otros clasificadores.
- Investigacion en mecanismos de atencion subcuadratica: el checkpoint sirve como punto de partida reproducible para comparar `phantom` frente a MHA en tareas de GLUE.
- Destilacion y experimentacion en bajo presupuesto: el protocolo empleado (representaciones cacheadas del profesor) permite reproducir el entrenamiento en una unica GPU de 24 GB y en menos de un minuto, util como banco de pruebas docente o de laboratorio.
- Clasificacion por lotes en dispositivos con poca memoria: los ~55 MB de pesos de atencion en FP16, junto con la base reconstruida, facilitan el despliegue en entornos modestos para tareas de polaridad en ingles.

## Benchmarks y rendimiento

| Metrica | Profesor (`bert-base-uncased`) | Estudiante `phantom` antes de KD | Modelo destilado |
|---|---:|---:|---:|
| Accuracy GLUE SST-2 (validacion, 872 muestras) | 91,63 % | 50,92 % | 78,78 % |
| Entropia cruzada de validacion | 0,2428 | No disponible (sin calibrar) | 0,4713 |
| Delta de accuracy frente a pre-KD | No aplica | No aplica | +27,87 puntos |

Metricas de entrenamiento: 276 pasos, 51,8 s, throughput efectivo de 43677,2 tokens/s, pico de VRAM de 6870 MB sobre RTX 3090 (24 GB).

## Requisitos de hardware

- VRAM de inferencia: no publicada de forma especifica. El pico durante el entrenamiento fue de 6870 MB en una RTX 3090; la inferencia con un modelo de ~110M de parametros en FP16 requiere del orden de 1-2 GB, aunque no se ha medido oficialmente.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en FP16; la RTX 3090 es la GPU usada en el entrenamiento.
- Cabe en GPU de consumo: si, en tarjetas de gama media y alta (por ejemplo, RTX 3060, RTX 3090, RTX 4090), segun el tamano del modelo base.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API modular de NeuralOps (`neuralops.hub`). No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI; `llama.cpp`/Ollama no aplican a un modelo de clasificacion BERT.
- Latencia y throughput: durante el entrenamiento se registro un throughput efectivo de 43677,2 tokens/s en una RTX 3090 con batch diferenciado; no se han publicado cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Notas |
|---|---:|---|---:|---|---|
| `tahamajs/bert-phantom-sst2` | ~110M (base) + pesos de atencion FP16 (~55 MB) | No disponible (heredado de BERT-base, 512) | 78,78 % | MIT | Atencion `phantom` subcuadratica, destilado |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor citado) | 110M | 512 | 91,63 % | Apache-2.0 (base) | MHA cuadratico estandar |
| BERT-base con MHA y destilacion equivalente | 110M | 512 | No disponible | No disponible | No se aportan resultados comparables |
| Otras alternativas de atencion subcuadratica (Longformer, BigBird, Performer) | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos en la ficha |

La comparativa se limita a los datos publicados por el autor; no se dispone de resultados de otros modelos subcuadraticos en SST-2 en la informacion proporcionada.

## Limitaciones y advertencias

- La accuracy de 78,78 % supone una perdida de 12,85 puntos porcentuales frente al profesor (91,63 %) y queda lejos del rendimiento estandar de un BERT-base afinado; no es adecuado como sustituto directo en aplicaciones sensibles a la precision.
- La evaluacion se limita al split de validacion de SST-2 (872 muestras) y a una unica tarea de clasificacion binaria; no hay resultados en otros subconjuntos de GLUE ni en dominios fuera de resenas.
- Modelo unicamente en ingles; no hay soporte multilingue.
- Riesgo de alucinacion no aplicable en sentido estricto (no genera texto libre), pero si de clasificaciones erroneas o sesgadas sobre dominios distintos al de entrenamiento (SST-2).
- Sesgos no analizados: no se documentan evaluaciones de sesgo ni de robustez adversarial.
- Requiere `trust_remote_code=True` y la carga de la base `bert-base-uncased` desde el Hub, por lo que la reproducibilidad depende de la disponibilidad de ese repositorio y del codigo remoto.
- La licencia MIT se aplica al repositorio; la base `bert-base-uncased` tiene licencia Apache-2.0, se deben cumplir ambas.
- No se ha documentado soporte oficial para motores de inferencia en produccion (vLLM, TGI) ni formato GGUF, lo que puede complicar el despliegue en entornos fuera de `transformers` y NeuralOps.
- El repositorio tiene un uso y una difusion muy bajos (35 descargas, 0 likes en el momento de la captura) y no presenta revision por pares; conviene validar la reproducibilidad antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-phantom-sst2
- Repositorio GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Modelo base (BERT-base-uncased): https://huggingface.co/bert-base-uncased
