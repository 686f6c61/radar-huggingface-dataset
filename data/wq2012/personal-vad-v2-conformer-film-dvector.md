# wq2012/personal-vad-v2-conformer-film-dvector

## Resumen

Personal VAD 2.0 (variante E1) es un detector de actividad de voz (VAD) personalizado: dado el flujo de audio y un vector de identidad de hablante (d-vector) de referencia, decide cuadro a cuadro si el audio corresponde al hablante objetivo, a otro hablante o a silencio. Lo desarrolla el usuario wq2012 como reproducción open source independiente de los artículos Personal VAD 1.0 (Ding et al., Odyssey 2020) y Personal VAD 2.0 (Ding et al., INTERSPEECH 2022), que originalmente dependian de datos y redes internas de Google.

El modelo combina un Conformer causal de 4 capas y dimensión 64 con modulación FiLM condicionada por el d-vector objetivo, y tiene apenas 716.419 parámetros entrenables, lo que lo hace apto para despliegue en dispositivo mediante TFLite en estado de streaming. Se entrena desde cero sobre un benchmark multilingüe de 8 idiomas derivado de Multilingual LibriSpeech (MLS) más LibriSpeech en inglés.

Su relevancia actual está en que ofrece una alternativa completamente abierta (licencia Apache 2.0, pesos safetensors y TFLite, evaluación reproducible con 40 hablantes de test no vistos) a los VAD personales propietarios que se usan en diarización, activación por voz y filtrado de audio en escenarios con varios hablantes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer causal de 4 capas y 64 dimensiones con modulación FiLM sobre d-vector objetivo |
| Parametros totales | 716.419 (parámetros entrenables) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; procesamiento por tramas con ventana acústica causal de 14 tramas (140 ms) para las puntuaciones de hablante |
| Tipos de cuantizacion | FP32 y cuantización dinámica de rango de 8 bits (TFLite) |
| Idiomas soportados | 8 idiomas en el benchmark de entrenamiento: alemán, inglés, español, francés, italiano, neerlandés, polaco y portugués (la model card no declara lista de idiomas oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, Keras HDF5 (`model.weights.h5`), TFLite FP32 y TFLite 8 bits |

## Arquitectura y entrenamiento

El modelo es un Conformer causal en modo streaming de 4 capas y 64 dimensiones que recibe como entrada energías de filtro log-Mel puras (100% log-Mel filterbank energies). La condición de hablante se inyecta mediante Feature-wise Linear Modulation (FiLM) sobre un d-vector objetivo, con función de pérdida de entropía cruzada por trama y salida de clase (hablante objetivo / otro hablante / no voz). Los ficheros publicados incluyen `model.safetensors` (2809,16 KB), un checkpoint HDF5 de Keras, la configuración serializada en `model_config.json`, dos flatbuffers TFLite con estado (`state_in` -> `(probs, state_out)`) en FP32 (2885,05 KB) y cuantización dinámica de 8 bits (899,35 KB).

El extractor de d-vector es un diseño propio no neuronal: `speaker_subspace.npz` (472,8 KB) implementa `OpenSetSpeakerSubspace`, una proyección de subespacio de hablante de 256 dimensiones L2-normalizada entrenada con LDA regularizada, WCCN y completado ortogonal PCA sobre los 98 hablantes de entrenamiento (1159 enunciados) del benchmark MLS de 8 idiomas, con verificación de hablante en abierto de ROC-AUC 0,9579 en 16 hablantes de desarrollo y 0,9449 en 40 hablantes de test no vistos. El resumen acústico multi-resolución es de 360 dimensiones: 40-D log-Mel con `[mean, std, pos_dev, neg_dev, delta_rms]` (200-D) más 80-D log-Mel con `[mean, std]` (160-D) sobre tramas sonoras o una ventana causal de 14 tramas (140 ms).

El entrenamiento parte de un warm-start lineal (`warm_start_speaker_conditioning()` con `w_x_v1`, `w_x_v2`, `w_e_32` calculados solo con el split de entrenamiento) y continúa con optimización end-to-end con Adam (`lr = 2.5e-3`, 8 épocas) sobre audio limpio y mezclas multi-objetivo contrarias sintéticas (MTR). Los enunciados se recortan a 1,45 s con márgenes de 0,12 s de ruido de sala; las etiquetas binarias de referencia se generan con umbral de energía log-Mel de banda vocal más varianza espectral y suavizado morfológico de hang-over, en lugar de alineamiento forzado con ASR propietario. No se emplea RLHF ni DPO, al ser un modelo de clasificación por trama y no de generación.

## Capacidades

- Detección de actividad de voz personalizada: clasifica cada trama como hablante objetivo, otro hablante o no voz, condicionada por un d-vector de 256 dimensiones.
- Condicionamiento de hablante abierto: acepta el subespacio incluido (`speaker_subspace.npz`) o cualquier d-vector neuronal externo de 256 dimensiones L2-normalizado.
- Streaming causal con estado explícito, adecuado para audio en tiempo real dentro de un dispositivo.
- Extractor de embeddings de hablante integrado (360-D -> 256-D) con ROC-AUC 0,9449 en 40 hablantes de test no vistos.
- Multilingüe por construcción en el benchmark de entrenamiento: alemán, inglés, español, francés, italiano, neerlandés, polaco y portugués.
- No soporta generación de texto, tool calling, uso como agente, visión ni modo de razonamiento: es un modelo especializado de audio.
- Cuantización dinámica de 8 bits disponible para reducir la huella de 899,35 KB.

## Casos de uso

- Activación por voz (wake word) personalizada en dispositivos: el modelo filtra las tramas del hablante autorizado usando su d-vector y rechaza a terceros, con un tamaño inferior a 1 MB en TFLite 8 bits para ejecución en microcontroladores o móviles.
- Sistemas de asistencia en espacios compartidos: en una oficina o coche con varios hablantes, Personal VAD 2.0 decide qué segmentos pertenecen al usuario que inició la interacción, evitando que el asistente responda a conversaciones ajenas.
- Preprocesado en pipelines de ASR: al segmentar el habla del usuario objetivo antes de pasar audio a un reconocedor, reduce las transcripciones espurias y el coste de cómputo del ASR aguas abajo.
- Diarización y grabación selectiva: en reuniones o llamadas, separar las intervenciones del hablante objetivo para generar notas o resúmenes personalizados, empleando el extractor de d-vectors para identificar quién habla.
- Filtrado de audio en producción de contenido: en edición automática de pódcast o vídeo, conservar solo los segmentos del locutor principal y descartar voces de fondo o público.
- Telefonía y atención al cliente: en un centro de contactos, verificar que la voz que habla tras la autenticación sigue siendo el cliente registrado en lugar de otra persona que toma el teléfono.
- Investigación en reproducción de modelos: sirve como baseline reproducible y abierto para comparar variantes de Personal VAD (Conformer vs. LSTM, FiLM vs. concatenación) con métricas claras (mAP micro de 0,8436 y exactitud de trama de 0,7437 en el conjunto de test concatenado).

## Benchmarks y rendimiento

| Conjunto o métrica | Resultado |
|---|---|
| Test concatenado, micro-mAP | 0,8436 |
| Test concatenado, exactitud por trama | 0,7437 |
| Verificación de hablante en abierto (dev, 16 hablantes, 192 enunciados), ROC-AUC | 0,9579 |
| Verificación de hablante en abierto (test, 40 hablantes, 480 enunciados), ROC-AUC | 0,9449 |
| Similitud coseno media positiva / negativa (test) | 0,5424 / -0,0166 |

No se han publicado resultados de benchmarks comparativos con modelos externos (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo de audio) en la información disponible.

## Requisitos de hardware

- Memoria: el checkpoint safetensors ocupa 2809,16 KB en FP32 y 899,35 KB en TFLite de 8 bits, por lo que la VRAM o RAM necesaria para los pesos es del orden de megabytes, independiente de GPU.
- GPU recomendadas: no requiere GPU. Puede ejecutarse en CPU embebida, DSP, NPU o aceleradores TFLite; en GPU convencional (RTX 4090, A100, H100) funcionaría sin explotar su capacidad.
- Cabe en cualquier GPU de consumo y en hardware sin GPU (móviles, microcontroladores con TFLite Micro si el operador de estado es compatible).
- Opciones de despliegue: TensorFlow Lite (FP32 o 8 bits) con inferencia en streaming mediante `state_in`/`state_out`; Keras/TensorFlow con el checkpoint HDF5; carga de pesos con safetensors en entornos Python; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; el diseño causal por tramas con ventana de 140 ms es compatible con operación en tiempo real, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Condicionamiento por hablante | Licencia | Disponibilidad |
|---|---|---|---|---|
| Personal VAD 2.0 E1 Conformer + FiLM (wq2012) | 716.419 | d-vector vía FiLM, extractor open set de 256-D | Apache 2.0 | Pesos safetensors, HDF5 y TFLite en el Hub |
| Personal VAD 1.0 (Ding et al., 2020) | no disponible (red neuronal de hablante de 4,88M en el original) | Concatenación de embeddings de hablante | No abierto (investigación con datos internos de Google) | No publicados |
| Personal VAD 2.0 (Ding et al., 2022) | no disponible | FiLM con embeddings de hablante | No abierto (datos internos de Google) | No publicados |
| Silero VAD | no disponible | No (VAD genérico sin identidad de hablante) | No disponible en la información proporcionada | Disponible como librería de código abierto |

La diferencia clave frente a los dos artículos originales es la apertura total de pesos y datos de evaluación, y frente a VAD genéricos como Silero, la capacidad de distinguir al hablante objetivo de otros hablantes presentes en el mismo audio.

## Limitaciones y advertencias

- No es un producto oficial de Google, tal y como advierte la propia model card; es una reproducción independiente y los resultados no son directamente comparables con las cifras de los artículos originales, que usaron datos y redes internas.
- El extractor de embedding de hablante es un subespacio lineal (LDA + WCCN + PCA), no una red neuronal; su ROC-AUC de 0,9449 en test es inferior al de los encoders neuronales propietarios de referencia, y puede degradarse con condiciones acústicas o dominios muy distintos de MLS.
- Las etiquetas de referencia de voz se generaron mediante umbrales de energía y varianza espectral, no con alineamiento forzado con ASR; esto introduce un sesgo en el objetivo de aprendizaje, especialmente en audio con ruido de fondo o música.
- Riesgo de confusión entre hablantes del mismo género o timbre similar, así como en voz convertida sintéticamente o reproducida; el subespacio se entrenó solo con 98 hablantes.
- El modelo se entrenó con enunciados recortados a 1,45 s y con 8 idiomas concretos; el comportamiento en otros idiomas, en habla continua larga o en audio de baja calidad no está documentado.
- No se declaran métricas como FPR/FNR por umbral ni latencia medida, por lo que cualquier uso en producción exige calibrar el umbral con datos propios.
- La licencia Apache 2.0 permite uso comercial, pero no hay garantías ni soporte oficial del autor ni de Google.
- La cuantización de 8 bits puede afectar a la precisión de las puntuaciones; no se publican métricas de la variante cuantizada frente a FP32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/personal-vad-v2-conformer-film-dvector
- Librería `personal-vad` en GitHub: https://github.com/wq2012/personal_vad
- Artículo Personal VAD 1.0 (Odyssey 2020): https://arxiv.org/abs/1908.04284
- Artículo Personal VAD 2.0 (INTERSPEECH 2022): https://arxiv.org/abs/2204.03793
- Dataset Multilingual LibriSpeech en Hugging Face: https://huggingface.co/datasets/facebook/multilingual_librispeech
