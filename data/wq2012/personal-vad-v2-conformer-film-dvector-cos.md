# wq2012/personal-vad-v2-conformer-film-dvector-cos

## Resumen

Personal VAD 2.0 (variante E3) es un detector de actividad de voz personalizado (personal VAD) que determina, fotograma a fotograma, si la voz presente en una señal de audio pertenece a un hablante concreto (el "hablante objetivo") o a cualquier otro. Lo desarrolla el usuario `wq2012` como reproducción independiente y de código abierto de los artículos Personal VAD 1.0 (Ding et al., Odyssey 2020) y Personal VAD 2.0 (Ding et al., INTERSPEECH 2022), cuyos modelos originales se entrenaron con datos e infraestructura internos de Google.

El modelo combina un Conformer causal de 4 capas y 64 dimensiones con un pre-net de hablante de 2 capas y condicionamiento FiLM sobre un vector de hablante (`d-vector`) y una puntuación de similitud coseno. Con solo 1.091.267 parámetros entrenables, está pensado para despliegue en dispositivo: se distribuye en safetensors, Keras H5 y dos variantes TFLite (FP32 de 4,4 MB y cuantizada a 8 bits de 1,4 MB) con estado estacionario para streaming.

Su relevancia radica en que permite filtrar la voz de un usuario concreto en escenarios con múltiples hablantes (asistentes de voz, auriculares con cancelación de voz ajena, diarización ligera) sin necesidad de un verificador de hablante propietario, y con una licencia Apache 2.0 permisiva y un pipeline íntegramente en TensorFlow/NumPy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer causal apilable en streaming: 4 capas de Conformer de 64 dimensiones + pre-net de hablante de 2 capas + condicionamiento FiLM |
| Parametros totales | 1.091.267 entrenables (backbone `conformer`, modo `film_dvector_cos`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; ventana causal de 14 fotogramas (140 ms) para las puntuaciones de similitud fotograma a fotograma; las locuciones de entrenamiento/evaluación se recortan a 1,45 s con márgenes de 0,12 s |
| Tipos de cuantizacion | FP32 sin cuantizar y cuantización dinámica de rango de 8 bits en TFLite |
| Idiomas soportados | No disponibles en metadatos; el conjunto de entrenamiento cubre 8 idiomas (de, en, es, fr, it, nl, pl, pt) de Multilingual LibriSpeech + LibriSpeech |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (4,28 MB), `model.weights.h5`, `model_fp32.tflite` (4,39 MB), `model_quantized.tflite` (1,37 MB) |

## Arquitectura y entrenamiento

El modelo es un Conformer causal de 4 capas y 64 dimensiones diseñado para inferencia en streaming con estado (`state_in` -> `(probs, state_out)`). La entrada acústica `x_t` son energías de banco de filtros log-Mel de 100 dimensiones. El condicionamiento del hablante se aplica mediante FiLM sobre la combinación de un `d-vector` de 256 dimensiones (normalizado L2) y una puntuación de similitud coseno por fotograma, calculada con una ventana causal estricta de 14 fotogramas (140 ms). La pérdida de entrenamiento es entropía cruzada sobre etiquetas binarias de VAD.

Como los artículos originales usaban un codificador neuronal de hablante LSTM de 3 capas (4,88 M de parámetros) entrenado con pérdida GE2E sobre corpus propietarios, esta reproducción implementa su propio extractor de subespacio de hablante `OpenSetSpeakerSubspace` (no neuronal, 256-D, en `speaker_subspace.npz`, 472,8 KB). Este extractor calcula un resumen acústico causal multirresolución de 360 dimensiones (200-D de log-Mel de 40 bandas con media, desviación típica, desviaciones positivas/negativas y delta RMS; 160-D de log-Mel de 80 bandas con media y desviación típica) y lo proyecta mediante LDA regularizado, normalización de covarianza intraclase (WCCN) y completado ortogonal PCA ajustados sobre los 98 hablantes de entrenamiento (1.159 locuciones). El resultado se normaliza L2.

El entrenamiento se hizo desde cero sobre un benchmark MLS de 8 idiomas: 98 hablantes de entrenamiento (1.159 locuciones), 16 hablantes de desarrollo no vistos (192 locuciones) y 40 hablantes de test no vistos (480 locuciones). Se usa inicialización de calentamiento por subespacio lineal (`warm_start_speaker_conditioning()`) seguida de optimización Adam de extremo a extremo (`lr = 2,5e-3`, 8 épocas sobre audio limpio y aumentos contrafactuales MTR sintéticos, texto del README truncado). Las etiquetas de referencia se generan mediante umbralización de energía log-Mel en banda vocal y varianza espectral con suavizado morfológico de "hang-over", en lugar de alineamiento forzado de ASR.

## Capacidades

- Detección de actividad de voz personalizada: clasifica cada fotograma de audio como voz del hablante objetivo o voz de otro hablante/ruido.
- Condicionamiento abierto por vector de hablante: acepta cualquier `d-vector` neuronal externo de 256-D normalizado L2, además de su propio extractor de subespacio.
- Inferencia en streaming con estado: los grafos TFLite exponen `state_out` para procesar audio por bloques sin reprocesar el histórico.
- Operación causal estricta: válida para pipelines de baja latencia (asistentes en tiempo real, wake-word, grabación selectiva).
- Extracción de similitud coseno fotograma a fotograma (`s_t`) para análisis fino de cambios de hablante.
- Verificación de hablante en conjunto abierto mediante `speaker_subspace.npz`; ROC-AUC de 0,9579 en 16 hablantes de desarrollo y 0,9449 en 40 hablantes de test.
- Sin dependencias de PyTorch, SpeechBrain ni JAX: implementación íntegra en TensorFlow/NumPy.
- No soporta generación de texto ni tool calling: es un clasificador acústico, no un modelo de lenguaje.

## Casos de uso

- Asistente de voz multiusuario en dispositivos compartidos: el modelo filtra la voz de terceros antes de activar el reconocimiento automático de habla, usando el vector del propietario como condición y la ventana causal de 140 ms para mantener latencia de activación mínima.
- Auriculares y equipos de conferencia con cancelación selectiva: distinguir la voz del usuario frente a voces de fondo permite atenuar o descartar segmentos que no pertenecen al portador antes de aplicar supresión de ruido.
- Grabación selectiva ("solo graba cuando hablo yo"): un grabador de notas personales puede segmentar audio y marcar únicamente los instantes del hablante objetivo, aprovechando la salida de probabilidad por fotograma y los 1,37 MB del TFLite cuantizado en móvil.
- Transcripción con diarización ligera: al obtener tramos de voz propia frente a voz ajena, el sistema puede enrutar cada segmento a modelo o backend distinto y reducir costes de reconocimiento.
- Preprocesado de datasets de ASR: filtrar locuciones o fotogramas no pertenecientes al hablante diana en corpus de grabaciones personales de larga duración antes de entrenar o evaluar ASR.
- Control de acceso o verificación complementaria: el extractor de subespacio alcanza ROC-AUC de 0,9449 en 40 hablantes no vistos, útil como señal adicional (no suficiente por sí sola) en autenticación de voz en conjunto abierto.
- Segmentación de reuniones grabadas: al conocer el vector de cada participante, se ejecutan instancias del modelo por hablante y se obtiene un mapa de quién habla cuándo sin un diarizador completo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| micro-mAP en conjunto de test concatenado (40 hablantes no vistos) | 0,8830 |
| Precisión global por fotograma en test | 0,7901 |
| ROC-AUC de verificación de hablante (`speaker_subspace.npz`), 16 hablantes de desarrollo | 0,9579 |
| ROC-AUC de verificación de hablante (`speaker_subspace.npz`), 40 hablantes de test | 0,9449 |
| Similitud coseno media positiva / negativa en test | 0,5424 / -0,0166 |

No se han publicado resultados de benchmarks frente a modelos externos (DLM, Silero VAD, WebRTC VAD u otros) en la información disponible; las métricas anteriores se reportan con intervalos de confianza bootstrap del 95 % agrupados por locución en `evaluation_metrics.json`.

## Requisitos de hardware

- Inferencia en CPU: viable por tamaño; los grafos TFLite (1,37 MB cuantizado, 4,39 MB FP32) están diseñados para ejecutarse en tiempo real en móviles y SBCs.
- VRAM estimada: inferior a 50 MB en cualquiera de los formatos, incluyendo buffers de estado; no requiere GPU.
- GPU recomendadas: ninguna imprescindible; cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutar inferencia por lotes para procesado offline de corpus.
- Cabe en cualquier GPU de consumo e incluso en CPU de gama baja.
- Opciones de despliegue: TensorFlow Lite (runtime de intérprete con estado), TensorFlow/Keras para carga de `model.weights.h5`, `safetensors` para carga de pesos, y la librería `personal-vad` del autor (`personal_vad.ModelConfig`, `PersonalVadModel`, `PersonalVadInferenceEngine`). No hay integración oficial con vLLM, llama.cpp, Ollama ni TGI, por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. La ventana causal de 14 fotogramas (140 ms) fija un mínimo estructural de latencia de puntuación.

## Comparativa con modelos similares

| Modelo | Naturaaleza | Parametros | Condicionamiento de hablante | Licencia | Formato |
|---|---|---|---|---|---|
| Personal VAD 2.0 (este modelo, `wq2012`) | VAD personalizado, Conformer causal + FiLM | 1,09 M | d-vector 256-D + coseno | Apache 2.0 | safetensors, H5, TFLite FP32/8-bit |
| Personal VAD 1.0 (Ding et al., 2020) | VAD personalizado, red neuronal con embedding de hablante | No disponible en la información | embedding de hablante | No disponible (artículo) | Pesos no públicos en la información |
| Personal VAD 2.0 (Ding et al., INTERSPEECH 2022) | VAD personalizado con mejoras de arquitectura | No disponible en la información | embedding de hablante | No disponible (artículo) | Pesos no públicos en la información |
| VAD genéricos (p. ej. Silero VAD, WebRTC VAD) | VAD no personalizado | No disponible en la información | Ninguno (no distinguen hablante) | Varía | Varía |

La diferencia clave frente a los VAD genéricos es la condición de hablante: los VAD genéricos detectan voz humana sin identificar locutor, mientras que este modelo requiere un vector de hablante para separar la voz del objetivo de las voces ajenas.

## Limitaciones y advertencias

- El autor declara explícitamente que no es un producto oficialmente soportado por Google; se trata de una reproducción independiente.
- No es un verificador de hablante completo: la Métrica ROC-AUC de 0,9449 se obtuvo en un conjunto pequeño (40 hablantes, 480 locuciones) y con extractor de subespacio propio, no con un encoder neuronal entrenado con GE2E; no debe usarse como control de acceso único.
- La extracción de características de hablante (`speaker_subspace.npz`) se ajustó con LDA/WCCN/PCA sobre solo 98 hablantes de entrenamiento; puede degradarse en dominio distinto (canal telefónico, micrófonos lejanos, acentos fuera de MLS).
- Las etiquetas de referencia se generan por umbralización energética y no por alineamiento forzado de ASR, por lo que la exactitud de los límites de fotograma puede ser inferior a la de modelos entrenados con etiquetas de ASR.
- El README está truncado en la descripción del entrenamiento, por lo que no se detallan la composición completa del dataset sintético MTR ni el número de épocas finales; los datos de entrenamiento son limitados en escala.
- Los idiomas soportados no están declarados en los metadatos; el entrenamiento cubre 8 idiomas de MLS, pero el rendimiento por idioma no se reporta desglosado.
- El modelo no genera texto ni razona; el riesgo de alucinación en el sentido habitual de modelos de lenguaje no aplica, pero sí existe riesgo de falsos positivos/negativos en la detección de voz (precisión global de 0,7901 por fotograma).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de cambios; no hay cláusulas adicionales conocidas.
- El repositorio es muy reciente (creado en octubre de 2026) y con cero "likes"; la adopción comunitaria es baja, por lo que la disponibilidad de soporte y mantenimiento no está garantizada.

## Enlaces

- [Hugging Face](https://huggingface.co/wq2012/personal-vad-v2-conformer-film-dvector-cos)
- [Personal VAD 1.0 (arXiv:1908.04284)](https://arxiv.org/abs/1908.04284)
- [Personal VAD 2.0 (arXiv:2204.03793)](https://arxiv.org/abs/2204.03793)
- [Repositorio `personal-vad`](https://github.com/wq2012/personal_vad)
- [Multilingual LibriSpeech (facebook/multilingual_librispeech)](https://huggingface.co/datasets/facebook/multilingual_librispeech)
