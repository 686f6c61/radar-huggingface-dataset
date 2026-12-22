# Soothsayer-CK/whisper-large-v3-hebrew

## Resumen

Soothsayer-CK/whisper-large-v3-hebrew es una redistribucion del modelo de reconocimiento automatico del habla (ASR) ivrit-ai/whisper-large-v3, especializado en hebreo y derivado de la arquitectura Whisper large-v3 de OpenAI. El repositorio lo mantiene el usuario Soothsayer-CK para el proyecto Soothsayer Saga, que descarga los pesos desde esta copia; el modelo original es obra de ivrit.ai, que no respalda esta redistribucion.

El valor anadido de esta copia no es el entrenamiento (que no realiza el autor del repositorio) sino el empaquetado en dos formatos de inferencia: un fichero GGML renombrado del original (3,10 GB) y una exportacion ONNX cuantizada a int8 pensada para CPU sin AVX2, con el preprocesado de audio integrado para aceptar directamente audio a 16 kHz. El repositorio ocupa 5,0 GB en total.

Es relevante para desarrolladores que necesitan transcripcion de audio en hebreo en entornos sin GPU o con CPU antiguas, ya que la variante ONNX reduce el requisito de hardware frente a los pesos completos en punto flotante. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | no disponible (arquitectura large-v3; el repo no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | GGML (fichero de 3,10 GB); ONNX int8 con redondeo a 7 bits por canal y algunas capas en float16 |
| Idiomas soportados | hebreo (modelo especializado); el repo no declara lista de idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGML (.bin) y ONNX (.onnx + .onnx.data) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper large-v3, un transformer encoder-decoder para ASR que procesa ventanas de audio de 30 segundos y genera texto token a token. El modelo original fue ajustado al hebreo por ivrit.ai; esta copia no aporta entrenamiento adicional ni datos nuevos, solo reempaquetado.

Los cambios documentados son dos. Primero, el fichero GGML es el de ivrit.ai renombrado. Segundo, la version ONNX se exporto desde el mismo modelo para CPU sin AVX2, con los pesos redondeados a 7 bits por canal (algunas capas mantenidas en float16) y la preparacion de audio integrada, de modo que la entrada es audio a 16 kHz. No se documentan detalles del dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en hebreo sobre grabaciones de audio.
- Transcripcion de audio a 16 kHz en la variante ONNX, con preprocesado integrado.
- Inferencia en CPU sin AVX2 mediante la exportacion ONNX int8.
- Inferencia con el formato GGML (compatible con runtimes basados en GGML/whisper.cpp).
- No se documentan capacidades de traduccion, diarizacion, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y entrevistas en hebreo en servidores sin GPU: la variante ONNX int8 permite ejecutar la inferencia en CPU sin AVX2, lo que cubre maquinas antiguas o entornos virtualizados con instrucciones SIMD limitadas.
- Archivado y busqueda de contenido audiovisual en hebreo: transcribir grabaciones para indexarlas y hacerlas buscables por texto, usando el fichero GGML con un runtime whisper.cpp en equipos de escritorio.
- Subtitulado de videos en hebreo: generar transcripciones por tramos de audio de hasta 30 segundos, que es la ventana nativa de Whisper large-v3.
- Integracion en el proyecto Soothsayer Saga: el repositorio existe precisamente para que ese proyecto descargue los pesos desde una ubicacion fija con checksums SHA256 verificables.
- Procesamiento por lotes de llamadas o notas de voz en hebreo: desplegar la version ONNX en un servicio CPU y procesar ficheros de 16 kHz sin dependencia de GPU.
- Prototipado local en portatiles: usar el GGML de 3,10 GB para pruebas de ASR en hebreo sin infraestructura cloud, aceptando los tiempos de inferencia de CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El fichero GGML ocupa 3,10 GB en disco; la variante ONNX int8 suma aproximadamente 1,9 GB en dos pares de ficheros (.onnx + .onnx.data) mas 1,2 MB de tokens.
- GPU recomendadas: no disponibles; el empaquetado ONNX esta orientado explicitamente a CPU sin AVX2.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano de 3,10 GB del GGML es compatible con GPUs de consumo con al menos 4 GB de memoria, aunque el repo no lo declara.
- Opciones de despliegue: runtimes GGML/whisper.cpp para el fichero .bin; ONNX Runtime para los ficheros .onnx con audio de entrada a 16 kHz.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soothsayer-CK/whisper-large-v3-hebrew | no disponible (large-v3) | ventana de audio de 30 s | no disponible | Apache-2.0 | GGML y ONNX en este repo |
| ivrit-ai/whisper-large-v3 | no disponible (large-v3) | ventana de audio de 30 s | no disponible | Apache-2.0 | modelo original en Hugging Face |
| Whisper large-v3 (OpenAI) | no disponible | ventana de audio de 30 s | no disponible | MIT (segun el modelo original de OpenAI) | pesos originales en Hugging Face |

La diferencia practica frente al modelo original de ivrit.ai es el empaquetado: esta copia anade la exportacion ONNX int8 para CPU sin AVX2 y el fichero GGML renombrado, con checksums SHA256.

## Limitaciones y advertencias

- Es una copia no oficial: ivrit.ai no respalda esta redistribucion, segun la propia model card.
- El autor del repositorio no ha entrenado el modelo; cualquier limitacion del modelo original en hebreo se hereda sin cambios.
- La cuantizacion ONNX a 7 bits por canal puede degradar la precision de transcripcion respecto a los pesos originales; no se publican metricas comparativas.
- La ventana de audio nativa de Whisper es de 30 segundos; audios mas largos requieren troceado externo.
- El modelo esta especializado en hebreo; no se declara soporte para otros idiomas.
- Riesgo de alucinacion en pasajes de audio con ruido, silencio o habla solapada, comportamiento conocido de la familia Whisper; no hay evaluacion publicada para esta copia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de los ficheros mas alla de los checksums incluidos.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar el aviso de licencia y la atribucion a ivrit.ai.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soothsayer-CK/whisper-large-v3-hebrew
- Modelo original: https://huggingface.co/ivrit-ai/whisper-large-v3
