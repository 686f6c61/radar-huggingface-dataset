# wq2012/ge2e-kws-multilingual-tiny

## Resumen

GE2E-KWS Multilingual Tiny es un modelo de detección de palabras clave (keyword spotting / wake-word) zero-shot desarrollado por wq2012. Implementa una arquitectura GE2E (Generalized End-to-End loss, originalmente planteada para verificación de hablante) adaptada a KWS y entrenada en JAX/Flax, con exportación a ONNX y TFLite sin dependencias de JAX en inferencia. Con solo 387.273 parámetros y un peso INT8 de en torno a 452 KB en ONNX (458 KB en modo streaming con estado, 753 KB en TFLite), está pensado para ejecutarse en dispositivos de muy bajos recursos.

La propuesta es "zero-shot": el usuario aporta unas pocas grabaciones (N_enroll = 4) o audio sintético de TTS de la frase que quiere detectar, y el modelo construye un perfil de embeddings sin reentrenar. Soporta streaming de audio con estado, con una paridad verificada frente a la inferencia offline (máx. |Δcos| de 2,31e-7). Es relevante porque permite wake-words arbitrarias, multilingües y personalizables en el propio dispositivo sin un modelo distinto por frase.

Cubre 11 idiomas (en, zh, es, de, fr, it, pt, ru, ar, ja, ko), se distribuye bajo licencia Apache-2.0 y está empaquetado como librería Python `ge2e-kws` desde PyPI junto con pesos en Hugging Face.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de embeddings con pérdida GE2E adaptada a KWS (implementación clean-room en JAX/Flax, exportada a ONNX y TFLite) |
| Parametros totales | 387.273 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como ventana de texto; ventana de audio de 1,0 s en evaluación de flujo continuo |
| Tipos de cuantizacion | INT8 (ONNX utterance, ONNX streaming, TFLite) |
| Idiomas soportados | en, zh, es, de, fr, it, pt, ru, ar, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (estático, modo utterance y streaming con estado) y TFLite |
| Tamaño en disco | 452,37 KB (INT8 ONNX utterance), 457,68 KB (INT8 ONNX streaming), 753,25 KB (TFLite INT8) |
| RTF (1 hilo CPU) | 0,0117 (17,54 ms para un clip de 1,5 s) |
| Paridad offline vs. streaming | Máx. |Δcos| = 2,31e-7 |

## Arquitectura y entrenamiento

El modelo sigue la familia GE2E-KWS: un encoder que proyecta audio de corta duración a un espacio de embeddings y una pérdida GE2E que agrupa las grabaciones de una misma frase (enrollment) y separa las de frases distintas. La detección en streaming utiliza una versión con estado (stateful streaming ONNX) que mantiene coherencia temporal con la versión offline. El pipeline de entrenamiento se construyó en JAX/Flax y las exportaciones a ONNX y TFLite no requieren JAX en el entorno de inferencia.

El autor cita una línea de trabajos sobre datos sintéticos y aumentación: Synth4Kws (arXiv:2407.16840), uso de datos TTS para KWS (arXiv:2407.18879), entrenamiento adversario para reducir sobreajuste a TTS (arXiv:2408.10463), GraphemeAug (arXiv:2505.14814) y LLM-Synth4KWS (arXiv:2505.22995). En la evaluación zero-shot los 35 keywords de Speech Commands v0.02 y las palabras zero-shot de MSWC se excluyen del entrenamiento. El número exacto de horas de audio, composición del conjunto de datos y esquema de optimización no están detallados en la información proporcionada.

## Capacidades

- Detección zero-shot de palabras clave y wake-words arbitrarias a partir de 4 grabaciones de enrollment (N_enroll = 4, 3 trials en benchmark).
- Enrollment alternativo por texto mediante TTS (Kokoro-82M, Piper-VITS, KittenTTS o Gemini TTS con clave de usuario), sin necesidad de grabar la frase.
- Streaming de audio con estado, ventana de 1,0 s, con paridad verificada frente a la inferencia offline.
- Multilingüe en 11 idiomas (en, zh, es, de, fr, it, pt, ru, ar, ja, ko); evaluación zero-shot publicada en 9.
- Detección de múltiples perfiles simultáneos en un mismo flujo (`detect_stream(..., [profile_a, profile_b], threshold=...)`).
- Robusta frente a negativos confusables y negativos adversarios (GraphemeAug).
- No es un modelo de generación de texto, visión ni razonamiento; su única salida es la puntuación de coincidencia por perfil.

## Casos de uso

- Wake-word personalizada en dispositivos de consumo: el usuario graba su frase de activación y el modelo calcula el embedding; con 458 KB en ONNX streaming cabe en microcontroladores o DSP con memoria limitada.
- Voice assistant en altavoces inteligentes: detección continua sobre micrófono con ventana de 1,0 s y umbral ajustable (por defecto 0,55 en el ejemplo del autor) para equilibrar falsos positivos y falsos negativos.
- Aplicaciones móviles multilingües: la misma build cubre 11 idiomas, lo que permite desplegar una única versión en Europa (es, de, fr, it, pt), Asia (zh, ja, ko) y mercados de árabe y ruso.
- Enrollment sin grabación en entornos sin micrófono: usar TTS para generar N muestras sintéticas de la frase y construir el perfil, útil en pipelines de QA o para palabras de activación en idiomas que el operador no habla.
- Filtro de activación previo a ASR en streaming: reducir el coste de un pipeline de reconocimiento de voz usando KWS como puerta de entrada (RTF 0,0117 en un solo hilo de CPU).
- Investigación en KWS zero-shot: reproducir los benchmarks de Speech Commands, MSWC y LibriPhrase con la librería `ge2e-kws` y el conjunto de datos sintéticos del autor.
- Detección de comandos en robots e IoT: múltiples perfiles simultáneos en el mismo flujo para "encender", "apagar", "parar" u otras instrucciones, sin reentrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (INT8 ONNX, evaluación zero-shot estricta, N_enroll = 4, 3 trials, excluyendo todos los keywords de Speech Commands v0.02 y palabras zero-shot de MSWC del entrenamiento):

| Benchmark | Metrica | Valor |
|---|---|---|
| Speech Commands v2 (35 palabras no vistas) | Global DET-AUC / EER | 2,98% / 8,12% |
| Speech Commands v2 grupos confusables | c-AUC / c-EER | 10,94% / 17,05% |
| GraphemeAug negativos adversarios | c-AUC | 10,93% |
| LibriPhrase Easy (135k pares) | DET-AUC | 14,58% |
| LibriPhrase Hard (135k pares) | DET-AUC | 35,13% |
| MSWC inglés, palabras no vistas | Zero-Shot EER | 6,14% |
| Flujo continuo (LibriSpeech + MUSAN, ventana 1,0 s) | FRR @ 1,0 FA/h | 55,20% |

Evaluación zero-shot en 9 idiomas sobre MSWC:

| Idioma | Zero-Shot EER | DET-AUC |
|---|---:|---:|
| en | 6,14% | 1,61% |
| zh-CN | 10,25% | 4,26% |
| es | 4,21% | 0,90% |
| de | 2,89% | 0,41% |
| fr | 4,23% | 0,84% |
| it | 2,72% | 0,39% |
| pt | 2,71% | 0,36% |
| ru | 3,02% | 0,49% |
| ar | 5,08% | 1,23% |
| Macro promedio (9 idiomas) | 4,58% | — |

## Requisitos de hardware

- VRAM / RAM necesaria: inferencia 100% en CPU; residuo de pesos de 452,37 KB (utterance) o 457,68 KB (streaming) en ONNX INT8, 753,25 KB en TFLite.
- GPU: no requiere GPU. Puede ejecutarse en GPUs A100, H100, RTX 4090, etc., pero no aporta ventaja; el objetivo del modelo es CPU y edge.
- Consumidor / edge: cabe en microcontroladores, DSP y SoCs de smartphones. No hay requisito de GPU.
- Opciones de despliegue: runtime `ge2e-kws` desde PyPI (auto-descarga de pesos), ONNX Runtime (estático y streaming con estado), TFLite. Compatible con Python vía `GE2EKWSRuntime`.
- Latencia y throughput: RTF de 0,0117 en un hilo de CPU (17,54 ms para un clip de 1,5 s), lo que equivale a más de 80 veces tiempo real.
- Streaming: paridad offline vs. streaming con |Δcos| máx. de 2,31e-7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Despliegue edge | Notas |
|---|---:|---|---|---|---|
| GE2E-KWS Multilingual Tiny (este modelo) | 387.273 | Ventana de audio de 1,0 s | Apache-2.0 | ONNX / TFLite, ~450 KB INT8 | Zero-shot, 11 idiomas, enrollment por texto o audio |
| Modelos de wake-word por palabra fija (p. ej. detectores clásicos tipo Porcupine/MicroWakeWord) | No disponible | No disponible | Comercial / variable | TFLite, ONNX | Entrenados por palabra específica; sin enrollment zero-shot; comparación detallada no disponible |
| KWS zero-shot basados en embeddings grandes (Whisper/E-BERT) | Orden de millones a cientos de millones | Varios segundos | Apache-2.0 / MIT (varía) | CPU/GPU, más memoria | Mayor precisión potencial pero peso órdenes de magnitud superior; no disponible en la información proporcionada |

No se han publicado resultados comparativos con otros modelos en la información disponible. Los benchmarks del autor se reportan sobre Speech Commands v2, MSWC, LibriPhrase y GraphemeAug, sin tabla de comparación directa con modelos de terceros.

## Limitaciones y advertencias

- El modelo no es un producto oficial de Google; la propia model card lo indica explícitamente. Aunque la licencia es Apache-2.0 y es una implementación clean-room, el respaldo "oficial" es limitado.
- La tarea es KWS, no ASR ni generación de texto: no transcribe, no traduce y no razona.
- La detección en flujo continuo tiene una tasa de falsos negativos del 55,20% a 1,0 FA(h); en aplicaciones críticas con umbrales bajos puede perder eventos.
- El rendimiento varía por idioma: EER de 10,25% en zh-CN y 5,08% en árabe frente a 2,71% en pt o 2,89% en de. Para esos idiomas se requieren más datos de enrollment o umbrales ajustados.
- En LibriPhrase Hard el DET-AUC sube a 35,13%, lo que indica degradación con negativos lingüísticamente parecidos.
- En la evaluación zero-shot con grupos confusables (c-EER 17,05%) el modelo puede confundir palabras fonéticamente similares.
- El enrollment con TTS puede inducir sobreajuste a las características del motor de síntesis; el autor ha publicado trabajo específico con entrenamiento adversario para mitigarlo, pero el riesgo persiste.
- No se detallan en la información disponible el conjunto de datos de entrenamiento exacto, horas de audio ni el esquema de optimización, lo que dificulta la reproducibilidad completa.
- No hay datos de benchmarks en otras tareas ni de detección en condiciones de ruido severo distintas a MUSAN.
- El tamaño del repo Hugging Face figura como 0,0 GB en la información disponible; los tamaños de los artefactos son los reportados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ge2e-kws-multilingual-tiny
- Librería `ge2e-kws` en PyPI: https://pypi.org/project/ge2e-kws/
- GE2E-KWS (IEEE SLT 2024 Best Paper Finalist): https://arxiv.org/abs/2410.16647
- Synth4Kws: https://arxiv.org/abs/2407.16840
- Utilizing TTS Synthesized Data for Efficient KWS: https://arxiv.org/abs/2407.18879
- Adversarial Training of KWS to Minimize TTS Overfitting: https://arxiv.org/abs/2408.10463
- GraphemeAug (Interspeech 2025): https://arxiv.org/abs/2505.14814
- LLM-Synth4KWS (Interspeech 2025): https://arxiv.org/abs/2505.22995
