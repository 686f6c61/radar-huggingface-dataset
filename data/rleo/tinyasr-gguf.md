# rleo/TinyASR-GGUF

## Resumen

TinyASR-GGUF es la conversión a formato GGUF de TinyASR, un modelo de reconocimiento automático del habla (ASR) de 62 millones de parámetros desarrollado originalmente por Telegram Messenger. La conversión la firma el usuario rleo y está pensada para ejecutarse con tinyasr-rs, un motor de inferencia en Rust que funciona exclusivamente en CPU. El modelo emplea una arquitectura transducer con encoder Zipformer2 y decodificador transducer, y se distribuye en dos paquetes de idiomas: uno para francés y alemán, y otro para inglés, español, italiano y portugués.

La relevancia de esta ficha radica en su propuesta de despliegue: un reconocedor de voz multilingüe de tamaño reducido que cabe en 70-76 MB, incluye los tokenizadores y el detector de actividad de voz Silero VAD en el mismo archivo, y alcanza velocidades de 165x a 225x tiempo real en un procesador de escritorio (i9-14900K, 8 hilos). Esto lo hace atractivo para transcripción local, aplicaciones de escritorio y entornos sin GPU.

Es importante señalar que estos archivos no son compatibles con llama.cpp ni whisper.cpp, y que el código fuente del motor tinyasr-rs no es público en el momento de publicar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer con encoder Zipformer2 y decodificador transducer (TDT con LSTM en el paquete fr-de; RNN-T stateless en el paquete en-es-it-pt) |
| Parametros totales | 62.248.601 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion distribuida) |
| Idiomas soportados | Frances, aleman, ingles, espanol, italiano, portugues |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base, TelegramMessenger/TinyASR, es un reconocedor de voz de 62 M de parámetros basado en un encoder Zipformer2 y un decodificador transducer. La conversión a GGUF parte de los checkpoints oficiales en float32 y cuantiza los pesos a Q8_0. Cada archivo GGUF contiene los pesos, los tokenizadores y el detector de voz Silero VAD embebido, de modo que el despliegue no requiere dependencias externas para la segmentación de audio.

Los dos paquetes difieren en el decodificador: el archivo `tinyasr-fr-de-q8_0.gguf` (76 MB) usa un decodificador TDT con LSTM y no incluye cabecera de fin de turno; el archivo `tinyasr-en-es-it-pt-q8_0.gguf` (70 MB) usa un decodificador RNN-T stateless e incluye una cabecera de detección de fin de turno. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en seis idiomas: francés, alemán, inglés, español, italiano y portugués.
- Detección de actividad de voz integrada mediante Silero VAD, embebido en el archivo GGUF.
- Detección de fin de turno en el paquete en-es-it-pt (cabecera end-of-turn), útil para sistemas conversacionales.
- Inferencia exclusivamente en CPU mediante el motor tinyasr-rs (Rust).
- Servidor HTTP compatible con el endpoint `/v1/audio/transcriptions` para integración tipo API.
- No detecta el idioma automáticamente: el usuario debe indicar el idioma hablado.
- No dispone de soporte de tool calling, agentes, visión ni audio generativo; es un modelo especializado únicamente en transcripción.

## Casos de uso

- Transcripción local en aplicaciones de escritorio: el modelo cabe en 70-76 MB y se ejecuta en CPU, por lo que puede integrarse en aplicaciones de notas de voz o dictado sin GPU ni conexión a la nube.
- Servicio de transcripción autoalojado: el modo `serve` expone un endpoint compatible con `/v1/audio/transcriptions`, lo que permite sustituir APIs de transcripción en la nube por un servicio local con latencias de 41-60 ms por clip.
- Procesamiento por lotes de audio en servidores sin GPU: con velocidades de 165x a 225x tiempo real en 8 hilos, se pueden transcribir horas de audio en minutos en infraestructura CPU estándar.
- Sistemas de atención al cliente con detección de fin de turno: el paquete en-es-it-pt incluye cabecera end-of-turn, adecuada para pipelines conversacionales que necesitan saber cuándo el usuario ha terminado de hablar.
- Subtitulado y archivado de reuniones multilingües: cubre seis idiomas europeos con un solo motor y archivos pequeños, útil para transcripción de reuniones o podcasts en entornos con recursos limitados.
- Integración en pipelines de Rust: al estar pensado para tinyasr-rs, encaja en aplicaciones Rust que necesiten transcripción embebida sin dependencias de Python ni de bibliotecas de deep learning.
- Preprocesado de voz para asistentes de voz locales: el VAD integrado permite segmentar audio antes de pasar la transcripción a un LLM o a un sistema de comandos por voz.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre FLEURS test, i9-14900K, 8 hilos, beam 4, con VAD, WER tras el normalizador básico de Whisper:

| Idioma | WER | Tiempo mediano por clip | Velocidad |
|---|---|---|---|
| Frances (676 clips), estos archivos | 10,22 % | 60 ms | 165x tiempo real |
| Frances, motor upstream (INT4) | 10,34 % | 109 ms | 90x |
| Ingles (647 clips), estos archivos | 11,80 % | 41 ms | 225x tiempo real |
| Ingles, motor upstream (INT4) | 11,70 % | 50 ms | 170x |

La diferencia en inglés está dentro del intervalo de confianza. No se midieron alemán, español, italiano ni portugués. Como referencia, la model card indica que Parakeet TDT 0.6B v3 obtiene 7,66 % WER en los mismos clips en francés.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU.
- RAM estimada: inferior a 1 GB para el modelo y el VAD, dado el tamaño de 70-76 MB de los archivos.
- GPU: no se requiere ni se soporta; el motor tinyasr-rs es solo CPU.
- CPU de referencia: i9-14900K con 8 hilos, con velocidades de 165x (francés) y 225x (inglés) tiempo real.
- Despliegue: exclusivamente con tinyasr-rs (CLI `tinyasr transcribe` y servidor `tinyasr serve`). No es compatible con llama.cpp, whisper.cpp, vLLM, TGI ni Ollama.
- Latencia: 60 ms por clip en francés y 41 ms en inglés (mediana, beam 4, con VAD).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER frances | Licencia | Motor |
|---|---|---|---|---|---|
| TinyASR-GGUF (estos archivos) | 62 M | fr, de, en, es, it, pt | 10,22 % | Apache-2.0 | tinyasr-rs (CPU) |
| TinyASR upstream (INT4) | 62 M | fr, de, en, es, it, pt | 10,34 % | Apache-2.0 | Motor upstream |
| Parakeet TDT 0.6B v3 | 600 M | no disponible | 7,66 % | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos ASR de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El modelo no detecta el idioma automáticamente; es obligatorio indicarlo en la petición.
- La precisión es inferior a la de modelos más grandes: Parakeet TDT 0.6B v3 obtiene 7,66 % WER frente al 10,22 % de TinyASR en francés.
- Solo se han publicado mediciones de WER para francés e inglés; alemán, español, italiano y portugués no están evaluados.
- Los archivos solo funcionan con tinyasr-rs, cuyo código fuente no es público, lo que supone un riesgo de dependencia para producción.
- No son compatibles con llama.cpp ni whisper.cpp, pese al formato GGUF.
- Solo se han convertido dos paquetes de idiomas; otros paquetes del modelo upstream no están disponibles en este repositorio.
- La licencia Apache-2.0 permite uso comercial, pero el VAD embebido (Silero VAD) tiene licencia MIT, que debe respetarse por separado.
- Riesgo de alucinación en audio con ruido o silencios largos, inherente a los modelos transducer pequeños; el VAD integrado mitiga parcialmente este problema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rleo/TinyASR-GGUF
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Silero VAD: https://github.com/snakers4/silero-vad
