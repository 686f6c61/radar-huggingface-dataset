# nikh360pro/capsbro-indic-conformer

## Resumen

CapsBro IndicConformer es un paquete de modelos de reconocimiento automatico del habla (ASR) derivado de AI4Bharat IndicConformer 600M multilingual, publicado por el usuario nikh360pro. No se trata de un modelo entrenado desde cero, sino de una redistribucion de los pesos originales convertidos a ONNX con cuantizacion int8 y empaquetados para su uso con la libreria sherpa-onnx. El repositorio contiene un fichero independiente por idioma (bengali, gujarati, kannada, malayo, marathi, punyabi, tamil y telugu) mas un vocabulario de tokens compartido.

El modelo resuelve el problema de la transcripcion de voz en ocho lenguas indias sobre hardware modesto: al estar en int8 y en formato ONNX, puede ejecutarse en CPU sin GPU y con una huella de memoria reducida, lo que lo hace adecuado para subtitulado en tiempo real o procesamiento por lotes en entornos con recursos limitados. Su relevancia actual radica en la escasez de sistemas ASR abiertos y ligeros para lenguas indias con licencia permisiva.

La arquitectura subyacente es un Conformer con cabecera CTC de aproximadamente 600 millones de parametros, heredada del modelo de AI4Bharat. El repositorio ocupa 5,3 GB, lo que incluye los ocho ficheros int8 y el vocabulario. La licencia es MIT, igual que la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con cabecera CTC (heredada de ai4bharat/indic-conformer-600m-multilingual) |
| Parametros totales | aproximadamente 600 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (un fichero ONNX por idioma) |
| Idiomas soportados | bengali (bn), gujarati (gu), kannada (kn), malayo (ml), marathi (mr), punyabi (pa), tamil (ta), telugu (te) |
| Licencia | MIT |
| Formato de pesos | ONNX int8 (sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo base es un Conformer, es decir, un transformer que combina bloques de autoatencion con convoluciones depthwise para capturar dependencias locales y globales en la senal de audio. La salida se decodifica mediante una cabecera CTC (Connectionist Temporal Classification), lo que permite alineamientos sin necesidad de segmentacion previa y simplifica la inferencia en streaming. El modelo original de AI4Bharat se entreno de forma multilingue para ocho lenguas indias, aunque los detalles concretos sobre volumen de datos, composicion del corpus y posibles fases de ajuste fino no estan disponibles en la informacion proporcionada.

La innovacion de este repositorio no esta en el entrenamiento, sino en el empaquetado: la conversion a ONNX con cuantizacion int8 reduce el peso y acelera la inferencia en CPU, y la separacion en un fichero por idioma permite cargar solo el modelo necesario. Los ficheros se copian sin modificaciones desde el repositorio Docglasses-AI/indic-conformer-600m-sherpa-onnx-int8.

## Capacidades

- Reconocimiento automatico del habla (transcripcion audio a texto) en ocho lenguas indias.
- Decodificacion CTC, adecuada para inferencia en streaming y por lotes.
- Ejecucion en CPU gracias al formato ONNX int8, sin requerir GPU.
- Integracion nativa con sherpa-onnx, lo que facilita su uso en aplicaciones de escritorio, moviles y sistemas embebidos.
- Un fichero de modelo independiente por idioma, con vocabulario compartido (indicconformer-tokens.txt).
- No se documentan capacidades de traduccion, diarizacion, puntuacion automatica ni deteccion de idioma.

## Casos de uso

- Subtitulado en tiempo real: el modelo puede transcribir audio en directo en cualquiera de las ocho lenguas con baja latencia al ejecutarse en CPU mediante sherpa-onnx, lo que encaja en herramientas de videoconferencia o retransmision.
- Generacion de subtitulos para video bajo demanda: procesamiento por lotes de pistas de audio para producir ficheros de texto alineados, con un fichero de modelo por idioma que se carga segun la pista.
- Asistentes de voz sin conexion: al no requerir GPU ni servicios en la nube, puede embeberse en aplicaciones de escritorio o moviles que necesiten dictado o comandos por voz en lenguas indias.
- Transcripcion de reuniones y actas: conversion de grabaciones multilingues a texto para su posterior indexacion o resumen, aprovechando que el paquete cubre ocho idiomas habituales en la India.
- Accesibilidad: generacion de subtitulos automaticos para personas con discapacidad auditiva en contenido audiovisual en bengali, tamil, telugu u otras lenguas soportadas.
- Archivado y busqueda de audio: transcripcion masiva de archivos de audio historicos para permitir busqueda por texto en emisoras de radio o archivos institucionales.
- Investigacion en ASR de bajos recursos: punto de partida ligero y reproducible para experimentos con lenguas indias sin necesidad de infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso habitual, ya que el formato ONNX int8 esta pensado para ejecucion en CPU; en GPU, la huella seria de aproximadamente 0,6 GB por el tamano del modelo en int8, aunque no se documenta soporte GPU especifico.
- GPU recomendadas: no disponibles; el paquete esta orientado a CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de memoria libre, aunque el uso previsto es CPU.
- Opciones de despliegue: sherpa-onnx (libreria principal), con soporte para C++, Python, C#, Java, Kotlin y otros bindings del proyecto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| CapsBro IndicConformer (este) | aproximadamente 600 M | 8 lenguas indias | ONNX int8 | MIT | no disponible |
| ai4bharat/indic-conformer-600m-multilingual | aproximadamente 600 M | 8 lenguas indias | safetensors / PyTorch | MIT | no disponible |
| Docglasses-AI/indic-conformer-600m-sherpa-onnx-int8 | aproximadamente 600 M | 8 lenguas indias | ONNX int8 | MIT | no disponible |
| Whisper large-v3 | 1550 M | multilingue (incluye varias lenguas indias) | safetensors, GGUF, ONNX | MIT | 30 s de audio |

La comparativa con Whisper es orientativa: Whisper cubre mas idiomas y tareas (traduccion, deteccion de idioma), pero es mas pesado y no esta especializado en lenguas indias. Los tres primeros comparten esencialmente los mismos pesos; las diferencias estan en el empaquetado.

## Limitaciones y advertencias

- Es una redistribucion de pesos ajenos: el merito del entrenamiento corresponde a AI4Bharat y la conversion a Docglasses-AI; el autor de este repositorio solo copia los ficheros.
- El repositorio no incluye documentacion sobre el proceso de cuantizacion ni sobre la perdida de precision respecto al modelo original en float32.
- Solo cubre ocho lenguas indias; no soporta castellano ni otras lenguas no listadas.
- No se documentan capacidades de puntuacion, mayusculas, marcas de tiempo o diarizacion, por lo que la salida sera texto plano en el alfabeto nativo.
- Riesgo de errores en audio con ruido, acentos marcados o cambio de codigo entre lenguas, comun en habla real india; no se aportan tasas de error (WER) para cuantificar este riesgo.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y citar adecuadamente a AI4Bharat.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion independiente.
- La fecha de creacion indicada (2026) es posterior a la de esta ficha en algunos entornos; conviene verificar la integridad de los ficheros antes de desplegarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nikh360pro/capsbro-indic-conformer
- Modelo base: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- Repositorio de origen del empaquetado: https://huggingface.co/Docglasses-AI/indic-conformer-600m-sherpa-onnx-int8
- Proyecto sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- AI4Bharat: https://ai4bharat.org
