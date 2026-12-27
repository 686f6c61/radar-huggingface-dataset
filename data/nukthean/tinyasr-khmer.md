# Nukthean/TinyASR-Khmer

## Resumen
TinyASR-Khmer es un espejo independiente del modelo de reconocimiento automático de voz (ASR) para jemer (km) e inglés (en) desarrollado originalmente por Telegram Messenger dentro del proyecto TinyASR. Se trata de un modelo Zipformer cuantizado en INT4 de aproximadamente 62 millones de parámetros y 28,7 MiB en disco, pensado para inferencia en dispositivo (on-device) y en navegador mediante WebAssembly, con soporte de streaming. El autor del repositorio, Nukthean, lo republica sin modificar los pesos originales para facilitar el acceso individual al modelo jemer, que en el repositorio upstream convive con otros idiomas.

Su relevancia radica en la combinación de tamano muy reducido y calidad competitiva en jemer: con un checkpoint de 28,7 MiB obtiene un CER del 8,63 % en FLEURS `km_kh` (400 clips), frente al 104,49 % de Whisper Large v3 o el 55,39 % de OWSM v4 Medium en el mismo conjunto. Frente a APIs en la nube como Google Chirp 3 (13,19 %) o MAI Transcribe 2.5 (5,16 %), ofrece un punto intermedio de precision sin coste por peticion ni dependencia de red. La arquitectura Zipformer, la cuantizacion INT4 y la inclusion de VAD (Silero) lo hacen adecuado para despliegues en movil, escritorio y web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transformer eficiente para ASR, checkpoint INT4 TZF3 y maestro float32) |
| Parametros totales | ~62M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de streaming por ventanas de audio; entrada de 16 kHz mono) |
| Tipos de cuantizacion | INT4 (checkpoint `en-km.tzf.gz`) y float32 (pesos maestros `model.safetensors`) |
| Idiomas soportados | jemer (km), inglés (en) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | TZF3 comprimido (gz) para INT4; safetensors para float32; tokenizers SentencePiece BPE |
| Libreria | tinyasr |
| Tamano del repositorio | 0,3 GB |
| Modelo base | TelegramMessenger/TinyASR |
| Entrada de audio | 16 kHz mono (float) |
| Dependencias | Silero VAD (`silero_vad.onnx`, MIT) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura Zipformer, una variante de transformer con codificadores de multiples escalas temporales disenada para ASR de bajo coste computacional y compatible con inferencia en streaming. El checkpoint distribuido para produccion es un TZF3 cuantizado a INT4 de 28,7 MiB, que debe descomprimirse antes de cargarse; se incluye ademas el maestro en float32 (235,6 MiB) en `float32/model.safetensors`. El modelo base es `TelegramMessenger/TinyASR` y la relacion declarada es de cuantizacion, es decir, los pesos INT4 derivan del checkpoint original de Telegram Messenger.

Los datos de entrenamiento citados en la model card son `espnet/yodas3` y `google/fleurs`. No se especifica en la informacion disponible el numero exacto de horas o tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables habitualmente en ASR puro). El repositorio incluye tokenizers SentencePiece BPE para ingles y jemer, con identificadores de idioma `lang.0=en` y `lang.1=km`, lo que permite forzar el idioma de decodificacion en tiempo de inferencia (`lang="km"`). El pipeline ASR usa Silero VAD como prefiltro obligatorio.

## Capacidades
- Reconocimiento automatico de voz en jemer (km) e ingles (en) con audio de entrada a 16 kHz mono.
- Decodificacion con busqueda por haz (beam search); la evaluacion publicada usa `beam=4`.
- Streaming: el modelo puede procesar audio de forma continua, segun la documentacion del runtime `tinyasr`.
- Inferencia en dispositivo y en navegador mediante WebAssembly (`tinyasr-relaxed.wasm`).
- Deteccion de actividad de voz integrada via Silero VAD (`silero_vad.onnx`), necesaria para el pipeline.
- Seleccion de idioma explicita mediante el parametro `lang` (`en` o `km`).
- Runtime multiplataforma: libreria Rust con bindings para C y WASM (repositorio `dkaraush/tinyasr`).
- No se declaran capacidades de traduccion, puntuacion automatica, diarizacion, vision ni tool calling.

## Casos de uso
- Subtitulado y transcripcion de audio jemer en el navegador: el checkpoint INT4 de 28,7 MiB y el runtime WASM permiten ejecutar ASR sin servidor, con 16,8x tiempo real en un solo hilo de CPU (Intel Core i5-13400F), lo que hace viable transcribir entrevistas o videos directamente en el cliente.
- Aplicaciones moviles de dictado y notas de voz en jemer: el tamano de 28,7 MiB y el soporte on-device reducen el consumo de memoria y permiten uso sin conexion.
- Transcripcion de llamadas y mensajes de voz en plataformas de mensajeria: el modelo base proviene de Telegram Messenger y esta optimizado para audio corto en 16 kHz, con VAD para segmentar intervenciones.
- Procesamiento por lotes en servidor de bajo coste: con 8 workers WASM en paralelo sobre una CPU de escritorio se alcanzan 94x tiempo real agregados, suficiente para transcribir horas de audio en minutos sin GPU.
- Integracion en pipelines de accesibilidad (subtitulos en directo para contenido en jemer): el streaming y la decodificacion por haz de 4 permiten baja latencia en hardware modesto.
- Analisis de corpus de investigacion en linguistica jemer: el modelo ofrece CER de 6,75 % macro en cuatro conjuntos de prueba limpios (DDD, NXKMER, FLEURS, iAny), util para etiquetado preliminar de audio a gran escala.
- Sistemas de voz a texto en entornos con requisitos de privacidad: al ejecutarse localmente, el audio no sale del dispositivo, lo que facilita el cumplimiento en sectores regulados.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (model-index):

| Conjunto | Metrica | Valor | Verificado |
|---|---|---|---|
| FLEURS km_kh (400 clips — Telegram benchmark) | CER (%) | 8,63 | no |
| FLEURS km_kh (200 clean test) | CER (%) | 7,27 | no |

Comparativa oficial de Telegram en FLEURS `km_kh` (400 clips):

| Modelo | Tipo | Parametros | Tamano | FLEURS km CER (%) |
|---|---|---|---|---|
| TinyASR (en-km) | On-device (INT4) | ~62M | 28,7 MiB | 8,63 |
| omniASR-CTC-300M | Open-source | 300M | 600 MB | 17,15 |
| omniASR-LLM-7B | Open-source | 7,0B | 29,1 GB | 8,23 |
| OWSM v4 Medium | Open-source | 1,02B | 3,9 GB | 55,39 |
| Whisper Large v3 | Open-source | 1,55B | 3,1 GB | 104,49 |
| Google Chirp 3 | Cloud API | — | API | 13,19 |
| Voxtral Small Transcribe 3 | Cloud API | — | API | 6,94 |
| MAI Transcribe 2.5 | Cloud API | — | API | 5,16 |

Evaluacion local del autor en 4 conjuntos limpios de jemer (765 clips, 16 kHz mono; CER menor es mejor):

| Modelo | Tamano | DDD | NXKMER | FLEURS | iAny | Macro CER 4 datasets |
|---|---:|---:|---:|---:|---:|---:|
| Krama v3 (joint) | 366 MB (INT8 ONNX) | 2,76 | 4,02 | 5,19 | 2,51 | 3,62 % |
| Sota-ASR-Khmer v4b (beam5) | 31,6 MB (INT8 ONNX) | 2,08 | 4,35 | 5,64 | 2,28 | 3,59 % |
| Kiri ASR Medium (fp32, beam) | 252 MB (fp32 ONNX) | 2,70 | 7,35 | 7,55 | 2,34 | 4,98 % |
| TinyASR Khmer (en-km, beam4) | 28,7 MiB (INT4) | 6,26 | 6,46 | 7,27 | 7,03 | 6,75 % |

Same-Sound CER % (equiparando variantes homofonas: `្ដ` a `្ត`, `ឲ` a `ឱ`):

| Modelo | DDD | NXKMER | FLEURS | iAny | Macro CER 4 datasets |
|---|---:|---:|---:|---:|---:|
| Krama v3 (joint) | 2,76 | 4,02 | 5,19 | 1,98 | 3,49 % |
| Sota-ASR-Khmer v4b | 1,89 | 4,02 | 5,57 | 2,24 | 3,43 % |
| Kiri ASR Medium | 2,55 | 7,25 | 7,51 | 2,08 | 4,85 % |
| TinyASR Khmer (en-km, beam4) | 6,26 | 6,46 | 7,27 | 6,51 | 6,62 % |

Velocidad en CPU (Intel Core i5-13400F, subconjunto estratificado de 100 clips, 799,3 s de audio):

| Modelo | Runtime | Tamano | Velocidad (x tiempo real) |
|---|---|---:|---:|
| TinyASR Khmer (en-km, beam4) | WASM (`tinyasr-relaxed.wasm`, 1 hilo) | 28,7 MiB | 16,8x |
| Sota-ASR-Khmer v4b (beam5) | ONNX Runtime nativo (multi-hilo) | 31,6 MB | 16,7x |
| Krama v3 (joint) | ONNX Runtime nativo (multi-hilo) | 366 MB | 5,7x |
| Kiri ASR Medium (fp32, beam) | ONNX Runtime nativo (4 hilos) | 252 MB | 5,1x |

Con 8 workers WASM en paralelo sobre el mismo CPU, TinyASR alcanza 94x tiempo real agregados.

## Requisitos de hardware
- Inferencia en CPU con WebAssembly: 16,8x tiempo real en un solo hilo de Intel Core i5-13400F; hasta 94x tiempo real agregados con 8 workers WASM.
- GPU: no disponible; no se declara soporte CUDA ni requisitos de VRAM en la informacion proporcionada.
- Tamano en memoria: checkpoint INT4 de 28,7 MiB (descomprimido de `en-km.tzf.gz`) mas Silero VAD (1,85 MiB comprimido); el maestro float32 ocupa 235,6 MiB.
- Cabe en cualquier dispositivo con unos pocos cientos de MB de RAM, incluidos moviles y navegadores; no requiere GPU de consumo.
- Opciones de despliegue: runtime `tinyasr` (Rust, con bindings C y WASM); demo web en `dkaraush.github.io/tinyasr/web/`; flujo oficial con `tinyasr-relaxed.wasm` + `silero_vad.onnx`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR Zipformer).
- Latencia: no disponible de forma directa; el throughput medido de 16,8x tiempo real implica una latencia efectiva de aproximadamente 60 ms por segundo de audio en un hilo de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | FLEURS km CER (%) | Macro CER 4 datasets (%) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| TinyASR Khmer (en-km) | ~62M | 28,7 MiB (INT4) | 8,63 | 6,75 (6,62 same-sound) | GPL-3.0 | Hugging Face, WASM, Rust |
| Sota-ASR-Khmer v4b | no disponible (26M segun nombre) | 31,6 MB | no disponible | 3,59 (3,43) | no disponible | Hugging Face (ONNX) |
| Krama v3 (joint) | no disponible | 366 MB (INT8 ONNX) | no disponible | 3,62 (3,49) | no disponible | Hugging Face (ONNX) |
| Kiri ASR Medium | no disponible | 252 MB (fp32 ONNX) | no disponible | 4,98 (4,85) | no disponible | Hugging Face (ONNX) |
| omniASR-LLM-7B | 7,0B | 29,1 GB | 8,23 | no disponible | no disponible | Open-source |
| Whisper Large v3 | 1,55B | 3,1 GB | 104,49 | no disponible | MIT (conocida) | Open-source |

TinyASR Khmer destaca por ser el mas pequeno del grupo (28,7 MiB) y por su despliegue WASM de un solo hilo con 16,8x tiempo real. Sota-ASR-Khmer v4b ofrece mejor precision (3,59 % macro) con un tamano similar (31,6 MB), pero requiere ONNX Runtime nativo multi-hilo. Krama v3 y Kiri ASR Medium son mas precisos que TinyASR pero entre 9 y 13 veces mas grandes y mas lentos en CPU (5,7x y 5,1x tiempo real).

## Limitaciones y advertencias
- El checkpoint publicado es un espejo sin modificaciones de `TelegramMessenger/TinyASR`; cualquier incidencia debe reportarse al repositorio original.
- Licencia GPL-3.0-or-later: el uso comercial y la redistribucion estan sujetos a obligaciones copyleft (publicacion del codigo derivado bajo la misma licencia). Verificar implicaciones antes de integrarlo en productos propietarios.
- Precision inferior a modelos mas grandes: CER macro de 6,75 % frente a 3,59 % de Sota-ASR-Khmer v4b en los mismos cuatro conjuntos; especialmente debil en iAny (7,03 % frente a 2,28 %).
- Soporte linguistico limitado a jemer e ingles; no se declaran otros idiomas.
- Requiere audio de entrada a 16 kHz mono; el remuestreo previo corre a cargo del usuario.
- El VAD de Silero es obligatorio en el pipeline; su presencia anade una dependencia externa (MIT) y puede recortar segmentos cortos o ruidosos.
- El checkpoint INT4 esta comprimido en `en-km.tzf.gz` y debe descomprimirse antes de cargarse; no es un safetensors listo para `AutoModel`.
- No hay resultados de benchmarks verificados: los CER declarados en el model-index tienen `verified: false`.
- Riesgo de alucinacion y errores en nombres propios y numeros en jemer, habitual en modelos ASR pequenos; se recomienda postprocesado y revision humana en usos sensibles.
- No se proporciona informacion sobre sesgos, composicion demografica del entrenamiento ni rendimiento en audio con ruido o acentos no vistos.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta; no existe validacion comunitaria extensa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Nukthean/TinyASR-Khmer
- Repositorio original: https://huggingface.co/TelegramMessenger/TinyASR
- Runtime y libreria (Rust / C / WASM): https://github.com/dkaraush/tinyasr
- Demo web WASM: https://dkaraush.github.io/tinyasr/web/
- Benchmarks completos: https://dkaraush.github.io/tinyasr/benchmark.html
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset ESPnet YODAS3: https://huggingface.co/datasets/espnet/yodas3
- Comparativa Krama v3: https://huggingface.co/Nukthean/krama-asr-khmer
- Comparativa Sota-ASR-Khmer v4b: https://huggingface.co/muyleanging/Sota-ASR-Khmer-26M-ONNX
- Comparativa Kiri ASR Medium: https://huggingface.co/kiritts/kiri-asr-medium
