# onemira/whisper-large-v3-turbo-ggml

## Resumen

`onemira/whisper-large-v3-turbo-ggml` es un espejo (mirror) byte a byte de los pesos GGML cuantizados de Whisper Large v3 Turbo de OpenAI, publicados originalmente en el repositorio `ggerganov/whisper.cpp`. Lo mantiene OneMira, fabricante del grabador de voz con IA OneMira C1, para su uso como motor de reconocimiento automatico del habla (ASR) offline dentro de sus aplicaciones de escritorio (macOS 12+ y Windows 10/11) y movil (iOS 18.0+).

El repositorio no contiene el checkpoint PyTorch completo, sino dos artefactos `.bin` listos para el runtime `whisper.cpp`: una cuantizacion `Q8_0` (874.188.075 bytes, orientada a escritorio) y una `Q5_0` (574.041.195 bytes, orientada a movil). El modelo resuelve transcripcion multilingue en local, sin subir audio a servidores en la nube, y se apoya en la arquitectura encoder-decoder de Whisper Large v3 Turbo, la variante destilada de OpenAI que reduce las capas del decoder para acelerar la inferencia.

Su relevancia radica en que ofrece una via reproducible y verificable (con hashes SHA-256 y revision upstream fijada) para desplegar ASR de alta calidad en dispositivos sin GPU dedicada, con licencia MIT y sin cuotas de minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3 Turbo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio de 30 s, propia de Whisper) |
| Tipos de cuantizacion | GGML `Q8_0` (escritorio) y `Q5_0` (movil) |
| Idiomas soportados | 99 idiomas mas deteccion automatica (segun la model card) |
| Licencia | MIT |
| Formato de pesos | GGML (`.bin`) para `whisper.cpp`; no incluye safetensors ni PyTorch |
| Tamano del repo | 1,4 GB |
| Modelo base | openai/whisper-large-v3-turbo |
| Revision upstream | `5359861c739e955e79d9a303bcbc70fb988958b1` (ggerganov/whisper.cpp) |

## Arquitectura y entrenamiento

Whisper Large v3 Turbo es una variante de OpenAI derivada de Whisper Large v3 en la que se reduce el numero de capas del decoder (de 32 a 4 en la version turbo estandar de OpenAI), manteniendo el encoder. Esto rebaja el coste de inferencia a cambio de una ligera perdida de precision en tareas de decodificacion compleja. El modelo trabaja sobre ventanas de audio de 30 segundos y produce transcripciones con marcas de tiempo.

Este repositorio concreto no aporta entrenamiento propio: es un mirror sin modificaciones de los pesos GGML generados por el proyecto `whisper.cpp`. Los archivos `ggml-large-v3-turbo-q8_0.bin` y `ggml-large-v3-turbo-q5_0.bin` son byte-identicos a los de la revision upstream indicada, con SHA-256 documentados en la model card. La cuantizacion `Q8_0` preserva practicamente la precision del modelo en punto flotante original, mientras que `Q5_0` reduce el tamano a aproximadamente dos tercios para caber en dispositivos moviles con menos memoria.

## Capacidades

- Reconocimiento automatico del habla multilingue en 99 idiomas con deteccion automatica del idioma.
- Transcripcion offline en dispositivo, sin envio de audio a la nube ni cuotas de minutos.
- Separacion de hablantes (speaker ID) en la aplicacion OneMira, segun la model card.
- Generacion de marcas de tiempo por segmento, propia de Whisper.
- Integracion con el runtime `whisper.cpp` en macOS, Windows, iOS y otros entornos con soporte C/C++.
- No dispone de tool calling, modo thinking, vision ni capacidades de agente: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa audio de Zoom, Teams, Meet o Slack desde el microfono o el audio del sistema, sin subir grabaciones a servidores, gracias a su ejecucion en `whisper.cpp` con cuantizacion `Q8_0` en escritorio.
- Grabadoras de voz portatiles: la variante `Q5_0` (574 MB) cabe en dispositivos con almacenamiento y RAM limitados como el OneMira C1 (32/64 GB), permitiendo transcripcion offline de hasta 45 horas de grabacion continua.
- Dictado y notas de voz en movil: integracion en apps iOS 18.0+ para convertir notas de voz en texto editable sin conexion.
- Generacion de actas y resumenes: la transcripcion sirve como entrada a un LLM local (en el caso de OneMira Desktop) para producir resumenes, decisiones y elementos de accion.
- Entrevistas y periodismo: transcripcion multilingue con separacion de hablantes en 99 idiomas, util para entrevistas con interlocutores de distintos idiomas.
- Subtitulado y accesibilidad: generacion de subtitulos con marcas de tiempo para videos y grabaciones, ejecutable en local sin coste por minuto.
- Investigacion y prototipado ASR: punto de partida reproducible (hashes verificables, revision fijada) para experimentos con `whisper.cpp` en entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas WER, MMLU ni comparativas numericas; unicamente documenta tamanos de archivo, cuantizaciones y hashes SHA-256.

## Requisitos de hardware

- VRAM/RAM estimada: `Q8_0` ocupa 874 MB en disco y requiere aproximadamente 1-1,5 GB de RAM en ejecucion; `Q5_0` ocupa 574 MB y requiere aproximadamente 0,8-1,2 GB de RAM.
- GPU recomendadas: no requiere GPU; `whisper.cpp` ejecuta en CPU con aceleracion opcional (Metal en macOS, CUDA/Vulkan en otros entornos).
- Compatibilidad con GPU de consumo: si, cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en iGPU, aunque el caso de uso principal es CPU.
- Opciones de despliegue: `whisper.cpp` (runtime oficial para estos pesos GGML); no es compatible directamente con vLLM, TGI ni Ollama, que no consumen GGML de Whisper.
- Latencia y throughput: no disponible en la informacion proporcionada. La cuantizacion `Q8_0` en escritorio y `Q5_0` en movil estan elegidas por OneMira para equilibrar precision y velocidad, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| onemira/whisper-large-v3-turbo-ggml | no disponible | ventana 30 s | 99 | MIT | GGML (`Q8_0`, `Q5_0`) | Hugging Face (mirror) |
| openai/whisper-large-v3-turbo | no disponible | ventana 30 s | 99 | MIT | PyTorch/safetensors | Hugging Face (oficial) |
| ggerganov/whisper.cpp (GGML upstream) | no disponible | ventana 30 s | 99 | MIT | GGML | Hugging Face (fuente del mirror) |
| Whisper Large v3 | no disponible | ventana 30 s | 99 | MIT | PyTorch/safetensors | Hugging Face (oficial) |

La diferencia practica frente al checkpoint oficial de OpenAI es el formato: este mirror ofrece pesos GGML listos para `whisper.cpp`, mientras que el oficial requiere conversion. Frente al repositorio upstream de `ggerganov/whisper.cpp`, el contenido es identico byte a byte; la aportacion de OneMira es la seleccion de dos cuantizaciones concretas y la trazabilidad documentada.

## Limitaciones y advertencias

- Es un mirror, no un modelo nuevo: cualquier limitacion de Whisper Large v3 Turbo aplica igual (alucinaciones en silencios o ruido, errores en audio muy degradado, sesgos de idioma y acento).
- La cuantizacion `Q5_0` introduce una perdida de precision adicional frente a `Q8_0`; para maximizar calidad en escritorio conviene usar `Q8_0`.
- La ventana de audio es de 30 segundos por segmento; audios muy largos requieren troceado y gestion de contexto por parte de la aplicacion.
- No incluye el checkpoint PyTorch completo: no sirve para fine-tuning directo ni para cargar en frameworks como Hugging Face Transformers sin conversion.
- La licencia MIT del upstream se aplica al modelo; la model card aclara que el mirror no implica respaldo de OpenAI ni de los autores de `whisper.cpp`.
- La model card incluye contenido comercial de OneMira (productos, enlaces de afiliado y comparativas); debe tratarse como material promocional y no como documentacion tecnica neutral.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; su mantenimiento depende de OneMira y no de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/onemira/whisper-large-v3-turbo-ggml
- Modelo base oficial: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Pesos GGML upstream: https://huggingface.co/ggerganov/whisper.cpp/tree/5359861c739e955e79d9a303bcbc70fb988958b1
- Producto OneMira C1: https://onemira.com/products/c1
- OneMira C1 en Amazon US: https://www.amazon.com/dp/B0HM6YDLJ4
- OneMira C1 en Amazon FR: https://www.amazon.fr/OneMira-C1-Dictaphone-Abonnement-Identification/dp/B0HS7PZ9ZW
- OneMira en Microsoft Store: https://apps.microsoft.com/detail/xpfp15k52l9lz3
- Comparativa de grabadoras IA (We Are Mobians): https://wearemobians.com/2026/11/enregistreurs-ia-onemira-pocket-plaud/
- Repositorio OKF Wiki MCP: https://github.com/onemira-space/okf-wiki-mcp
- Dataset TCO de grabadoras IA: https://huggingface.co/datasets/onemira/ai-voice-recorder-without-subscription-2026
