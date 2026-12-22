# Soothsayer-CK/granite-speech-5.0-470m-turboctc

## Resumen

Granite Speech 5.0 470M TurboCTC es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por IBM, redistribuido en este repositorio por el usuario Soothsayer-CK para el proyecto Soothsayer Saga. Se trata de un modelo compacto de 473 millones de parámetros orientado a transcripción rápida, con soporte para inglés, francés, alemán, español, portugués, italiano y japonés.

El repositorio ofrece únicamente versiones cuantizadas y exportadas del modelo original de IBM: un GGUF en Q4_K_M (0,28 GB) y un ONNX en int8 (0,55 GB) pensado para CPU sin AVX2. La relevancia de esta copia radica en que facilita el despliegue en entornos con recursos limitados, con formatos listos para motores de inferencia ligeros.

La licencia Apache-2.0 se mantiene respecto al modelo original. El autor de la copia declara explícitamente que no es trabajo suyo y que IBM no respalda esta redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de IBM, detalles no incluidos en la información proporcionada) |
| Parametros totales | 473.014.752 (473M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M; ONNX int8 (pesos redondeados a 7 bits por canal, algunas capas en float16) |
| Idiomas soportados | inglés, francés, alemán, español, portugués, italiano y japonés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF y ONNX |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base de IBM (`ibm-granite/granite-speech-5.0-470m-turboctc`). El nombre "TurboCTC" sugiere el uso de decodificación CTC (Connectionist Temporal Classification), habitual en modelos ASR rápidos, pero no se confirma en la documentación disponible. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento o ajuste fino supervisado.

En cuanto a las modificaciones de esta copia: el GGUF se convirtió desde los pesos originales de IBM y se cuantizó a Q4_K_M; la versión ONNX se exportó desde el mismo modelo con pesos redondeados a 7 bits por canal (algunas capas en float16) e incluye el preprocesado de audio integrado, aceptando audio a 16 kHz. El repositorio incluye un archivo `SHA256SUMS` con las sumas de verificación de cada fichero.

## Capacidades

- Reconocimiento automático del habla en siete idiomas: inglés, francés, alemán, español, portugués, italiano y japonés.
- Transcripción rápida orientada a baja latencia (según la denominación "TurboCTC").
- Inferencia en CPU mediante ONNX int8, sin requerir AVX2.
- Inferencia con cuantización Q4_K_M en GGUF para motores ligeros.
- Preprocesado de audio integrado en la versión ONNX (entrada de audio a 16 kHz).
- No se documentan capacidades de traducción, diarización, tool calling ni agentes.

## Casos de uso

- Transcripción de reuniones y notas de voz en aplicaciones de escritorio: el tamaño reducido (0,28 GB en GGUF Q4_K_M) permite ejecutar la transcripción localmente en portátiles sin GPU dedicada.
- Subtitulado automático de vídeo en varios idiomas: al cubrir siete idiomas, puede generar subtítulos para contenido en inglés, español, francés, alemán, portugués, italiano o japonés desde un único modelo.
- Atención al cliente con entrada por voz: la versión ONNX int8 con preprocesado integrado a 16 kHz simplifica la integración en backends CPU para transcribir llamadas o mensajes de voz.
- Asistentes de voz para dispositivos embebidos: el bajo consumo de memoria y la compatibilidad con CPU sin AVX2 lo hacen adecuado para hardware modesto o entornos edge.
- Accesibilidad: generación de transcripciones en tiempo real para personas con dificultades auditivas en aplicaciones web o móviles.
- Pipelines de análisis de audio masivo: procesar grandes volúmenes de grabaciones en servidores CPU mediante ONNX, evitando el coste de GPU.
- Integración en el proyecto Soothsayer Saga: el repositorio existe específicamente para que dicho proyecto descargue el modelo, por lo que su uso principal es como dependencia de esa aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquiera de los formatos disponibles (0,28 GB en GGUF Q4_K_M; 0,55 GB en ONNX int8), más el espacio de trabajo de inferencia.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con al menos 1-2 GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna (por ejemplo, GTX 1650, RTX 3060, RTX 4090) e incluso en iGPU con memoria compartida.
- Despliegue: la versión ONNX está pensada para CPU sin AVX2; el GGUF Q4_K_M puede ejecutarse con motores compatibles con GGUF (como llama.cpp u Ollama, siempre que soporten la arquitectura del modelo base). No se indica soporte explícito de vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos | Notas |
|---|---|---|---|---|---|---|
| Granite Speech 5.0 470M TurboCTC (esta copia) | 473M | no disponible | 7 idiomas | Apache-2.0 | GGUF Q4_K_M, ONNX int8 | Copia cuantizada de IBM |
| ibm-granite/granite-speech-5.0-470m-turboctc | 473M | no disponible | 7 idiomas | Apache-2.0 | pesos originales (no detallados) | Modelo base oficial de IBM |
| Whisper small (OpenAI) | ~244M | no disponible en la información | multilingüe | MIT | múltiples | Alternativa ASR ampliamente usada; datos no verificados en esta búsqueda |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Esta es una copia no oficial: IBM no respalda ni mantiene este repositorio, y el autor original no participa en su actualización.
- La versión ONNX está destinada a CPU sin AVX2 y usa pesos de 7 bits por canal con algunas capas en float16; puede haber una pérdida de precisión respecto a los pesos originales.
- No se documentan sesgos conocidos, pero al ser un modelo ASR multilingüe es esperable un rendimiento desigual entre idiomas y acentos.
- Riesgo de alucinación en transcripciones con audio ruidoso o de baja calidad: no se han publicado evaluaciones al respecto.
- No se especifica la longitud máxima de audio procesable ni el contexto del modelo.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar el fichero `LICENSE` incluido en el repositorio.
- Al ser una redistribución con 204 descargas y 0 likes, el soporte de la comunidad es mínimo; para producción se recomienda partir del repositorio oficial de IBM.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/Soothsayer-CK/granite-speech-5.0-470m-turboctc
- Modelo base oficial de IBM: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
