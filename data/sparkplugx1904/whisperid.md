# Sparkplugx1904/whisperid

## Resumen

whisperid es un ajuste fino de OpenAI Whisper (concretamente del checkpoint `openai/whisper-small`) desarrollado por el usuario Sparkplugx1904 para reconocimiento automático de habla en indonesio. El modelo parte de la arquitectura encoder-decoder transformer de Whisper y se ha entrenado durante 9 epochs sobre el corpus Mozilla Common Voice en indonesio (splits de entrenamiento y validación), sin podar vocabulario ni capas.

El resultado reportado por el autor es un WER de 0,0935 sobre el conjunto de validación monitorizado y una pérdida de validación de 0,2268, con un vocabulario completo de 51.865 tokens. El repositorio ocupa 52,0 GB (probablemente por incluir múltiples checkpoints de entrenamiento) y acumula 1.011 descargas desde su publicación el 26 de diciembre de 2026.

Su relevancia radica en que el indonesio es un idioma con recursos abiertos limitados para ASR; un ajuste fino de Whisper pequeño con licencia MIT y métricas de entrenamiento detalladas ofrece una alternativa ligera y desplegable en hardware modesto para transcripción en indonesio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 241.734.912 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de hasta 29,5 s durante el entrenamiento; ventana estándar de Whisper de 30 s |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas por el autor) |
| Idiomas soportados | indonesio (id), según la model card |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura estándar de Whisper-small: un encoder que procesa espectrogramas log-Mel de 80 canales y un decoder autorregresivo que genera tokens de texto, con el tokenizador multilingüe completo de Whisper (51.865 tokens, sin poda) y sin eliminación de capas (`drop_enc_layers: 0`, `drop_dec_layers: 0`).

El ajuste fino se realizó sobre Mozilla Common Voice en indonesio con empaquetado de locuciones cortas en ventanas de hasta 29,5 s, recompuestas aleatoriamente en cada epoch. Se aplicó aumento de datos con silencio en el 10 % de los elementos (etiquetados con el token especial `nocaptions`) y SpecAugment (máscaras de tiempo y frecuencia con probabilidad 0,05 cada una). El optimizador fue AdamW con cosine annealing, warmup, *learning rate* inicial de 3e-05, *weight decay* de 0,01, *gradient clipping* de 1,0, *batch* efectivo objetivo de 256 y precisión mixta FP16/BF16 (TF32 en Ampere o superior). Se usó *early stopping* por paciencia (4 epochs, `min_delta` 0,003) sobre la pérdida de validación; el mejor checkpoint corresponde al epoch 9, con WER 0,0935 y pérdida monitorizada 0,2285.

## Capacidades

- Transcripción de voz a texto en indonesio (reconocimiento automático de habla).
- Procesamiento de entradas de audio de hasta 30 s por ventana, con encadenamiento posible para audio largo en aplicaciones externas.
- Traducción y transcripción multilingüe heredadas de Whisper-small, aunque el ajuste se ha centrado en indonesio.
- Generación de marcas de tiempo a nivel de segmento (capacidad estándar de Whisper).
- Detección de segmentos sin habla mediante el token `nocaptions`, reforzada por el entrenamiento con aumento de silencio.
- No se documenta soporte de *tool calling*, agentes ni modos de razonamiento; se trata de un modelo ASR puro.

## Casos de uso

- Transcripción de grabaciones de atención al cliente en indonesio: el modelo convierte llamadas o mensajes de voz en texto para análisis de calidad y búsqueda posterior, con ventanas de 30 s suficientes para turnos de conversación típicos.
- Subtitulado automático de vídeo o pódcast en indonesio: se puede segmentar el audio en bloques de 30 s y generar marcas de tiempo con el formato estándar de Whisper.
- Generación de actas y notas de reuniones en indonesio: integrado en un pipeline que transcribe en tiempo casi real y pasa el texto a un LLM para resumen.
- Sistemas de búsqueda por voz en catálogos o bases de conocimiento: el bajo tamaño del modelo permite desplegarlo junto a un índice de búsqueda para indexar consultas habladas.
- Accesibilidad para personas con discapacidad auditiva: transcripción en directo de avisos, charlas o clases en indonesio con latencia baja en GPU de consumo.
- Etiquetado y curación de datasets de voz: el modelo puede pretranscribir audios de nuevos corpus en indonesio para acelerar la validación humana.
- Dictado en aplicaciones móviles o de escritorio: el tamaño de 241 M de parámetros permite ejecución local en portátiles con GPU o incluso CPU.

## Benchmarks y rendimiento

La model card incluye la evolución del entrenamiento por epoch, que funciona como benchmarking interno sobre el conjunto de validación:

| Epoch | Train loss | Monitored loss | WER |
|---|---|---|---|
| 1 | 0,5308 | 0,4114 | 0,1977 |
| 2 | 0,3005 | 0,2807 | 0,1609 |
| 3 | 0,1907 | 0,2467 | 0,1361 |
| 4 | 0,1286 | 0,2357 | 0,1266 |
| 5 | 0,0911 | 0,2268 | 0,1133 |
| 6 | 0,0652 | 0,2323 | 0,1096 |
| 7 | 0,0479 | 0,2318 | 0,1017 |
| 8 | 0,0340 | 0,2316 | 0,0997 |
| 9 | 0,0259 | 0,2285 | 0,0935 |

El autor menciona un "VOT Benchmark" enlazado como imagen, pero no se han publicado en la información disponible resultados comparativos con otros modelos (MLU, HumanEval, GSM8K u otros) ni se han detallado los valores numéricos de dicha imagen.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: en torno a 1 GB de pesos más el estado de decodificación, aproximadamente 1,5–2 GB en total durante la inferencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (RTX 3050, RTX 3060, T4, A10); para procesamiento por lotes grandes, A100 o H100 permiten mayor *throughput*.
- Caben en GPU de consumo: sí, en RTX 3050/3060/4060/4090 y en portátiles con GPU integrada o discreta de gama media.
- Opciones de despliegue: transformers (tal como indica la model card), vLLM no aplica a Whisper de forma directa, llama.cpp y whisper.cpp para ejecución en CPU, faster-whisper como alternativa optimizada, y servidores de inferencia especializados como TGI (con soporte ASR limitado).
- Latencia y *throughput*: no disponibles en la información proporcionada. El tamaño del modelo permite, en GPU de gama media, procesar varios minutos de audio por segundo en modo *batched*, pero no se han publicado velocidades medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (audio) | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisperid (este modelo) | 241 M | 30 s por ventana | WER 0,0935 en Common Voice indonesio (validación) | MIT | Hugging Face |
| openai/whisper-small | 241 M | 30 s por ventana | WER multilingüe publicado por OpenAI; indonesio sin ajuste fino dedicado | MIT | Hugging Face |
| openai/whisper-medium | 769 M | 30 s por ventana | Mejor WER general, mayor coste | MIT | Hugging Face |
| Whisper fine-tuned indonesioso de terceros | no disponible | no disponible | no disponible | variable | Hugging Face |

La única comparación cuantitativa en la información es frente a su modelo base: whisper-small sin ajuste fino sobre Common Voice indonesio no reporta WER en la ficha, por lo que no es posible afirmar la mejora numérica respecto al base con los datos disponibles.

## Limitaciones y advertencias

- El modelo está ajustado únicamente en indonesio; el rendimiento en otros idiomas puede degradarse respecto a Whisper-small original.
- El WER de 0,0935 corresponde al conjunto de validación de Common Voice, dominado por audio leído y limpio; en entornos con ruido, acento marcado o audio telefónico el error puede ser mayor.
- Riesgo de alucinación tipo Whisper: en segmentos ambiguos o con silencio puede generar frases plausibles sin sustento; el entrenamiento con 10 % de `nocaptions` mitiga pero no elimina este problema.
- Sesgos debidos a la composición del dataset Common Voice (distribución de hablantes, géneros y registros limitada).
- Licencia MIT: permitido uso comercial sin restricciones significativas, contando con el cumplimiento de la licencia del modelo base.
- El repositorio ocupa 52,0 GB, muy por encima de lo esperado para un modelo de 241 M de parámetros, probablemente porque incluye checkpoints de los 9 epochs; conviene descargar solo los pesos finales para despliegues ligeros.
- No se ha publicado información sobre el pipeline tag oficial, por lo que la integración con las pipelines de transformers debe hacerse manualmente (como indica el autor).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sparkplugx1904/whisperid
- Repositorio OpenAI Whisper: https://github.com/openai/whisper
- Mozilla Common Voice: https://commonvoice.mozilla.org/
- Common Voice indonesio (grabación): https://commonvoice.mozilla.org/id/speak
- Common Voice indonesio (validación): https://commonvoice.mozilla.org/id/listen
- Common Voice indonesio (escritura): https://commonvoice.mozilla.org/id/write
- Imagen del "VOT benchmark": https://huggingface.co/Sparkplugx1904/whisperid/resolve/main/vot-benchmark.png
