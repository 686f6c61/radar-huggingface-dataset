# wq2012/ge2e-kws-ablation-zoo

## Resumen

GE2E-KWS Ablation Zoo (v0.2) es una colección de checkpoints en formato ONNX y TFLite (cuantización INT8) publicada por el usuario wq2012 en Hugging Face, orientada a la detección de palabras clave (*keyword spotting*, KWS) en inglés. El paquete agrupa los modelos resultantes de una escalera controlada de seis papers progresivos, de un estudio del ratio de mezcla Real/TTS (Panel A) y de un experimento de diversidad TTS con tres motores (Panel B). El autor declara explícitamente que no es un producto oficialmente soportado por Google.

El propósito de la publicación es servir como banco de ablaciones reproducible: cada checkpoint corresponde a una variante de entrenamiento concreta y viene acompañado de métricas de error (SC DET-AUC, SC c-AUC, G-Aug c-AUC, LP-Hard DET y Stream FRR@1FA/hr), lo que permite comparar el efecto de cada decisión de diseño (datos reales frente a sintéticos, aumento por grafemas, confusables generados por LLM, número de motores TTS) sobre el rendimiento final. Es relevante ahora porque los modelos KWS ligeros cuantizados a INT8 para ejecución en dispositivo (*on-device*) son la base de asistentes por voz y activación por palabra clave en móviles, wearables y dispositivos IoT, y este zoo ofrece variantes ya convertidas a ONNX y TFLite listas para integrar.

La información disponible no detalla la arquitectura interna, el número de parámetros ni la longitud de contexto de audio, por lo que esos campos se marcan como no disponibles. El repositorio ocupa 0.0 GB según Hugging Face y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia GE2E-KWS; modelos de deteccion de palabras clave) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (checkpoints ONNX y TFLite) |
| Idiomas soportados | ingles (conjunto de ablaciones en ingles controlado; no se enumeran otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y TFLite (INT8) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de la etiqueta `ge2e-kws` y la librería `ge2e-kws`, ni indica el número de parámetros, la profundidad de la red ni el tipo de entrada (por ejemplo, features espectrales o embeddings). Lo que sí documenta es el diseño experimental: una escalera progresiva de seis papers en inglés controlado y dos paneles de ablación. El Panel A estudia el ratio de mezcla entre audio real y audio sintético TTS, con variantes `0real_100tts`, `25real_75tts` y `75real_25tts`; el Panel B estudia la diversidad de TTS con tres motores, incluyendo `tts_kokoro_single`, `tts_kokoro_multi` y `tts_kokoro_piper`.

Los nombres de los runs de la escalera indican las técnicas probadas: línea base con pérdida triplet (`en_tiny_triplet_baseline`), solo datos reales (`en_tiny_real`), solo datos sintéticos (`en_tiny_synth`), aumento con confusables generados por LLM (`en_tiny_llm_confusable`) y aumento a nivel de grafema (`en_tiny_grapheme_aug`). No se especifica el volumen de horas de audio, la composición del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO; en KWS estos mecanismos no son habituales, pero no se confirma en la información disponible.

## Capacidades

- Detección de palabras clave (*keyword spotting*) en audio en inglés, con salida de puntuación de detección por ventana de streaming.
- Ejecución en dispositivo mediante checkpoints cuantizados a INT8 en ONNX y TFLite.
- Evaluación en escenarios de streaming con métrica FRR@1FA/hr (tasa de rechazo falso a una falsa alarma por hora).
- Evaluación frente a audio aumentado (`G-Aug c-AUC`) y frente a casos difíciles (`LP-Hard DET`).
- Variantes entrenadas con datos reales, con TTS y con mezclas de ambos, lo que permite seleccionar el compromiso entre coste de datos y rendimiento.
- No se documentan capacidades de reconocimiento de voz general, transcripción, traducción, diálogo ni visión.

## Casos de uso

- Activación por palabra clave en dispositivos IoT y wearables: los checkpoints INT8 en TFLite están pensados para microcontroladores y DSP con presupuesto de memoria reducido; se elegiría la variante con menor FRR@1FA/hr en streaming, por ejemplo `en_tiny_synth` (54.80%) o `en_tiny_mix_75real_25tts` (55.60%).
- Asistentes de voz en móvil con modo de escucha permanente: la métrica FRR@1FA/hr permite fijar el umbral de detección para limitar falsas activaciones a una por hora, y el formato ONNX facilita la integración en runners como ONNX Runtime Mobile.
- Selección de estrategia de datos para un equipo que no dispone de corpus real etiquetado: los resultados del Panel A muestran que entrenar solo con TTS (`en_tiny_mix_0real_100tts`, 23.86% DET-AUC) degrada gravemente el rendimiento, mientras que una mezcla 25/75 (`en_tiny_mix_25real_75tts`, 3.05% DET-AUC) se acerca a la línea base, lo que sirve de guía para planificar la recolección de audio.
- Evaluación comparativa de motores TTS para generación de datos sintéticos: el Panel B permite decidir entre un único motor Kokoro (`tts_kokoro_single`, 19.24% G-Aug c-AUC) y varios motores (`tts_kokoro_multi`, 6.55% G-Aug c-AUC), lo que orienta la configuración del pipeline de aumento de datos.
- Investigación reproducible en KWS: los checkpoints sirven como referencia para replicar ablaciones sobre augmentación por grafemas o confusables generados por LLM, comparando directamente con las cifras publicadas.
- Filtrado previo en pipelines de audio: un detector KWS ligero puede actuar como primera etapa que descarta segmentos sin palabra clave antes de enviar audio a un modelo ASR o LLM de mayor coste.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (todas las métricas son porcentajes y cuanto menor, mejor):

| Run | SC DET-AUC | SC c-AUC | G-Aug c-AUC | LP-Hard DET | Stream FRR@1FA/hr |
|---|---:|---:|---:|---:|---:|
| `en_tiny_triplet_baseline` | 3.44% | 11.34% | 11.87% | 26.14% | 62.40% |
| `en_tiny_real` | 2.68% | 11.88% | 11.67% | 26.90% | 84.00% |
| `en_tiny_synth` | 2.53% | 10.61% | 8.81% | 29.04% | 54.80% |
| `en_tiny_llm_confusable` | 3.96% | 10.72% | 11.47% | 31.20% | 96.40% |
| `en_tiny_grapheme_aug` | 3.01% | 11.36% | 8.12% | 33.55% | 73.20% |
| `en_tiny_mix_0real_100tts` | 23.86% | 31.76% | 16.36% | 42.70% | 100.00% |
| `en_tiny_mix_25real_75tts` | 3.05% | 11.42% | 8.10% | 35.90% | 94.80% |
| `en_tiny_mix_75real_25tts` | 2.66% | 10.72% | 9.93% | 34.21% | 55.60% |
| `tts_kokoro_single` | 4.54% | 15.44% | 19.24% | 32.58% | 79.60% |
| `tts_kokoro_multi` | 2.68% | 11.43% | 6.55% | 30.75% | 76.40% |
| `tts_kokoro_piper` | 2.80% | 11.52% | 9.33% | 34.49% | 81.20% |

No se han publicado resultados comparativos frente a otros modelos de KWS externos (por ejemplo, Google Speech Commands o Hello Edge) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indica el número de parámetros; los checkpoints son INT8 y el repositorio ocupa 0.0 GB según Hugging Face, lo que sugiere modelos pequeños, pero no hay cifra confirmada).
- GPU recomendadas: no disponible. Por el formato (TFLite y ONNX INT8), el objetivo declarado es la ejecución en dispositivo más que en GPU de servidor.
- Ejecución en GPU de consumo: no confirmada, aunque el tamaño de repositorio y la cuantización INT8 apuntan a que cabría en cualquier GPU de consumo e incluso en CPU; no hay datos oficiales.
- Opciones de despliegue: inferencia con ONNX Runtime (escritorio, móvil y web) y con TFLite (Android, iOS, microcontroladores). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La única métrica de streaming publicada es FRR@1FA/hr, que mide tasa de rechazo falso, no latencia.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Dentro del propio zoo, la comparación entre variantes es la siguiente:

| Variante | DET-AUC | FRR@1FA/hr | Nota |
|---|---:|---:|---|
| `en_tiny_real` | 2.68% | 84.00% | mejor DET-AUC con datos reales |
| `en_tiny_synth` | 2.53% | 54.80% | mejor DET-AUC global y buen FRR |
| `tts_kokoro_single` | 4.54% | 79.60% | peor G-Aug c-AUC (19.24%) |
| `en_tiny_mix_0real_100tts` | 23.86% | 100.00% | degradación severa sin datos reales |

## Limitaciones y advertencias

- El autor advierte de que no es un producto oficialmente soportado por Google; no hay garantía de soporte ni de mantenimiento.
- No se documentan sesgos conocidos, pero al estar entrenado solo en inglés controlado, el rendimiento fuera de ese dominio (acentos, ruido de fondo, otros idiomas) no está medido.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de falsas activaciones: la métrica FRR@1FA/hr varía entre 54.80% y 100.00% según la variante, lo que obliga a calibrar el umbral por caso de uso.
- Las métricas publicadas corresponden a evaluaciones internas del autor; no hay verificación independiente ni comparación con líneas base externas.
- La variante `en_tiny_mix_0real_100tts` muestra que entrenar solo con TTS produce un rendimiento muy degradado (23.86% DET-AUC); no debe usarse en producción.
- La licencia Apache 2.0 permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales, pero tampoco se aporta un NOTICE o aviso legal específico más allá de la nota de no soporte de Google.
- El repositorio no registra descargas ni likes, y la fecha de actualización es la misma que la de creación, lo que sugiere una publicación reciente sin validación comunitaria.
- No se especifica el preprocesado de audio esperado (frecuencia de muestreo, tipo de features, tamaño de ventana), dato crítico para integrar los checkpoints correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ge2e-kws-ablation-zoo
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
