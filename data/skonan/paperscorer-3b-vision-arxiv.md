# skonan/PaperScorer-3B-Vision-arXiv

## Resumen

PaperScorer-3B-Vision-arXiv es un ajuste fino supervisado (SFT) del modelo multimodal Qwen2.5-VL-3B-Instruct, desarrollado por el usuario skonan en el contexto del proyecto PaperScorer del laboratorio zlab-princeton. Su tarea es predecir el veredicto de aceptacion o rechazo de articulos academicos al estilo de ICLR, a partir del texto del articulo y de capturas de pantalla por pagina. El modelo combina entrada textual con imagenes de cada pagina, lo que le permite captar informacion de figuras, tablas y formato que el texto plano no recoge.

El modelo cuenta con 3.754.622.976 parametros y se distribuye en formato safetensors, con un repositorio de 16,3 GB. Se entreno sobre el conjunto arxiv-large (71k ejemplos balanceados por venue) durante 4 epocas, con un cutoff de longitud de 24.480 tokens, lo que le permite procesar articulos completos en una sola pasada. Es relevante porque ofrece una herramienta de revision automatizada con calibracion explicita de la tasa base, algo poco habitual en modelos de este tamano.

La licencia figura como "other", lo que obliga a revisar los terminos del modelo base Qwen2.5-VL-3B-Instruct antes de cualquier uso comercial. El modelo esta pensado para investigacion sobre evaluacion de articulos y como componente de un pipeline de revision asistida, no como sustituto del juicio humano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen2.5-VL (vision-lenguaje) |
| Parametros totales | 3.754.622.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | cutoff de entrenamiento de 24.480 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal que procesa texto e imagenes. El ajuste fino se realizo con LLaMA-Factory y FSDP2, con tasa de aprendizaje 1e-6, planificador cosine_then_constant (decay_ratio 0,75, min_lr_rate 0,001), tamano de lote 16 y cutoff_len de 24.480. El checkpoint final corresponde al paso 17.724, fin de la epoca 4 de 4, sobre el conjunto arxiv-large de 71k ejemplos balanceados por venue (aproximadamente 8.884 pasos por epoca).

La entrada se estructura como conversaciones sharegpt de tres turnos (system, human, gpt). El mensaje de sistema es identico en los ocho modelos PaperScorer: "You are an expert academic reviewer tasked with evaluating research papers." El preambulo de usuario especifico de arXiv pide predecir el resultado de aceptacion y responder con `\boxed{Accept}` o `\boxed{Reject}`. Las variantes de vision anaden un token `<image>` por cada captura de pagina al final del mensaje de usuario. La decision se extrae de la log-odds del token de decision: aceptar si `ℓ = logprob(Accept) − logprob(Reject) ≥ 0`, equivalente a parsear la respuesta en `\boxed{}`.

## Capacidades

- Prediccion binaria de aceptacion o rechazo de articulos academicos con justificacion en formato `\boxed{}`.
- Procesamiento conjunto de texto y capturas de pantalla por pagina, lo que permite considerar figuras, tablas y maquetacion.
- Manejo de articulos completos gracias al cutoff de 24.480 tokens.
- Salida de log-probabilidades en el token de decision, lo que habilita calibracion posterior mediante escalado de temperatura.
- Calibracion documentada con temperatura τ = 1,702 y tasa base π = 0,232 por defecto, ajustable a la tasa de aceptacion de cada venue.
- Capacidad de recibir PDF anonimizado, directorio LaTeX o identificador de arXiv a traves del orquestador PaperScorer.
- Soporte de servicio via vLLM con API compatible con OpenAI.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni thinking mode.

## Casos de uso

- Triaje previo al envio: un autor puede ejecutar el modelo sobre su PDF anonimizado antes de enviarlo y obtener una probabilidad calibrada de aceptacion, usando `p_accept` con la tasa base del venue objetivo para decidir si conviene reforzar secciones concretas.
- Revision asistida por comite: los organizadores pueden usar el modelo como primera senal para priorizar articulos que requieren revision detallada, aprovechando la AUC de 0,839 y la calibracion con ECE de 0,030 en el conjunto balanceado.
- Investigacion sobre sesgos de evaluacion: al disponer de log-odds y calibracion explicita, es util para estudiar como varian las predicciones segun venue o dominio, siempre que se tenga en cuenta la asimetria de datos de entrenamiento.
- Integracion en pipelines de gestion de conferencias: el endpoint FastAPI del orquestador permite enviar PDFs, directorios LaTeX o identificadores de arXiv y consultar el estado del trabajo, lo que facilita el procesamiento por lotes.
- Analisis de la relacion entre formato visual y aceptacion: al recibir capturas por pagina, el modelo puede emplearse para estudiar si determinados patrones de figuras o tablas correlacionan con el veredicto.
- Prototipado de herramientas de feedback automatico: el modelo sirve como base para construir asistentes que senalen areas de mejora en un manuscrito, combinando la prediccion con el texto del articulo.
- Docencia y formacion de revisores: permite mostrar de forma cuantitativa como se distribuyen las probabilidades de aceptacion en un corpus de articulos, con la advertencia de que no sustituye la revision humana.

## Benchmarks y rendimiento

Resultados en distribucion sobre `arxiv-balanced-test` (articulos de 2024 en adelante), con decision propia del modelo sin umbral ajustado:

| n_test | Acc | AUC | pA | A_rec | R_rec |
|---|---|---|---|---|---|
| 1414 | 75,7% | 0,839 | 46% | 72,8% | 78,5% |

Calibracion (error de calibracion esperado, 10 bins):

| Conjunto | ECE sin calibracion | ECE calibrado |
|---|---|---|
| arxiv-balanced-test (π = 0,5) | 0,096 | 0,030 |
| split natural de arXiv | 0,134 (sin termino de tasa base) | 0,034 (con termino de tasa base) |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.754 millones de parametros, en precision bf16 el peso ronda los 7,5 GB, a los que hay que sumar la cache KV para contextos de hasta 24.480 tokens y el codificador visual.
- GPU recomendadas: no se especifican en la informacion; por tamano, una GPU con 16-24 GB de VRAM es un punto de partida razonable, aunque no esta confirmado por el autor.
- Cabe en GPU de consumo: probable en tarjetas de 16 GB o mas con cuantizacion, aunque no se documentan cuantizaciones oficiales.
- Despliegue: vLLM (`vllm serve skonan/PaperScorer-3B-Vision-arXiv --task generate --gpu-memory-utilization 0.85`), con API compatible con OpenAI en el puerto 8000; el orquestador PaperScorer levanta el servidor de scoring y la interfaz web en el puerto 8003.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaperScorer-3B-Vision-arXiv | 3.754 M | 24.480 tokens (entrenamiento) | Prediccion de aceptacion con vision | other | Hugging Face |
| Qwen2.5-VL-3B-Instruct (base) | 3.754 M aprox. | no disponible | Vision-lenguaje general | no disponible | Hugging Face |
| PaperScorer-7B (variante del proyecto) | no disponible | no disponible | Prediccion de aceptacion | other | Referenciado en el paper del proyecto |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada. El autor advierte que los modelos entrenados con arXiv vieron aproximadamente 71k ejemplos, unas tres veces mas que los entrenados con ICLR, por lo que las comparaciones directas entre ambos deben tener en cuenta esa asimetria.

## Limitaciones y advertencias

- Entrenado unicamente en ingles; no se garantiza comportamiento en otros idiomas.
- Especializado en venues de machine learning y en el estilo de ICLR; su validez fuera de ese dominio no esta demostrada.
- La tasa de aceptacion predicha (pA = 46%) en el conjunto balanceado no refleja la tasa real de los venues, por lo que es imprescindible aplicar la calibracion con la tasa base correcta antes de interpretar probabilidades.
- Riesgo de alucinacion y de sobreajuste a artefactos de formato o de las capturas de pagina, no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados; al entrenarse con datos de arXiv puede heredar sesgos de seleccion de ese repositorio.
- Licencia "other": es necesario revisar los terminos del modelo base Qwen2.5-VL-3B-Instruct y del proyecto PaperScorer antes de un uso comercial.
- Solo 40 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa limitada.
- No debe usarse como sustituto de la revision por pares; su uso etico en decisiones reales de aceptacion es cuestionable.
- La calibracion reportada para el modelo de 3B se obtuvo con el mismo procedimiento que el paper, pero la tabla I.1 del paper solo reporta valores de 7B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skonan/PaperScorer-3B-Vision-arXiv
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio del orquestador: https://github.com/zlab-princeton/PaperScorer
