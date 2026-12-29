# Trelis/streaming-text-to-speech-2

## Resumen

`Trelis/streaming-text-to-speech-2` (denominado v2.1 en la model card) es un modelo de texto a voz en streaming en tiempo real, multimodal y multilingüe, publicado por Trelis y ajustado a partir de `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice`. Genera audio mono de 24 kHz en un reloj de tramas de 80 ms (12,5 Hz) con un lookahead causal fijo de 240 ms (3 tramas), lo que permite sintetizar voz directamente a partir de la salida incremental de un modelo de lenguaje sin esperar al texto completo.

El modelo incorpora 24 voces sintéticas predefinidas (`spk_id` en las ranuras 2900–2923), clonación de voz zero-shot, 6 idiomas (inglés, francés, alemán, español, portugués e italiano) y 17 tokens de dialecto regional (`codec_language_id` en 2300–2316). La versión v2.1 se centra en la fiabilidad de entidades habladas: monedas decimales, códigos postales de EE. UU. y Europa, identificadores de pedido alfanuméricos y cambio de idioma dentro de una misma frase.

Su relevancia actual reside en que cubre el caso de uso de agentes de voz conversacionales de baja latencia (integraciones con LiveKit y Pipecat, API compatible con el SDK de OpenAI y WebSocket de streaming) con pesos distribuidos en safetensors y licencia Apache 2.0, lo que facilita el despliegue tanto local como gestionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto a voz sobre `Qwen3-TTS` (familia `qwen3_tts`), con tokenizador de audio `Qwen3-TTS-Tokenizer-12Hz` a 12,5 Hz y decodificacion en streaming causal |
| Parametros totales | 1.928.677.440 (aproximadamente 1,93 mil millones, segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card recomienda hasta 30 s de audio por turno y trocear parrafos largos en fronteras de frase) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors sin indicar variantes cuantizadas) |
| Idiomas soportados | en, fr, de, es, pt, it; 17 tokens de dialecto regional: en-us, en-gb, en-ie, en-au, en-in, en-za, en-ca, fr-fr, fr-ca, de-de, de-at, de-ch, es-es, es-mx, pt-br, pt-pt, it-it |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (con `SHA256SUMS.txt` de integridad; sin ficheros pickle) |

Otros datos relevantes: tamano del repositorio de 3,9 GB; pipeline `text-to-speech`; biblioteca `transformers`; region `us`; fecha de creacion 2026-12-23 y ultima actualizacion 2026-12-28; 305 descargas y 7 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo se basa en `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice` y mantiene su esquema de generacion de audio a 12,5 Hz (tramas de 80 ms) con un tokenizador de audio dedicado (`Qwen/Qwen3-TTS-Tokenizer-12Hz`, revision `7dd38ad4e9bad454aae9cd937d0cd577604fe229`). La inferencia en streaming emplea `lead_mode="codec_pad_lead"` con `lead_frames=3`, es decir, una ventana causal de 240 ms que introduce un retardo fijo pero acotado, compatible con la salida incremental de un LLM. Los ajustes de muestreo recomendados son `do_sample=True`, `temperature=0.88`, `top_k=50`, `repetition_penalty=1.05`, y para el subtalker `subtalker_dosample=True`, `subtalker_temperature=0.75` y `subtalker_top_k=50`.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; estos datos no estan disponibles. Las innovaciones declaradas por el autor se concentran en la version v2.1: robustez en la verbalizacion de entidades (monedas decimales como `$412.50`, `412,50 €`, `CHF 412.50`, `R$ 412,50`; codigos postales como `02139`, `94107-1234`, `SW1A 1AA`, `D02 X285`, `H2X 1Y4`; identificadores de pedido como `ORD-7749`, `order #1585`, `58213`) y cambio de idioma multilingue. Las 24 voces integradas son personas sinteticas, no modeladas sobre individuos reales, y se condicionan mediante ranuras `spk_id` especificas.

## Capacidades

- Sintesis de voz en streaming en tiempo real a 24 kHz mono, con reloj de tramas de 80 ms y lookahead causal de 240 ms (3 tramas).
- Sintesis de texto completo en modo buffer usando los mismos pesos.
- 24 voces sinteticas integradas (`spk_id` 2900–2923) repartidas entre los 6 idiomas.
- Clonacion de voz zero-shot.
- 17 tokens de dialecto regional (`codec_language_id` 2300–2316) para ingles (EE. UU., Reino Unido, Irlanda, Australia, India, Sudafrica, Canada), frances (Francia, Canada), aleman (Alemania, Austria, Suiza), espanol (Espana, Mexico), portugues (Brasil, Portugal) e italiano (Italia).
- Manejo mejorado de entidades habladas: monedas decimales, codigos postales de EE. UU. y Europa, identificadores alfanumericos y numericos, y code-switching multilingue.
- Parada fiable de fin de turno: 1.296/1.296 (0,000 % de desbordamiento) en el stop gate de 6 idiomas de los Trelis Internal Benchmarks.
- Integracion con el SDK de OpenAI (streaming HTTP), LiveKit (`livekit-plugins-trelis`), Pipecat (`pipecat-trelis`) y API WebSocket de streaming con marcas de tiempo (`timestamps=true`).

## Casos de uso

- Agentes de voz conversacionales de baja latencia: el modelo puede consumir tokens de un LLM en tiempo real con solo 240 ms de lookahead causal y emitir audio a 24 kHz, lo que encaja en pipelines de telefonos o asistentes con LiveKit y Pipecat.
- Atencion al cliente automatizada multilingue: cubre 6 idiomas y 17 dialectos regionales con 24 voces sinteticas, permitiendo adaptar acento y variante (por ejemplo, es-ES frente a es-MX, o en-GB frente a en-US) segun la region del usuario.
- Lectura fiable de datos transaccionales: la mejora v2.1 en monedas decimales, codigos postales e identificadores de pedido (`ORD-7749`, `$412.50`, `02139`) la hace adecuada para confirmaciones de pedido, lecturas de saldo o verificaciones de direccion, donde un error de cifra es critico.
- Clonacion de voz para demos y prototipos: la clonacion zero-shot permite generar audios de un locutor concreto sin reentrenamiento, util en generacion de contenido y pruebas A/B de experiencias de voz.
- Subtitulado y doblaje con marcas de tiempo: el streaming WebSocket admite `timestamps=true`, lo que facilita la sincronizacion de audio con transcripciones o interfaces.
- Generacion de voz para contenidos multilingues con code-switching: la mejora en cambio de idioma dentro de una misma frase resulta util en soporte bilingue (por ejemplo, espanol-ingles en EE. UU.).
- Integracion como endpoint compatible con OpenAI: permite sustituir un TTS existente cambiando la base URL a `https://api.trelis.com/v1` y el modelo a `streaming-text-to-speech-2`, reduciendo el coste de migracion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los Trelis Internal Benchmarks declarados en la model card. No se han publicado resultados de benchmarks externos (por ejemplo, MMLU, HumanEval o pruebas estandar de TTS como WER/CER sobre datasets publicos) en la informacion disponible.

| Metrica | Resultado | Ambito |
|---|---|---|
| Pass rate en entidades habladas (v2.1) | 90,79 % | Trelis Internal Benchmarks |
| Precision exacta de digitos | 96,05 % | Trelis Internal Benchmarks |
| CER en sonda conversacional | 0,462 % | Sonda de 40 prompts |
| Stop gate de fin de turno | 1.296/1.296 (0,000 % de desbordamiento) | 6 idiomas |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, los pesos en safetensors suman unos 1,93 mil millones de parametros (repositorio de 3,9 GB); en fp16/bf16 se situaria en el entorno de 4 GB solo de pesos, mas el tokenizador de audio y el overhead de activaciones.
- GPU recomendadas: no indicadas por el autor. Por tamano, un modelo de ~1,9 B de parametros es manejable en GPU de consumo de gama alta y en GPUs de datacenter.
- Cabida en GPU de consumo: previsiblemente si en tarjetas con 8–16 GB de VRAM en fp16/bf16 (no confirmado en la informacion proporcionada).
- Opciones de despliegue: la model card no cita backends especificos como vLLM, llama.cpp, Ollama o TGI; si documenta el uso via `transformers` con el tokenizador `Qwen/Qwen3-TTS-Tokenizer-12Hz` y la API gestionada de Trelis (HTTP compatible con OpenAI y WebSocket). El autor anuncia un modelo alojado a 0,25 USD/hora con retencion cero de datos y creditos de prueba de 0,25 USD.
- Latencia y throughput: el lookahead causal es de 240 ms (3 tramas a 12,5 Hz) y el reloj de generacion de 80 ms por trama; no se publican cifras de RTF (real-time factor) ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas / dialectos | Contexto por turno | Licencia | Distribucion |
|---|---|---|---|---|---|
| `Trelis/streaming-text-to-speech-2` | ~1,93 B | 6 idiomas, 17 dialectos | Hasta 30 s recomendados | Apache 2.0 | Safetensors + API gestionada |
| `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice` (modelo base) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Otras alternativas de TTS open source de tamano comparable | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

La informacion proporcionada no permite establecer una comparativa cuantitativa con alternativas externas: no hay datos de benchmarks publicos ni listado de modelos comparables en la model card.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; procede evaluar sesgos de voz, genero y dialecto antes de produccion.
- Riesgo de alucinacion aplicado a TTS: aunque v2.1 mejora la lectura de cifras y entidades, la model card no garantiza una precision del 100 % en entidades (el pass rate reportado es del 90,79 % en los benchmarks internos).
- Limitacion de longitud: la calidad recomendada es de hasta 30 s por turno; los parrafos mas largos deben trocearse en fronteras de frase.
- Cobertura idiomatica limitada a 6 idiomas y 17 variantes dialectales; no hay soporte declarado para otros idiomas.
- Las 24 voces integradas son sinteticas y el autor declara que no estan modeladas sobre individuos reales; la clonacion zero-shot hace necesario verificar derechos de imagen y voz antes de uso comercial con voces reales.
- Licencia Apache 2.0: permite uso comercial, pero deben cumplirse las obligaciones de atribucion y aviso de cambios.
- La API gestionada con retencion cero de datos y el precio de 0,25 USD/hora son politicas del proveedor y pueden cambiar; el despliegue local requiere obtener por separado el tokenizador de audio.
- No se documentan requisitos de hardware del autor ni cifras de tiempo real; deben medirse en el entorno de destino antes de dimensionar produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/streaming-text-to-speech-2
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Tokenizador de audio: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Pagina de la API de streaming TTS: https://trelis.com/api/streaming-tts/
- Consola para claves de API: https://console.trelis.com
- Endpoint compatible con OpenAI: https://api.trelis.com/v1
- Endpoint WebSocket de streaming: `wss://api.trelis.com/v1/audio/speech/stream`
- Plugin de LiveKit: paquete `livekit-plugins-trelis`
- Plugin de Pipecat: paquete `pipecat-trelis`
