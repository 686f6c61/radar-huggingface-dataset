# wq2012/personal-vad-v1-set-ce

## Resumen

Personal VAD 1.0 SET-CE (`wq2012/personal-vad-v1-set-ce`) es un modelo de detección de actividad de voz personalizada (personal VAD) que determina, fotograma a fotograma, si la voz presente en una señal de audio pertenece a un hablante objetivo concreto, en lugar de limitarse a detectar voz genérica. Lo desarrolla el usuario `wq2012` como reproducción open source independiente de los artículos Personal VAD 1.0 (Ding et al., Odyssey 2020) y Personal VAD 2.0 (Ding et al., INTERSPEECH 2022), entrenada desde cero con la librería `personal-vad` sobre el benchmark Multilingual LibriSpeech (MLS) en ocho idiomas.

El modelo es muy pequeño: 130.051 parámetros entrenables, con una arquitectura de LSTM de 2 capas (64 unidades) más una capa fully-connected de 64 dimensiones condicionada mediante un d-vector del hablante y una similitud coseno a nivel de fotograma. Se distribuye en safetensors (508,75 KB), Keras HDF5, TFLite en FP32 (631,30 KB) y TFLite cuantizado a 8 bits (265,70 KB), lo que lo hace apto para despliegue en dispositivo.

Su relevancia actual radica en que cubre una carencia habitual en pipelines de ASR y diarización: filtrar la voz de un hablante concreto (por ejemplo, en grabaciones multiparte o entornos con ruido de fondo) con un coste computacional mínimo y sin dependencias de PyTorch, SpeechBrain o JAX. El modelo logra un micro-mAP de 0,8858 en el conjunto de test concatenado de 40 hablantes no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de 2 capas (64 unidades) + capa FC de 64 dimensiones, condicionada por d-vector y similitud coseno por fotograma (backbone `lstm_v1`) |
| Parametros totales | 130.051 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio en streaming por fotogramas; ventana causal de 14 fotogramas / 140 ms para las puntuaciones de similitud) |
| Tipos de cuantizacion | FP32 y cuantizacion dinamica de rango de 8 bits (TFLite) |
| Idiomas soportados | Entrenado sobre 8 idiomas de MLS: aleman, ingles, espanol, frances, italiano, neerlandes, polaco y portugues |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, Keras HDF5, TFLite (FP32 y 8 bits) |

## Arquitectura y entrenamiento

La red es un modelo secuencial estadoful pensado para streaming: recibe características log-Mel por fotograma y mantiene un estado interno (`state_in` -> `(probs, state_out)` en las variantes TFLite). La condicionacion del hablante se realiza en modo SET (score and embedding conditioned), es decir, combinando el embedding del hablante objetivo (d-vector de 256 dimensiones, normalizado L2) con la similitud coseno a nivel de fotograma entre la representación acústica y dicho embedding. La función de pérdida es entropía cruzada.

El entrenamiento se hizo desde cero con la librería `personal-vad` sobre el benchmark MLS de 8 idiomas, con 98 hablantes de entrenamiento (1.159 enunciados), 16 hablantes de desarrollo (192 enunciados) y 40 hablantes de test no vistos (480 enunciados). Cada enunciado se recorta a un máximo de 1,45 s con márgenes de 0,12 s de tono de sala, y las etiquetas binarias de referencia se generan mediante umbralización de energía log-Mel en banda vocal y varianza espectral con suavizado morfológico hang-over, en lugar de alineamiento forzado de ASR. La optimización usa Adam con `lr = 2.5e-3` durante 8 épocas sobre mezclas limpias y contrafactuales sintéticas MTR multi-objetivo, con inicialización warm-start de las capas de condicionación mediante proyecciones ridge lineales calculadas solo con el split de entrenamiento.

Como el extractor de d-vector original de Google (red LSTM de 3 capas, 4,88 M de parámetros, entrenada con pérdida GE2E) no es público, el autor entrenó un extractor no neuronal de subespacio de hablante de 256 dimensiones (`OpenSetSpeakerSubspace`, 472,8 KB), basado en resumen acústico causal multi-resolución de 360 dimensiones seguido de LDA regularizado, normalización de covarianza intraclase (WCCN) y PCA ortogonal. Este extractor alcanza un ROC-AUC de verificación de hablante de 0,9579 en los 16 hablantes de desarrollo no vistos y de 0,9449 en los 40 hablantes de test.

## Capacidades

- Detección de actividad de voz personalizada: distingue la voz del hablante objetivo de otras voces y de ruido, fotograma a fotograma.
- Condicionación por hablante: acepta un d-vector de 256 dimensiones normalizado L2, ya sea el extractor incluido (`speaker_subspace.npz`) o cualquier d-vector neuronal externo de 256 dimensiones.
- Inferencia en streaming con estado: las variantes TFLite mantienen estado entre llamadas, aptas para procesamiento en tiempo real.
- Multilingüe: entrenado y evaluado en 8 idiomas (de, en, es, fr, it, nl, pl, pt).
- Despliegue en dispositivo: la versión cuantizada a 8 bits ocupa 265,70 KB.
- No soporta generación de texto, razonamiento, código, visión, tool calling ni agentes; es un clasificador binario de voz personalizada.

## Casos de uso

- Filtrado de voz en reuniones multiparte: dado un d-vector del hablante objetivo, el modelo marca qué fotogramas le pertenecen, permitiendo aislar su intervención antes de pasarla a un ASR o a un sistema de actas.
- Preprocesado para ASR en entornos ruidosos: al eliminar segmentos que no son del hablante objetivo, se reduce el coste de transcripción y se evita que el ASR transcriba conversaciones ajenas.
- Asistentes de voz en dispositivo: la variante TFLite de 8 bits (265,70 KB) cabe en microcontroladores o móviles y permite activar la captura solo cuando habla el usuario registrado.
- Diarización asistida: combinado con un diarizador genérico, refina la asignación de segmentos a un hablante concreto en grabaciones de larga duración.
- Detección de presencia de un locutor en llamadas: en un sistema de telefonía, verificar si el hablante registrado sigue en la línea o ha cedido la palabra.
- Evaluación de calidad de grabaciones: medir la proporción de voz del hablante objetivo en un corpus para descartar muestras contaminadas por otras voces.
- Sistemas de vigilancia con consentimiento: activar la grabación únicamente cuando habla una persona autorizada, reduciendo el almacenamiento de audio ajeno.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| micro-mAP en test concatenado (40 hablantes no vistos) | 0,8858 |
| Exactitud media por fotograma (overall frame accuracy) | 0,8048 |
| ROC-AUC de verificación de hablante (16 hablantes de desarrollo) | 0,9579 |
| ROC-AUC de verificación de hablante (40 hablantes de test) | 0,9449 |
| Similitud coseno media positiva / negativa (test) | 0,5424 / -0,0166 |

No se han publicado resultados comparativos frente a otros modelos de personal VAD en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB en FP32 (508,75 KB de pesos safetensors más buffers de estado); la versión TFLite cuantizada ocupa 265,70 KB.
- GPU recomendadas: no requiere GPU; funciona en CPU sin problema. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer y en dispositivos móviles o embebidos mediante TFLite.
- Opciones de despliegue: TensorFlow/Keras (HDF5 o safetensors con la librería `personal-vad`), TensorFlow Lite (FP32 o cuantizado de 8 bits) para Android, iOS y microcontroladores. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo y la ventana causal de 140 ms, se espera latencia muy baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/personal-vad-v1-set-ce` | 130.051 | Streaming por fotogramas (ventana causal de 140 ms) | micro-mAP 0,8858; ROC-AUC de hablante 0,9449 | Apache 2.0 | Hugging Face, safetensors, HDF5, TFLite |
| Personal VAD 1.0 original (Ding et al., 2020) | No disponible (extractor GE2E de 4,88 M) | No disponible | No disponible en la información proporcionada | No disponible (interno de Google) | No público |
| Personal VAD 2.0 original (Ding et al., 2022) | No disponible | No disponible | No disponible en la información proporcionada | No disponible (interno de Google) | No público |
| Silero VAD | No disponible | No aplica (VAD genérico, sin condicionación por hablante) | No disponible en la información proporcionada | No disponible en la información proporcionada | Público, pero no es personal VAD |

Los dos artículos originales de Personal VAD no son reproducibles públicamente porque dependen de datos y extractores internos de Google; esta reproducción es, según la model card, la única implementación abierta conocida de la arquitectura. Silero VAD resuelve un problema distinto (detección de voz genérica sin identificar al hablante), por lo que la comparación es solo orientativa.

## Limitaciones y advertencias

- El modelo no es un producto oficialmente soportado por Google; es una reproducción independiente.
- El extractor de d-vector incluido es no neuronal y se entrenó solo con 98 hablantes de MLS; su capacidad de generalización a voces fuera de ese dominio (micrófonos, acentos, condiciones acústicas distintas) no está documentada.
- Las etiquetas de referencia se generaron con umbralización de energía y varianza espectral, no con alineamiento forzado de ASR, lo que introduce ruido en las etiquetas y puede sesgar el rendimiento en condiciones distintas a las de entrenamiento.
- Los enunciados de entrenamiento y evaluación se recortan a 1,45 s; el comportamiento en grabaciones muy largas o con cambios frecuentes de hablante no está evaluado.
- Riesgo de confusión entre hablantes con timbre similar: la similitud coseno media positiva en test es 0,5424, con solapamiento respecto a la negativa (-0,0166).
- El modelo solo produce probabilidades de voz personalizada; no transcribe, no identifica el contenido y no genera texto.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en productos derivados.
- No se han publicado datos de sesgo por idioma, género o edad; el entrenamiento multilingüe no garantiza rendimiento uniforme entre los 8 idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/personal-vad-v1-set-ce
- Repositorio de la librería: https://github.com/wq2012/personal_vad
- Artículo Personal VAD 1.0: https://arxiv.org/abs/1908.04284
- Artículo Personal VAD 2.0: https://arxiv.org/abs/2204.03793
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
