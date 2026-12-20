# pankaj0/qwen3.5-4b-sst-refiner

## Resumen

`pankaj0/qwen3.5-4b-sst-refiner` es un ajuste fino (fine-tuning) del modelo `pankaj0/qwen3.5-4b-asr-sft`, que a su vez deriva de la familia Qwen 3.5 de 4.000 millones de parametros. Lo publica el usuario pankaj0 en Hugging Face con licencia Apache 2.0 y pipeline declarado `image-text-to-text`, aunque las etiquetas de la model card apuntan a generacion de texto y a un flujo de refinamiento de transcripciones (SST, probablemente *speech-to-text*). El nombre sugiere que el ajuste busca refinar salidas de reconocimiento automatico del habla.

Se trata de un modelo de 4.659.865.088 parametros (unos 4,66 B) en formato safetensors, con un repositorio de 9,3 GB, y fue entrenado con Unsloth y la libreria TRL de Hugging Face. La model card es minima: no documenta datos de entrenamiento, hiperparametros, contexto ni resultados de evaluacion, por lo que la ficha se apoya en los metadatos del Hub y en las convenciones de la familia Qwen 3.5.

Su relevancia es limitada pero concreta: sirve como ejemplo de pipeline de ajuste ligero (LoRA/QLoRA con Unsloth) sobre un modelo multimodal de ~4 B para una tarea especifica de post-procesado de texto, y resulta desplegable en GPU de consumo. No obstante, al no haber publicado evaluaciones ni detalles del dataset, debe tratarse como un modelo experimental y no como una opcion lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline declarado | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 9,3 GB |
| Modelo base | pankaj0/qwen3.5-4b-asr-sft |
| Entrenamiento | Unsloth + TRL |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base `pankaj0/qwen3.5-4b-asr-sft`, que pertenece a la familia Qwen 3.5 y tiene 4,66 B de parametros. La model card no especifica numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea alguna variante como atencion lineal o decodificacion especulativa. El tag `image-text-to-text` indica que el pipeline soporta entradas de imagen y texto, lo que es coherente con un modelo multimodal de la familia Qwen, pero no hay documentacion que confirme que capacidades visuales se conservan tras el ajuste.

El entrenamiento se realizo con Unsloth y TRL, segun la propia model card, lo que suele implicar un ajuste eficiente en memoria (tipicamente LoRA o QLoRA) sobre el checkpoint base. No se publican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o SFT adicionales. Tampoco hay informacion sobre la tarea exacta de "refiner" (presumiblemente refinamiento de transcripciones ASR), ni sobre hiperparametros, epocas o tasa de aprendizaje.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen 3.5 de 4,66 B.
- Procesamiento de entradas de imagen y texto segun el pipeline declarado `image-text-to-text` (nivel de soporte real no verificado).
- Refinamiento de transcripciones o salidas de ASR, inferido del nombre `sst-refiner` y del checkpoint base `asr-sft`; no documentado formalmente.
- Conversacional: el tag `conversational` sugiere formato de chat, aunque no se detalla la plantilla.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Post-procesado de transcripciones ASR: el modelo se usaria como segunda etapa tras un sistema de reconocimiento de voz, recibiendo el texto bruto y devolviendo una version corregida (puntuacion, muletillas, errores de reconocimiento). Es el uso mas coherente con el nombre y el checkpoint base.
- Limpieza de subtitulos y actas: integrar el modelo en un pipeline que recibe transcripciones de reuniones o videos y produce texto legible, aprovechando su tamano reducido para ejecutarse en servidor modesto.
- Normalizacion de texto para busqueda y analitica: pasar transcripciones crudas por el modelo antes de indexarlas, para reducir ruido y mejorar la calidad de las consultas.
- Prototipado de asistentes conversacionales en ingles: con 4,66 B y licencia Apache 2.0, sirve para validar flujos de chat en local antes de escalar a modelos mayores.
- Evaluacion de tecnicas de ajuste eficiente: el modelo es un ejemplo reproducible de fine-tuning con Unsloth y TRL, util como referencia para equipos que quieran replicar el pipeline.
- Experimentos academicos sobre refinamiento de ASR: permite comparar variantes de post-procesado con un modelo pequeno y desplegable en una sola GPU.
- Procesamiento de documentos con imagen y texto: si se confirma el soporte multimodal, podria usarse para extraer y limpiar texto de capturas o imagenes, aunque no hay evaluacion que lo respalde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K, WER ni ninguna otra evaluacion, ni comparaciones con el checkpoint base.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB.
- Cuantizacion a 8 bits: en torno a 5 GB de pesos, viable en GPUs de 8 GB con margen ajustado.
- Cuantizacion a 4 bits: en torno a 2,5-3 GB de pesos, viable en GPUs de consumo de 6-8 GB (RTX 3060, RTX 4060, RTX 4070).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090, RTX 3090, RTX 4080 para desarrollo; RTX 3060/4060 para pruebas con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo), vLLM y TGI (el tag `text-generation-inference` sugiere compatibilidad), llama.cpp/Ollama solo si se generan cuantizaciones GGUF, que no estan publicadas.
- Latencia y throughput estimados: no disponible; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| pankaj0/qwen3.5-4b-sst-refiner | ~4,66 B | no disponible | Apache 2.0 | Ajuste especifico para refinamiento ASR, sin benchmarks |
| pankaj0/qwen3.5-4b-asr-sft | ~4,66 B | no disponible | Apache 2.0 | Checkpoint base del anterior |
| Qwen 3.5 4B (modelo original de la familia) | ~4 B | no disponible en esta ficha | Apache 2.0 (segun familia Qwen) | Modelo generalista sin ajuste ASR |
| Modelos ASR-refiner de ~3-7 B (p. ej. variantes Whisper + LLM) | variable | variable | variable | No disponible comparativa directa en la informacion proporcionada |

La comparativa con alternativas concretas no esta respaldada por datos publicados; los unicos puntos verificables son el checkpoint base y la familia Qwen 3.5.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de un modelo generalista de Qwen, hereda los sesgos del corpus de entrenamiento original, no evaluados.
- Riesgo de alucinacion: no cuantificado; en tareas de refinamiento de transcripciones un LLM puede introducir contenido no presente en el audio original, lo que es un riesgo relevante en produccion.
- Limitaciones de contexto e idioma: solo ingles declarado; longitud de contexto no disponible, lo que impide planificar ventanas largas con garantias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original de Qwen 3.5 y de los datos de ajuste, no detallados.
- Ausencia de evaluacion: no hay benchmarks, ni WER, ni comparacion con el checkpoint base; el modelo debe considerarse experimental.
- Documentacion insuficiente: no se especifican dataset, hiperparametros, plantilla de chat ni si se conservan las capacidades multimodales tras el ajuste.
- Fecha de publicacion inusual (2026-12-19 segun metadatos del Hub): conviene verificar la procedencia y reproducibilidad del checkpoint.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pankaj0/qwen3.5-4b-sst-refiner
- Checkpoint base: https://huggingface.co/pankaj0/qwen3.5-4b-asr-sft
- Unsloth (repositorio): https://github.com/unslothai/unsloth
