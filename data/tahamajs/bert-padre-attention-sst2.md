# tahamajs/bert-padre-attention-sst2

## Resumen

`tahamajs/bert-padre-attention-sst2` es un checkpoint de `bert-base-uncased` (110 millones de parametros) en el que los bloques de atencion softmax cuadraticos de las 12 capas del transformer se han sustituido por el mecanismo `padre_attention` de la libreria NeuralOps, con complejidad efectiva subcuadratica (O(N) o O(N log N) frente a O(N^2)). El modelo se ha destilado y evaluado sobre la tarea SST-2 del benchmark GLUE, orientada a clasificacion binaria de sentimiento en ingles.

El checkpoint se distribuye en un formato modular poco habitual: solo contiene los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), mientras que los pesos base congelados de BERT se inicializan en tiempo de carga desde `bert-base-uncased` mediante codigo remoto (`trust_remote_code=True`). La destilacion se ejecuto con el protocolo NeuralOps Cached Representation Distillation, que evita asignar VRAM para el modelo profesor mediante cacheado offline de representaciones, en una unica NVIDIA GeForce RTX 3090 de 24 GB durante 49,4 segundos y 210 pasos de optimizacion.

Su relevancia es fundamentalmente experimental: sirve como referencia reproducible de que un mecanismo de atencion subcuadratico puede igualar la precision de BERT-Base en SST-2 (91,51 % frente a 91,63 % del profesor, una caida de 0,23 puntos) con un coste de entrenamiento minimo y una huella de disco reducida. El repositorio tiene 43 descargas y 0 likes, y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas) con atencion `padre_attention` subcuadratica en lugar de softmax cuadratica |
| Parametros totales | 110 millones (base BERT-Base) mas cabeza de clasificacion; el checkpoint distribuido solo incluye pesos de atencion y cabeza (~55 MB en FP16) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 en el checkpoint distribuido (`attention_only_fp16`); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) mas pesos base cargados desde `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas y 110 millones de parametros, y reemplaza en todas las capas el mecanismo de multi-head attention estandar por `padre_attention`, un mecanismo de la Attention Zoo de NeuralOps con escalado subcuadratico declarado O(N) u O(N log N). Los pesos base permanecen congelados; solo se entrenan los parametros de atencion y la cabeza de clasificacion de secuencia, que se serializan por separado en `attention_weights.safetensors`. El codigo remoto `modeling_neuralops_bert.py` reconstruye el modelo completo al vuelo combinando los pesos base de Hugging Face con los adaptadores destilados.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation en dos etapas: primero una alineacion de subespacio en el espacio oculto y despues una fase combinada de divergencia KL sobre logits y entropia cruzada de la tarea. El profesor (`bert-base-uncased` afinado) no se carga en GPU, sino que sus representaciones se cachean offline, lo que explica un pico de VRAM de 8615 MB y una duracion total de 49,4 segundos para 210 pasos en una RTX 3090, con un throughput efectivo de 34854,9 tokens por segundo. El dataset de evaluacion y entrenamiento es la tarea SST-2 de GLUE (clasificacion binaria de sentimiento), con 872 muestras en el split de validacion.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre frases y textos cortos.
- Extraccion de representaciones contextuales de secuencias en ingles, al heredar el encoder de BERT-Base.
- Inferencia con atencion subcuadratica, lo que reduce el coste asintotico frente a la atencion cuadratica estandar en secuencias largas, aunque el modelo esta afinado para SST-2.
- Carga modular con `AutoModelForSequenceClassification` y `trust_remote_code=True`, o mediante la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- No soporta generacion de texto, tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es un modelo exclusivamente discriminativo de clasificacion de secuencias.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una probabilidad binaria por secuencia con una precision de 91,51 % en SST-2, adecuada para pipelines de moderacion o monitorizacion de opinion.
- Clasificacion de tickets de soporte en ingles: permite etiquetar automaticamente quejas frente a mensajes neutros o positivos antes de enrutarlos a un agente humano, con un coste de inferencia bajo al ser un encoder de 110 millones de parametros.
- Filtrado de feedback en encuestas abiertas: procesar respuestas cortas en lote y agregar la polaridad por producto, campana o segmento de clientes.
- Investigacion en mecanismos de atencion subcuadraticos: el checkpoint sirve como linea base reproducible para comparar `padre_attention` con atencion softmax estandar en tareas GLUE, dado que el codigo de carga y el protocolo de destilacion estan documentados.
- Evaluacion de tecnicas de destilacion sin VRAM del profesor: el protocolo Cached Representation Distillation permite reproducir el entrenamiento en una unica GPU de consumo (RTX 3090) en menos de un minuto, util para experimentos academicos con recursos limitados.
- Prototipado de clasificadores con pesos modulares: al distribuir solo 55 MB de pesos de atencion y cabeza, el modelo reduce el coste de almacenamiento y transferencia en entornos donde los pesos base de BERT ya estan presentes.
- Deteccion de sentimiento en tiempo real en formularios o chats: la latencia de un encoder BERT-Base en GPU de consumo es baja y el modelo no requiere generacion autoregresiva.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`padre_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Precision GLUE SST-2 | 91,63 % | 91,74 % | 91,51 % | -0,23 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,2791 | Convergida |

Telemetria de entrenamiento: RTX 3090 de 24 GB, 49,4 segundos, 210 pasos de optimizacion, 34854,9 tokens por segundo, pico de VRAM de 8615 MB. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint distribuido ocupa unos 55 MB en FP16, pero al cargarse reconstruye el BERT-Base completo de 110 millones de parametros, por lo que la huella en memoria ronda los 450 MB en FP16 mas activaciones; el pico de entrenamiento documentado fue de 8615 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en FP16; el entrenamiento documentado se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4070, RTX 4090 o incluso GPUs integradas con suficiente memoria para un encoder de 110 millones de parametros.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) y, previsiblemente, servidores de inferencia compatibles con modelos de clasificacion de Hugging Face; no se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no se publican datos de latencia de inferencia; el throughput de entrenamiento fue de 34854,9 tokens por segundo en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-padre-attention-sst2` | 110 M (base BERT-Base) | No disponible (heredado de BERT-Base) | 91,51 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `bert-base-uncased` afinado en SST-2 (profesor) | 110 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a estos tres modelos porque la informacion proporcionada solo documenta el profesor y la arquitectura base; no se dispone de datos de rendimiento de DistilBERT en SST-2 dentro de la informacion disponible.

## Limitaciones y advertencias

- Solo ingles: el modelo esta entrenado y evaluado exclusivamente en SST-2, por lo que no se garantiza su comportamiento en otros idiomas.
- Dominio restringido: es un clasificador binario de sentimiento afinado en frases cortas de resenas; su uso fuera de ese dominio (textos largos, otros generos, clasificacion multietiqueta) no esta validado.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o con negaciones complejas, inherente a cualquier clasificador de sentimiento.
- Dependencia de codigo remoto: la carga requiere `trust_remote_code=True` y ejecuta `modeling_neuralops_bert.py`, lo que implica revisar el codigo antes de usarlo en produccion.
- Dependencia de pesos externos: el checkpoint no es autocontenido; necesita descargar `bert-base-uncased` para reconstruir el modelo, lo que anade una dependencia de red y de version del modelo base.
- Licencia MIT permisiva para uso comercial, pero el modelo base `bert-base-uncased` tiene su propia licencia (Apache 2.0) que debe respetarse.
- Repositorio con muy poca adopcion (43 descargas, 0 likes) y creado en 2026; no hay evidencia de mantenimiento continuado ni de validacion independiente de los resultados.
- La model card incluye dos bloques de citacion con URLs distintas (`tahamajs/NeuralOps` y `Hooshaai/bert-padre-attention-sst2`), lo que genera ambiguedad sobre la organizacion responsable del modelo.
- No se documentan sesgos especificos del checkpoint; los sesgos heredados de BERT-Base y de SST-2 (resenas de peliculas en ingles) no se han analizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-padre-attention-sst2
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/bert-base-uncased
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Citacion alternativa referenciada en la model card: https://huggingface.co/Hooshaai/bert-padre-attention-sst2
