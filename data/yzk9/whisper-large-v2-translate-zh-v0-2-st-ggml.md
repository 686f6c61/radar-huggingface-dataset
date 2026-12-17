# yzk9/whisper-large-v2-translate-zh-v0.2-st-ggml

## Resumen

`yzk9/whisper-large-v2-translate-zh-v0.2-st-ggml` es una cuantización en formato GGML del modelo `chickenrice0721/whisper-large-v2-translate-zh-v0.2-st`, un fine-tuning de OpenAI Whisper large-v2 especializado en traducción directa de voz en japonés a subtítulos en chino. Lo publica el usuario yzk9 y está pensado para su uso con whisper.cpp en dispositivos locales, incluyendo móviles Android.

El modelo resuelve un caso concreto: transcribir y traducir audio japonés a texto chino en un solo paso, sin depender de servicios en la nube. Al estar cuantizado en GGML, reduce el peso de los pesos originales de Whisper large-v2 (unos 1.550 millones de parámetros) hasta ficheros de entre 848 MiB (Q4_0) y 3,09 GB (F16), lo que permite ejecutarlo en hardware modesto.

Su relevancia actual es práctica: se integra en aplicaciones como Yogurt (reproductor Android) y KotobaSub (subtítulos de escritorio), y ofrece una alternativa offline a APIs de traducción para contenido en japonés dirigido a audiencias chinas. La licencia Apache 2.0 del modelo upstream facilita su redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v2) |
| Parametros totales | no disponible en la informacion proporcionada (Whisper large-v2 tiene ~1.550 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper large-v2 procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | Q4_0, Q8_0, F16 |
| Idiomas soportados | ja (entrada), zh (salida) |
| Licencia | Apache 2.0 (upstream); pesos originales OpenAI Whisper bajo MIT |
| Formato de pesos | GGML (.bin para whisper.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGML del fine-tuning `whisper-large-v2-translate-zh-v0.2-st`, que parte de Whisper large-v2 de OpenAI. Whisper large-v2 es un transformer encoder-decoder con 1.550 millones de parámetros, entrenado por OpenAI sobre 680.000 horas de audio multilingüe, y diseñado para transcripción y traducción de voz. En este caso, el fine-tuning de chickenrice0721 adapta la tarea de traducción hacia el par japonés-chino.

La información proporcionada no detalla el dataset de fine-tuning, el número de tokens de audio empleados, ni si se aplicaron técnicas de RLHF o DPO. La conversión a GGML y la cuantización las realiza yzk9 para whisper.cpp, generando tres variantes: Q4_0 (847,8 MiB), Q8_0 (1,66 GB) y F16 (3,09 GB). La cuantización Q4_0 reduce el tamaño aproximadamente a la mitad respecto a Q8_0 y a un 27 % respecto a F16, con la consiguiente pérdida de precisión numérica.

## Capacidades

- Reconocimiento automático de voz (ASR) en japonés y traducción directa a chino en un solo paso.
- Generación de subtítulos sincronizados con marcas de tiempo (formato compatible con whisper.cpp).
- Ejecución offline en dispositivos locales, incluidos móviles Android.
- Integración con whisper.cpp, lo que permite su uso en aplicaciones de escritorio y móviles.
- Soporte de cuantización para reducir requisitos de memoria.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción/traducción.

## Casos de uso

- Subtitulado offline de audio japonés en chino: el modelo traduce directamente la voz a subtítulos sin pasar por una transcripción intermedia, lo que simplifica el pipeline y reduce latencia en aplicaciones como reproductores de audio.
- Integración en reproductores Android (Yogurt): la aplicación usa el fichero Q4_0 (847,8 MiB) para ofrecer subtítulos offline en dispositivos con Snapdragon 8 Elite o superior, verificando tamaño y SHA-256.
- Subtítulos de escritorio con KotobaSub: el cliente descarga automáticamente Q8_0 (1,66 GB) o F16 (3,09 GB) y genera subtítulos en chino para contenido en japonés.
- Procesamiento de contenido doujin o audio de nicho: al ser un modelo pequeño y offline, encaja en bibliotecas personales de audio japonés donde no se quiere enviar material a servicios externos.
- Traducción de reuniones o clases grabadas en japonés para audiencias chinas: el modelo puede procesar ficheros de audio por lotes con whisper.cpp en un servidor modesto.
- Prototipado de pipelines ASR+traducción: al estar en GGML, se puede evaluar rápidamente en CPU o GPU consumer antes de escalar a un modelo mayor.
- Aplicaciones de accesibilidad: subtitulado en tiempo casi real de audio japonés en dispositivos con recursos limitados, usando la variante Q4_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de fichero sirve como referencia (Q4_0: 847,8 MiB; Q8_0: 1,66 GB; F16: 3,09 GB). En la práctica, whisper.cpp añade overhead de memoria para el encoder/decoder y buffers de audio.
- GPU recomendadas: no se especifican; el modelo está orientado a ejecución local con whisper.cpp, que soporta CPU, CUDA, Metal y otros backends.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 4 GB o más de VRAM para Q4_0 y Q8_0; F16 requiere alrededor de 3-4 GB.
- Opciones de despliegue: whisper.cpp (formato nativo GGML), aplicaciones que lo integran como Yogurt y KotobaSub.
- Latencia y throughput: no disponibles en la información proporcionada. Yogurt recomienda Snapdragon 8 Elite o superior para la función de subtítulos offline, lo que sugiere que en móviles de gama alta es viable en tiempo real o casi real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-large-v2-translate-zh-v0.2-st-ggml (este) | ~1.550 M (base) | ventanas de 30 s (Whisper) | ja → zh | Apache 2.0 | GGML (Q4_0, Q8_0, F16) |
| chickenrice0721/whisper-large-v2-translate-zh-v0.2-st | ~1.550 M | ventanas de 30 s | ja → zh | Apache 2.0 | safetensors (upstream) |
| yzk9/whisper-ja-51M-ggml | ~51 M | ventanas de 30 s | ja | no disponible | GGML |
| yzk9/whisper-ja-760M-ggml | ~760 M | ventanas de 30 s | ja | no disponible | GGML |

El modelo comparado directamente es su upstream sin cuantizar, que ofrece mayor precisión numérica pero mayor tamaño. Los otros dos modelos del mismo autor son alternativas más ligeras para transcripción en japonés, pero no incluyen la traducción directa a chino.

## Limitaciones y advertencias

- El modelo está especializado en el par japonés-chino; no se debe esperar buen rendimiento en otros idiomas.
- La cuantización Q4_0 introduce pérdida de precisión respecto a F16; para aplicaciones sensibles a la calidad de traducción conviene usar Q8_0 o F16.
- Riesgo de alucinación típico de Whisper en segmentos de silencio o audio ruidoso; no se documentan mitigaciones específicas.
- No se han publicado benchmarks que permitan comparar la calidad de traducción frente a otros modelos.
- La licencia Apache 2.0 del upstream permite uso comercial, pero los pesos originales de OpenAI Whisper están bajo MIT; conviene revisar ambas licencias antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.
- No se documenta soporte para tool calling, agentes ni otras capacidades más allá de ASR y traducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yzk9/whisper-large-v2-translate-zh-v0.2-st-ggml
- Modelo base (upstream): https://huggingface.co/chickenrice0721/whisper-large-v2-translate-zh-v0.2-st
- Yogurt (reproductor Android): https://github.com/ribeye0/yogurt-player
- Fichero Q4_0: https://huggingface.co/yzk9/whisper-large-v2-translate-zh-v0.2-st-ggml/resolve/main/whisper-large-v2-translate-zh-v0.2-st-q4_0.bin
- Fichero Q8_0: https://huggingface.co/yzk9/whisper-large-v2-translate-zh-v0.2-st-ggml/resolve/main/whisper-large-v2-translate-zh-v0.2-st-q8_0.bin
- Fichero F16: https://huggingface.co/yzk9/whisper-large-v2-translate-zh-v0.2-st-ggml/resolve/main/whisper-large-v2-translate-zh-v0.2-st-f16.bin
- Checksums SHA-256: https://huggingface.co/yzk9/whisper-large-v2-translate-zh-v0.2-st-ggml/blob/main/SHA256SUMS
- Modelo alternativo whisper-ja-51M: https://huggingface.co/yzk9/whisper-ja-51M-ggml
- Modelo alternativo whisper-ja-760M: https://huggingface.co/yzk9/whisper-ja-760M-ggml
