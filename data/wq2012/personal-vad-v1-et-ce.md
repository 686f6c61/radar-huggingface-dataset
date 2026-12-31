# wq2012/personal-vad-v1-et-ce

## Resumen

Personal VAD v1-et-ce es un modelo de detección de actividad de voz personalizada (personal VAD) desarrollado por el usuario wq2012 como reproducción open source independiente de los artículos Personal VAD 1.0 (Ding et al., Odyssey 2020) y Personal VAD 2.0 (Ding et al., INTERSPEECH 2022). Resuelve un problema concreto: determinar no solo cuándo hay voz en una señal de audio, sino cuándo habla un locutor objetivo concreto, condicionando la decisión en un embedding de locutor (d-vector) de 256 dimensiones.

El modelo es muy ligero: 129.795 parámetros entrenables, con una arquitectura de LSTM de 2 capas (64 unidades) más una capa fully-connected de 64 dimensiones condicionada por el d-vector del locutor, entrenada con pérdida de entropía cruzada. Se distribuye en safetensors, Keras HDF5 y dos flatbuffers TFLite (FP32 y cuantizado a 8 bits), lo que lo hace apto para despliegue en dispositivo.

Su relevancia actual radica en que ofrece una alternativa autocontenida en TensorFlow/NumPy, sin dependencias de PyTorch, SpeechBrain ni JAX, con un extractor de embeddings de locutor propio (subespacio LDA+WCCN+PCA) entrenado sobre el benchmark multilingüe MLS de 8 idiomas, y con métricas de evaluación publicadas sobre 40 locutores no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de 2 capas (64 unidades) + FC de 64 dimensiones condicionada por d-vector de 256 dimensiones (backbone `lstm_v1`) |
| Parametros totales | 129.795 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio en streaming por fotogramas; ventana causal de 14 fotogramas / 140 ms para puntuaciones de locutor) |
| Tipos de cuantizacion | FP32 y cuantizacion dinamica de rango de 8 bits (TFLite) |
| Idiomas soportados | no disponible (entrenado sobre 8 idiomas de MLS: de, en, es, fr, it, nl, pl, pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, Keras HDF5, TFLite (FP32 y 8 bits), NPZ (subespacio de locutor) |

## Arquitectura y entrenamiento

El modelo sigue la formulación de Personal VAD: recibe características log-Mel de 100 dimensiones por fotograma y las procesa con un backbone LSTM de 2 capas y 64 unidades. La salida se condiciona mediante un modo de condicionamiento `et` (embedding-conditioned) con un vector de locutor de 256 dimensiones L2-normalizado, y se entrena con pérdida de entropía cruzada sobre etiquetas binarias de VAD por fotograma. El modelo forma parte de la librería `personal-vad` y se entrenó desde cero sobre el benchmark Multilingual LibriSpeech (MLS) de 8 idiomas, combinando los 7 idiomas no ingleses de `facebook/multilingual_librispeech` con LibriSpeech en inglés de OpenSLR 12.

El extractor de embeddings de locutor es propio y no neuronal: un subespacio abierto de 256 dimensiones (`OpenSetSpeakerSubspace`, serializado en `speaker_subspace.npz`) entrenado con LDA regularizado, normalización de covarianza intraclase (WCCN) y completado ortogonal PCA sobre los 98 locutores de entrenamiento (1.159 enunciados). Sobre 16 locutores de desarrollo no vistos alcanza un ROC-AUC de 0,9579, y sobre 40 locutores de test no vistos (480 enunciados en 8 idiomas) un ROC-AUC de 0,9449. El entrenamiento usa inicialización warm-start mediante proyecciones ridge lineales (`w_x_v1`, `w_x_v2`, `w_e_32`) y optimización Adam con `lr = 2.5e-3` durante 8 épocas sobre audio limpio y mezclas contrafactuales multiobjetivo sintéticas (MTR). Cada enunciado se recorta a 1,45 s con márgenes de 0,12 s de ruido de sala, y las etiquetas de referencia se calculan por umbralización de energía log-Mel en banda vocal y varianza espectral con suavizado morfológico.

## Capacidades

- Detección de actividad de voz (VAD) binaria por fotograma con condicionamiento de locutor.
- Personal VAD: identifica cuándo habla un locutor objetivo concreto frente a otros hablantes o ruido.
- Extracción de embeddings de locutor de 256 dimensiones mediante subespacio LDA+WCCN+PCA (ROC-AUC de 0,9449 en test no visto).
- Inferencia en streaming con estado (`state_in` -> `(probs, state_out)`) en los flatbuffers TFLite.
- Acepta d-vectors neuronales externos de 256 dimensiones L2-normalizados, además del extractor propio.
- Soporte multilingüe de facto: entrenado sobre 8 idiomas (alemán, inglés, español, francés, italiano, neerlandés, polaco y portugués).
- No soporta generación de texto, tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Detección de voz en asistentes de voz en dispositivo: el modelo TFLite cuantizado (265,37 KB) permite filtrar audio antes del reconocimiento de voz en móviles o dispositivos IoT, reduciendo consumo y falsos positivos de activación.
- Diarización ligera en reuniones: combinado con el subespacio de locutor, permite etiquetar qué segmentos pertenecen a un participante concreto en grabaciones multilingües de hasta 8 idiomas.
- Transcripción selectiva de un hablante: en pipelines de ASR, se usa para pasar solo los fotogramas del locutor objetivo, mejorando la precisión en entornos con múltiples voces.
- Segmentación de audio para datasets: preprocesado automático de corpus de voz para recortar regiones activas y etiquetar hablantes antes de entrenar otros modelos.
- Control de ruido y push-to-talk inteligente: activación de canales de micrófono solo cuando habla el usuario registrado, útil en auriculares y sistemas de conferencia.
- Verificación de presencia de locutor en llamadas: comprobar que la voz recibida corresponde al locutor esperado en sistemas de autenticación de baja exigencia.
- Evaluación de calidad de grabaciones: detectar silencios y actividad vocal para métricas de inteligibilidad o recorte automático en producción de pódcast.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| micro-mAP en conjunto de test concatenado | 0,8452 |
| Exactitud de fotograma global | 0,7672 |
| ROC-AUC de verificación de locutor (16 locutores dev no vistos) | 0,9579 |
| ROC-AUC de verificación de locutor (40 locutores test no vistos) | 0,9449 |
| Similitud coseno media positiva / negativa | 0,5424 / -0,0166 |

No se han publicado resultados comparativos frente a otros modelos de VAD personalizada en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en FP32 (pesos de 507,75 KB en safetensors y 630,22 KB en TFLite FP32); 265,37 KB en TFLite cuantizado a 8 bits.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer y en microcontroladores o dispositivos móviles con TFLite.
- Opciones de despliegue: TensorFlow Lite (incluido en Android/iOS), TensorFlow/Keras para el checkpoint HDF5, y carga directa de safetensors con la librería `personal-vad`.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (129.795 parámetros) y la ventana causal de 140 ms, es apto para streaming en tiempo real en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Personal VAD v1-et-ce (este) | 129.795 | streaming por fotogramas | VAD personalizada | Apache 2.0 | Hugging Face, TFLite |
| Silero VAD | no disponible | ventana de audio | VAD genérica | MIT (según versión) | GitHub, ONNX |
| WebRTC VAD | no disponible | fotogramas de 10/20/30 ms | VAD genérica | BSD | Integrado en WebRTC |
| Personal VAD original (Google) | 4,88 M (encoder de locutor) | no disponible | VAD personalizada | no disponible | No público |

La diferencia clave frente a Silero VAD y WebRTC VAD es que este modelo condiciona la detección en la identidad del locutor, algo que los VAD genéricos no hacen. Frente al Personal VAD original de Google, esta reproducción es totalmente abierta y autocontenida, aunque con un encoder de locutor no neuronal y métricas obtenidas sobre MLS en lugar de corpus propietarios.

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google; es una reproducción open source independiente.
- Las etiquetas de referencia se generan por umbralización de energía y varianza espectral, no por alineamiento forzado de ASR, lo que puede introducir diferencias respecto a las etiquetas del artículo original.
- El extractor de locutor es un subespacio lineal (LDA+WCCN+PCA), no una red neuronal; su rendimiento en condiciones de ruido severo o canal desconocido no está documentado.
- Entrenado con enunciados recortados a 1,45 s; el comportamiento en segmentos mucho más largos o con cambios de locutor dentro de la ventana no está evaluado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica (modelo discriminativo, no generativo).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías.
- Para producción: validar el umbral de decisión y el rendimiento con el extractor de locutor propio frente a d-vectors neuronales externos según el dominio de audio.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/personal-vad-v1-et-ce
- Paper Personal VAD 1.0: https://arxiv.org/abs/1908.04284
- Paper Personal VAD 2.0: https://arxiv.org/abs/2204.03793
- Librería personal-vad: https://github.com/wq2012/personal_vad
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
