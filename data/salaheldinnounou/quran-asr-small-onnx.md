# SalaheldinNounou/quran-asr-small-onnx

## Resumen

`SalaheldinNounou/quran-asr-small-onnx` es una copia sin modificaciones del fichero `model.int8.onnx` del modelo Abdou/quran-asr-small, un sistema de reconocimiento automático del habla (ASR) especializado en recitación coránica en árabe. El modelo original lo desarrolla Abdeladim Fadheli y esta réplica la publica el usuario SalaheldinNounou para su uso en Mutqin, una aplicación personal de memorización del Corán que sigue la recitación en directo en el propio dispositivo, sin enviar audio a ningún servidor.

La arquitectura es un Conformer con cabecera CTC (Connectionist Temporal Classification), cuantizado a int8 y exportado a formato ONNX para inferencia en dispositivo. El único artefacto publicado ocupa 36.081.762 bytes (aproximadamente 36 MB), lo que permite ejecutarlo en teléfonos y equipos con recursos muy limitados. Es relevante porque demuestra un caso de uso de ASR de dominio muy restringido (árabe coránico con reglas de recitación) donde un modelo pequeño y cuantizado supera en despliegue práctico a modelos generalistas mucho más grandes.

El repositorio en Hugging Face no incluye tarjeta de modelo propia más allá de la atribución al modelo base, ni pesos en otros formatos, ni código de entrenamiento o inferencia. Toda la documentación técnica, resultados y código deben consultarse en la página del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con cabecera CTC |
| Parametros totales | no disponible (el fichero ONNX int8 ocupa 36.081.762 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | MIT (codigo y pesos; las grabaciones de entrenamiento tienen sus propios terminos) |
| Formato de pesos | ONNX (`quran-asr-small.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la familia Conformer-CTC: bloques Conformer que combinan auto-atención y convolución para capturar dependencias locales y globales en la señal de audio, con una cabecera CTC que permite alineación sin necesidad de transcripciones a nivel de fotograma. La versión publicada en este repositorio es una cuantización int8 en ONNX del modelo `Abdou/quran-asr-small`, pensada para inferencia en dispositivo.

No se dispone en este repositorio de datos sobre el número de tokens o horas de audio empleados en el entrenamiento, la composición del dataset ni si hubo etapas de ajuste con RLHF o DPO. La tarjeta del modelo base menciona que las grabaciones de entrenamiento provienen de fuentes con licencias distintas, incluyendo IqraEval (CC BY-NC 4.0, no comercial) y EveryAyah (sin licencia declarada). El trabajo asociado es el artículo "Small Conformer-CTC Models for On-Device Quranic Recitation Recognition" (DOI 10.5281/zenodo.23761691), donde deben consultarse los detalles de entrenamiento.

## Capacidades

- Reconocimiento automático del habla en árabe para recitación coránica.
- Salida de transcripción mediante decodificación CTC.
- Inferencia en dispositivo gracias a la cuantización int8 y al formato ONNX.
- Ejecución local sin envío de audio a servidores externos.
- Integración en aplicaciones móviles o de escritorio con runtimes ONNX.
- No se documentan capacidades de traducción, diarización, puntuación, tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Seguimiento en directo de la recitación: Mutqin usa el modelo para detectar en tiempo real qué versículo está recitando el usuario, aprovechando la inferencia local y el tamaño reducido del fichero int8.
- Aplicaciones de memorización del Corán: verificación de que la recitación del estudiante coincide con el texto esperado, con retroalimentación inmediata sin necesidad de conexión.
- Corrección de errores de recitación (tajwid): al comparar la transcripción del modelo con el texto de referencia se pueden señalar omisiones o palabras mal pronunciadas.
- Aplicaciones móviles sin conectividad: el modelo cabe en un paquete de unos 36 MB y puede ejecutarse en un teléfono, útil en entornos con conectividad limitada o para preservar la privacidad del audio.
- Sistemas de evaluación educativa: transcripción automática de grabaciones de alumnos para su posterior análisis por profesores.
- Investigación en ASR de dominio específico: punto de partida para experimentos de cuantización, ajuste fino o comparación de arquitecturas Conformer-CTC en árabe.
- Integración en dispositivos embebidos: el formato ONNX y la cuantización int8 permiten desplegarlo en placas con recursos limitados mediante ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del repositorio remite a la página del modelo base (Abdou/quran-asr-small) y al artículo asociado para consultar resultados.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el fichero int8 de 36 MB, incluyendo buffers de inferencia y audio de entrada; no se publican mediciones exactas.
- GPU recomendadas: no se especifican; por el tamaño del modelo, cualquier GPU moderna es suficiente, aunque está diseñado para CPU y dispositivos móviles.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en CPU de teléfono.
- Opciones de despliegue: ONNX Runtime (Python, C++, Android, iOS, web); no se distribuyen pesos en GGUF, safetensors ni otros formatos en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; el caso de uso declarado (seguimiento en directo en un teléfono) sugiere latencia lo bastante baja para streaming, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SalaheldinNounou/quran-asr-small-onnx | no disponible (36 MB int8) | no disponible | ONNX int8 | MIT | Hugging Face |
| Abdou/quran-asr-small | no disponible | no disponible | no disponible en este repositorio (incluye el ONNX original) | MIT | Hugging Face |
| Whisper small (OpenAI) | 244 M | 30 s de audio | safetensors, GGUF, etc. | MIT | Hugging Face, múltiples runtimes |

Whisper small es un modelo generalista multilingüe con muchos más parámetros, orientado a transcripción general y no específicamente a recitación coránica; no se dispone de comparación cuantitativa de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una copia sin cambios del fichero `model.int8.onnx` del modelo base; no incluye código de inferencia, tokenizador, configuración ni tarjeta técnica propia.
- Solo cubre árabe y, presumiblemente, el dominio de recitación coránica; no se garantiza su rendimiento en árabe conversacional ni en otros idiomas.
- La licencia MIT cubre código y pesos, pero no las grabaciones de entrenamiento: algunas son no comerciales (IqraEval, CC BY-NC 4.0) o sin licencia declarada (EveryAyah), por lo que el uso comercial requiere revisar la tarjeta del modelo original.
- Riesgo de alucinación inherente a los modelos CTC: en audio ruidoso o fuera de dominio puede producir transcripciones incorrectas o vacías.
- No se publican métricas de error (WER/CER), latencia ni evaluación independiente en este repositorio.
- El tamaño del repositorio aparece como 0.0 GB en los metadatos, aunque el fichero declarado ocupa 36.081.762 bytes; conviene verificar la integridad mediante el SHA-256 indicado en la tarjeta.
- Licencia MIT atribuida a Abdou (2026); cualquier uso en producción debe acreditar al autor original y al artículo asociado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SalaheldinNounou/quran-asr-small-onnx
- Modelo base: https://huggingface.co/Abdou/quran-asr-small
- Sección de licencia del modelo base: https://huggingface.co/Abdou/quran-asr-small#license
- Artículo: https://doi.org/10.5281/zenodo.23761691
- Commit de referencia del modelo base: `8671b275faf7169c20d2c852520a056c4c4b8cfa`
