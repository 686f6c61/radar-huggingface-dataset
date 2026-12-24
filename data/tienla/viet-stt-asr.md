# tienla/viet-stt-asr

## Resumen
`tienla/viet-stt-asr` es un paquete de modelos de reconocimiento automático del habla (ASR) en vietnamita distribuido en formato ONNX y pensado para su uso con la librería `sherpa-onnx`. El repositorio no contiene pesos nuevos: es una copia sin modificaciones de dos modelos de la familia Zipformer entrenados por doanhlt (Cabin), un modelo en streaming para transcripción incremental y un modelo offline para la transcripción final.

La arquitectura subyacente es Zipformer, una variante de transformer eficiente en parámetros y cómputo, y el alcance lingüístico declarado es exclusivamente vietnamita (`vi`). El paquete ocupa aproximadamente 0,2 GB e incluye los artefactos necesarios para integrar ASR de baja latencia en aplicaciones en tiempo real.

Su relevancia radica en que facilita el despliegue de ASR vietnamita sin dependencias de PyTorch, al ofrecer pesos ONNX listos para `sherpa-onnx`, y en que su diseño en dos pasadas (streaming + offline) permite mostrar texto mientras se habla y consolidar la frase una vez terminada. Se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer (transformer eficiente), exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se menciona el paquete `package-c32` del modelo base streaming, sin detallar el esquema de cuantización) |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (librería `sherpa-onnx`) |

## Arquitectura y entrenamiento
Los dos modelos incluidos emplean arquitectura Zipformer, una evolución del transformer que reduce el coste computacional mediante atención eficiente y bloques de codificación jerárquicos, adecuada para reconocimiento de voz en producción. El repositorio expone dos carpetas: `streaming/`, correspondiente al modelo `doanhlt/cabin-asr-vi-zipformer-streaming-r1` (subdirectorio `package-c32`), que transcribe de forma incremental mientras el usuario habla; y `final/`, correspondiente a `doanhlt/cabin-asr-vi-zipformer-offline-r3` (subdirectorio `package`), que consolida la transcripción de una frase completa.

No se proporcionan en la información disponible datos sobre número de tokens de audio, composición del dataset de entrenamiento, uso de técnicas de RLHF o ajuste fino, ni innovaciones técnicas adicionales más allá de la exportación a ONNX y el diseño en dos pasadas. El autor indica que los modelos originales provienen de `zzasdf/viet_iter3_pseudo_label` y remite a `SOURCE.txt` y `MODEL_CARD.md` de cada carpeta para detalles de entrenamiento y evaluación.

## Capacidades
- Reconocimiento de voz en vietnamita en modalidad streaming (transcripción incremental en tiempo real).
- Reconocimiento de voz en vietnamita en modalidad offline (transcripción final de una frase completa).
- Integración directa con `sherpa-onnx`, lo que permite inferencia en entornos sin PyTorch.
- Ejecución de doble pasada: el modelo streaming ofrece texto provisional y el modelo offline lo refina al final de la intervención.
- No se declaran capacidades de traducción, síntesis, visión, tool calling ni razonamiento multilingüe.

## Casos de uso
- Transcripción en tiempo real de llamadas o reuniones en vietnamita: usando `streaming/`, la aplicación muestra subtítulos mientras el hablante habla y, al terminar la intervención, `final/` corrige la frase, reduciendo la latencia percibida.
- Subtitulado automático de vídeo y streaming: el modelo offline genera la transcripción final de cada segmento con mayor precisión que el modo streaming, apto para pipelines de postprocesado.
- Asistentes de voz y comandos por voz en vietnamita: los pesos ONNX con `sherpa-onnx` permiten desplegar ASR embebido en dispositivos con recursos limitados y latencia baja.
- Sistemas de atención al cliente con grabaciones: transcripción por lotes de audios en vietnamita para alimentar búsqueda, resúmenes o análisis de calidad.
- Accesibilidad y documentación: generación de transcripciones de charlas, entrevistas o material educativo en vietnamita.
- Integración en aplicaciones móviles o de escritorio que requieran ASR offline sin enviar audio a servidores externos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. El tamaño del repositorio es de aproximadamente 0,2 GB, lo que sugiere que el uso de memoria en inferencia será moderado, pero no se especifican cifras.
- GPUs recomendadas: no disponible. Al tratarse de modelos ONNX con `sherpa-onnx`, es previsible que funcionen tanto en CPU como en GPU, pero no se detalla hardware.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el tamaño reducido del paquete indica que en principio cabe en GPUs de consumo, sin datos confirmados.
- Opciones de despliegue: `sherpa-onnx` (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables directamente a ASR ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tienla/viet-stt-asr` | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| `doanhlt/cabin-asr-vi-zipformer-streaming-r1` | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face (origen) |
| `doanhlt/cabin-asr-vi-zipformer-offline-r3` | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face (origen) |
| `zzasdf/viet_iter3_pseudo_label` | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face (modelo del que derivan) |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparativa cuantitativa.

## Limitaciones y advertencias
- El repositorio es una copia sin modificación de los pesos originales; cualquier defecto o sesgo del modelo base se hereda.
- El alcance lingüístico es solo vietnamita; no se garantiza funcionamiento en otros idiomas.
- No hay información sobre sesgos conocidos, tasas de alucinación o error (WER) en la información disponible.
- No se detallan las condiciones de reproducción del paquete `package-c32` ni el esquema exacto de cuantización empleado.
- Para producción conviene consultar `SOURCE.txt` y `MODEL_CARD.md` en cada carpeta, donde el autor original documenta la procedencia y evaluación.
- La licencia Apache-2.0 permite uso comercial con atribución, pero no se incluyen garantías; no se especifican restricciones adicionales.

## Enlaces
- Hugging Face: https://huggingface.co/tienla/viet-stt-asr
- Modelo base streaming: https://huggingface.co/doanhlt/cabin-asr-vi-zipformer-streaming-r1
- Modelo base offline: https://huggingface.co/doanhlt/cabin-asr-vi-zipformer-offline-r3
- Modelo origen: https://huggingface.co/zzasdf/viet_iter3_pseudo_label
