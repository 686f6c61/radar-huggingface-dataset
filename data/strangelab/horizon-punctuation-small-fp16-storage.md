# strangelab/horizon-punctuation-small-fp16-storage

## Resumen

Horizon punctuation small fp16 storage es un checkpoint de restauración de puntuación derivado de Horizon-Labs/punctuation-restoration-small, publicado por el usuario strangelab. Se trata de una conversión que solo modifica los pesos: la arquitectura, el tokenizador y las etiquetas de salida son idénticos al modelo original de Horizon Labs, pero las matrices se almacenan en FP16, lo que reduce la descarga de 562,6 MB a 281,3 MB. El modelo resuelve un problema muy concreto en pipelines de ASR: los transcriptores automáticos producen texto sin mayúsculas ni signos de puntuación, y este modelo inserta puntos, comas, interrogaciones y mayúsculas para hacer el texto legible.

Técnicamente es un modelo de clasificación de tokens basado en ModernBERT con 140.643.846 parámetros (aproximadamente 140,6 millones), empaquetado para la librería transformers y consumible a través del wrapper deepmultilingualpunctuation. Su relevancia es práctica: permite sustituir el checkpoint original por uno de la mitad de tamaño sin cambiar el código de integración, algo útil en despliegues con ancho de banda o almacenamiento limitados.

La model card aclara que la verificación se limita a la paridad de puntuación terminal en 24 extractos de Earnings-21 en inglés y 64 extractos de VoxPopuli en alemán, francés, español e italiano. No se ha evaluado el comportamiento de audio de extremo a extremo ni la cobertura lingüística restante del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, token classification) |
| Parametros totales | 140.643.846 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en FP16 (almacenamiento); runtime por defecto en FP32 |
| Idiomas soportados | no disponible en la ficha; la verificacion cubre ingles, aleman, frances, espanol e italiano |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0,3 GB (descarga de pesos: 281,3 MB) |
| Pipeline | token-classification |
| Modelo base | Horizon-Labs/punctuation-restoration-small |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT orientado a clasificación de tokens, con 140,6 millones de parámetros. La tarea consiste en asignar a cada token una etiqueta de puntuación (coma, punto, interrogación, mayúscula inicial, etc.), de modo que el texto sin puntuar de un ASR se transforme en texto legible. El tokenizador y el conjunto de etiquetas son los mismos que los del checkpoint original de Horizon Labs, lo que garantiza compatibilidad directa con el wrapper deepmultilingualpunctuation.

Esta publicación concreta no entrena nada nuevo: es una conversión de pesos que almacena las matrices en FP16 manteniendo la licencia, el aviso y las atribuciones de datos de entrenamiento del modelo original. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información correspondería a la ficha del checkpoint base. La verificación realizada por el autor compara la salida de este checkpoint con la del original en 24 extractos de Earnings-21 (inglés) y 64 extractos de VoxPopuli (alemán, francés, español e italiano), usando transcripciones humanas de referencia sin los signos terminales, y mide paridad de puntuación de texto.

## Capacidades

- Restauración de puntuación en texto sin formato procedente de ASR: inserta puntos, comas, signos de interrogación y exclamación, y aplica mayúsculas.
- Clasificación de tokens a nivel de palabra o subtoken con etiquetas compatibles con el checkpoint original de Horizon Labs.
- Integración con el wrapper deepmultilingualpunctuation mediante `PunctuationModel(model=...)`.
- Uso dentro del runner paralelo de Whisper-diarization seleccionando este ID en la llamada local a `PunctuationModel`.
- Cobertura multilingüe verificada en inglés, alemán, francés, español e italiano para signos terminales; el resto de idiomas del modelo base no se ha evaluado en esta conversión.
- No es un modelo generativo: no produce texto libre, no razona, no hace tool calling ni soporta agentes.

## Casos de uso

- Postprocesado de transcripciones ASR en producción: tras ejecutar Whisper o un modelo similar, se pasa el texto sin puntuar por este modelo para obtener párrafos legibles antes de almacenarlos o mostrarlos.
- Subtitulado automático: insertar puntuación y mayúsculas en los segmentos generados por un sistema de reconocimiento de voz para mejorar la legibilidad de los subtítulos.
- Generación de actas y notas de reuniones: aplicar el modelo a la salida de un transcriptor de reuniones para que el texto resultante pueda revisarse y editarse con comodidad.
- Pipelines de diarización con Whisper-diarization: sustituir el checkpoint por defecto en el runner paralelo por este ID para reducir el peso de la descarga sin cambiar el código.
- Indexación y búsqueda sobre transcripciones: un texto puntuado y con mayúsculas facilita la segmentación en frases y mejora la calidad de los índices de búsqueda o de los resúmenes posteriores.
- Despliegue en entornos con almacenamiento o ancho de banda limitados: al ocupar 281,3 MB frente a 562,6 MB del original, encaja mejor en contenedores pequeños, dispositivos edge o instalaciones con cuotas de descarga.
- Procesamiento por lotes de archivos de audio históricos: aplicar la restauración de puntuación a grandes volúmenes de transcripciones ya generadas para hacerlas archivables y citables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una verificación de paridad: el checkpoint a mitad de tamaño preservó los signos terminales del Horizon Small original en 24 extractos de Earnings-21 en inglés y 64 extractos de VoxPopuli en alemán, francés, español e italiano. No se aportan métricas como F1, precisión o recall, ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 140,6 millones de parámetros; en FP16 los pesos ocupan aproximadamente 281 MB, y en FP32 unos 562 MB. El runtime probado por el autor calcula en FP32, por lo que conviene reservar al menos 1-2 GB de VRAM contando activaciones y overhead.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090, A100 o H100 lo ejecutan con holgura, pero el modelo es lo bastante pequeño como para no necesitarlas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM (GTX 1650, RTX 3060, RTX 4060, etc.), e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers con el wrapper deepmultilingualpunctuation; también es posible servirlo con TGI u otros servidores compatibles con token-classification. No se documenta soporte de llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/horizon-punctuation-small-fp16-storage | 140,6 M | no disponible | Restauracion de puntuacion | Apache-2.0 | Hugging Face |
| Horizon-Labs/punctuation-restoration-small | no disponible | no disponible | Restauracion de puntuacion | Apache-2.0 | Hugging Face |
| oliverguhr/fullstop-punctuation-multilang-large (referencia del wrapper) | no disponible | no disponible | Restauracion de puntuacion | no disponible | Hugging Face |

La comparación más directa es con el checkpoint base de Horizon Labs, del que este modelo es una conversión de pesos: misma arquitectura, mismas etiquetas y mismo tokenizador, con la mitad de tamaño de descarga. Frente al modelo multilingüe grande de oliverguhr, que es el que suele usar por defecto el wrapper deepmultilingualpunctuation, no hay datos de rendimiento comparables en la información disponible.

## Limitaciones y advertencias

- Solo se ha verificado la paridad de signos terminales en un conjunto reducido de extractos; el resto de la cobertura lingüística del modelo base y el comportamiento de audio de extremo a extremo quedan fuera de la evaluación.
- No hay métricas publicadas de precisión, recall o F1, por lo que no se puede cuantificar la calidad frente al checkpoint original más allá de la paridad cualitativa reportada.
- Es un modelo de clasificación de tokens, no generativo: no corrige errores de reconocimiento, no reformula y no puede usarse para tareas de razonamiento o generación.
- Riesgo de errores en textos con estructuras atípicas (listas, código, nombres propios, siglas) donde la puntuación esperada no sigue los patrones del entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero se mantienen las atribuciones de datos de entrenamiento del modelo original (Earnings-21 y VoxPopuli entre las fuentes citadas).
- El runtime probado calcula en FP32 aunque los pesos se almacenen en FP16; no se garantiza que la inferencia en FP16 puro produzca exactamente las mismas salidas.
- No se especifican los idiomas soportados oficialmente en la ficha; la cobertura verificada es limitada a cinco idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/horizon-punctuation-small-fp16-storage
- Modelo base: https://huggingface.co/Horizon-Labs/punctuation-restoration-small/tree/23399c0377ed6202a3b8a79265087db6f92bafc8
- Wrapper deepmultilingualpunctuation: https://github.com/oliverguhr/deepmultilingualpunctuation
- Dataset Earnings-21: https://github.com/revdotcom/speech-datasets/tree/main/earnings21
- Dataset VoxPopuli: https://github.com/facebookresearch/voxpopuli
