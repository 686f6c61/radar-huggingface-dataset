# NI7E/whisper-base-onnx

## Resumen

NI7E/whisper-base-onnx es una exportación a formato ONNX del modelo Whisper base multilingüe de OpenAI, preparada para reconocimiento automático del habla (ASR) en dispositivos Android mediante onnxruntime. El autor, NI7E, mantiene esta conversión como parte del proyecto NotifyMe (Intend), una aplicación Android que incorpora un motor Whisper opcional.

El repositorio ocupa 0,4 GB e incluye seis archivos con un total aproximado de 252 MB: el encoder en fp16 y el decoder en fp32. La decisión de mantener el decoder en fp32 responde a un criterio de paridad de salida: las variantes int8 y fp16 del decoder fueron rechazadas por no superar dicha comprobación. El proyecto publica un archivo `SHA256SUMS` que fija el hash de cada archivo.

Es relevante porque ofrece una ruta lista para usar de Whisper base en entornos móviles sin GPU dedicada, con inferencia local vía onnxruntime y semántica de forzado de idioma y detección restringida a un conjunto seleccionado de idiomas, orientada a aplicaciones Android con requisitos de privacidad y funcionamiento offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base de OpenAI) exportado a ONNX |
| Parametros totales | no disponible (Whisper base original: ~74 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper base) |
| Tipos de cuantizacion | encoder fp16, decoder fp32; int8 y fp16 del decoder descartados por paridad de salida |
| Idiomas soportados | multilingüe (Whisper base multilingüe); lista concreta no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (seis archivos, ~252 MB totales) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper base multilingüe de OpenAI: un transformer encoder-decoder entrenado para transcripción de audio a texto, con una ventana de entrada de 30 segundos de audio y tokenización multilingüe. Esta ficha describe únicamente la exportación a ONNX realizada por NI7E, no el entrenamiento original del modelo, cuyos detalles no se incluyen en la información disponible.

La innovación técnica de esta conversión reside en el proceso de exportación y validación: el encoder se exporta en fp16 y el decoder en fp32, y se aplica una comprobación de paridad de salida frente al modelo original. Las variantes int8 y fp16 del decoder no superaron esa comprobación y fueron descartadas. El script de exportación reproducible se encuentra en `packages/android-app/scripts/export_whisper_base_onnx.py` dentro del repositorio de la aplicación. La inferencia en el dispositivo se implementa en Kotlin sobre onnxruntime, con forzado de idioma y detección restringida a un conjunto de idiomas seleccionado.

## Capacidades

- Transcripción de voz a texto en modo multilingüe, heredada de Whisper base.
- Inferencia local en Android mediante onnxruntime, sin necesidad de conexión a red.
- Forzado de idioma explícito y detección de idioma limitada a un conjunto seleccionado por el usuario.
- Detección de actividad de voz y segmentación de audio de hasta 30 segundos por ventana (según la arquitectura Whisper base).
- Integración como motor opcional dentro de una aplicación Android (NotifyMe/Intend).
- No dispone de tool calling, capacidades de agente, visión ni audio de salida.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción offline en Android: la aplicación puede convertir notas de voz o grabaciones en texto sin enviar audio a servidores externos, usando el encoder fp16 y el decoder fp32 sobre onnxruntime.
- Dictado por voz en aplicaciones de productividad: el forzado de idioma permite fijar el idioma de reconocimiento y reducir errores en entornos con ruido o acentos marcados.
- Subtitulado de grabaciones cortas: con ventanas de 30 segundos, el modelo puede transcribir clips de audio para generar subtítulos en el dispositivo.
- Asistentes de voz con privacidad: al ejecutarse localmente, el audio no sale del dispositivo, lo que resulta adecuado para aplicaciones con requisitos de confidencialidad.
- Accesibilidad: conversión de voz a texto para personas con dificultades auditivas en aplicaciones móviles, con latencia controlada al no depender de la red.
- Búsqueda por voz en catálogos locales: indexación de contenido mediante transcripción previa de notas o mensajes de audio almacenados en el dispositivo.
- Detección de idioma restringida: cuando la aplicación conoce el conjunto de idiomas posibles, la detección dentro de ese conjunto evita confusiones entre idiomas cercanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está orientado a CPU móvil con onnxruntime y un total de ~252 MB en disco.
- GPU recomendadas: no aplica para el caso de uso principal (Android); en escritorio podría ejecutarse en CPU o en GPU con onnxruntime, sin datos de rendimiento publicados.
- Cabe en GPU consumer: sí, por tamaño (~252 MB), aunque no hay datos de latencia ni throughput.
- Opciones de despliegue: onnxruntime (Android, Kotlin), onnxruntime en escritorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ONNX de ASR.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NI7E/whisper-base-onnx | ~74 M (Whisper base) | 30 s de audio | ONNX | MIT | Hugging Face |
| openai/whisper-base | ~74 M | 30 s de audio | PyTorch (safetensors) | MIT | Hugging Face |
| whisper-small (OpenAI) | ~244 M | 30 s de audio | PyTorch | MIT | Hugging Face |
| whisper-tiny (OpenAI) | ~39 M | 30 s de audio | PyTorch | MIT | Hugging Face |

La diferencia principal frente a `openai/whisper-base` es el formato ONNX y la validación de paridad de salida, orientados a inferencia móvil. Frente a `whisper-small` y `whisper-tiny`, el compromiso es el habitual: menor tamaño y coste computacional que small, mayor precisión que tiny, sin datos de benchmarks publicados en esta ficha.

## Limitaciones y advertencias

- El decoder en fp32 limita la reducción de tamaño y puede aumentar el coste de inferencia frente a variantes cuantizadas, que fueron descartadas por no superar la paridad de salida.
- No se han publicado métricas de precisión (WER) ni benchmarks en la información disponible; no es posible comparar su rendimiento con el modelo original sin medirlo.
- La lista concreta de idiomas soportados no está disponible; aunque Whisper base es multilingüe, la cobertura real por idioma no se detalla.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El modelo está pensado para el proyecto NotifyMe (Intend); su integración en otras aplicaciones requiere adaptar la inferencia en Kotlin o portar el pipeline a otro runtime ONNX.
- Riesgo de alucinación inherente a Whisper en audio con ruido, silencios o voces superpuestas; no se documentan mitigaciones específicas en esta exportación.
- La licencia MIT permite uso comercial, pero el modelo base es de OpenAI y se recomienda revisar los términos del proyecto original.
- No dispone de funcionalidades de agente, tool calling ni razonamiento multi-paso; su uso debe limitarse a transcripción.

## Enlaces

- Hugging Face: https://huggingface.co/NI7E/whisper-base-onnx
- Modelo original: https://huggingface.co/openai/whisper-base
- Repositorio de la aplicación (script de exportación citado en la model card): `packages/android-app/scripts/export_whisper_base_onnx.py` en el repositorio de NotifyMe (Intend); URL no disponible en la información proporcionada.
