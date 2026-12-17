# RafaelNerapps/arranjador-alinhador-pt

## Resumen

`RafaelNerapps/arranjador-alinhador-pt` es un modelo de reconocimiento automático de voz (ASR) en portugués, publicado por RafaelNerapps bajo licencia Apache 2.0. Se trata de una exportación a ONNX con cuantización int8 del modelo `lgris/sew-tiny-portuguese-cv8`, que a su vez deriva de la arquitectura SEW-tiny con una cabeza CTC entrenada en portugués. El autor no introduce cambios en los pesos más allá de la conversión de formato y la reducción de precisión a int8.

El propósito declarado es servir como motor de alineación entre letra y grabación dentro de la aplicación Arranjador Vocal, ejecutándose íntegramente en el propio teléfono móvil. La motivación principal es, por tanto, el despliegue en dispositivo (on-device) con requisitos mínimos de memoria y cómputo, no la obtención de máximas métricas de transcripción. El repositorio ocupa 0.0 GB según los metadatos de Hugging Face y no registra descargas ni likes en el momento de la consulta.

Su relevancia radica en ser un ejemplo de pipeline ASR compacto y portable (ONNX int8, CTC, sin dependencias de framework pesado) orientado a una tarea concreta de sincronización temporal, en lugar de transcripción generalista de alta precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEW (Squeeze-and-Excitation Waveform), variante tiny, con cabeza CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SEW-tiny del checkpoint base `lgris/sew-tiny-portuguese-cv8`. SEW (Squeeze-and-Excitation Waveform) es una familia de modelos de reconocimiento de voz que combina un extractor de características convolucional sobre la forma de onda con un codificador transformer y mecanismos de squeeze-and-excitation; la variante tiny reduce el número de capas y dimensiones para permitir inferencia en dispositivos con recursos limitados. La cabeza de salida es CTC (Connectionist Temporal Classification), lo que permite alinear secuencias de audio y texto sin necesidad de segmentación previa por fonema.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de ajuste como RLHF o DPO, ni detalles del proceso de exportación a ONNX más allá de lo indicado en la model card: exportación y reducción a int8 sin otras modificaciones. El autor reporta una comprobación con voz sintética en la que se reconocen 12 de 14 palabras correctamente, con un margen temporal de hasta 150 ms, dato que debe interpretarse como una prueba cualitativa y no como una evaluación sistemática.

## Capacidades

- Reconocimiento automático de voz en portugués con salida CTC (transcripción de audio a texto).
- Alineación temporal entre letra y grabación de audio, objetivo principal declarado en la aplicación Arranjador Vocal.
- Ejecución on-device mediante ONNX Runtime, con pesos cuantizados a int8 para reducir huella de memoria.
- Inferencia sobre audio en formato de onda, sin necesidad de features externas (el extractor convolucional forma parte del modelo).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.
- Capacidad multilingüe limitada al portugués; no hay evidencia de soporte para otros idiomas.

## Casos de uso

- Sincronización de letra y audio en aplicaciones móviles de karaoke o playback: el modelo transcribe el audio y, gracias a la salida CTC, permite estimar marcas temporales por palabra para resaltar la letra en pantalla; su tamaño int8 encaja en un teléfono sin GPU dedicada.
- Alineación de subtítulos en portugués: a partir de una grabación y un texto de referencia, se usa la transcripción y los tiempos CTC para ajustar los subtítulos a la locución.
- Transcripción de notas de voz en apps offline: al ejecutarse en ONNX int8, permite dictado o transcripción sin conexión en dispositivos con poca RAM.
- Indexación y búsqueda de contenido hablado en portugués: transcripción previa de audios cortos para generar índices de búsqueda en aplicaciones de podcast o archivos personales.
- Preprocesado en pipelines de subtitulado automático: como primera etapa de un pipeline que luego aplica corrección ortográfica o traducción, aprovechando su bajo coste computacional.
- Prototipado de interfaces de voz en portugués: integración en asistentes o formularios por voz en entornos con recursos limitados, donde un modelo tiny con CTC es suficiente para comandos cortos.
- Evaluación comparativa de cuantización: servir como referencia para medir la degradación de precisión al pasar de float a int8 en tareas ASR en portugués.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada por el autor es una prueba con voz sintética: 12 de 14 palabras reconocidas correctamente, con una tolerancia temporal de hasta 150 ms. No se proporcionan cifras de WER, CER ni comparaciones con el modelo base en float.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; al tratarse de un SEW-tiny en ONNX int8, la huella esperada es de decenas de megabytes, aunque el dato exacto no está publicado.
- GPU recomendadas: no aplica como requisito; el modelo está pensado para CPU y ejecución on-device (móvil).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el tamaño tiny y la cuantización int8; no hay cifras oficiales.
- Opciones de despliegue: ONNX Runtime (escritorio, móvil y web), con posibles conversiones a otros runtimes compatibles con ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son adecuadas para un modelo ASR CTC.
- Latencia y throughput estimados: no disponible; el autor solo indica que la alineación funciona en el propio teléfono y con tolerancia de 150 ms en la prueba sintética.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RafaelNerapps/arranjador-alinhador-pt | no disponible (SEW-tiny, int8) | no disponible | 12/14 palabras en prueba sintética | Apache 2.0 | Hugging Face (ONNX) |
| lgris/sew-tiny-portuguese-cv8 | no disponible (SEW-tiny) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Whisper (variantes small/medium) | 244M–769M | 30 s de audio | benchmarks públicos amplios | MIT | Hugging Face / OpenAI |
| Wav2Vec2 base en portugués | ~95M | no disponible | benchmarks públicos variables | según checkpoint | Hugging Face |

La comparación es limitada porque el modelo aquí descrito no publica métricas propias y es una conversión int8 de un checkpoint concreto. Frente a Whisper o Wav2Vec2, su ventaja es el tamaño reducido y el formato ONNX listo para móvil; su desventaja es la ausencia de evaluación pública y el soporte restringido a portugués.

## Limitaciones y advertencias

- No hay evaluación pública de WER/CER; la única referencia es una prueba con voz sintética (12/14 palabras), insuficiente para estimar rendimiento en producción.
- La cuantización int8 puede degradar la precisión respecto al checkpoint original en float; no se documenta el delta.
- Soporte exclusivo de portugués; no hay evidencia de robustez ante acentos, ruido o audio de baja calidad.
- Riesgo de alucinación en ASR: errores de transcripción en segmentos ambiguos o con solapamiento de voces; no se documentan mecanismos de confianza.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `lgris/sew-tiny-portuguese-cv8` y de los datos de entrenamiento originales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni issues documentados, lo que implica riesgo de falta de soporte.
- No se especifica la ventana de audio soportada ni el formato de entrada exacto (frecuencia de muestreo, normalización), datos críticos para integrarlo correctamente.
- El tamaño del repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que los metadatos están incompletos; debe comprobarse antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/RafaelNerapps/arranjador-alinhador-pt
- Modelo base: https://huggingface.co/lgris/sew-tiny-portuguese-cv8
