# strangelab/horizon-punctuation-small-fp16-storage

## Resumen

Horizon punctuation small fp16 storage es una conversión de pesos del checkpoint Horizon-Labs/punctuation-restoration-small, publicada por el usuario strangelab. Se trata de un modelo de clasificación de tokens (token-classification) basado en arquitectura ModernBERT, especializado en restaurar la puntuación en transcripciones generadas por sistemas de reconocimiento automático del habla (ASR). El problema que resuelve es concreto: los transcriptores ASR suelen producir texto sin mayúsculas ni signos de puntuación, lo que dificulta su lectura y su procesamiento posterior.

La relevancia de esta variante es puramente práctica: reduce el peso de descarga de los pesos de 562,6 MB a 281,3 MB almacenando las matrices en FP16, manteniendo los mismos identificadores de etiquetas y el mismo tokenizador que el checkpoint original. Según la model card, conserva los signos de puntuación de fin de frase del modelo original en las 88 muestras de transcripción evaluadas (24 llamadas de Earnings-21 en inglés y 64 extractos de VoxPopuli en alemán, francés, español e italiano).

El modelo cuenta con 140.643.846 parámetros y un repositorio de 0,3 GB. Está pensado para integrarse en el wrapper estándar de Transformers para puntuación, en concreto la librería deepmultilingualpunctuation, y en pipelines de Whisper-diarization. La licencia es Apache-2.0, heredada del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, token-classification) |
| Parametros totales | 140.643.846 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en FP16 (conversión weight-only); el runtime probado por defecto computa en FP32 |
| Idiomas soportados | no disponible de forma oficial; evaluado en inglés, alemán, francés, español e italiano |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT configurado para clasificación de tokens, es decir, asigna una etiqueta de puntuación a cada token de entrada. La conversión publicada por strangelab no reentrena ni modifica la arquitectura: es una conversión weight-only del checkpoint Horizon-Labs/punctuation-restoration-small, en la que las matrices de pesos se almacenan en FP16. La model card indica explícitamente que el runtime probado por defecto sigue computando en FP32, por lo que la reducción de tamaño afecta al almacenamiento y a la descarga, no necesariamente a la precisión de cálculo en inferencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card remite a las atribuciones de datos de entrenamiento y al aviso del checkpoint original, que no se detallan en la información proporcionada. La evaluación de paridad se realizó sobre transcripciones de referencia humana con los signos terminales ocultos, comparando los signos de fin de frase generados por la variante compacta frente al modelo original.

## Capacidades

- Restauración de puntuación en transcripciones ASR: inserta signos de puntuación de fin de frase sobre texto sin puntuar.
- Clasificación de tokens a nivel de etiqueta de puntuación, con el mismo conjunto de etiquetas y tokenizador que el checkpoint original.
- Procesamiento multilingüe evaluado en inglés, alemán, francés, español e italiano sobre el corpus VoxPopuli y Earnings-21.
- Integración con la librería deepmultilingualpunctuation mediante la clase PunctuationModel.
- Integración en el runner paralelo de Whisper-diarization seleccionando el identificador del modelo en la llamada local a PunctuationModel.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento extendido; es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Postprocesado de transcripciones de reuniones: tras un pipeline ASR, el modelo recibe el texto sin puntuar y devuelve el mismo texto con signos de fin de frase, mejorando la legibilidad de las actas generadas automáticamente.
- Subtitulado y transcripción de llamadas de negocios: la evaluación sobre Earnings-21 en inglés respalda su uso en transcripciones de llamadas de resultados, donde la puntuación correcta facilita la lectura y el análisis posterior.
- Pipelines de diarización con Whisper: se puede seleccionar este identificador en la llamada local a PunctuationModel del runner de Whisper-diarization para obtener transcripciones diarizadas y puntuadas en una sola pasada.
- Preparación de corpus para NLP: textos ASR sin puntuar se normalizan antes de tareas de análisis sintáctico, segmentación de frases o indexación de documentos, ya que los signos de fin de frase permiten dividir correctamente en oraciones.
- Despliegue con restricciones de ancho de banda o almacenamiento: al ocupar 281,3 MB frente a 562,6 MB del original, encaja en entornos con cuotas de descarga ajustadas o en contenedores donde el tamaño de la imagen importa.
- Procesamiento multilingüe en Europa: la paridad verificada en alemán, francés, español e italiano sobre VoxPopuli lo hace adecuado para transcripciones de audio parlamentario o institucional en esos idiomas.
- Servicio de transcripción como API: al ser un modelo de 140 millones de parámetros y 0,3 GB de repositorio, se puede servir en una sola GPU consumer con latencia baja para volúmenes moderados de texto.

## Benchmarks y rendimiento

La model card no publica métricas estándar de benchmarks (MMLU, HumanEval, GSM8K u otras). El único dato de evaluación disponible es una comprobación de paridad de puntuación frente al modelo original:

| Prueba de paridad | Resultado |
|---|---|
| Mismos signos de fin de frase, Earnings-21 (inglés) | 24/24 extractos |
| Mismos signos de fin de frase, VoxPopuli (alemán, francés, español, italiano) | 64/64 extractos |
| Tamano del archivo de pesos | 281,3 MB frente a 562,6 MB del original |

No se han publicado resultados de benchmarks estándar en la información disponible. La evaluación mide paridad de texto y de checkpoint, no calidad absoluta de puntuación ni comportamiento de extremo a extremo sobre audio.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 140,6 millones de parámetros, los pesos en FP16 ocupan aproximadamente 281 MB; en FP32, unos 562 MB. Con activaciones y overhead del runtime, la inferencia cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente. Funciona en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090, así como en A100 y H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: Transformers con la librería deepmultilingualpunctuation, según la model card (transformers 4.57.6, torch >= 2.8). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/horizon-punctuation-small-fp16-storage | 140,6 M | no disponible | Restauración de puntuación | Apache-2.0 | Hugging Face |
| Horizon-Labs/punctuation-restoration-small | no disponible | no disponible | Restauración de puntuación | Apache-2.0 | Hugging Face |
| Modelos de puntuación multilingüe de deepmultilingualpunctuation | no disponible | no disponible | Restauración de puntuación | no disponible | GitHub / Hugging Face |

La comparación directa más relevante es con el checkpoint original Horizon-Labs/punctuation-restoration-small, del que esta variante es una conversión de pesos: misma arquitectura, mismos parámetros y mismas etiquetas, con la mitad de tamaño de descarga. No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- La evaluación de paridad cubre únicamente signos de fin de frase; no se evaluaron otros signos (comas, interrogaciones internas, etc.) ni el comportamiento de extremo a extremo sobre audio.
- La cobertura de idiomas del modelo original más allá de los cinco evaluados no está documentada; no se debe asumir soporte para otros idiomas sin verificación.
- La conversión es weight-only en FP16, pero el runtime probado computa en FP32; no hay garantía de que la inferencia en FP16 puro mantenga la misma paridad.
- Riesgo de alucinación de puntuación: al ser un clasificador de tokens, puede insertar o omitir signos en textos ambiguos o con ruido de ASR, lo que altera la segmentación de frases.
- Sesgos: no se documentan sesgos específicos, pero al derivar de un checkpoint entrenado sobre corpus concretos (Earnings-21, VoxPopuli y otros no detallados) puede reflejar los dominios y estilos de esos datos.
- Licencia Apache-2.0: permite uso comercial, pero se deben respetar el aviso de licencia y las atribuciones de datos de entrenamiento del checkpoint original.
- El modelo no genera texto ni razona; no debe emplearse para tareas generativas, de tool calling o de agentes.
- El tamaño del repositorio (0,3 GB) y la madurez del proyecto (50 descargas, 0 likes en el momento de la consulta) sugieren que es una conversión comunitaria sin validación extensa más allá de las 88 muestras reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/horizon-punctuation-small-fp16-storage
- Checkpoint original: https://huggingface.co/Horizon-Labs/punctuation-restoration-small/tree/23399c0377ed6202a3b8a79265087db6f92bafc8
- Librería deepmultilingualpunctuation: https://github.com/oliverguhr/deepmultilingualpunctuation
- Dataset Earnings-21: https://github.com/revdotcom/speech-datasets/tree/main/earnings21
- Dataset VoxPopuli: https://github.com/facebookresearch/voxpopuli
