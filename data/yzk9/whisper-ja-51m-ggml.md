# yzk9/whisper-ja-51M-ggml

## Resumen

whisper-ja-51M-ggml es una conversión al formato GGML del modelo efwkjn/whisper-ja-51M, una variante de Whisper ajustada para el reconocimiento automático de voz en japonés. El trabajo de conversión y cuantización lo publica el usuario yzk9 en Hugging Face, y su propósito declarado es servir como motor de transcripción offline dentro de la aplicación Yogurt para Android, generando subtítulos en japonés a partir de audio.

El modelo base es un Whisper de aproximadamente 51 millones de parámetros, una arquitectura transformer encoder-decoder con atención estándar, especializada en la tarea de transcripción. Esta versión GGML no añade capacidades nuevas: su valor está en el empaquetado. Se ofrecen dos cuantizaciones, Q6_K (62,2 MiB, la predeterminada en Yogurt) y Q4_0 (44,8 MiB), ambas derivadas de una misma copia de pesos F16, lo que permite ejecutar la transcripción en dispositivos móviles sin conexión.

La relevancia de esta ficha es acotada y conviene ser explícito: el repositorio tiene cero descargas y cero likes en el momento de la consulta, el autor no publica resultados de benchmarks y la licencia del modelo ajustado no está declarada. Es, por tanto, un artefacto de distribución para un caso de uso muy concreto (subtitulado offline en japonés en Android) más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | ~51M (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la model card) |
| Tipos de cuantizacion | Q6_K (62,2 MiB) y Q4_0 (44,8 MiB), ambas desde pesos F16 |
| Idiomas soportados | japonés (ja) |
| Licencia | no disponible para los pesos ajustados; se referencia la licencia MIT original de OpenAI Whisper |
| Formato de pesos | GGML (.bin) para whisper.cpp |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper, un transformer encoder-decoder que procesa espectrogramas de audio y genera tokens de texto. En esta variante el modelo se ha ajustado específicamente para japonés, pero la model card no detalla el corpus de ajuste fino, el número de tokens de audio utilizados, ni si hubo etapas de RLHF o DPO. El autor de la conversión tampoco documenta el proceso de entrenamiento del modelo base.

La innovación técnica de este repositorio es la conversión a GGML: durante la conversión se restauran las posiciones del vocabulario a partir del fichero mapping.txt del modelo original, y el decodificador de Yogurt enmascara los tokens recortados del vocabulario. Es decir, el modelo base parece haber reducido su vocabulario y la conversión preserva esa correspondencia para que la decodificación sea coherente. Se proporciona además un listado de comprobación SHA-256 para verificar la integridad de los ficheros descargados.

## Capacidades

- Transcripción de voz a texto en japonés, orientada a la generación de subtítulos.
- Ejecución offline en dispositivos Android mediante whisper.cpp.
- Dos niveles de cuantización que permiten elegir entre tamaño y fidelidad.
- Verificación de integridad de los ficheros mediante SHA-256.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Subtitulado offline de vídeo en japonés en Android: la aplicación Yogurt carga el modelo Q6_K o Q4_0 y transcribe el audio localmente, sin enviar datos a servidores externos.
- Transcripción de reuniones o entrevistas en japonés en dispositivos con recursos limitados: los 45-62 MiB de pesos permiten ejecución en teléfonos sin GPU dedicada.
- Generación de subtítulos para contenido audiovisual personal: al ser un modelo de 51M, el coste computacional es bajo y adecuado para procesamiento por lotes en segundo plano.
- Prototipado de pipelines de ASR en japonés con whisper.cpp: sirve como modelo ligero para pruebas de integración antes de escalar a variantes mayores.
- Aplicaciones de accesibilidad: transcripción en tiempo casi real de conversaciones para usuarios con dificultades auditivas, siempre que la latencia del dispositivo lo permita.
- Archivado y búsqueda de audio: convertir grabaciones japonesas a texto indexable en entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, CER ni comparaciones con otras variantes de Whisper.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamaño de los pesos (45-62 MiB) la huella de memoria es mínima y cabe holgadamente en cualquier dispositivo móvil moderno.
- GPU recomendadas: no aplica para el caso de uso declarado; está pensado para CPU en Android mediante whisper.cpp.
- Cabe en GPU de consumo: sí, con enorme margen, aunque el formato GGML está orientado a CPU.
- Opciones de despliegue: whisper.cpp y la aplicación Yogurt; no se documenta soporte para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-ja-51M-ggml | ~51M | no disponible | ja | no disponible (MIT referenciada para Whisper) | GGML |
| whisper-ja-760M-ggml (mismo autor) | ~760M | no disponible | ja | no disponible | GGML |
| OpenAI Whisper base | ~74M | ventana de audio de 30 s | multilingüe | MIT | PyTorch, GGML, etc. |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia de los pesos ajustados no está declarada; el autor indica que el modelo original no especifica una autorización para los pesos de ajuste fino, lo que genera incertidumbre para uso comercial.
- El modelo está limitado al japonés; no se documenta soporte para otros idiomas.
- Al ser una variante de 51M, la precisión esperada es inferior a la de modelos Whisper grandes; no hay métricas que lo confirmen.
- Riesgo de alucinación inherente a los modelos de ASR, especialmente con audio ruidoso o con silencios prolongados.
- El vocabulario está recortado y depende del enmascaramiento de tokens en el decodificador de Yogurt; otros clientes pueden no manejar correctamente esa correspondencia.
- Repositorio sin descargas ni validación comunitaria en el momento de la consulta.
- No hay información sobre sesgos, composición del dataset de ajuste ni evaluación de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yzk9/whisper-ja-51M-ggml
- Modelo base: https://huggingface.co/efwkjn/whisper-ja-51M/tree/5b78f64cae04aa14d2be83e8ef5acc64e084657d
- Descarga Q6_K: https://huggingface.co/yzk9/whisper-ja-51M-ggml/resolve/main/whisper-ja-51M-q6_k.bin
- Descarga Q4_0: https://huggingface.co/yzk9/whisper-ja-51M-ggml/resolve/main/whisper-ja-51M-q4_0.bin
- Listado SHA-256: https://huggingface.co/yzk9/whisper-ja-51M-ggml/blob/main/SHA256SUMS
- Licencia OpenAI Whisper (MIT): https://huggingface.co/yzk9/whisper-ja-51M-ggml/blob/main/licenses/OpenAI-Whisper-MIT.txt
- Otro modelo del autor (760M): https://huggingface.co/yzk9/whisper-ja-760M-ggml
- Otro modelo del autor (large-v2 translate): https://huggingface.co/yzk9/whisper-large-v2-translate-zh-v0.2-st-ggml
