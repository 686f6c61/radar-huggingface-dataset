# nextbigapp/Nilly-Nano-TTS

## Resumen

Nilly Nano TTS es un modelo de síntesis de voz (text-to-speech) para turco desarrollado por NextBigApp, diseñado específicamente para ejecución local en dispositivos sin conexión a red ni servidor. Con 996.823 parámetros totales (889.749 en el lector y 107.074 en el vocoder), el modelo se distribuye como un fichero de voz cuantizado en INT8 de 1,05 MB y se ejecuta mediante un runtime nativo escrito en Rust, sin dependencias de Python, frameworks de machine learning ni GPU.

La propuesta es deliberadamente minimalista: una única voz neutra en turco, sin clonación de voz ni controles de emoción, orientada a asistentes offline, kioscos locales y anuncios embebidos en dispositivos con recursos muy limitados (teléfonos, relojes, portátiles y placas de un solo board). El frontend en Rust se encarga de la normalización de texto (horas, cantidades, porcentajes), la conversión a pronunciación y la generación de entradas de timing, mientras que el lector predice características acústicas y el vocoder las convierte en muestras de audio a 24 kHz.

Su relevancia radica en el extremo de eficiencia que alcanza: menos de un millón de parámetros y un fichero de voz de 1 MB, con mediciones en cinco dispositivos físicos que reportan 8 minutos y 17,8 segundos de habla sintetizada en 194 peticiones, con 2,37 segundos de tiempo de síntesis en iPhone y 13,95 segundos en reloj. Es un caso de estudio de TTS on-device en lugar de un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector de características acústicas + vocoder, runtime nativo en Rust (no Transformer) |
| Parametros totales | 996.823 (889.749 lector + 107.074 vocoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | INT8 con escalas FP16 y pesos adicionales FP16; inferencia en FP32 tras la carga |
| Idiomas soportados | Turco (tr) |
| Licencia | nilly-nano-community-1.0 (etiquetada como "other") |
| Formato de pesos | Binario propietario `nilly-nano-int8.bin` (1.051.880 bytes); no cargable con Transformers |
| Frecuencia de salida | 24.000 Hz, mono, PCM con signo de 16 bits o WAV |
| Voz | Una voz neutra, sin clonación ni control de emoción |

## Arquitectura y entrenamiento

Nilly Nano no es un modelo Transformer de lenguaje sino un pipeline TTS en dos etapas ejecutado en Rust. El frontend expande formas escritas como horas y cantidades, convierte el texto en entradas de pronunciación y timing, el lector predice características acústicas y el vocoder las transforma en muestras de onda. El ejecutable contiene las reglas de lectura y requiere memoria adicional en tiempo de ejecución; el fichero de voz de 1,05 MB cubre únicamente los pesos del modelo.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí indica que los 150 prompts de evaluación del centro de llamadas "ayudaron a dar forma al lector", lo que sugiere que esos datos participaron en el desarrollo, y que las puntuaciones deben tratarse como mediciones de desarrollo. No se documenta ninguna innovación técnica más allá del propio diseño de runtime nativo sin framework.

## Capacidades

- Síntesis de voz en turco a partir de texto impreso, con una voz neutra única.
- Normalización de texto en turco: horas con sufijos turcos ("14:30'da"), porcentajes ("%25") y cantidades.
- Expansión de formas escritas a pronunciación y timing antes de la síntesis.
- Ejecución completamente offline y on-device, sin red, sin servidor, sin Python ni GPU.
- Runtime nativo en Rust con CLI y servidor HTTP local para streaming.
- Salida en WAV o PCM de 16 bits a 24 kHz mono.
- No soporta clonación de voz, control de emoción, ni múltiples estilos o voces.
- No es un modelo de lenguaje: no hay razonamiento, generación de texto, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Asistentes offline en dispositivos móviles: el modelo cabe en un fichero de 1,05 MB y se ejecuta en iPhone con 2,37 segundos de síntesis para 29 prompts, lo que permite respuestas habladas locales sin conexión.
- Kioscos locales de información: anuncios de horarios, precios y descuentos en turco, aprovechando la normalización de horas y porcentajes integrada en el frontend Rust.
- Anuncios embebidos en relojes y dispositivos vestibles: con 13,95 segundos de síntesis para el mismo conjunto de 29 prompts, es viable para mensajes cortos y predecibles.
- Automatización de atención telefónica con prompts controlados: en la evaluación con filtro telefónico de 300–3400 Hz y G.711 A-law, 420 de 500 prompts críticos pasaron con todos los detalles anotados correctos, incluyendo 207 de 233 importes y 144 de 156 fechas.
- Sistemas de accesibilidad en placas de un solo board: el runtime Rust no requiere framework de ML ni GPU, lo que simplifica el despliegue en hardware restringido.
- Servidor HTTP local para prototipos: la model card documenta un servidor HTTP para streaming desde localhost, útil para integrar la síntesis en aplicaciones locales de escritorio.
- Lectura de importes y fechas en aplicaciones de comercio: los porcentajes y cantidades son los casos con mejor tasa de acierto en la evaluación telefónica, aunque los identificadores como IBAN no son fiables.

## Benchmarks y rendimiento

Evaluación sobre 150 frases de centro de llamadas, transcritas con faster-whisper large-v3 en turco (FP32, beam size 5):

| Regla de puntuacion | WER | CER | Cero errores de palabra |
|---|---:|---:|---:|
| Variantes aceptadas | 0,964 % | 0,216 % | 139 / 150 |
| Estricta | 5,01 % | 2,37 % | 128 / 150 |

Evaluación telefónica sobre los primeros 500 prompts críticos de TR-TTS-Bench, con filtro de 300–3400 Hz y codificación G.711 A-law:

| Metrica | Resultado |
|---|---:|
| Prompts con todos los detalles correctos | 420 / 500 |
| Importes correctos | 207 / 233 |
| Fechas correctas | 144 / 156 |
| Numeros de telefono correctos | 65 / 86 |
| IBAN correctos | 4 / 25 |
| Entradas con audio generado (conjunto de 5.000) | 3.832 (76,64 %) |

Pruebas en cinco dispositivos físicos con los mismos 29 prompts (194 peticiones, 8 minutos y 17,8 segundos de habla por dispositivo):

| Dispositivo | Tiempo de sintesis |
|---|---:|
| iPhone | 2,37 s |
| Reloj | 13,95 s |

La model card advierte de que los sistemas de comparación usan resultados archivados con voces y ajustes de inferencia distintos, que los errores de reconocimiento afectan a ambas tasas y que las cifras no miden preferencia de oyentes.

## Requisitos de hardware

- VRAM: no aplica; el modelo no requiere GPU y ejecuta inferencia en FP32 sobre CPU tras cargar los pesos INT8.
- Almacenamiento: fichero de voz de 1,05 MB más el ejecutable Rust con las reglas de lectura.
- GPU recomendadas: ninguna; el diseño es explícitamente CPU-only.
- Compatibilidad con GPU de consumo: no aplica, no necesita GPU.
- Dispositivos probados: cinco dispositivos físicos, incluyendo iPhone y reloj; la model card indica que no hay mediciones para iPad, Android ni Raspberry Pi 5.
- Despliegue: runtime nativo Rust con CLI y servidor HTTP local; no es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia: 2,37 s de síntesis en iPhone y 13,95 s en reloj para 29 prompts (194 peticiones totales, 8 min 17,8 s de audio por dispositivo).
- Cobertura: en el conjunto de 5.000 entradas, el modelo generó audio para 3.832 (76,64 %), cifra que mide cobertura y no precisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nilly Nano TTS | 996.823 | No aplica (TTS) | nilly-nano-community-1.0 | Hugging Face, runtime Rust propio | Turco, una voz, INT8, 1,05 MB, offline |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | La model card menciona sistemas de comparación con resultados archivados, pero no los identifica ni aporta sus especificaciones |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (TTS turco on-device de tamaño similar) con parámetros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- Una única voz neutra: no hay clonación de voz ni controles de emoción o estilo.
- Cobertura limitada de idioma: solo turco; no se documenta soporte de acentos, grupos de edad ni dialectos.
- Riesgo en identificadores: solo 4 de 25 IBAN pasaron la evaluación telefónica; la model card recomienda un paso de verificación separado para identificadores.
- Nombres, códigos y puntuación propios deben probarse antes del despliegue; las lecturas ambiguas deben escribirse de forma explícita.
- Cobertura incompleta: en el conjunto de 5.000 entradas solo se generó audio para el 76,64 %; las peticiones rechazadas deben gestionarse de forma explícita.
- Las métricas son mediciones de desarrollo y los 150 prompts de evaluación ayudaron a conformar el lector; los errores de faster-whisper afectan a WER y CER.
- Las mediciones móviles provienen de una app de prueba nativa y no implican una app o SDK instalable.
- Sin mediciones en iPad, Android ni Raspberry Pi 5.
- Licencia "nilly-nano-community-1.0" etiquetada como "other": las restricciones de uso comercial deben consultarse en el enlace de licencia antes de producción.
- Formato de pesos propietario: no es cargable con Transformers ni con runtimes TTS estándar.
- No es un modelo de lenguaje: no ofrece razonamiento, tool calling, agentes ni capacidades multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/nextbigapp/Nilly-Nano-TTS
- Licencia: https://huggingface.co/nextbigapp/Nilly-Nano-TTS/blob/main/LICENSE
- GitHub: https://github.com/nextbig-app/nilly-nano-tts
- Web del autor: https://nextbig.app
- README en turco: README.tr.md (referenciado en la model card)
- Muestras de audio: samples/welcome.wav, samples/time.wav, samples/discount.wav
- Graficas: charts/github-cover.png, charts/voice-prints.png, charts/reading-errors.png, charts/call-details.png
