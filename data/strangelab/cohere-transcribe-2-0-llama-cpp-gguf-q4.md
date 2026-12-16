# strangelab/Cohere-Transcribe-2.0-llama.cpp-GGUF-Q4

## Resumen

Cohere-Transcribe-2.0-llama.cpp-GGUF-Q4 es una cuantización en formato GGUF del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario strangelab para su uso con llama.cpp y llama-server. El modelo base es un sistema de transcripción de audio a texto desarrollado por Cohere Labs, y esta variante concreta reduce el peso de los ficheros a unos 1,21 GB (decoder de 95 MB en Q4_K_M más proyector de audio de 1.119 MB en Q4_K), lo que supone un ahorro de 986 MB (44,8 %) frente a la descarga estándar Q8_0 de 2,20 GB.

La relevancia de esta ficha radica en que permite transcripción offline en hardware modesto, incluidos equipos Apple Silicon, con una calidad prácticamente idéntica a la versión Q8_0: 2,46 % de tasa de error por palabra (WER) frente a 2,49 % en habla leída y 20,54 % frente a 20,99 % en conversaciones. El modelo soporta 14 idiomas y se distribuye bajo licencia Apache 2.0.

El modelo tiene 151.024.640 parámetros según los metadatos del Hub y está pensado para ejecutarse con llama-server (compilación b13368 o superior con soporte Cohere) mediante el endpoint compatible con OpenAI `/v1/audio/transcriptions`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de transcripción de audio a texto (encoder de audio + decoder tipo LLM) en formato GGUF para llama.cpp |
| Parametros totales | 151.024.640 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la configuración de ejemplo usa `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (decoder) + Q4_K (proyector de audio); el modelo base ofrece también Q8_0 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: decoder `cohere-transcribe-2.0-Q4_K_M.gguf` y proyector `mmproj-cohere-transcribe-2.0-Q4_K.gguf`) |

## Arquitectura y entrenamiento

El modelo base CohereLabs/cohere-transcribe-2.0 es un sistema de reconocimiento automático del habla con arquitectura de encoder de audio acoplado a un decoder de tipo transformer. En esta cuantización, el decoder se comprime a Q4_K_M (95 MB) y el proyector de audio a Q4_K (1.119 MB), manteniendo la estructura original pero reduciendo el espacio en disco. La cuantización Q4_K y Q8_0 se aplica al encoder de audio, mientras que todos los modelos comparados usan el decoder Q4_K_M correspondiente.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. Esta variante concreta omite las cabezas de alineación (alignment heads), por lo que no genera marcas de tiempo por palabra; para eso el autor remite a un modelo separado para audio.cpp. Los ficheros de esta cuantización no son compatibles con el runtime audio.cpp.

## Capacidades

- Transcripción de audio a texto (speech-to-text) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección y especificación de idioma mediante código de dos letras en la petición (`language=en`, etc.).
- Ejecución offline y en máquinas aisladas (air-gapped) mediante llama-server con los dos ficheros GGUF en un mismo directorio.
- API compatible con OpenAI a través del endpoint `/v1/audio/transcriptions` de llama-server, con formatos de respuesta JSON y control de temperatura.
- Soporte de audio en formato WAV (probado con el ejemplo `jfk.wav` de whisper.cpp).
- No incluye marcas de tiempo por palabra en esta variante (se omiten las alignment heads).
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso; el pipeline declarado es exclusivamente `automatic-speech-recognition`.

## Casos de uso

- Dictado local en escritorio: el modelo puede transcribir grabaciones WAV del usuario en un equipo Apple Silicon con llama-server, gracias a su tamaño reducido (1,21 GB) y a tiempos de petición de ~497 ms en caliente sobre un M4.
- Transcripción offline en entornos aislados: en máquinas air-gapped se copian los dos ficheros GGUF y se arranca llama-server con `--offline`, sin dependencias de red ni servicios en la nube.
- Subtitulado y actas de reuniones en inglés y español: con 2,46 % de WER en habla leída sobre FLEURS (inglés, español, polaco y alemán), es adecuado para grabaciones limpias de voz, aunque en conversaciones el WER sube al 20,54 % y requiere revisión humana.
- Procesamiento por lotes de audios cortos con idioma conocido: la API `/v1/audio/transcriptions` acepta el código de idioma y devuelve JSON, lo que facilita integrarlo en pipelines de transcripción masiva.
- Integración en aplicaciones con API compatible OpenAI: al exponer llama-server un endpoint tipo OpenAI, se puede sustituir una llamada a un servicio de transcripción en la nube por una instancia local sin cambiar el cliente.
- Prototipado y evaluación de ASR en investigación: el bajo coste de almacenamiento (1,21 GB) y la cercanía de resultados a Q8_0 (2,46 % frente a 2,49 % de WER) permiten desplegar el modelo en portátiles para experimentos comparativos.
- Alternativa de bajo consumo para dispositivos con poca VRAM o memoria unificada: la variante Nano Q8_0 (438 MB) del mismo ecosistema ofrece 196 ms de mediana por petición si la prioridad es la latencia o el espacio mínimo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre llama-server b13368:

| Conjunto | Métrica | 2B Q4_K (esta ficha) | 2B Q8_0 (stock) | Nano Q8_0 |
|---|---|---:|---:|---:|
| FLEURS test, 40 clips × 4 idiomas (160 clips, 3.658 palabras) | WER (%) | 2,46 | 2,49 | 4,07 |
| FLEURS test | Ediciones de palabra | 90 | 91 | 149 |
| HCRC Map Task, 24 clips (1.753 palabras) | WER (%) | 20,54 | 20,99 | 22,53 |
| HCRC Map Task | Ediciones de palabra | 360 | 368 | 395 |
| FLEURS warm server, 20 clips en Apple M4 | Mediana por petición (ms) | 496,52 | 482,09 | 195,86 |
| Tamaño de decoder + proyector | Bytes | 1.213.466.336 | 2.199.752.288 | 437.836.384 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el peso en disco de los dos ficheros es de 1,21 GB, por lo que la memoria necesaria ronda esa cifra más el overhead del runtime.
- GPU recomendadas: no se especifican; el autor probó en Apple M4 (Apple Silicon) con llama-server b13368.
- Cabe en GPU de consumo: sí, por tamaño (1,21 GB) es compatible con GPUs de consumo con al menos ~2 GB de memoria libre, aunque no se documentan pruebas concretas en RTX 4090, A100 ni H100.
- Opciones de despliegue: llama.cpp v1.2.0 con soporte Cohere y llama-server (compilación b13368 o superior); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: mediana de 496,52 ms por petición en caliente sobre Apple M4 con 20 clips de FLEURS (frente a 482,09 ms en Q8_0 y 195,86 ms en Nano Q8_0); no se reporta throughput.
- Configuración de ejemplo: `llama-server -hf strangelab/Cohere-Transcribe-2.0-llama.cpp-GGUF-Q4 -np 1 -c 2048 -t 5 --host 127.0.0.1 --port 8080 --no-ui`, con un solo slot y warmup por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER FLEURS (4 idiomas) | WER conversaciones | Tamaño en disco | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Cohere-Transcribe-2.0 Q4_K (esta ficha) | 151.024.640 | No disponible | 2,46 % | 20,54 % | 1,21 GB | Apache 2.0 | Hugging Face (strangelab) |
| Cohere-Transcribe-2.0 Q8_0 (stock, ggml-org) | No disponible | No disponible | 2,49 % | 20,99 % | 2,20 GB | Apache 2.0 | Hugging Face (ggml-org) |
| Cohere-Transcribe-2.0 Nano Q8_0 (ggml-org) | No disponible | No disponible | 4,07 % | 22,53 % | 438 MB | Apache 2.0 | Hugging Face (ggml-org) |
| Cohere-Transcribe-2.0 audio.cpp Q4 (strangelab) | No disponible | No disponible | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (strangelab) |

## Limitaciones y advertencias

- En conversaciones (HCRC Map Task) el WER alcanza el 20,54 %, por lo que el autor recomienda revisar la transcripción antes de usarla en producción.
- Esta variante omite las cabezas de alineación: no genera marcas de tiempo por palabra. Para ello debe usarse el modelo separado de audio.cpp, incompatible con esta cuantización.
- Los ficheros no son compatibles entre runtimes (llama.cpp frente a audio.cpp).
- Los benchmarks declarados no están verificados (`verified: false` en el model-index) y corresponden a pruebas con clips cortos y de idioma conocido.
- No se documentan sesgos conocidos ni tasas de alucinación específicas en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- El modelo está pensado para ejecutarse con un solo slot (`-np 1`); no se documenta comportamiento con concurrencia elevada.
- No se dispone de información sobre el modelo base (datos de entrenamiento, RLHF/DPO) en la documentación proporcionada.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/strangelab/Cohere-Transcribe-2.0-llama.cpp-GGUF-Q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- GGUF stock Q8_0 (ggml-org): https://huggingface.co/ggml-org/cohere-transcribe-2.0-GGUF/tree/85835b317ef5a84e574b0fc0bce3e9bb11880f84
- GGUF Nano Q8_0 (ggml-org): https://huggingface.co/ggml-org/cohere-transcribe-2.0-nano-GGUF/tree/5f9f904d20e6f5184dbf8458400d4782dc272b58
- Variante audio.cpp Q4: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4
- llama.cpp v1.2.0: https://github.com/ggml-org/llama.cpp/releases/tag/v1.2.0
- Muestra de audio de whisper.cpp: https://github.com/ggml-org/whisper.cpp/tree/927cfce34f31707e17f2bff35c349632fb9e2c3a/samples
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs/tree/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data
