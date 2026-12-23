# tahamajs/bert-comp-dynamic-rank-sst2

## Resumen

`tahamajs/bert-comp-dynamic-rank-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` (109,48 millones de parametros) afinado para clasificacion de sentimiento en GLUE SST-2 y reducido fisicamente mediante la tecnica `dynamic_rank` (`dynamic_entropy_svd_factory`) de la libreria NeuralOps. El checkpoint empaquetado corresponde al rango `k=128`, con 45.782.786 parametros tras la compresion (reduccion del 58,18 %, ratio fisico de 2,391x) y recuperacion posterior mediante LoRA.

El modelo resuelve un problema concreto de ingenieria: evaluar cuanto se puede comprimir un encoder BERT mediante descomposicion SVD de rango dinamico y si un ajuste LoRA de bajo coste (r=8, 50 pasos, 45 s) permite recuperar parte de la precision perdida. Es relevante como referencia reproducible del compromiso entre tamano y precision en modelos de clasificacion, no como modelo de proposito general.

La precision final declarada en SST-2 es del 73,62 %, frente al 91,63 % del modelo profesor sin comprimir, lo que supone una perdida de 18,01 puntos. El autor publica ademas la evaluacion Pareto en cuatro rangos (k=256, 128, 64 y 32) sobre la particion de validacion de SST-2 (872 muestras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, dimension oculta D=768 |
| Parametros totales | 45.782.786 (checkpoint comprimido, k=128); 109.483.778 en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-base admite 512 tokens) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en `pytorch_model.bin` (float) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`) con factores de bajo rango y adaptadores LoRA integrados |
| Libreria | neuralops |
| Tamano del repositorio | 0,1 GB |
| Modelo base | google-bert/bert-base-uncased |
| Metodo de compresion | dynamic_rank (`dynamic_entropy_svd_factory`, familia svd), rango k=128 |
| Tarea | text-classification (sentimiento binario, 2 etiquetas) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base sin mayusculas: un transformer encoder de 12 capas con D=768 y 109.483.778 parametros, afinado originalmente en GLUE SST-2. Sobre ese modelo se aplica el compresor `dynamic_rank`, implementado en `neuralops/compression/svd/dynamic_rank.py`, que realiza una descomposicion SVD con rango seleccionado dinamicamente segun la entropia de los valores singulares de cada matriz. El resultado es un modelo fisicamente mas pequeno (45.782.786 parametros, 2,391x de compresion) que no depende de enmascaramiento en tiempo de inferencia.

El proceso de recuperacion descrito por el autor es el siguiente: cuando la compresion zero-shot degrada la precision mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps aplica un ajuste LoRA dirigido con r=8, 50 pasos, tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos. En el rango k=128, la precision zero-shot es del 52,41 % y tras el ajuste LoRA sube al 73,62 %. El autor no detalla el numero de tokens de entrenamiento, la composicion del dataset mas alla de GLUE SST-2 ni si hubo tecnicas de alineacion adicionales.

## Capacidades

- Clasificacion de sentimiento binario en ingles (0 = negativo, 1 = positivo) sobre textos de opinion.
- Inferencia de una sola pasada sobre entradas tokenizadas con el vocabulario estandar de `bert-base-uncased`.
- Modelo de encoder: no genera texto libre ni mantiene conversaciones multi-turno.
- No dispone de soporte de tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio) ni de modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles, heredada del modelo base.

## Casos de uso

- Clasificacion de resenas de producto en ingles: el modelo recibe una resena tokenizada y devuelve una etiqueta binaria de sentimiento; su tamano reducido (45,8 M de parametros) permite desplegarlo en CPU o en GPU de gama baja para volumenes altos.
- Filtrado de comentarios en foros y redes sociales: util como primera etapa de un pipeline de moderacion que descarta contenido claramente negativo o positivo antes de pasar a un modelo mayor.
- Analisis de encuestas con preguntas abiertas: agregacion de sentimiento por pregunta o por segmento de clientes en lotes pequenos, con coste de inferencia bajo.
- Prototipado de investigacion en compresion de modelos: el checkpoint sirve como referencia reproducible para comparar tecnicas de SVD de rango dinamico y ajuste LoRA frente al profesor de 91,63 % en SST-2.
- Evaluacion comparativa de encoders comprimidos: el autor publica resultados en cuatro rangos (k=256, 128, 64, 32), lo que permite usar el modelo como punto de partida en estudios de Pareto tamano-precision.
- Demostracion de la API `load_surgeried_model` de NeuralOps: el repositorio incluye un ejemplo de carga en una linea desde el Hub, util para validar la integracion de la libreria en un entorno nuevo.
- Clasificacion en dispositivos con memoria restringida: al ocupar 0,1 GB en disco y 45,8 M de parametros, cabe en entornos embebidos donde un BERT-base completo no es viable.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion, accuracy (checkpoint k=128 con LoRA) | 73,62 % |
| GLUE SST-2, validacion, accuracy (profesor sin comprimir) | 91,63 % |
| GLUE SST-2, validacion, accuracy (zero-shot, k=128) | 52,41 % |
| Diferencia frente al profesor | -18,01 puntos |

Evaluacion Pareto multi-rango publicada por el autor (872 muestras de validacion de SST-2, RTX 3090 de 24 GB):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 2,39x | 45.782.786 (-58,2 %) | 52,41 % | 73,62 % | -18,01 |
| 128 (checkpoint publicado) | 2,39x | 45.782.786 (-58,2 %) | 52,41 % | 73,62 % | -18,01 |
| 64 | 3,08x | 35.500.034 (-67,6 %) | 51,15 % | 50,92 % | -40,71 |
| 32 | 3,65x | 30.023.426 (-72,6 %) | 50,11 % | 61,70 % | -29,93 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para el checkpoint de 45,8 M de parametros (aproximadamente 183 MB en float32 solo de pesos, mas activaciones y tokenizador).
- GPU recomendadas: cualquier GPU consumer es suficiente; el autor evaluo la compresion en una NVIDIA GeForce RTX 3090 de 24 GB, pero el modelo cabe en tarjetas muy inferiores (GTX 1650, RTX 3050, etc.).
- Cabe en GPU consumer y tambien en CPU: al ser un encoder de 45,8 M de parametros, la inferencia en CPU es viable para lotes pequenos.
- Opciones de despliegue: el flujo documentado usa `transformers` junto con `neuralops.core.compression_pipeline.compress_model` para reconstruir la topologia comprimida antes de cargar el `state_dict`, o bien `neuralops.hub.load_surgeried_model` para carga directa desde el Hub. No se documenta exportacion a GGUF, ONNX ni integracion con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-comp-dynamic-rank-sst2 (k=128) | 45,8 M (comprimido) | no disponible | 73,62 % (autor, no verificado) | MIT | Hugging Face (52 descargas) |
| google-bert/bert-base-uncased afinado en SST-2 (profesor de referencia) | 109,5 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| DistilBERT-base afinado en SST-2 | 66 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos aportados por la model card; no se dispone de resultados de DistilBERT ni de otros encoders comprimidos en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision considerable: 73,62 % frente al 91,63 % del profesor en SST-2, una caida de 18,01 puntos que lo aleja de un modelo listo para produccion en tareas sensibles.
- El resultado de 73,62 % esta marcado como no verificado en el model-index; conviene reproducirlo antes de usarlo como referencia.
- El ajuste LoRA solo recupera parcialmente la precision: en k=64 el ajuste incluso empeora ligeramente el resultado zero-shot (51,15 % a 50,92 %), lo que indica que la recuperacion no es monotona con el rango.
- Riesgo de alucinacion no aplicable en sentido estricto (es un clasificador), pero si riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o fuera de dominio.
- Solo ingles: cualquier texto en otro idioma producira predicciones poco fiables.
- La carga no es directa con `AutoModel.from_pretrained`: requiere reconstruir la topologia comprimida con `neuralops` antes de cargar el `state_dict` con `strict=False`, lo que anade una dependencia externa y un paso de configuracion.
- Licencia MIT, permisiva para uso comercial, pero el modelo base `google-bert/bert-base-uncased` tiene su propia licencia Apache 2.0 que debe respetarse.
- El repositorio tiene un uso muy bajo (52 descargas, 0 likes) y no consta validacion independiente por parte de terceros.
- No se documentan sesgos especificos del checkpoint comprimido; los sesgos heredados del modelo base no se han analizado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-dynamic-rank-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor dynamic_rank: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/dynamic_rank.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
