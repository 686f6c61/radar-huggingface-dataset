# Trelis/streaming-transcription-2

## Resumen

Trelis Streaming Transcription 2 es un modelo de reconocimiento automático del habla (ASR) multilingüe en streaming, desarrollado por Trelis y publicado con licencia Apache 2.0. Con 2.349.217.408 parámetros en sus pesos completos (unos 2,35 mil millones), está construido sobre la arquitectura Qwen3ASR (`Qwen3ASRForConditionalGeneration`), es decir, un modelo multimodal de tipo audio-LLM que consume audio a 16 kHz a través de un frontend de log-mel y genera transcripciones mediante un decodificador de lenguaje.

Su rasgo distintivo es el funcionamiento completamente causal en tiempo real: procesa el audio en fragmentos de 480 ms (`48` tramas, `wait_k = 1`), produciendo 6 tokens acústicos por fragmento a 12,5 Hz, con 96 tokens (7,68 s) de contexto izquierdo y sin mirar al futuro más allá del fragmento actual. Eso lo hace apto para transcripción en directo en llamadas, reuniones o interfaces de voz, no solo para transcripción offline por lotes.

El modelo cubre 20 idiomas con detección automática de idioma, ofrece control de modo entre transcripción literal (`verbatim`, conservando muletillas) y limpia (`clean`), incluye control de escritura para hindi (devanagari o hinglish romanizado) y se acompaña de una cabeza auxiliar de detección de fin de turno (`Trelis/streaming-turn-end-2`) para agentes conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ASR (`Qwen3ASRForConditionalGeneration`), modelo audio-LLM con frontend log-mel y decodificador de lenguaje |
| Parametros totales | 2.349.217.408 |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | 96 tokens de contexto izquierdo (7,68 s de audio); sin lookahead futuro mas alla del fragmento actual |
| Tipos de cuantizacion | no disponible en esta ficha (disponibles cuantizaciones GGUF en el repositorio companion) |
| Idiomas soportados | 20: ar, de, el, en, es, fr, hi (con hinglish), id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con checksums en `SHA256SUMS.txt`); GGUF en repositorio companion |

Datos adicionales del protocolo:

| Parametro | Valor |
|---|---|
| Frecuencia de muestreo de entrada | 16.000 Hz, mono, `pcm_s16le` o `float32` normalizado en [-1,0, 1,0] |
| Frontend | Espectrograma log-mel Slaney de 128 bins a 100 Hz (`n_fft=400`, `hop_length=160`) |
| Fragmento de streaming | 48 tramas = 480 ms (`wait_k = 1`) |
| Tasa de tokens acusticos | 6 tokens por fragmento (12,5 Hz) |
| Tamano del repositorio | 4,7 GB |

## Arquitectura y entrenamiento

El modelo sigue el molde Qwen3ASR: un codificador acústico que consume espectrogramas log-mel de 128 bins a 100 Hz y los convierte en tokens acústicos a 12,5 Hz, acoplado a un decodificador de lenguaje que emite texto en formato de chat con marcadores especiales (`<|im_start|>`, `<|im_end|>`, `<|audio_start|>`, `<|asr_text>`). La operación es causal: cada fragmento de 480 ms se codifica con 96 tokens de contexto izquierdo y sin acceso al futuro, lo que permite emitir transcripciones incrementales con una latencia acústica mínima.

El control de comportamiento se realiza mediante el prompt de sistema: `mode=verbatim` o `mode=clean` para decidir si se transcriben las muletillas, y `script=hinglish` para forzar la salida romanizada en hindi. La detección de idioma es automática si se omite la línea `language {LanguageName}` en la instrucción del asistente, o forzada a un idioma concreto si se incluye. Se ofrece una cabeza de fin de turno companion (`Trelis/streaming-turn-end-2`) que reutiliza los mismos estados del codificador acústico para detectar el final semántico de turno, algo relevante en agentes de voz.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineamiento como RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla multilingüe en 20 idiomas: ar, de, el, en, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, vi y zh.
- Streaming incremental con fragmentos causales de 480 ms y una tasa de emisión de tokens acústicos de 12,5 Hz, con 7,68 s de contexto izquierdo.
- Detección automática de idioma, además de la posibilidad de fijar el idioma en el prompt.
- Modo `verbatim` para transcripción literal con muletillas preservadas y modo `clean` para omitir hesitaciones.
- Control de escritura para hindi: devanagari por defecto (`script=default`) o hinglish romanizado (`script=hinglish`).
- Integración directa con la cabeza de fin de turno `Trelis/streaming-turn-end-2` para detección semántica de fin de intervención en agentes de voz.
- Formato de prompt compatible con la plantilla de chat de Qwen (`im_start`/`im_end`) y marcadores de audio `<|audio_start|>`, `<|audio_pad|>`, `<|audio_end|>`.
- No se indica soporte de tool calling, function calling ni capacidades de visión o de razonamiento multi-paso; el uso descrito es de transcripción de audio a texto.

## Casos de uso

- Transcripción en tiempo real de llamadas y videoconferencias: el modelo emite 6 tokens acústicos cada 480 ms con 96 tokens de contexto izquierdo, de modo que puede alimentar un flujo de subtitulado en directo con latencia de fragmento y sin dependencia de la duración total de la grabación.
- Agentes de voz con detección de fin de turno: combinado con `Trelis/streaming-turn-end-2`, permite saber cuándo el usuario ha terminado de hablar para cortar la grabación y responder, evitando cortes prematuros o esperas largas.
- Atención al cliente automatizada multilingüe: la detección automática de idioma cubre 20 lenguas sin necesidad de configurar un pipeline por idioma, útil en centros de contacto con usuarios de distintas procedencias.
- Subtitulación y accesibilidad en directo: el modo `clean` produce transcripciones legibles para subtítulos al eliminar hesitaciones y muletillas, mientras que `verbatim` sirve para transcripciones forenses o de actas literales.
- Actas de reuniones y generación de notas: el streaming con 7,68 s de contexto izquierdo permite transcribir sesiones largas por fragmentos, reduciendo la memoria requerida respecto a enfoques offline de contexto completo.
- Transcripción para mercados de la India: el control de escritura permite emitir hindi en devanagari para productos locales o en hinglish romanizado para chat, redes sociales y entornos donde el usuario escribe en alfabeto latino.
- Integración en pipelines de voz sobre LiveKit o Pipecat: el autor ofrece plugins y una API alojada con retención cero de datos, lo que simplifica el despliegue en aplicaciones de voz sin gestionar infraestructura propia.
- Transcripción en el borde con cuantizaciones GGUF: el repositorio companion GGUF y el ejemplo con `llama.cpp` (`llama-mtmd-cli`) permiten ejecución en CPU y dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,349 mil millones de parámetros, una carga en `bfloat16` (el formato del ejemplo de la model card) requiere del orden de 4,7 GB solo para los pesos, más las activaciones y el estado del decodificador; no se proporcionan cifras medidas de VRAM pico.
- GPU recomendadas: no aparece una lista explícita de GPU recomendadas en la información disponible. Por tamaño de pesos, una GPU de 24 GB (por ejemplo, RTX 4090) permite holgura en `bfloat16`, y GPUs de centros de datos como A100 o H100 son viables pero sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, por tamaño de pesos; el ejemplo oficial usa `device_map="auto"` con `bfloat16`, y existe ruta GGUF para CPU y borde. No se documenta el requisito exacto de VRAM en GPU de consumo concreta.
- Opciones de despliegue: `transformers` con `Qwen3ASRForConditionalGeneration` y `AutoProcessor`; `llama.cpp` (`llama-mtmd-cli`) mediante el repositorio GGUF; API alojada en `trelis.com/api/streaming-asr/` con plugins de LiveKit y Pipecat. No se menciona vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no se publican cifras de latencia de extremo a extremo ni de throughput. El diseño impone una granularidad de fragmento de 480 ms y una tasa de 6 tokens acústicos por fragmento, que son los únicos datos temporales disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Enfoque |
|---|---|---|---|---|
| Trelis/streaming-transcription-2 | 2.349.217.408 | 96 tokens de contexto izquierdo (7,68 s), streaming causal | Apache 2.0 | ASR en streaming multilingüe (20 idiomas) |
| Trelis/streaming-turn-end-2 | no disponible | no disponible | no disponible | Cabeza companion de deteccion de fin de turno |
| Alternativas ASR comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos competidores en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa con alternativas de la misma categoría (por ejemplo, Whisper o modelos ASR en streaming de otros autores).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo demográfico, acento, género ni dialecto en la información disponible; no se puede asumir cobertura uniforme dentro de cada uno de los 20 idiomas.
- Riesgo de alucinación: al ser un decodificador de lenguaje acoplado a un codificador acústico, puede generar texto plausible en tramos de silencio o ruido; no se publican tasas medidas de inserción o alucinación.
- Limitaciones de contexto: el contexto izquierdo es de 96 tokens (7,68 s) y no hay lookahead más allá del fragmento actual; transcripciones que dependan de contexto largo o de desambiguación futura pueden degradarse.
- Dependencia de marcadores: la model card advierte de que, si aparece el marcador `<asr_text>` en la salida, hay que dividir por él y quedarse con la parte derecha; un postprocesado incorrecto produciría transcripciones contaminadas con etiquetas.
- Requisitos de audio: la entrada debe ser 16 kHz mono en `pcm_s16le` o `float32` normalizado; desviarse del formato o del frontend log-mel especificado invalida el comportamiento esperado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con obligaciones de atribución y de preservación del aviso de licencia; no se indican restricciones adicionales en la información disponible.
- Madurez y adopción: el repositorio registra 4 descargas y 0 likes en el momento de la ficha, con creación el 30 de diciembre de 2026 y actualización el 1 de enero de 2027; es un modelo muy reciente y sin evidencia pública de validación en producción.
- Versiones y hospedaje: el autor indica que la API alojada sirve generaciones más nuevas (incluida Streaming Transcription 2.5), por lo que el comportamiento del modelo alojado puede no coincidir exactamente con el de los pesos publicados en el Hub.
- Detección de fin de turno: requiere un segundo modelo (`Trelis/streaming-turn-end-2`) cuyo detalle de licencia, tamaño y rendimiento no se especifica en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Trelis/streaming-transcription-2
- Cuantizaciones GGUF: https://huggingface.co/Trelis/streaming-transcription-2-GGUF
- Cabeza de fin de turno companion: https://huggingface.co/Trelis/streaming-turn-end-2
- API alojada de streaming ASR: https://trelis.com/api/streaming-asr/
- Fichero de checksums (en el repositorio): SHA256SUMS.txt
- Licencia (en el repositorio): LICENSE
