# unbatch/quraq-1.7b

## Resumen

Quraq-1.7B v1.0 es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Unbatch, obtenido mediante ajuste fino de Qwen/Qwen3-ASR-1.7B. Su objetivo es transcribir audio en kazajo, ruso e ingles, incluyendo habla con cambio de idioma dentro de una misma frase o incluso dentro de una palabra (code-switching, por ejemplo «Kubernetes-те» o «TikTok-та»). Genera salida con puntuacion, mayusculas y numeros en digitos.

El modelo tiene 2,039 millones de parametros en BF16 (repositorio de 4,1 GB) y consume aproximadamente 5 GB de memoria de GPU en inferencia. Es relevante porque cubre un hueco mal servido por Whisper: el ASR de kazajo (11,4 % WER en FLEURS kazajo frente a 22,4 % de Whisper large-v3-turbo) y, sobre todo, el habla mixta kazajo-ruso (26,1 % frente a 80,6 %). Publicado el 25 de diciembre de 2026 bajo licencia Apache-2.0, con 63 descargas en el momento de la consulta.

Se distribuye como safetensors y se integra con el paquete `qwen-asr` y el proyecto `quraq` (que aporta segmentacion de audio, deteccion de habla y un servidor compatible con OpenAI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-ASR-1.7B (familias de metadatos: `qwen3_asr`); arquitectura interna concreta no disponible |
| Parametros totales | 2.038.052.480 (2,0 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el entrenamiento usa clips de 28 s como maximo |
| Tipos de cuantizacion | BF16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | Kazajo (kk), ruso (ru), ingles (en), con deteccion automatica de idioma y code-switching |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-1.7B y se ajusta fino para ASR multilingue con enfasis en kazajo y habla mixta. Los detalles internos de la arquitectura (tipo de codificador, decodificador, mecanismos de atencion) no se especifican en la informacion disponible. La inferencia se realiza con `Qwen3ASRModel` del paquete `qwen-asr` y el modelo espera clips de como maximo 28 s.

El conjunto de entrenamiento suma 1.480,6 horas, compuesto por: `govnejri/kazakh_speech_mfa_punctuation` (KSC2, kazajo, 525,0 h, MIT en Hugging Face / CC BY 4.0 en ISSAI), `espnet/yodas-granary` (ruso e ingles, 497,5 h, CC-BY-3.0 segun la etiqueta de los subidores), `farabi-lab/kazakh-stt` (kazajo, 98,8 h, AFL-3.0 en Hugging Face / CC BY-SA 3.0 en OpenSLR), `Vikhrmodels/ToneBooks` (ruso, 79,5 h, Apache-2.0), `bond005/sova_rudevices` (ruso, 59,8 h, CC-BY-4.0) y clips adicionales cuyo detalle queda truncado en la informacion proporcionada. No consta si se aplico RLHF o DPO. Se documenta una aumentacion que simula canal telefonico a 8 kHz, la misma usada en los conjuntos de evaluacion `tel8k_*`.

## Capacidades

- Transcripcion de voz a texto en kazajo, ruso e ingles con puntuacion, mayusculas y numeros en digitos.
- Deteccion automatica de idioma (`language=None`) y manejo de speech mixto kazajo-ruso dentro de frases y palabras.
- Segmentacion de audio largo: `cut_long_audio` corta por pausas y omite silencio; recortes de hasta 35 s con habla se devuelven como una pieza, y sin habla devuelven lista vacia.
- Servidor compatible con OpenAI via `python -m quraq.serve_bridge --backend qwen3_asr`, que realiza el corte automaticamente.
- Campo `language` por resultado para identificar el idioma detectado en cada fragmento.
- Ampliacion opcional: `quraq` anade el soporte de forzar idioma «Kazakh», que `qwen-asr` no acepta.
- No se declaran capacidades de tool calling, agentes ni vision; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en Kazajistan: conversaciones que mezclan kazajo y ruso en la misma frase se transcriben con WER de 30,7 % en llamadas reales (`open_calls_ru`) y 18,1 % en dispositivos ruidosos (`sova_ru`), superior a Whisper large-v3-turbo en este ultimo caso.
- Subtitulado y transcripcion de podcasts con code-switching: para grabaciones mixtas de podcasts (`aralas_test_disjoint`) el WER es 59,1 % frente a 128,2 % de Whisper; es el escenario mas dificil del modelo y requiere revision humana.
- Telefonia y grabaciones de baja calidad (8 kHz): el ajuste con simulacion de canal telefonico da 17,3 % WER en kazajo telefonico frente a 39,6 % de Whisper, adecuado para archivos de call centers.
- Transcripcion de audio movil en kazajo: 12,4 % WER en `farabi_kk`, util para dictado de notas o mensajes de voz en aplicaciones.
- Pipeline de ASR en produccion con API compatible con OpenAI: el servidor `quraq.serve_bridge` exige la version 1.0.1 o superior para evitar los errores de 1.0.0 en audios largos (7,6 % WER a 300 s frente a 79,2 % en el ejemplo 1.0.0).
- Forzado de idioma en entornos controlados: con el paquete `quraq` se puede fijar kazajo cuando se conoce el idioma, algo que `qwen-asr` no permite.
- Investigacion en ASR multilingue: los pesos Apache-2.0 y los conjuntos de evaluacion documentados (`fleurs_kk`, `tim2190_cs`, `sova_ru`, `open_calls_ru`) permiten reproducir comparativas frente a Whisper.

## Benchmarks y rendimiento

WER en %, menor es mejor. Todos los modelos eligieron el idioma por si mismos; el scorer ignora puntuacion y mayusculas. `tel8k` indica las mismas grabaciones pasadas por una linea telefonica simulada de 8 kHz con la misma aumentacion usada en entrenamiento (no muestra un canal no visto).

| Conjunto de prueba | Descripcion | Quraq-1.7B | Whisper large-v3-turbo | Qwen3-ASR-1.7B (base) |
|---|---|---:|---:|---:|
| `fleurs_kk` | Kazajo, lectura | 11,4 | 22,4 | 99,9 |
| `tel8k_fleurs_kk` | Kazajo, telefono 8 kHz | 17,3 | 39,6 | no disponible |
| `farabi_kk` | Kazajo, movil | 12,4 | 20,8 | no disponible |
| `fleurs_ru` | Ruso, lectura | 7,1 | 5,4 | 6,2 |
| `tel8k_fleurs_ru` | Ruso, telefono 8 kHz | 11,1 | 8,4 | no disponible |
| `sova_ru` | Ruso, dispositivos ruidosos | 18,1 | 19,4 | no disponible |
| `open_calls_ru` | Ruso, llamadas reales | 30,7 | 31,2 | no disponible |
| `fleurs_en` | Ingles, lectura | 4,9 | 5,3 | 4,3 |
| `tim2190_cs` | Kazajo + ruso mixto | 26,1 | 80,6 | 100,6 |
| `tel8k_tim2190_cs` | Mixto, telefono 8 kHz | 32,1 | 83,5 | no disponible |
| `aralas_test_disjoint` | Podcasts, mixto | 59,1 | 128,2 | 97,4 |

Notas: el WER puede superar 100 % cuando el modelo anade palabras extra. Frente a Whisper, Quraq-1.7B es mejor en kazajo, habla mixta e ingles leido, equivalente en `sova_ru` y `open_calls_ru` (diferencia dentro del margen de error) y peor en `fleurs_ru` y `tel8k_fleurs_ru`. En `tim2190_cs` solo hay 31 clips, por lo que las cifras son imprecisas. El proyecto publica intervalos de confianza, CER y tipos de error en `docs/BENCHMARKS.md`.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 GB de GPU en uso con pesos BF16 de 4,1 GB.
- GPU recomendadas: el modelo cabe en tarjetas de consumo; cabe en una RTX 4090, RTX 4080, RTX 3090, L4, A10G, A100 y H100. No se han publicado recomendaciones especificas de GPU.
- Despliegue: `Qwen3ASRModel.from_pretrained` con `torch` y `qwen-asr` (ejemplo oficial con `dtype=torch.bfloat16`, `device_map="cuda:0"`), mas el servidor `quraq.serve_bridge` compatible con OpenAI. No se documenta soporte para llama.cpp, vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ajuste importante: desactivar cuDNN SDP (`torch.backends.cuda.enable_cudnn_sdp(False)`) para evitar primeras llamadas muy lentas en audios de longitudes nuevas.
- Dependencias: `pip install "quraq[serve] @ git+https://github.com/unbatch/quraq@v1.0.1" qwen-asr`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion clip | Kazakh FLEURS | Mixto tim2190_cs | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Quraq-1.7B | 2,0 B | clips <=28 s; corte con `cut_long_audio` | 11,4 % | 26,1 % | Apache-2.0 | Hugging Face |
| Whisper large-v3-turbo | no disponible en la fuente | no disponible en la fuente | 22,4 % | 80,6 % | no disponible en la fuente | referencia de la card |
| Qwen3-ASR-1.7B (base) | 1,7 B en el nombre; total del finetune 2,0 B | clips <=28 s aprox. | 99,9 % | 100,6 % | no disponible en la fuente | Hugging Face (Qwen) |
| Quraq-stream-0.6b | 0,6 B | no disponible; orientado a subtitulos en vivo | no disponible | no disponible | no disponible en la fuente | Hugging Face (Unbatch) |

Conclusión de la comparativa: frente a Whisper large-v3-turbo gana en kazajo, habla mixta e ingles leido y solo pierde en ruso limpio; frente a su base Qwen3-ASR-1.7B la mejora en kazajo y habla mixta es de mas de 74 puntos porcentuales.

## Limitaciones y advertencias

- Ruso e ingles limpios ligeramente peores que en el modelo base: precio de anadir kazajo (7,1 % frente a 6,2 % en ruso FLEURS; 4,9 % frente a 4,3 % en ingles).
- Habla espontanea, solapada o muy ruidosa sigue siendo dificil: 59,1 % WER en podcasts mixtos.
- El conjunto mixto `tim2190_cs` solo tiene 31 clips; sus cifras son aproximadas.
- Defecto conocido de la version 1.0.0: en grabaciones largas el error crece con la longitud (+44 pp frente a corte manual a 120 s; 79,2 % WER a 300 s en el ejemplo 1.0.0 frente a 7,6 % con el servidor 1.0.1). Afecta a cualquiera que pase audio de mas de unos 45 s sin cortar. Recomendacion obligatoria: usar `cut_long_audio` o el servidor 1.0.1.
- El modelo inventa texto en audio sin habla: la version 1.0.0 escribio texto para 300 de 300 clips de ruido, tonos y silencio (mayoritariamente «Продолжение следует...»); el modelo base lo hizo para 7. El servidor 1.0.1 aun escribe texto en 8 de 400.
- Una frase muy corta y tenue (aprox. 1 s) puede devolver salida vacia: la comprobacion de voz necesita 0,2 s de habla detectada.
- La simulacion de telefono 8 kHz usa la misma aumentacion que el entrenamiento, por lo que no demuestra rendimiento en un canal no visto.
- No usar sin revision humana para decisiones medicas, legales o similares.
- Licencia Apache-2.0 permite uso comercial, pero deben verificarse las licencias de los conjuntos de entrenamiento (KSC2 con MIT/CC BY 4.0, farabi con AFL-3.0/CC BY-SA 3.0, ToneBooks donde la fuente no declara licencia).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unbatch/quraq-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Modelo hermano para subtitulos en vivo: https://huggingface.co/unbatch/quraq-stream-0.6b
- Codigo, gateway y evaluacion: https://github.com/unbatch/quraq
- Documentacion de benchmarks: https://github.com/unbatch/quraq/blob/main/docs/BENCHMARKS.md
- Changelog: https://github.com/unbatch/quraq/blob/main/CHANGELOG.md
- Web del autor: https://unbatch.dev
- Conjunto de entrenamiento (kazajo, KSC2): https://huggingface.co/datasets/govnejri/kazakh_speech_mfa_punctuation y https://issai.nu.edu.kz/kz-speech-corpus/
- Conjunto de entrenamiento (ruso/ingles): https://huggingface.co/datasets/espnet/yodas-granary
- Conjunto de entrenamiento (kazajo, farabi): https://huggingface.co/datasets/farabi-lab/kazakh-stt y https://www.openslr.org/140/
- Conjunto de entrenamiento (ruso, ToneBooks): https://huggingface.co/datasets/Vikhrmodels/ToneBooks
- Conjunto de entrenamiento (ruso, sova): https://huggingface.co/datasets/bond005/sova_rudevices
