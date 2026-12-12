# strangelab/legal-sbd-en-fp16-storage

## Resumen

`strangelab/legal-sbd-en-fp16-storage` es un checkpoint derivado del modelo MultiLegalSBD de deteccion de fronteras de frase (sentence boundary detection, SBD) para textos legales en ingles. Lo publica Strange Lab como una conversion de almacenamiento: toma el checkpoint original `rcds/distilbert-SBD-en-judgements-laws` (basado en DistilBERT multilingue) y redondea sus pesos a float16 para reducir a la mitad el tamano de descarga, de 538,96 MB a 269,49 MB, sin cambiar tokenizador, mapeo de etiquetas ni configuracion.

El modelo resuelve un problema muy concreto en el procesamiento de documentos juridicos: segmentar correctamente frases en sentencias y leyes, donde las abreviaturas, las citas y la puntuacion atipica rompen los segmentadores heuristicos. La tarea es de clasificacion de tokens (token-classification) con etiquetas de inicio de frase, no de generacion de texto.

Es relevante para pipelines de analisis legal que necesitan trocear documentos largos antes de pasarlos a modelos mayores (embeddings, RAG, resumen). Con 134,7 millones de parametros y un repositorio de 0,3 GB, es un componente ligero y desplegable en CPU. La evaluacion del autor sobre 72 opiniones judiciales anotadas reporta una F1 exacta de frontera interna del 97,08%, identica a la del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT multilingue, 6 capas) |
| Parametros totales | 134.736.387 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base, tipicamente 512 tokens; no confirmado en la informacion) |
| Tipos de cuantizacion | pesos almacenados en float16; inferencia en float32 |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 (DistilBERT subyacente bajo Apache 2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un DistilBERT multilingue afinado para clasificacion de tokens con la tarea de deteccion de fronteras de frase en el dominio legal. La conversion realizada por Strange Lab no implica reentrenamiento: unicamente redondea los pesos a float16 para almacenamiento y los carga en float32 durante la inferencia. El tokenizador, el mapeo de etiquetas y la configuracion provienen del checkpoint upstream `rcds/distilbert-SBD-en-judgements-laws`, desarrollado en el marco del proyecto MultiLegalSBD por Tobias Brugger, Matthias Sturmer y Joel Niklaus.

No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si hubo ajuste por RLHF o DPO; el modelo original se documenta en el paper de MultiLegalSBD (DOI 10.1145/3594536.3595132). La innovacion practica de esta version es exclusivamente de empaquetado: reduce el peso descargable manteniendo las predicciones. La evaluacion del autor indica que reproduce los 23.643 inicios de frase internos predichos por el modelo original sobre 72 opiniones de EE. UU. anotadas.

## Capacidades

- Segmentacion de frases en textos legales en ingles: detecta inicios de frase mediante etiquetado de tokens.
- Manejo de documentos completos preservando saltos de linea; extraccion de offsets sobre el texto original.
- Procesamiento por lotes con `stride` y `batch_size` configurables en el pipeline de Transformers.
- Inferencia en CPU viable (tiempo medido en Apple M4 con cuatro hilos de PyTorch).
- No es un modelo generativo: no produce texto, no razona y no responde preguntas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles en esta version, aunque la base DistilBERT sea multilingue.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Preprocesado de sentencias judiciales para RAG: dividir opiniones completas en frases coherentes antes de generar embeddings, evitando cortes erroneos en abreviaturas y citas legales.
- Segmentacion de contratos y leyes: trocear textos normativos largos en unidades de frase para tareas posteriores de clasificacion o extraccion de clausulas.
- Construccion de corpus anotados: generar offsets de inicio de frase sobre documentos originales para anotacion humana o evaluacion de segmentadores.
- Pipelines de resumen legal: alimentar modelos de resumen con fragmentos bien delimitados, reduciendo la perdida de contexto en los limites de frase.
- Indexacion de jurisprudencia: preparar indices de busqueda a nivel de frase sobre grandes colecciones de resoluciones en ingles.
- Evaluacion comparativa de segmentadores: usar el checkpoint como referencia ligera en CPU para medir la calidad de alternativas heuristicas o neuronales.
- Procesamiento en entornos con recursos limitados: al ocupar 269,49 MB de pesos y ejecutarse en CPU, encaja en servicios sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Checkpoint original | Checkpoint compacto |
|---|---:|---:|
| Descarga de pesos | 538,96 MB | 269,49 MB |
| F1 exacta de frontera interna | 97,08% | 97,08% |
| Tiempo medio en caliente por opinion (CPU Apple M4) | 1,15 s | 1,15 s |
| Inicios de frase reproducidos | 23.643 | 23.643 |
| Inicios extra | 728 | 728 |
| Inicios omitidos | 652 | 652 |

La evaluacion se realizo sobre 72 opiniones completas de EE. UU. anotadas manualmente, con cobertura de apelaciones de veteranos, ciberdelito, propiedad intelectual y Tribunal Supremo. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, el modelo en float32 ocupa aproximadamente 0,54 GB de pesos, por lo que cabe en cualquier GPU con 1 GB o mas de memoria.
- GPU recomendadas: no se especifican en la informacion; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: si, con margen amplio.
- Despliegue: pipeline `token-classification` de Transformers; compatible con endpoints. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (son motores orientados a generacion).
- Latencia y throughput: 1,15 s por opinion en caliente en CPU Apple M4 con cuatro hilos de PyTorch; no se proporcionan datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| strangelab/legal-sbd-en-fp16-storage | 134,7 M | no disponible | CC BY 4.0 | Pesos en fp16, 269,49 MB, F1 97,08% |
| rcds/distilbert-SBD-en-judgements-laws | 134,7 M | no disponible | CC BY 4.0 | Checkpoint original, 538,96 MB, mismas predicciones |
| distilbert-base-multilingual-cased | 134,7 M | no disponible | Apache 2.0 | Base sin afinar para SBD legal |

La comparativa se limita al linaje directo del modelo; no se dispone de datos de otros segmentadores legales en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no cubre otros idiomas aunque la base DistilBERT sea multilingue.
- Dominio restringido a textos legales (sentencias y leyes); el rendimiento fuera de ese dominio no esta documentado.
- Riesgo de errores en fronteras: 728 inicios extra y 652 omitidos sobre el corpus de evaluacion, lo que implica falsos positivos y negativos en la segmentacion.
- Exposicion previa al entrenamiento desconocida: el autor advierte que no se sabe si los documentos de evaluacion estuvieron en el entrenamiento original.
- La licencia CC BY 4.0 exige atribucion; el modelo base DistilBERT mantiene Apache 2.0, por lo que conviene revisar ambas condiciones en uso comercial.
- La inferencia carga los pesos en float32, de modo que el ahorro es de almacenamiento y descarga, no de memoria en tiempo de ejecucion.
- No es un modelo generativo: no debe usarse para responder preguntas ni para tareas fuera de la clasificacion de tokens.
- Compatibilidad fijada a versiones concretas de librerias (torch 2.8.0, transformers 4.57.6, safetensors 0.8.0); otras versiones pueden alterar el comportamiento del pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/legal-sbd-en-fp16-storage
- Checkpoint original: https://huggingface.co/rcds/distilbert-SBD-en-judgements-laws/tree/7ef3ce2067039e01e4000d5e6a6d46128c569f56
- Repositorio MultiLegalSBD: https://github.com/tobiasbrugger/MultiLegalSBD
- Licencia MultiLegalSBD: https://github.com/tobiasbrugger/MultiLegalSBD/blob/cd96f9790462e301d0eedf3f48a050c5f5319827/LICENSE
- Paper MultiLegalSBD: https://doi.org/10.1145/3594536.3595132
- Corpus anotado de opiniones: https://github.com/jsavelka/sbd_adjudicatory_dec/tree/5ca792d16fca21b84a4826146de9315ca6d34579
- DistilBERT base multilingue: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
