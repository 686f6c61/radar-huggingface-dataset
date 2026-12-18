# onemira/whisper-small-ggml

## Resumen

`onemira/whisper-small-ggml` es un espejo byte a byte de los pesos GGML cuantizados en formato `Q5_1` del modelo OpenAI Whisper Small, exportados originalmente por el proyecto `whisper.cpp` de Georgi Gerganov. No se trata de un modelo nuevo ni de un fine-tuning: el autor (OneMira) publica el artefacto `.bin` sin modificar para su uso en el runtime `whisper.cpp`, que es el que realiza la inferencia. El repositorio contiene unicamente el archivo GGML (190.085.487 bytes, aproximadamente 181 MiB), no el checkpoint completo en PyTorch.

El modelo resuelve reconocimiento automatico del habla (ASR) multilingue en local, sin envio de audio a la nube. Su relevancia practica radica en que permite transcripcion offline en escritorio y movil (macOS 12+, Windows 10/11, iOS 18.0+, con Android en preparacion) dentro del producto OneMira Desktop y Mobile, con una huella de disco muy reducida gracias a la cuantizacion `Q5_1`.

La arquitectura subyacente es la del transformer encoder-decoder de Whisper Small (alrededor de 244 millones de parametros), con ventana de audio de 30 segundos por segmento y soporte para 99 idiomas segun la model card, excluyendo cantonés independiente (`yue`). La licencia es Apache-2.0 para los pesos y MIT para el runtime `whisper.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | ~244 M (modelo base `openai/whisper-small`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento en Whisper) |
| Tipos de cuantizacion | GGML `Q5_1` (unico artefacto publicado) |
| Idiomas soportados | 99 idiomas segun la model card (excluye cantonés independiente `yue`); incluye deteccion automatica de idioma |
| Licencia | Apache-2.0 (pesos) / MIT (`whisper.cpp`) |
| Formato de pesos | GGML `.bin` (`ggml-small-q5_1.bin`) |

Datos adicionales del artefacto:

| Campo | Valor |
|---|---|
| Tamano del archivo | 190.085.487 bytes (~181 MiB) |
| SHA-256 | `ae85e4a935d7a567bd102fe55afc16bb595bdb618e11b2fc7591bc08120411bb` |
| Revision upstream | `5359861c739e955e79d9a303bcbc70fb988958b1` (`ggerganov/whisper.cpp`) |
| Revision base model | `973afd24965f72e36ca33b3055d56a652f456b4d` (`openai/whisper-small`) |
| Tamano del repo | 0.2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es Whisper Small de OpenAI, un transformer encoder-decoder disenado para ASR multilingue. El encoder procesa espectrogramas log-Mel de 80 canales extraidos de ventanas de 30 segundos de audio; el decoder genera tokens de texto de forma autoregresiva, condicionada por tokens especiales de idioma y tarea (transcripcion o traduccion). No es una arquitectura MoE ni hibrida: es un transformer denso estandar.

El entrenamiento corresponde al publicado por OpenAI para la familia Whisper (dataset multilingue a gran escala con audio debilmente supervisado de la web, segun la documentacion publica de Whisper; el numero exacto de tokens y la composicion detallada no se especifican en la informacion proporcionada). Este repositorio no anade entrenamiento, RLHF, DPO ni fine-tuning: es un espejo exacto de los pesos GGML `Q5_1` producidos por `whisper.cpp`. La unica transformacion respecto al checkpoint original es la conversion a GGML y la cuantizacion a 5 bits con `Q5_1`, que reduce el tamano del modelo a ~181 MiB manteniendo los bytes identicos a los del upstream de `whisper.cpp`.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en modo offline, con deteccion automatica de idioma.
- Transcripcion de audio en ventanas de 30 segundos, con segmentacion y marcas de tiempo generadas por `whisper.cpp`.
- Traduccion de voz a texto en ingles (capacidad estandar de Whisper, aunque no se detalla en la model card).
- Ejecucion 100% local en dispositivo, sin subida obligatoria de audio a servidores en la nube.
- Compatible con el runtime `whisper.cpp` en macOS 12+, Windows 10/11 e iOS 18.0+; Android en preparacion.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido (no aplica a un modelo ASR).

## Casos de uso

- Transcripcion de reuniones en local: integrado en OneMira Desktop/Mobile, el modelo transcribe audio de microfono o audio del sistema (Zoom, Teams, Meet, Slack) sin enviar el audio a la nube, aprovechando la ventana de 30 s y la segmentacion de `whisper.cpp`.
- Dictado offline en movil: en iOS 18.0+ (y Android cuando este disponible) permite dictar notas de voz sin conexion, con un peso de ~181 MiB que cabe comodamente en el almacenamiento del dispositivo.
- Grabadoras de voz con IA (OneMira C1): transcripcion en 99 idiomas de entrevistas, clases y llamadas, con identificacion de interlocutores gestionada por la capa de producto sobre las marcas de tiempo del ASR.
- Subtitulado y actas de clases o conferencias: generacion de transcripciones con timestamps para posterior resumen o indexacion, ejecutandose en portatiles con CPU.
- Pipelines de transcripcion en servidores sin GPU: al ser GGML `Q5_1`, puede ejecutarse en CPU con `whisper.cpp` en entornos con recursos limitados y sin dependencias de CUDA.
- Prototipado y evaluacion de ASR: util como baseline reproducible y verificable por hash (SHA-256 publicado) para comparar calidad frente a otras cuantizaciones o tamanos de Whisper.
- Aplicaciones de privacidad y cumplimiento: escenarios donde el audio no puede salir del dispositivo (sanitario, legal, entornos industriales) y se requiere transcripcion local auditable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, MMLU ni comparativas numericas; solo documenta el artefacto, su hash y la procedencia upstream.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: al ser un modelo GGML `Q5_1` de ~181 MiB, la huella en memoria es del orden de unos cientos de MB incluyendo buffers de `whisper.cpp`; no se proporcionan cifras exactas en la informacion disponible.
- GPU recomendadas: no disponible. `whisper.cpp` puede ejecutarse en CPU y, opcionalmente, con aceleracion Metal (macOS/iOS), CUDA o Vulkan segun la compilacion.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en CPU; el modelo esta pensado para ejecucion en dispositivo (escritorio y movil).
- Opciones de despliegue: `whisper.cpp` (runtime indicado por el autor). No se mencionan vLLM, TGI, Ollama ni llama.cpp para este artefacto.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `onemira/whisper-small-ggml` (este) | ~244 M | ventana de 30 s por segmento | GGML `Q5_1` | Apache-2.0 / MIT runtime | Hugging Face, espejo de `ggerganov/whisper.cpp` |
| `openai/whisper-small` | ~244 M | ventana de 30 s por segmento | PyTorch (safetensors/bin) | Apache-2.0 | Hugging Face |
| `ggerganov/whisper.cpp` (GGML upstream) | ~244 M (Small) | ventana de 30 s por segmento | GGML (varias cuantizaciones) | MIT (runtime) / Apache-2.0 (pesos) | Hugging Face |
| Whisper Base / Medium (familia) | ~74 M / ~769 M | ventana de 30 s por segmento | PyTorch / GGML | Apache-2.0 | Hugging Face |

La diferencia practica frente a `openai/whisper-small` es el formato: este repositorio solo sirve para `whisper.cpp`, no para `transformers`. Frente al upstream de `ggerganov/whisper.cpp`, el contenido es byte a byte identico; la utilidad del espejo es la trazabilidad (hash y revision documentados) para el producto OneMira.

## Limitaciones y advertencias

- Es un espejo, no un modelo nuevo: no aporta mejoras de calidad respecto a `openai/whisper-small` en `Q5_1`.
- Solo contiene el artefacto GGML `.bin`; no incluye el checkpoint PyTorch, por lo que no puede cargarse directamente con `transformers`.
- La cuantizacion `Q5_1` introduce una perdida de precision respecto al modelo en punto flotante; no se publican metricas de WER para cuantificar el impacto.
- Riesgo de alucinacion propio de Whisper en audio con ruido, silencios largos o idiomas poco representados; conviene validar en el dominio de uso.
- La model card declara 99 idiomas pero excluye cantonés independiente (`yue`); no se detalla el rendimiento por idioma.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; hereda los del modelo base de OpenAI.
- Licencia: Apache-2.0 para los pesos y MIT para `whisper.cpp`, lo que permite uso comercial; el espejo no implica aval de OpenAI ni de los autores de `whisper.cpp`.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso comunitario ni mantenimiento a largo plazo.
- Android aparece como "en preparacion"; la disponibilidad movil completa no esta garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/onemira/whisper-small-ggml
- Modelo base: https://huggingface.co/openai/whisper-small/tree/973afd24965f72e36ca33b3055d56a652f456b4d
- Pesos GGML upstream (`ggerganov/whisper.cpp`): https://huggingface.co/ggerganov/whisper.cpp/tree/5359861c739e955e79d9a303bcbc70fb988958b1
- Producto OneMira C1: https://onemira.com/products/c1
- OneMira en Microsoft Store: https://apps.microsoft.com/detail/xpfp15k52l9lz3
- Panorama de grabadoras IA (mencion a OneMira): https://wearemobians.com/2026/11/enregistreurs-ia-onemira-pocket-plaud/
