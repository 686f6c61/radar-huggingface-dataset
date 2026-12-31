# wq2012/personal-vad-v1-sc

## Resumen

Personal VAD 1.0 — Score Combination (SC Baseline), publicado por el usuario wq2012 bajo el identificador `wq2012/personal-vad-v1-sc`, es una reproducción open source del modelo Personal VAD 1.0 (Ding et al., Odyssey 2020) y de su extensión Personal VAD 2.0 (Ding et al., INTERSPEECH 2022). Resuelve el problema de la detección de actividad de voz personalizada: determinar, en una señal de audio, qué tramas pertenecen al hablante objetivo y no a otros hablantes presentes en la escena. A diferencia de un VAD convencional, el modelo condiciona la decisión en un embedding de hablante (d-vector) de 256 dimensiones.

La arquitectura es una red LSTM de dos capas con 64 unidades por capa, con un total de 64.194 parámetros entrenables, y un mecanismo de combinación por similitud coseno entre la puntuación del VAD estándar y la puntuación de verificación del hablante. Se distribuye en formato safetensors, Keras HDF5 y dos flatbuffers TFLite (FP32 y cuantizado a 8 bits), lo que permite despliegue en dispositivo. El modelo se entrenó desde cero con la librería `personal-vad` sobre un benchmark multilingüe de 8 idiomas derivado de Multilingual LibriSpeech y LibriSpeech.

Su relevancia actual radica en que reproduce de forma autocontenida, sin dependencias de PyTorch ni SpeechBrain, un sistema de VAD personalizado con pesos abiertos y licencia Apache 2.0. El autor advierte explícitamente de que no es un producto oficialmente soportado por Google y de que utiliza un extractor de embeddings de hablante propio, no neuronal, en lugar del extractor interno de 4,88 M de parámetros empleado en los artículos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de 2 capas con 64 unidades (backbone `lstm_v1`) más combinación por similitud coseno de puntuaciones |
| Parametros totales | 64.194 parámetros entrenables |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como ventana de tokens; el modelo opera sobre tramas de audio con ventana causal de 14 tramas (140 ms) para las puntuaciones de hablante |
| Tipos de cuantizacion | FP32 y cuantización dinámica de rango de 8 bits (TFLite) |
| Idiomas soportados | No disponibles en metadatos; el entrenamiento cubre 8 idiomas (de, en, es, fr, it, nl, pl, pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, Keras HDF5 (`model.weights.h5`), TFLite FP32 y TFLite cuantizado a 8 bits |

## Arquitectura y entrenamiento

El modelo sigue el esquema de Personal VAD 1.0 con condicionamiento de hablante en modo `sc` (score combination). La entrada acústica `x_t` son energías de banco de filtros log-Mel de 100 dimensiones; sobre ellas opera una LSTM de dos capas con 64 unidades que produce la puntuación de VAD estándar. En paralelo, un extractor de d-vector genera un embedding de 256 dimensiones del hablante objetivo, y la puntuación final combina la salida del VAD con la similitud coseno trama a trama entre el embedding de referencia y el embedding local. La función de pérdida es entropía cruzada.

El extractor de hablante es un componente propio y no neuronal denominado `OpenSetSpeakerSubspace`, serializado en `speaker_subspace.npz` (472,8 KB). Extrae un resumen acústico causal multirresolución de 360 dimensiones (40 dimensiones log-Mel con media, desviación típica, desviaciones positiva y negativa y delta RMS, más 80 dimensiones log-Mel con media y desviación típica) y lo proyecta a un subespacio discriminativo de 256 dimensiones mediante LDA regularizado, normalización de covarianza intraclase (WCCN) y completado ortogonal por PCA, con normalización L2 final. Se entrenó con 98 hablantes de entrenamiento (1.159 enunciados) del benchmark MLS de 8 idiomas.

El entrenamiento se realizó desde cero con `personal_vad.cli.train`, con inicialización mediante proyecciones ridge lineales (`warm_start_speaker_conditioning`) para las capas de condicionamiento de hablante, seguidas de optimización Adam extremo a extremo con tasa de aprendizaje 2,5e-3 durante 8 épocas sobre audio limpio y mezclas contrafactuales sintéticas multitarget (MTR). Cada enunciado se recorta a un máximo de 1,45 s con márgenes de 0,12 s de tono de sala, y las etiquetas binarias de referencia se calculan mediante umbralización de energía log-Mel en banda vocal y varianza espectral con suavizado morfológico, en lugar de alineamiento forzado de ASR.

## Capacidades

- Detección de actividad de voz personalizada: identifica qué tramas de audio pertenecen al hablante objetivo frente a otros hablantes.
- Condicionamiento por hablante: acepta un d-vector de 256 dimensiones normalizado en L2, propio o externo, para definir el hablante objetivo.
- Verificación de hablante en conjunto abierto: el subespacio de hablante incluido alcanza ROC-AUC de 0,9579 en 16 hablantes de desarrollo no vistos y 0,9449 en 40 hablantes de test no vistos.
- Inferencia en streaming con estado: los flatbuffers TFLite son stateful, con entrada `state_in` y salida `(probs, state_out)`, aptos para procesamiento trama a trama.
- Multilingüe en entrenamiento: cubre alemán, inglés, español, francés, italiano, neerlandés, polaco y portugués.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente; es un modelo exclusivamente de audio.

## Casos de uso

- Detección de voz en dispositivos con recursos limitados: los flatbuffers TFLite de 199,41 KB (8 bits) y 372,27 KB (FP32) permiten ejecutar el VAD en microcontroladores o móviles sin dependencias de servidor, con estado persistente entre tramas para streaming continuo.
- Asistentes de voz con activación por hablante: el modelo puede filtrar el audio de entrada para que solo el usuario registrado active el asistente, ignorando voces de terceros presentes en la misma sala gracias al condicionamiento por d-vector.
- Diarización y separación de hablantes en reuniones: combinado con un pipeline de segmentación, permite etiquetar qué intervalos corresponden al hablante objetivo en grabaciones multihablante, usando el subespacio de hablante incluido o un d-vector neuronal externo.
- Transcripción selectiva en entornos ruidosos: en un sistema de ASR, el VAD personalizado reduce el coste computacional y los errores al enviar al reconocedor únicamente las tramas del hablante de interés.
- Sistemas de grabación con privacidad: en escenarios donde solo se debe capturar la voz del usuario autorizado, el modelo actúa como puerta de audio antes del almacenamiento o la transmisión.
- Evaluación de pipelines de audio en investigación: al ser una reproducción abierta con métricas publicadas y conjunto de test reproducible sobre MLS, sirve como línea base para comparar nuevos extractores de hablante o arquitecturas de VAD personalizado.
- Integración en frameworks de inferencia en el borde: el formato TFLite y la API de la librería `personal-vad` facilitan el despliegue en Android, iOS o Linux embebido sin conversión adicional.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| micro-mAP en conjunto de test concatenado (40 hablantes no vistos) | 0,8422 |
| Exactitud de trama global | 0,7618 |
| ROC-AUC de verificación de hablante (16 hablantes de desarrollo no vistos) | 0,9579 |
| ROC-AUC de verificación de hablante (40 hablantes de test no vistos) | 0,9449 |
| Similitud coseno media positiva / negativa (test) | 0,5424 / -0,0166 |

Los resultados se publican en `evaluation_metrics.json` con intervalos de confianza bootstrap del 95 % por conglomerado de enunciados. No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos en cualquiera de los formatos; el modelo cabe holgadamente en cualquier GPU, CPU o acelerador.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU, en GPU consumer (RTX 4090, RTX 3060, etc.) o en NPU/DSP móviles mediante TFLite.
- Cabe en GPU consumer y en dispositivos embebidos: sí, con 64.194 parámetros y artefactos por debajo de 500 KB.
- Opciones de despliegue: TensorFlow/Keras para los pesos HDF5 y safetensors, TFLite Runtime para los flatbuffers, y la librería `personal-vad` del autor para la carga y la inferencia con estado.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo y la ventana causal de 140 ms, la latencia esperada es del orden de milisegundos por trama en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wq2012/personal-vad-v1-sc | 64.194 | Ventana causal de 14 tramas (140 ms) para puntuaciones de hablante | micro-mAP 0,8422; ROC-AUC de hablante 0,9449 | Apache 2.0 | Hugging Face, safetensors y TFLite |
| Personal VAD 1.0 original (Ding et al., 2020) | No disponible (extractor de hablante interno de 4,88 M) | No disponible | No disponible en la información proporcionada | No abierta | No disponible públicamente |
| Personal VAD 2.0 original (Ding et al., 2022) | No disponible | No disponible | No disponible en la información proporcionada | No abierta | No disponible públicamente |
| VAD estándar (p. ej. WebRTC VAD, Silero VAD) | No aplica / no disponible | No disponible | No disponible en la información proporcionada | Variable | Disponible, pero sin condicionamiento por hablante |

La diferencia principal frente a un VAD convencional es el condicionamiento por hablante: los VAD estándar detectan voz genérica y no discriminan entre hablantes. Frente a los artículos originales de Personal VAD, esta reproducción sustituye el extractor neuronal interno por un subespacio lineal propio, lo que reduce el tamaño y las dependencias a costa de no replicar exactamente el sistema original.

## Limitaciones y advertencias

- El autor declara explícitamente que no es un producto oficialmente soportado por Google; es una reproducción independiente.
- El extractor de hablante no es neuronal y se entrenó con solo 98 hablantes y 1.159 enunciados, por lo que su generalización a voces muy alejadas de la distribución de MLS puede degradarse.
- Las etiquetas de referencia se generaron mediante umbralización de energía y varianza espectral, no con alineamiento forzado de ASR, lo que introduce diferencias respecto a las métricas de los artículos originales.
- Los enunciados de entrenamiento y evaluación se recortan a 1,45 s; el comportamiento en grabaciones muy largas sin reinicio de estado no está documentado.
- Riesgo de confusión en escenas con varios hablantes de timbre similar o con ruido de fondo intenso; no hay datos publicados sobre robustez en esas condiciones.
- Los idiomas soportados no están listados en los metadatos del Hub; el entrenamiento cubre 8 idiomas, pero no se garantiza cobertura fuera de ellos.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el aviso de no soporte oficial debe conservarse.
- No se han publicado cifras de latencia ni de throughput, por lo que la planificación de producción debe medirse en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/personal-vad-v1-sc
- Librería `personal-vad`: https://github.com/wq2012/personal_vad
- Artículo Personal VAD 1.0 (arXiv:1908.04284): https://arxiv.org/abs/1908.04284
- Artículo Personal VAD 2.0 (arXiv:2204.03793): https://arxiv.org/abs/2204.03793
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
