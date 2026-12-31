# wq2012/personal-vad-v2-conformer-unified

## Resumen

Personal VAD 2.0 (variante E5 Unified) es un detector de actividad de voz personalizado (personal VAD) desarrollado por el usuario wq2012 como reproducción independiente y de código abierto de los artículos Personal VAD 1.0 (Ding et al., Odyssey 2020) y Personal VAD 2.0 (Ding et al., INTERSPEECH 2022). La tarea que resuelve no es la detección de voz genérica, sino la detección de voz objetivo condicionada por hablante: decidir, fotograma a fotograma, si la voz presente pertenece a un hablante de interés, a un hablante no objetivo o si no hay voz. Incluye un modo "enrolled" (con d-vector del hablante) y un modo "enrollment-less" (sin inscribir), de ahí el calificativo "unified".

El modelo es un Conformer causal en streaming de 4 capas y dimensión 64, con una red previa de hablante y acondicionamiento mediante FiLM sobre puntuaciones coseno de d-vector, entrenado con entropía cruzada y el Algoritmo 1 del artículo. Es un modelo muy pequeño: 1.091.267 parámetros entrenables, con checkpoint safetensors de 4278,78 KB y flatbuffers TFLite de 4391,39 KB en FP32 y 1367,07 KB en 8 bits dinámicos. Es relevante porque demuestra que la tarea de personal VAD se puede reproducir de forma autocontenida en TensorFlow/NumPy sobre un benchmark abierto multilingüe de 8 idiomas (Multilingual LibriSpeech) y desplegar en dispositivo, sin depender de codificadores de hablante propietarios.

El modelo se publica bajo licencia Apache 2.0 y su uso previsto es el streaming causal de audio: filtrado de voz del locutor, diarización asistida y activación de asistentes solo cuando habla el usuario autorizado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer causal en streaming de 4 capas (64-d) con Speaker Pre-Net y acondicionamiento FiLM (`film_dvector_cos`) |
| Parametros totales | 1.091.267 parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; ventana causal de 14 fotogramas (140 ms) para los scores de hablante; las utterances de entrenamiento/evaluación se recortan a 1,45 s con márgenes de 0,12 s |
| Tipos de cuantizacion | FP32 (TFLite sin cuantizar) y cuantización dinámica de rango 8 bits (TFLite) |
| Idiomas soportados | 8 idiomas en entrenamiento: alemán, inglés, español, francés, italiano, neerlandés, polaco y portugués (MLS + LibriSpeech vía OpenSLR 12) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), Keras HDF5 (`model.weights.h5`), TFLite FP32 estadoful (`model_fp32.tflite`), TFLite 8-bit (`model_quantized.tflite`), NPZ (`speaker_subspace.npz`) |

Datos adicionales de empaquetado: `model_config.json` serializa el `personal_vad.ModelConfig`; el repositorio ocupa 0.0 GB; el extractor de subespacio de hablante ocupa 472,8 KB con 256 dimensiones de rango completo.

## Arquitectura y entrenamiento

El núcleo es un Conformer causal de 4 capas con dimensión 64, orientado a inferencia en streaming: las capas de atención y convolución respetan la causalidad para emitir estados continuos. La entrada acústica `x_t` son energías log-Mel puras. Sobre esa secuencia actúa una Speaker Pre-Net y un acondicionamiento FiLM alimentado con la puntuación coseno entre el embedding de hablante extraído y el embedding objetivo (`film_dvector_cos`). La pérdida es entropía cruzada (clasificación por fotograma en tres clases: hablante objetivo, hablante no objetivo y silencio/ruido) y el entrenamiento sigue el Algoritmo 1 del artículo de Personal VAD 2.0 con `p_0 = 0.20`. El entrenamiento se realizó desde cero con la librería `personal-vad` de wq2012, con Adam (`lr = 2.5e-3`, 8 épocas) sobre mezclas limpias más mezclas contrafactuales multiobjetivo sintéticas MTR. Para converger sin un codificador neuronal preentrenado se aplicó un inicializado en caliente (`warm_start_speaker_conditioning()`) de las capas de acondicionamiento con proyecciones ridge lineales calculadas solo sobre el conjunto de entrenamiento (`w_x_v1`, `w_x_v2`, `w_e_32` guardadas en `speaker_subspace.npz`).

Una innovación destacable es el extractor de embeddings de hablante: en lugar del codificador LSTM de 3 capas y 4,88 M de parámetros de Google entrenado con pérdida GE2E sobre corpus propietarios, el autor entrena un subespacio abierto no neuronal de 256 dimensiones (`OpenSetSpeakerSubspace`) sobre los 98 hablantes de entrenamiento (1.159 utterances). El pipeline es: resumen acústico causal multiconsulta de 360 dimensiones (40 log-Mel con media, desviación estándar, desviación positiva, desviación negativa y delta de RMS = 200 dimensiones, concatenado con 80 log-Mel con media y desviación estándar = 160 dimensiones) y proyección 256-d con LDA regularizado, normalización de covarianza intraclase (WCCN) y completado PCA ortogonal, más un desplazamiento fijo en el cono positivo de la coordenada 255 y normalización L2. Los usuarios pueden pasar cualquier d-vector neuronal externo de 256 dimensiones normalizado en L2. Las etiquetas de referencia binarias de VAD por fotograma se generaron sobre el audio limpio con umbralización de energía log-Mel de banda vocal y varianza espectral, con suavizado morfológico de hang-over, en lugar de alineamiento forzado propietario. El conjunto de entrenamiento/evaluación es el benchmark MLS de 8 idiomas (los 7 idiomas no ingleses de `facebook/multilingual_librispeech` más inglés de OpenSLR 12), con 16 hablantes de desarrollo y 40 hablantes de test no vistos (480 utterances).

## Capacidades

- Detección de actividad de voz condicionada por hablante: clasificación por fotograma en hablante objetivo, hablante no objetivo y no voz, en modo causal apto para streaming.
- Modo dual "unified": funciona con inscripción de hablante (enrolled, aportando un embedding) y sin inscripción (enrollment-less).
- Extracción de embeddings de hablante de 256 dimensiones normalizados en L2 mediante el subespacio abierto incluido, sin dependencias de PyTorch, SpeechBrain ni JAX.
- Verificación de hablante de conjunto abierto con el subespacio: ROC-AUC de 0,9579 en 16 hablantes de desarrollo (192 utterances) y ROC-AUC de 0,9449 en 40 hablantes de test no vistos (480 utterances en 8 idiomas), con similitud coseno media positiva de 0,5424 frente a negativa de -0,0166.
- Acepta d-vectors externos de 256 dimensiones normalizados en L2, además del extractor propio.
- Solo tareas de audio/VAD: no incluye generación de texto, razonamiento, código, visión, tool calling ni agentes multi-paso.
- Soporte multidioma en los 8 idiomas del benchmark (alemán, inglés, español, francés, italiano, neerlandés, polaco, portugués).
- Salidas compatibles con despliegue en dispositivo mediante flatbuffers TFLite estadoful (`state_in` -> `(probs, state_out)`).

## Casos de uso

- Activación por voz de un asistente personalizado: el modelo decide fotograma a fotograma si la voz es la del propietario inscrito, de modo que ruido de fondo, medios audiovisuales o conversaciones ajenas no disparan el asistente. El modo causal en streaming y el tamaño de 1,09 M de parámetros lo hacen viable en el propio dispositivo.
- Gate de captura en aplicaciones de transcripción o notas de voz: se usa el resultado del VAD personalizado para activar o pausar el ASR solo cuando habla el usuario objetivo, ahorrando cómputo y reduciendo falsos segmentos; la ventana causal de 14 fotogramas (140 ms) da decisiones con latencia baja.
- Filtrado de voz en llamadas y reuniones multiparte: en escenarios con varios hablantes, el modelo etiqueta por fotograma las segmentos del hablante de interés frente al resto y permite extraer solo su audio para transmisión o grabación.
- Diarización asistida y refinado de segmentos: los cambios entre clase objetivo y no objetivo por fotograma sirven como pistas para asignar segmentos a hablantes cuando se combina con verificación de hablante mediante el subespacio LDA+WCCN+PCA.
- Aplicaciones de accesibilidad o control por voz con autorización por locutor: el dispositivo abre la captura cuando el usuario inscrito habla y la cierra cuando habla otra persona, con verificación continua (no solo en la primera frase) gracias al scoring por fotograma.
- Preprocesado de datasets de audio multilingüe: usar el modelo para generar segmentos de voz personalizados en los 8 idiomas del benchmark, o como filtro previo a corpus de entrenamiento de ASR/verificación de hablante.
- Despliegue en dispositivos con restricciones de memoria: la versión TFLite cuantizada de 8 bits dinámicos (1367,07 KB) permite integrar el módulo en móviles, auriculares o hardware embebido con TensorFlow Lite.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| micro-mAP (test concatenado) | 0,7850 | 40 hablantes no vistos (480 utterances, 8 idiomas) |
| Precisión de fotograma global | 0,7017 | 40 hablantes no vistos |
| ROC-AUC verificación de hablante (subespacio) | 0,9579 | 16 hablantes de desarrollo (192 utterances) |
| ROC-AUC verificación de hablante (subespacio) | 0,9449 | 40 hablantes de test no vistos |
| Similitud coseno media positiva / negativa | 0,5424 / -0,0166 | 40 hablantes de test no vistos |

Métricas declaradas en los metadatos del modelo: `average_precision` y `roc_auc`. El autor proporciona intervalos de confianza bootstrap del 95 % agrupados por utterance en `evaluation_metrics.json`, aunque los valores concretos de esos intervalos no aparecen en la información proporcionada. No constan resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida dado el tamaño de los pesos; el checkpoint safetensors ocupa 4278,78 KB en FP32 y el TFLite cuantizado 1367,07 KB, por lo que cabe en CPU sin GPU.
- GPU recomendadas: no se especifica ninguna; por tamaño, cualquier CPU moderna (x86/ARM) y cualquier GPU discreta o integrada es suficiente. No está indicada compatibilidad específica con A100, H100 ni RTX 4090, y es innecesaria.
- Cabe en GPU de consumo: sí, con margen holgado; el modelo no está destinado a GPU sino a ejecución en dispositivo.
- Opciones de despliegue: TensorFlow Lite (flatbuffers estadoful FP32 y 8-bit) para inferencia en dispositivo o móvil; Keras/TensorFlow con `model.weights.h5` o safetensors junto con la librería `personal-vad`; implementación NumPy pura para el extractor de subespacio. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada. La ventana causal de 14 fotogramas (140 ms) para scores de hablante ofrece una cota superior de latencia de decisión de 140 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wq2012/personal-vad-v2-conformer-unified (este) | 1.091.267 entrenables | Causal en streaming; ventana de 14 fotogramas (140 ms) para scores de hablante | Conformer causal + FiLM con d-vector, modo enrolled y enrollment-less | Apache 2.0 | Hugging Face (`wq2012/personal-vad-v2-conformer-unified`) |
| Personal VAD 1.0 (Ding et al., Odyssey 2020) | no disponible | no disponible | Detección de voz objetivo basada en bi-LSTM con embedding de hablante | no disponible | solo artículo (reproducción open source en `wq2012/personal_vad`) |
| Personal VAD 2.0 (Ding et al., INTERSPEECH 2022) | no disponible | no disponible | Personal VAD v2 con clasificación de hablante objetivo/no objetivo/nono voz | no disponible | solo artículo; este modelo es su reproducción abierta |
| VAD genérico tipo Silero VAD | no disponible | típicamente chunks de decenas de ms | VAD binario sin condicionamiento por hablante | MIT (según información pública del proyecto, no en la información proporcionada) | Repositorio abierto |

Nota: no hay datos de parametrización ni de rendimiento de los modelos comparados en la información proporcionada, salvo el número de parámetros de la arquitectura LSTM de verificación de hablante mencionada por el autor (4,88 M en el original de Google, sustituida aquí por el subespacio de 256-d).

## Limitaciones y advertencias

- Es una reproducción independiente de código abierto, no un producto oficial de Google: la propia model card lo declara ("This is not an officially supported Google product"). Los resultados no son directamente comparables con los de los artículos originales, que usaron conjuntos de datos e infraestructura internos.
- Sesgos conocidos: el entrenamiento se limita a 8 idiomas y a 98 hablantes de entrenamiento; el rendimiento en otros idiomas, acentos o condiciones acústicas (reverberación, ruido de fondo fuerte) puede degradarse y no está medido.
- Riesgo de alucinación y errores de etiquetado: las etiquetas de referencia del VAD se generaron con reglas de energía y varianza espectral sobre el audio limpio, sin alineamiento forzado, por lo que hay imprecisión intrínseca en las etiquetas y en la evaluación. La precisión de fotograma global de 0,7017 en el test indica un margen de error notable.
- Limitaciones de contexto y alcance: funciona a partir de utterances recortadas a 1,45 s con márgenes de 0,12 s durante entrenamiento y evaluación; no se documenta el comportamiento con audio continuo muy largo ni con hablantes fuera de la distribución.
- El modo enrollment-less no exige inscripción, pero la precisión de la verificación de hablante fuera de los hablantes vistos es limitada (ROC-AUC 0,9449, no 1,0), por lo que conviene usar un umbral conservador en producción.
- La verificación de hablante se basa en un subespacio lineal sobre log-Mel, no en un codificador neuronal; su capacidad de discriminación puede ser inferior a la de codificadores profundos con hablantes y dominios más variados.
- Restricciones de licencia: Apache 2.0, con uso comercial permitido; aun así, véase que el modelo es una reproducción no oficial y el autor pide transparencia sobre las diferencias con los artículos originales.
- Los límites de contexto en tokens no aplican, pero no hay un tamaño de ventana máximo documentado para el modo enrolled a largo plazo.
- En producción, el cálculo de scores por fotograma puede introducir retardos de hasta 140 ms si se usa la ventana causal completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/personal-vad-v2-conformer-unified
- Artículo Personal VAD 1.0 (Ding et al., Odyssey 2020): https://arxiv.org/abs/1908.04284
- Artículo Personal VAD 2.0 (Ding et al., INTERSPEECH 2022): https://arxiv.org/abs/2204.03793
- Librería de reproducción: https://github.com/wq2012/personal_vad
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- LibriSpeech (OpenSLR 12): https://www.openslr.org/12
