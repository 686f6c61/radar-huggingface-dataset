# Vana-Labs/stt-tinyasr

## Resumen

Vana-Labs/stt-tinyasr es un repositorio espejo que redistribuye, byte a byte, los 36 paquetes comprimidos de reconocimiento automatico del habla (ASR) de Telegram TinyASR empleados por Tetro, la aplicacion de Vana Labs. El repositorio incluye ademas TinyLID para identificacion de idioma y Silero VAD para deteccion de voz. No es un modelo entrenado por Vana Labs, sino un empaquetado de artefactos de terceros orientado al despliegue en dispositivo (on-device).

El interes practico esta en el formato: los paquetes `.tzf.gz` agrupan los idiomas por familias para descargarlos bajo demanda, de modo que la aplicacion solo trae el idioma activo. Cada paquete cubre uno o varios idiomas (por ejemplo, `en-es-it-pt.tzf.gz` agrupa ingles, italiano, portugues y espanol, y `en-ru-uk.tzf.gz` agrupa ingles, ruso y ucraniano). El repositorio ocupa 1.3 GB y se publica bajo licencia Apache 2.0, con los componentes de Silero VAD sujetos a su propia licencia MIT.

El modelo esta orientado a ASR ligero ejecutado localmente, sin dependencia de la nube. La model card no documenta arquitectura, numero de parametros, contexto ni resultados de benchmarks; toda esa informacion queda remitida a la model card original de Telegram, que no forma parte de los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card solo indica que es un sistema ASR TinyASR con TinyLID y Silero VAD) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los paquetes se distribuyen en formato `.tzf.gz` comprimido) |
| Idiomas soportados | 36 paquetes que cubren mas de 50 idiomas; entre ellos espanol (en `en-es-it-pt.tzf.gz`), ingles, ruso, arabe, chino, japones, coreano, hindi, aleman, frances y otros |
| Licencia | Apache 2.0 (Silero VAD bajo licencia MIT) |
| Formato de pesos | paquetes `.tzf.gz`; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

No hay informacion disponible en el repositorio sobre la arquitectura del modelo (no se especifica si es transformer, convolucional, hibrilo u otra), ni sobre el numero de parametros, la longitud de contexto o el esquema de cuantizacion. La model card se limita a describir el repositorio como un espejo de los paquetes de TinyASR de Telegram e indica que los datos de entrenamiento y la atribucion figuren en la model card original de `TelegramMessenger/TinyASR`.

El repositorio incorpora tres componentes funcionales en produccion: los paquetes ASR (36 archivos `.tzf.gz`), TinyLID para identificacion de idioma y Silero VAD para deteccion de actividad de voz. La organizacion por familias de idiomas permite activar un pack bajo demanda y, en algunos casos, reutilizar el pack de ingles (por ejemplo, al seleccionar ruso no se descarga un paquete adicional). Se recomienda verificar la integridad de los archivos con `shasum -a 256 -c SHA256SUMS` tras la descarga. Para los cambios en la transcripcion al armenio, la model card remite al decoder y a los resultados de prueba de Vana Labs.

## Capacidades

- Reconocimiento automatico del habla en mas de 50 idiomas agrupados en 36 paquetes descargables bajo demanda.
- Deteccion de actividad de voz (VAD) mediante Silero VAD.
- Identificacion de idioma (LID) mediante TinyLID.
- Ejecucion on-device, sin requerir servidores externos.
- Gestion de seleccion de idioma con reutilizacion de packs compartidos (ingles reutilizado por ruso, entre otros).
- Incluye un decoder especifico documentado para armenio por parte de Vana Labs.
- No se documentan tool calling, funciones de agente, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion local en aplicaciones de mensajeria: integrar los paquetes en una app tipo Tetro para convertir notas de voz en texto sin enviar audio a la nube, manteniendo la privacidad del usuario.
- Subtitulado de audio en tiempo real en dispositivos moviles: usar Silero VAD para detectar turnos de voz y TinyASR para transcribir solo los segmentos activos.
- Aplicaciones de grabacion de reuniones multilingues: cargar periodicamente el paquete de idioma correspondiente y detectar el idioma con TinyLID.
- Asistentes por voz para entornos con conectividad limitada: la disponibilidad en multiples familias de idiomas y el funcionamiento on-device permiten operar sin red.
- Transcripcion de contenidos en idiomas poco representados: los packs cubren idiomas como amharico, jemer, kurdo, mongol, tayico y uzbeko, que suelen quedar fuera de los modelos ASR habituales.
- Sistemas de transcripcion en kioscos o dispositivos embebidos: al no depender de API y poder distribuir los paquetes por seleccion, resulta viable instalarlo con una huella de almacenamiento controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los resultados de prueba de Vana Labs para el decoder de armenio, pero no incluye cifras de WER/WRA compartidas en este repositorio.

## Requisitos de hardware

- El repositorio ocupa 1.3 GB en disco; la aplicacion descarga solo el paquete del idioma activo, por lo que el espacio ocupado en ejecucion es inferior al total.
- El modelo se describe como on-device, por lo que cabe presumiblemente en hardware de usuario final; no se especifican cifras de VRAM ni de memoria recomendada.
- No hay recomendaciones de GPU (A100, H100, RTX 4090) ni requisitos de CPU en la model card.
- No se documentan opciones de inferencia con vLLM, llama.cpp, Ollama ni TGI; los paquetes usan un formato propio `.tzf.gz` que no es compatible con esos runners.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vana-Labs/stt-tinyasr | no disponible | no disponible | no disponible | Apache 2.0 (Silero VAD MIT) | Hugging Face |
| TelegramMessenger/TinyASR | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (fuente original) |
| Whisper (OpenAI) | 39M - 1.55B (segun variante) | ventanas de 30 s | WER publico en model cards de Whisper | MIT / pesos abiertos | Hugging Face |
| Silero VAD | no disponible (modelo de deteccion de voz) | por tramos | disponible en repo original | MIT | GitHub / Hugging Face |

La comparativa no dispone de datos suficientes para establecer una comparacion tecnica cuantitativa entre los modelos ASR; la diferencia principal frente a Whisper es el caracter on-device y la organizacion por packs multiidioma de TinyASR.

## Limitaciones y advertencias

- La model card no documenta arquitectura, parametros, contexto ni idiomas exactos por pack (solo la lista de idiomas que cubre cada archivo).
- No hay resultados de benchmarks publicados en los datos disponibles; cualquier comparacion con Whisper u otros sistemas ASR carece de base cuantitativa.
- El repositorio es un espejo de terceros (Telegram), y Vana Labs solo distribuye los archivos originales sin modificarlos, salvo un decoder especifico documentado para armenio.
- El formato `.tzf.gz` y el uso de TinyLID y Silero VAD requieren el runtime de Tetro o un decoder compatible; no se puede cargar directamente con pipelines estandar de Hugging Face.
- La licencia Apache 2.0 es permisiva para uso comercial, pero Silero VAD se rige por su propia licencia MIT y debe respetarse su aviso.
- No hay informacion sobre sesgos, tasas de alucinacion, rendimiento en ruido ni cobertura idiomatica por variante (por ejemplo, dialectos o acentos).
- Los packs agrupan varios idiomas; no se detalla el tamano individual de cada archivo ni el impacto en disco al activar un idioma concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Vana-Labs/stt-tinyasr
- Model card original de Telegram TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio de Tetro en GitHub: https://github.com/VanaLabs/tetro
- Decoder y resultados para armenio: https://huggingface.co/Vana-Labs/stt-tinyasr-armenian-decoder
- Silero VAD: https://github.com/snakers4/silero-vad
- Archivos de TinyASR de Telegram: https://huggingface.co/TelegramMessenger/TinyASR/tree/0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239/models
