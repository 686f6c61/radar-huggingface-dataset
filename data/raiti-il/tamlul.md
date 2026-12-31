# raiti-il/tamlul

## Resumen

`raiti-il/tamlul` es un repositorio de modelos y ficheros ONNX de reconocimiento automático del habla (ASR) en hebreo, empaquetados para su ejecución en el navegador mediante TensorFlow.js y sherpa-onnx. No se trata de un modelo entrenado por el autor, sino de una compilación de exportaciones ONNX y cuantizaciones de varios modelos ASR hebreos de terceros, con el objetivo de ofrecer alternativas ligeras y ejecutables en cliente sin depender de infraestructura de servidor.

El repositorio agrupa varios backends distintos bajo un mismo espacio: modelos de tipo transducer (Zipformer2) en formato encoder/decoder/joiner, modelos Whisper large-v3 y large-v3-turbo convertidos, y un clasificador de sonido YAMNet como componente auxiliar. Los pesos se distribuyen en cuantizaciones INT8 y 4 bits para reducir el tamaño de descarga, con un repositorio total de 4,5 GB.

Es relevante ahora porque demuestra un patrón práctico de despliegue de ASR hebreo totalmente en cliente (on-device), con licencias permisivas (Apache 2.0, MIT, CC BY 4.0) y una cadena de dependencias trazable hacia modelos base de ivrit.ai, asfberlin, kolai-he y thewh1teagle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Varios backends en ONNX: Zipformer2 (transducer), Whisper large-v3 / large-v3-turbo, YAMNet (clasificador de audio) |
| Parametros totales | No disponible (no declarado; los modelos base son de escala tipo 66M y Whisper large, sin conteo agregado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (repositorio ASR; no se declara ventana de entrada) |
| Tipos de cuantizacion | INT8 (duo, giga, fast), 4 bits (big) |
| Idiomas soportados | Hebreo (he) |
| Licencia | Mixta: Apache 2.0, MIT y CC BY 4.0 (identificador en Hugging Face: mixed-apache-2.0-mit-and-cc-by-4.0) |
| Formato de pesos | ONNX (ficheros encoder/decoder/joiner y tokens.txt), más yamnet.onnx |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: empaqueta exportaciones y conversiones de modelos existentes. El grupo `duo/` contiene un export INT8 (`s1-wise85-offline`) de Zipformer2 hebreo basado en `ttv20/zipformer2-he-personal-v5`, adaptado a su vez del Zipformer2 de Yakov Kolani vía ivrit.ai; emplea la estructura típica de transducer con ficheros `encoder.onnx`, `decoder.onnx`, `joiner.onnx` y vocabulario en `tokens.txt`. El mismo Zipformer2 de 66 millones de parámetros aparece en `fast/` como export INT8 de sherpa-onnx y en `duo/giga.onnx` procedente de `asfberlin/fast-hebrew-asr` con export ONNX y cuantización de 8 bits.

Los grupos `he/` y `he3/` corresponden a Whisper large-v3-turbo (vía `showf/hebstt-he-v11-ct2`) y Whisper large-v3 (vía `ivrit-ai/whisper-large-v3`), ambos convertidos a ONNX. El grupo `big/` es una conversión con cuantización de 4 bits de `kolai-he/KolAI-STT` (v16A85, Apache 2.0). `yamnet.onnx` es el clasificador de sonido de Google convertido a ONNX. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de ajuste (RLHF/DPO) porque el autor del repositorio no entrena: solo exporta. La principal innovación técnica es la conversión a ONNX con cuantización agresiva y la integración con sherpa-onnx para inferencia en cliente.

## Capacidades

- Reconocimiento automático del habla en hebreo (ASR) offline, incluyendo variantes transducers (Zipformer2) y variantes Whisper large-v3 / large-v3-turbo.
- Ejecución en el navegador mediante TensorFlow.js y sherpa-onnx, sin backend en servidor.
- Exportaciones cuantizadas (INT8 y 4 bits) para reducir tamaño y latencia en cliente.
- Clasificación de eventos de audio con YAMNet (componente auxiliar, no ASR).
- Salida de transcripción a texto con vocabulario específico de hebreo (tokens.txt).
- No se declaran capacidades de tool calling, agentes, razonamiento multietapa, visión ni audio generativo.
- No se declara modo "thinking" ni etiquetas think.

## Casos de uso

- Transcripción de audio en aplicaciones web hebreas: se pueden cargar los ficheros ONNX con TensorFlow.js y transcribir la voz del usuario localmente, lo que evita enviar datos de audio a servidores externos y cumple requisitos de privacidad.
- Subtitulado de vídeo o grabaciones en hebreo: el modelo Whisper large-v3-turbo (`he/`) ofrece una variante de mayor calidad para transcripción offline de contenido grabado, ejecutable en cliente o en servidor ligero.
- Reconocimiento de voz en tiempo real: el Zipformer2 de 66M de parámetros en INT8 (`fast/`, `duo/`) es adecuado para streaming en dispositivos con recursos limitados, gracias a su tamaño reducido y a su arquitectura prepared para inferencia incremental.
- Atención a usuarios con discapacidad auditiva en aplicaciones web: la disponibilidad de ONNX y sherpa-onnx permite integrar autor subtítulos en tiempo de ejecución en el navegador, sin latencia de red.
- Procesamiento por lotes en servidor sin GPU: al ser ficheros ONNX de bajo peso y 8 bits, se pueden ejecutar en CPU para transcribir archivos de audio en pipelines de ETL o archivado de locuciones.
- Detección de eventos sonoros complementaria: YAMNet (`yamnet.onnx`) permite clasificar sonidos (ruido, música, señales) junto a la transcripción en aplicaciones de monitoreo o análisis de contenido.
- Investigación y evaluación de ASR hebreo: el repositorio reúne varias alternativas en un mismo formato, útil para comparar calidad y rendimiento de Zipformer2 vs. Whisper en un entorno homogéneo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio total pesa 4,5 GB y las variantes cuantizadas INT8 (Zipformer2 de 66M y `giga`) deberían caber en un pequeño margen de memoria (<1-2 GB), mientras que las variantes Whisper large-v3 requieren del orden de varios GB en FP16. Las cifras no están confirmadas por el autor.
- GPU recomendadas: no disponibles; por el perfil de los modelos base, GPU de clase RTX 4090 o A100 son suficientes para Whisper large-v3, y el Zipformer2 puede ejecutarse en GPU de gama consumer.
- Ejecución en GPU consumer: las variantes Zipformer2 INT8 y el modelo `giga` deberían poder ejecutarse en GPUs genéricas con poca memoria; no hay confirmación oficial.
- Opciones de despliegue: TensorFlow.js (navegador), sherpa-onnx, conversión a otros runtimes ONNX; también es posible usar el runtime ONNX en CPU o GPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raiti-il/tamlul | No disponible (compilación de modelos de tipo 66M y Whisper large) | No disponible | Sin benchmarks publicados | Mixta (Apache 2.0, MIT, CC BY 4.0) | ONNX en Hugging Face |
| ttv20/zipformer2-he-personal-v5 | 66M (según modelo base) | No disponible | No disponible en la información | No disponible | Hugging Face |
| asfberlin/fast-hebrew-asr | No disponible | No disponible | No disponible en la información | MIT | Hugging Face |
| kolai-he/KolAI-STT | No disponible | No disponible | No disponible en la información | Apache 2.0 | Hugging Face |

La comparativa no dispone de datos de rendimiento para ninguno de los modelos en la información proporcionada; los modelos listados son las fuentes de las que se derivan los ONNX del repositorio.

## Limitaciones y advertencias

- Repositorio de agregación, no un modelo único: el usuario debe seleccionar el grupo concreto (`duo`, `fast`, `big`, `he`, `he3`) según calidad y coste.
- Solo cubre hebreo; no se declara soporte multilingüe.
- No se publican benchmarks ni métricas de calidad (WER/CER), por lo que no hay evidencia objetiva comparativa.
- Riesgo de alucinación y errores propios de ASR: Whisper tiene tendencia conocida a inventar texto en silencios o audio de baja calidad; no hay mitigaciones documentadas por el autor.
- Licencia mixta: el uso comercial exige verificar la licencia de cada subconjunto (Apache 2.0, MIT, CC BY 4.0) y respetar la atribución de los autores originales (ivrit.ai, thewh1teagle, kolai-he, asfberlin, showf, Google YAMNet).
- Los modelos base provienen de múltiples fuentes y no se describen datos de entrenamiento ni sesgos; hay riesgo de sesgos de dominio o de acento no documentados.
- Requisitos de memoria para las variantes Whisper large no están cuantificados y pueden ser altos en cliente.
- Actualización reciente (diciembre de 2026) con 0 descargas en el momento de la consulta: escaso historial de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/raiti-il/tamlul
- Model card (licencia): https://huggingface.co/raiti-il/tamlul/blob/main/README.md
- ttv20/zipformer2-he-personal-v5: https://huggingface.co/ttv20/zipformer2-he-personal-v5
- Yakov Kolani zipformer2 (thewh1teagle): https://huggingface.co/thewh1teagle/zipformer2-66m-streaming-he
- ivrit-ai zipformer2: https://huggingface.co/ivrit-ai/zipformer2-66m-streaming-he
- ivrit-ai en proyecto: https://www.ivrit.ai
- asfberlin/fast-hebrew-asr: https://huggingface.co/asfberlin/fast-hebrew-asr
- kolai-he/KolAI-STT: https://huggingface.co/kolai-he/KolAI-STT
- ivrit-ai/whisper-large-v3: https://huggingface.co/ivrit-ai/whisper-large-v3
- ivrit-ai/whisper-large-v3-turbo: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- showf/hebstt-he-v11-ct2: https://huggingface.co/showf/hebstt-he-v11-ct2
- YAMNet (TensorFlow models): https://github.com/tensorflow/models/tree/master/research/audioset/yamnet
- CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
