# strangelab/horizon-punctuation-small-fp16-storage

## Resumen

`strangelab/horizon-punctuation-small-fp16-storage` es una conversión de solo pesos (weight-only) del checkpoint `Horizon-Labs/punctuation-restoration-small`, un modelo de etiquetado de tokens (token classification) basado en ModernBERT y orientado a la restauración de puntuación en transcripciones de ASR. Lo publica el usuario `strangelab` con licencia Apache 2.0 y mantiene la misma arquitectura, tokenizador y etiquetas que el modelo original, de modo que es un reemplazo directo en los wrappers estándar de Transformers.

El cambio principal es el almacenamiento de las matrices de pesos en FP16: el archivo de pesos pasa de 562,6 MB a 281,3 MB, aproximadamente la mitad. Según las mediciones del autor, el modelo conserva las marcas de puntuación final de oración del checkpoint original en 24 de 24 extractos de llamadas de resultados en inglés (Earnings-21) y en 64 de 64 extractos de VoxPopuli en alemán, francés, español e italiano.

Su relevancia práctica es de despliegue: reduce el coste de descarga y almacenamiento sin cambiar la interfaz de uso, algo útil en pipelines de transcripción y diarización que necesitan un modelo de puntuación ligero y multilingüe. El modelo tiene 140.643.846 parámetros y el repositorio ocupa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, token classification) |
| Parametros totales | 140.643.846 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en FP16; la inferencia por defecto se ejecuta en FP32 |
| Idiomas soportados | No disponible en metadatos; evaluado en inglés, alemán, francés, español e italiano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT configurado como tarea de token classification, con la etiqueta de pipeline `token-classification` y el tag `punctuation-restoration`. Hereda del checkpoint base `Horizon-Labs/punctuation-restoration-small` la arquitectura, el tokenizador y el conjunto de etiquetas; esta versión es una conversión de pesos que almacena las matrices en FP16, sin cambios en la estructura ni en la salida de etiquetas.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que las atribuciones de datos de entrenamiento y la licencia del modelo original siguen aplicándose, y referencia Earnings-21 y VoxPopuli como conjuntos empleados en la verificación. La innovación técnica destacable es la reducción a la mitad del tamaño de descarga de pesos manteniendo la paridad de puntuación final de oración con el checkpoint original.

## Capacidades

- Restauración de puntuación en transcripciones de ASR: inserta marcas de puntuación final de oración sobre texto sin puntuar.
- Etiquetado de tokens a nivel de secuencia mediante ModernBERT, con salida de etiquetas compatible con el modelo base.
- Uso multilingüe verificado en inglés, alemán, francés, español e italiano sobre extractos de VoxPopuli y Earnings-21.
- Compatibilidad directa con el wrapper `PunctuationModel` de `deepmultilingualpunctuation`.
- Integración en runners de diarización, como el runner paralelo de Whisper-diarization.
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión, audio, tool calling ni modo de pensamiento: es un modelo discriminativo de etiquetado.

## Casos de uso

- Puntuación de transcripciones ASR en producción: se aplica sobre la salida de un sistema de reconocimiento de voz para insertar marcas de fin de oración antes de entregar el texto al usuario o almacenarlo.
- Pipelines de diarización y transcripción con Whisper: se selecciona este ID en la llamada local a `PunctuationModel(model=...)` del runner paralelo para puntuar segmentos por hablante.
- Procesamiento de llamadas de resultados financieros en inglés: los extractos de Earnings-21 verificados muestran paridad con el modelo original en este dominio.
- Subtitulado y actas multilingües: la verificación en alemán, francés, español e italiano lo hace adecuado para transcripciones de VoxPopuli y contenidos parlamentarios o de dominio público.
- Despliegue con restricciones de ancho de banda o almacenamiento: al ocupar 281,3 MB de pesos frente a 562,6 MB del original, reduce el coste de descarga en entornos con muchos nodos o contenedores.
- Sustitución directa en sistemas existentes: al conservar tokenizador y etiquetas, se puede cambiar el checkpoint sin modificar el código de integración.
- Normalización de texto previa a indexación o búsqueda: mejora la legibilidad y la segmentación en oraciones de corpus transcritos antes de almacenarlos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) en el conjunto `strangelab-horizon-endings`, que mide la concordancia de puntuación final de oración con el checkpoint original:

| Metrica | Valor |
|---|---|
| Descarga de pesos (MB) | 281,3 |
| Descarga de pesos de referencia (MB) | 562,6 |
| Extractos de llamadas de resultados en inglés con marcas coincidentes | 24 / 24 |
| Extractos de VoxPopuli en alemán, francés, español e italiano con marcas coincidentes | 64 / 64 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, F1 de puntuación, etc.) en la información disponible. Las métricas anteriores miden paridad de texto con el modelo original, no calidad absoluta de puntuación.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6 GB en FP32 (140,6 M de parámetros) y aproximadamente 0,3 GB si se ejecuta en FP16; el autor indica que el runtime probado por defecto computa en FP32.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, y también en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: Transformers (`transformers==4.57.6`, `torch>=2.8`), wrapper `deepmultilingualpunctuation`, y endpoints compatibles según el tag `endpoints_compatible`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `strangelab/horizon-punctuation-small-fp16-storage` | 140,6 M | No disponible | Paridad con el original en 88/88 extractos (autor) | Apache 2.0 | Hugging Face, 66 descargas |
| `Horizon-Labs/punctuation-restoration-small` (original) | No disponible | No disponible | Referencia de paridad | Apache 2.0 | Hugging Face |
| Otros modelos de restauración de puntuación basados en `deepmultilingualpunctuation` | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al checkpoint original de Horizon Labs: misma arquitectura y etiquetas, con la mitad de tamaño de descarga de pesos y paridad declarada en las pruebas de puntuación final de oración.

## Limitaciones y advertencias

- La evaluación se limita a marcas de puntuación final de oración en 88 extractos; no cubre el resto de la cobertura lingüística del modelo original ni el comportamiento extremo a extremo sobre audio.
- Los resultados de benchmarks están marcados como no verificados por el autor.
- El runtime probado por defecto computa en FP32, por lo que la ventaja de FP16 es de almacenamiento y descarga, no necesariamente de velocidad de inferencia.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede insertar o omitir marcas de puntuación incorrectas en textos con estructura atípica.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial; se mantienen las atribuciones de datos de entrenamiento y el aviso del modelo original.
- En Whisper-diarization el checkpoint por defecto se fija en código, por lo que hay que seleccionar este ID explícitamente en la llamada local a `PunctuationModel(model=...)`.
- No se documentan longitudes máximas de contexto ni límites de idioma más allá de los evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/horizon-punctuation-small-fp16-storage
- Modelo base: https://huggingface.co/Horizon-Labs/punctuation-restoration-small/tree/23399c0377ed6202a3b8a79265087db6f92bafc8
- Medidas y limitaciones del autor: https://huggingface.co/strangelab/horizon-punctuation-small-fp16-storage/blob/4adbb1cbdba759b03e725140d2373c68e221efe5/README.md
- Librería `deepmultilingualpunctuation`: https://github.com/oliverguhr/deepmultilingualpunctuation.git
- Dataset Earnings-21: https://github.com/revdotcom/speech-datasets/tree/main/earnings21
- Dataset VoxPopuli: https://github.com/facebookresearch/voxpopuli
