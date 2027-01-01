# wq2012/ge2e-kws-multilingual-base

## Resumen
GE2E-KWS Multilingual Base es un modelo ligero de detección de palabras clave (keyword spotting o wake-word) en modo zero-shot, desarrollado por el usuario wq2012 como implementación limpia bajo licencia Apache-2.0, entrenada en JAX/Flax y exportada sin dependencia de JAX a ONNX dinámico y TFLite mediante la librería `ge2e-kws`. Su propósito es identificar palabras clave arbitrarias definidas por el usuario en tiempo real a partir de un pequeño conjunto de grabaciones de inscripción (enrollment), sin necesidad de reentrenar el modelo para cada nueva palabra.

El modelo combina un enfoque de embeddings de locución tipo GE2E con detección por similitud coseno sobre audio en streaming, lo que permite evaluar cualquier palabra clave nueva con tan solo 4 muestras. Con 1.537.153 parámetros y un peso INT8 ONNX de aproximadamente 1,6 MB, está diseñado para ejecutarse en CPU de un solo hilo con un factor de tiempo real (RTF) de 0,0086, lo que lo hace adecuado para dispositivos con recursos muy limitados.

Es relevante ahora porque cubre 11 idiomas (en, zh, es, de, fr, it, pt, ru, ar, ja, ko) con evaluación zero-shot publicada en MSWC para 9 de ellos, mantiene paridad numérica verificada entre inferencia offline y streaming (diferencia máxima de similitud coseno de 1,34e-7) y ofrece inscripción por texto mediante TTS sintético (Kokoro-82M, Piper-VITS, KittenTTS o Gemini TTS), evitando al usuario tener que grabar muestras.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Embedding de locución tipo GE2E (red neuronal para similitud coseno sobre audio en streaming) |
| Parametros totales | 1.537.153 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio en streaming de 1,0 s en la evaluación continua) |
| Tipos de cuantizacion | INT8 (ONNX y TFLite); soporte de exportación a dynamic-T ONNX y TFLite |
| Idiomas soportados | en, zh, es, de, fr, it, pt, ru, ar, ja, ko (11 idiomas; evaluación zero-shot publicada en 9) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (dynamic-T, utterance y stateful streaming), TFLite, JAX/Flax (entrenamiento) |

## Arquitectura y entrenamiento
El modelo se enmarca en la serie GE2E-KWS, un enfoque de detección de palabras clave zero-shot basado en embeddings de audio con similitud coseno, del que el autor publicó un artículo en IEEE SLT 2024 (finalista a mejor artículo). La arquitectura procesa audio en streaming con estado (stateful streaming) y produce un embedding que se compara con el perfil de inscripción de la palabra clave; la paridad verificada entre la inferencia offline y la streaming (diferencia máxima de 1,34e-7 en similitud coseno) confirma que el estado interno reproduce exactamente el procesado por lotes.

El entrenamiento se realizó en JAX/Flax y se complementó con técnicas de aumentación sintética documentadas en la serie de artículos del autor: Synth4Kws (arXiv:2407.16840), utilización de datos sintéticos por TTS para KWS (arXiv:2407.18879), entrenamiento adversario para minimizar el sobreajuste a TTS (arXiv:2408.10463), GraphemeAug (arXiv:2505.14814) y LLM-Synth4KWS (arXiv:2505.22995). Las métricas zero-shot publicadas se obtuvieron excluyendo del entrenamiento las 35 palabras de Speech Commands v0.02 y las palabras de test zero-shot de MSWC, con N_enroll = 4 y 3 ensayos. No se ha publicado en la información disponible el número exacto de tokens o horas de audio empleadas en el entrenamiento ni si hubo RLHF/DPO, algo esperable dado que no es un modelo de lenguaje.

## Capacidades
- Detección de palabras clave y wake-words arbitrarias en zero-shot, definidas por el usuario con solo 4 grabaciones de inscripción.
- Inscripción por texto mediante TTS sintético (Kokoro-82M, Piper-VITS, KittenTTS o Gemini TTS con clave de API del usuario), sin requerir grabaciones del usuario.
- Procesado de audio en streaming con estado, con paridad numérica verificada frente a la inferencia offline.
- Evaluación de múltiples perfiles de palabras clave simultáneamente en un mismo flujo de audio (`detect_stream` con lista de perfiles y umbral configurable).
- Multilingüe: cobertura declarada de 11 idiomas y evaluación zero-shot publicada en 9 idiomas (en, zh-CN, es, de, fr, it, pt, ru, ar).
- Inferencia extremadamente ligera en CPU de un solo hilo (RTF 0,0086).
- Exportación a ONNX (dynamic-T, utterance y stateful streaming) y TFLite INT8.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling, por ser un clasificador de audio y no un modelo de lenguaje.

## Casos de uso
- Activación por voz en dispositivos IoT y embebidos: el modelo de 1,6 MB INT8 puede ejecutarse en microcontroladores o CPU de un solo hilo para detectar wake-words personalizadas, con RTF 0,0086 que deja margen sobrado para tareas concurrentes.
- Asistentes de voz personalizados con wake-word a medida: el usuario define su propia palabra clave con 4 grabaciones o mediante inscripción por texto con TTS, sin reentrenar el modelo.
- Aplicaciones de accesibilidad para personas con movilidad reducida: permite definir comandos de voz personalizados (por ejemplo, "abrir puerta" o "llamar") con inscripción rápida por texto.
- Moderación y monitorización de audio en tiempo real: detectar términos concretos en flujos continuos de audio (con FRR @ 1.0 FA/hr de 73,20% medido en LibriSpeech + MUSAN, 1,0 s de ventana) para alertar de palabras clave en llamadas u otros flujos.
- Sistemas de vigilancia de palabras clave en centros de atención al cliente: sustituir el reconocimiento de voz completo por detección directa de términos críticos, reduciendo el consumo de cómputo frente a un ASR.
- Prototipado y pruebas de concepto en entornos sin GPU: la librería `ge2e-kws` permite instalar y ejecutar la detección en un portátil con `pip install ge2e-kws` y un par de archivos WAV.
- Aplicaciones móviles con TFLite INT8 (2.041,54 KB): integrar la detección en Android u otros entornos compatibles con TFLite sin depender de servicios en la nube.
- Investigación en KWS zero-shot: usar el modelo como línea base reproducible frente a los benchmarks Speech Commands v2, MSWC, LibriPhrase y GraphemeAug del autor.

## Benchmarks y rendimiento
Evaluación zero-shot con las 35 palabras de Speech Commands v0.02 y las palabras de test de MSWC excluidas del entrenamiento (N_enroll = 4, 3 ensayos), sobre ONNX INT8:

| Benchmark | Metrica | Valor medido |
|---|---|---|
| Speech Commands v2 (35 palabras no vistas) | DET-AUC / EER | 3,53% / 9,19% |
| Speech Commands v2 (grupos confundibles) | c-AUC / c-EER | 12,15% / 18,27% |
| GraphemeAug (negativos adversarios difíciles) | c-AUC | 11,96% |
| LibriPhrase Easy / Hard (135k pares cada uno) | DET-AUC | 24,08% / 38,87% |
| MSWC inglés (palabras no vistas) | Zero-Shot EER | 5,76% |
| Flujo continuo (LibriSpeech + MUSAN, ventana de 1,0 s) | FRR @ 1,0 FA/hr | 73,20% |

Evaluación zero-shot estricta MSWC en 9 idiomas:

| Idioma | Zero-Shot EER | DET-AUC |
|---|---|---|
| en | 5,76% | 1,46% |
| zh-CN | 10,15% | 3,88% |
| es | 3,82% | 0,71% |
| de | 2,50% | 0,34% |
| fr | 3,77% | 0,74% |
| it | 2,62% | 0,33% |
| pt | 2,45% | 0,33% |
| ru | 2,53% | 0,43% |
| ar | 4,61% | 1,09% |
| Macro Avg (9L) | 4,25% | — |

Métricas de eficiencia y paridad medidas por el autor:

| Metrica | Valor medido |
|---|---|
| Parametros | 1.537.153 |
| Utterance INT8 ONNX | 1627,92 KB |
| Stateful Streaming INT8 ONNX | 1635,45 KB |
| TFLite INT8 | 2041,54 KB |
| RTF en CPU de un hilo | 0,0086 (12,93 ms por clip de 1,5 s) |
| Diferencia máxima offline vs. streaming (abs coseno) | 1,34e-7 |

No se han publicado comparativas con modelos de KWS de terceros en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: no requiere GPU; el modelo INT8 ocupa entre 1,6 y 2,0 MB de memoria, por lo que cabe en cualquier CPU moderna, microcontrolador de gama media o dispositivo móvil.
- GPU recomendadas: no aplica, diseñado para CPU; no se han publicado requisitos ni recomendaciones de GPU.
- Cabe en GPU de consumo (y en CPU sin GPU): sí, aunque su diseño objetivo es CPU.
- Opciones de despliegue: runtime `ge2e-kws` en Python sobre ONNX (utterance y stateful streaming) o TFLite INT8; la instalación es `pip install ge2e-kws` y la carga se hace con `GE2EKWSRuntime.from_pretrained("multilingual_base")`.
- Latencia y throughput: RTF de 0,0086 en CPU de un solo hilo, equivalente a 12,93 ms por clip de 1,5 s (unas 116 veces más rápido que tiempo real). No se ha publicado throughput en otros hw.
- Otros: la inscripción por texto requiere acceso a TTS externo (Kokoro-82M, Piper-VITS, KittenTTS o Gemini TTS con clave de API del usuario).

## Comparativa con modelos similares
No se dispone en la información proporcionada de comparativas publicadas frente a modelos de KWS zero-shot de terceros (por ejemplo, Porcupine de Picovoice o modelos de Google Speech Commands). Los datos disponibles se limitan al propio modelo y a sus benchmarks en Speech Commands v2, MSWC, LibriPhrase y GraphemeAug, detallados en la sección anterior.

| Modelo | Parametros | Contexto | Licencia | Evaluacion zero-shot | Disponibilidad |
|---|---|---|---|---|---|
| GE2E-KWS Multilingual Base (wq2012) | 1.537.153 | no disponible | Apache-2.0 | Si (SC v2, MSWC 9 idiomas, LibriPhrase, GraphemeAug) | ONNX y TFLite en Hugging Face |
| Alternativas de KWS zero-shot de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Tasa de falsos rechazos alta en flujo continuo: el FRR @ 1,0 FA/hr medido es del 73,20% en LibriSpeech + MUSAN con ventana de 1,0 s, por lo que en audio continuo se pierde la mayor parte de las detecciones a esa tasa de falsa alarma; conviene calibrar el umbral para el caso de uso y asumir compromisos FA/FRR.
- Rendimiento desigual entre idiomas: el EER zero-shot de zh-CN (10,15%) y ar (4,61%) es notablemente peor que el de de, it o pt (en torno al 2,5%); no hay datos de evaluación de ja y ko aunque estén declarados en la lista de idiomas.
- Sensibilidad a palabras confundibles: en grupos confundibles de Speech Commands v2 el c-EER sube al 18,27% y en LibriPhrase Hard el DET-AUC alcanza el 38,87%, por lo que conviene evitar palabras clave con pares fonéticamente cercanos en el mismo sistema.
- El resultado en negativos adversarios GraphemeAug (c-AUC 11,96%) refleja sensibilidad a perturbaciones adversarias; no está garantizado el mismo rendimiento fuera de la distribución de prueba.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí existe riesgo de falsos positivos en audio con contenido fónico parecido al de la palabra clave.
- La model card indica explícitamente que no es un producto oficialmente soportado por Google, aunque la implementación sea una reimplementación desde cero bajo Apache-2.0; no existe soporte ni SLA de un fabricante.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una validación comunitaria nula fuera del autor.
- La inscripción por texto depende de TTS de terceros (con claves de API o modelos descargables) y la calidad del perfil de inscripción influye directamente en la tasa de detección.
- No se ha publicado información sobre límites de contexto, tamaño máximo de audio o consumo energético fuera del RTF declarado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/ge2e-kws-multilingual-base
- Librería `ge2e-kws` en PyPI: https://pypi.org/project/ge2e-kws/
- Paper GE2E-KWS (IEEE SLT 2024): https://arxiv.org/abs/2410.16647
- Paper Synth4Kws: https://arxiv.org/abs/2407.16840
- Paper Utilizing TTS Synthesized Data for Efficient KWS: https://arxiv.org/abs/2407.18879
- Paper Adversarial Training of KWS to Minimize TTS Overfitting: https://arxiv.org/abs/2408.10463
- Paper GraphemeAug (Interspeech 2025): https://arxiv.org/abs/2505.14814
- Paper LLM-Synth4KWS (Interspeech 2025): https://arxiv.org/abs/2505.22995
- Repositorio del autor: no disponible en la información proporcionada
- Demos: no disponible en la información proporcionada
