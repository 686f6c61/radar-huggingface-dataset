# Trelis/streaming-transcription-1

## Resumen

Trelis/streaming-transcription-1 es un modelo de reconocimiento automatico del habla (ASR) disenado especificamente para transcripcion en streaming de baja latencia. Lo desarrolla Trelis Research y se distribuye en Hugging Face bajo la licencia PolyForm Small Business 1.0.0. Resuelve el problema de la transcripcion incremental nativa: procesa audio en trozos causales de 480 ms sin re-codificar el audio previo ni esperar al final de la locucion, lo que lo hace apto para agentes de voz en tiempo real, subtitulado en directo y telefonia conversacional.

El modelo cubre 20 idiomas con deteccion automatica de lengua e incluye controles nativos por prompt de sistema para alternar entre transcripcion literal (conservando muletillas como "um", "uh") y transcripcion limpia (0,0 % de muletillas), ademas de control de escritura para hindi e hinglish romanizado. Su arquitectura se apoya en el tag `qwen3_asr` y en un encoder causal con atencion de ventana deslizante por bloques.

Con 2.349.217.408 parametros (unos 2,35 mil millones) y un repo de 9,4 GB, es un modelo compacto que prioriza latencia y despliegue en produccion frente a maximos de precision en benchmarks de ASR offline. Su relevancia actual radica en que cubre un nicho poco atendido: streaming causal real con control de estilo de transcripcion y multilingueismo amplio en un unico checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder causal basado en qwen3_asr, con encoder de atencion block-causal de ventana deslizante y decodificacion intercalada Wait-k |
| Parametros totales | 2.349.217.408 (aprox. 2,35 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 96 tokens acusticos de contexto pasado (7,68 s de contexto izquierdo); sin lookahead futuro |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 20: arabe, chino, neerlandes, ingles, frances, aleman, griego, hindi (mas hinglish), indonesio, italiano, japones, coreano, polaco, portugues, ruso, espanol, sueco, tailandes, turco y vietnamita |
| Licencia | PolyForm Small Business 1.0.0 (acceso con gate; uso comercial sujeto a requisitos de facturacion y tamano de empresa) |
| Formato de pesos | safetensors (con streaming_config.json, ficheros de tokenizer y SHA256SUMS.txt) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder orientado a streaming. El frontend acustico genera un espectrograma log-mel Slaney de 128 bins a 100 Hz (n_fft=400, hop_length=160) que se agrupa en trozos no solapados de 48 frames (480 ms), produciendo 6 tokens acusticos por trozo a 12,5 Hz. El encoder aplica atencion causal de ventana deslizante por bloques con 96 tokens acusticos de contexto pasado (7,68 s) y cero lookahead futuro, de modo que el modelo nunca re-codifica audio ya procesado.

La decodificacion usa un esquema intercalado Wait-k con wait_k = 1: cada trozo de audio se envuelve como `<|audio_start|>` + 6 tokens acusticos + `<|audio_end|>` (8 tokens por trozo) y se anade incrementalmente a la cache KV del decoder. Tras un retardo inicial de un trozo, los tokens de texto se emiten inmediatamente despues de cada trozo de audio hasta que aparece `<|audio_start|>` (cesion para el siguiente trozo) o `<|im_end|>` (fin de locucion). El control de modo (verbatim o clean) y de escritura (hinglish) se inyecta mediante el prompt de sistema, sin cambiar de checkpoint. No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion ASR incremental en streaming real con trozos causales de 480 ms y Wait-k = 1, sin re-encoding del audio previo.
- Deteccion automatica de idioma (`language=auto`) sobre 20 lenguas, mas seleccion explicita de idioma en el prompt.
- Control nativo de estilo de transcripcion: modo `verbatim` (conserva muletillas como "um", "uh", "er", "hmm") y modo `clean` (0,0 % de muletillas), conmutables por prompt de sistema sobre el mismo checkpoint.
- Control de escritura para hindi: Devanagari por defecto (`script=default`) o hinglish romanizado (`script=hinglish`) para habla con code-switching hindi-ingles.
- Salida de transcripcion con separador `<asr_text>` opcional para delimitar el texto util.
- Entrada de audio mono a 16 kHz en PCM signed 16-bit little-endian o waveform float32 normalizada en [-1,0, 1,0].
- Capacidad de operar en telefonia y audio de campo lejano con interferencia de hablantes de fondo (segun la evaluacion del autor).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; es un modelo especializado en ASR.

## Casos de uso

- Agentes de voz en tiempo real: el modelo emite transcripcion parcial cada 480 ms tras un retardo de un trozo, lo que permite alimentar un LLM conversacional y un sintetizador de voz con latencia compatible con turnos naturales de telefonia.
- Subtitulado en directo de reuniones y webinars: gracias a su contexto causal de 7,68 s y a la ausencia de lookahead, puede generar subtitulos incrementales sin esperar al cierre de frase, adecuado para plataformas de videoconferencia.
- Transcripcion de llamadas de atencion al cliente: el modo `clean` elimina muletillas y produce texto listo para analitica, mientras que el modo `verbatim` conserva la fidelidad para auditoria o compliance.
- Sistemas de notas clinicas o legales en directo: el control verbatim permite preservar hesitaciones y reformulaciones relevantes en contextos donde la literalidad importa.
- Subtitulado multilingue en 20 idiomas: la deteccion automatica de lengua simplifica el despliegue en plataformas con audiencia internacional sin seleccion manual de idioma por sesion.
- Procesamiento de habla hinglish en centros de contacto de India: la salida romanizada (`script=hinglish`) evita la conversion a Devanagari y facilita el post-procesado con modelos de lenguaje entrenados en texto latino.
- Analitica de audio de campo lejano (mesas de reunion, salas): la evaluacion del autor incluye audio AMI y de mesa con interferencia, lo que respalda su uso en diarizacion y resumen de reuniones.

## Benchmarks y rendimiento

La informacion disponible incluye una comparativa de streaming real (trozos de 480 ms, Wait-k = 1, sin re-encoding) sobre clips emparejados. La tabla publicada en la model card aparece truncada en el material proporcionado; solo se ha podido recuperar la primera fila completa.

| Slice de evaluacion | Metrica | Trelis/streaming-transcription-1 | ElevenLabs scribe_v3_live | Google gemini-transcribe-live-1 | Voxtral-Mini-4B-Realtime |
|---|---|---:|---:|---:|---:|
| AMI Spontaneous Meetings (n=100) | Clean WER | 8,15 % | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

El resto de filas y slices (llamadas espontaneas, audio de mesa, interferencia de hablantes, acentos tecnicos, code-switching arabe e hindi/hinglish) no estan disponibles en la informacion proporcionada. La metrica OIWER se emplea para code-switching hindi/hinglish y la recall de "um"/"uh" para el modo verbatim.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 2,35 mil millones de parametros, una estimacion orientativa en fp16 seria de unos 4,7 GB solo para pesos, mas cache KV y buffers de audio; en cuantizaciones de 8 o 4 bits cabria en GPUs consumer de 8-12 GB, aunque el autor no publica cifras.
- GPU recomendadas: no disponible. Por tamano, una RTX 4090 o A100 encajan con holgura; una RTX 3060 de 12 GB podria ser suficiente en cuantizacion, sin confirmacion oficial.
- Cabe en GPU consumer: probablemente si en modelos con 8-12 GB de VRAM segun cuantizacion, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: el modelo se distribuye como safetensors con `streaming_config.json`; el autor ofrece API alojada en Trelis.com y un Space de demo. No se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: el diseno impone un retardo inicial de un trozo (480 ms) y emision posterior por trozo; no se publican cifras de throughput ni de RTF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trelis/streaming-transcription-1 | 2,35 mil millones | Streaming causal 480 ms, contexto 7,68 s | 20 | PolyForm Small Business 1.0.0 | Hugging Face (con gate) y API alojada |
| ElevenLabs scribe_v3_live | no disponible | Streaming en vivo (usado como referencia en la comparativa del autor) | no disponible | propietaria | API comercial |
| Google gemini-transcribe-live-1 | no disponible | Streaming en vivo (referencia del autor) | no disponible | propietaria | API comercial |
| Voxtral-Mini-4B-Realtime | aprox. 4 mil millones (por nombre) | Realtime (referencia del autor) | no disponible | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los modelos de comparacion no se detallan en la informacion proporcionada; solo aparecen como sistemas evaluados en la comparativa del autor.

## Limitaciones y advertencias

- Licencia PolyForm Small Business 1.0.0: el uso comercial esta sujeto a requisitos de grupo empresarial, numero de empleados e ingresos ajustados por inflacion; el acceso requiere aceptar el gate y compartir usuario y correo con Trelis Research.
- El modelo esta especializado en ASR; no es un modelo de lenguaje general y no debe usarse para generacion de texto libre, razonamiento o codigo.
- Riesgo de alucinacion en pasajes de audio ruidoso o con habla solapada; no se documentan tasas de insercion o sustitucion mas alla de la comparativa parcial.
- La ventana de contexto acustico es de 7,68 s; locuciones con dependencias de largo alcance pueden perder coherencia entre trozos.
- La cobertura de 20 idiomas no implica calidad uniforme; no se publican WER por idioma en la informacion disponible.
- El control hinglish esta limitado a hindi-ingles; no se documenta code-switching para otras parejas de lenguas.
- La evaluacion de benchmarks esta truncada en el material disponible, lo que impide verificar el rendimiento completo frente a los sistemas propietarios citados.
- El modelo se creo y actualizo en diciembre de 2026 segun los metadatos; verificar la vigencia de la version antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/streaming-transcription-1
- Demo en Space: https://huggingface.co/spaces/Trelis/streaming-transcription-1
- API alojada: https://trelis.com/api/streaming-asr/
- Licencia PolyForm Small Business 1.0.0: https://polyformproject.org/licenses/small-business/1.0.0/
