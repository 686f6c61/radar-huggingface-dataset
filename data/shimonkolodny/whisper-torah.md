# shimonkolodny/whisper-torah

## Resumen

whisper-torah es una familia de modelos de reconocimiento automático del habla (ASR) derivados de Whisper, desarrollada por shimonkolodny y publicada en Hugging Face. Resuelve un problema muy concreto: transcribir shiurim (clases) de Torá impartidos en inglés yeshiví, una variante del inglés que mezcla de forma sistemática términos en hebreo, arameo y yiddish (gemara, halacha, parsha, mussar). Las palabras hebreas y arameas se escriben en transliteración latina, lo que evita depender de alfabetos no latinos en la salida.

La familia se organiza en tres tamaños (Legacy de 1,5B, Large de 2B y Lightweight de 0,6B), y cada uno tiene dos variantes: una versión "plain" que produce una transcripción con puntuación y una versión "cc" que genera segmentos cortos con marcas de tiempo, pensados como subtítulos automáticos. El repositorio ocupa 18,1 GB y se distribuye en pesos safetensors en bf16, además de conversiones a CTranslate2 int8 y adaptadores LoRA para el modelo Legacy.

Es relevante ahora porque cubre un nicho lingüístico que los modelos ASR generalistas (Whisper estándar, por ejemplo) transcriben mal: la mezcla code-switching inglés-hebreo-arameo con transliteración consistente. El modelo se publica con licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de tipo Whisper (familia Whisper, según la model card) |
| Parametros totales | 0,6B (Lightweight), 1,5B (Legacy), 2B (Large) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta ~30 segundos por clip (el modelo no procesa audio más largo sin segmentación previa) |
| Tipos de cuantizacion | bf16 (pesos originales), int8 (conversión CTranslate2 para Legacy), LoRA (adaptadores de 230 MB) |
| Idiomas soportados | Inglés (inglés yeshiví con términos en hebreo, arameo y yiddish transliterados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), CTranslate2 int8, adaptadores LoRA |

## Arquitectura y entrenamiento

La model card indica que los modelos son de tipo Whisper, es decir, un transformer encoder-decoder para ASR con ventana de audio de unos 30 segundos. La familia incluye tres configuraciones de tamaño (0,6B, 1,5B y 2B parámetros) y dos variantes funcionales por tamaño: "plain" (transcripción con puntuación) y "cc" (segmentos con marcas de tiempo para subtítulos).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO. Tampoco se especifican innovaciones técnicas concretas más allá del ajuste fino sobre Whisper y de la conversión a CTranslate2 int8 y adaptadores LoRA para el modelo Legacy. La model card sí menciona que el modelo Large debe decodificarse con un límite de repetición de frases y 5 beams para evitar bucles de repetición, lo que sugiere que el ajuste fino introdujo cierta inestabilidad en la decodificación por defecto.

## Capacidades

- Reconocimiento automático del habla en inglés yeshiví con mezcla de hebreo, arameo y yiddish.
- Transliteración a letras latinas de términos hebreos y arameos (gemara, halacha, parsha, mussar).
- Transcripción con puntuación (variante "plain").
- Generación de subtítulos con marcas de tiempo de inicio y fin por segmento (variante "cc").
- Procesamiento de clips de audio de hasta ~30 segundos; para audio más largo se requiere segmentación previa por detección de actividad de voz.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de shiurim de Torá: el modelo convierte grabaciones de clases en inglés yeshiví en texto con términos hebreos y arameos transliterados de forma consistente, algo que los modelos ASR generalistas suelen escribir de forma errática o traducir.
- Generación de subtítulos para vídeo educativo: la variante "cc" produce segmentos cortos con marcas de tiempo (`start --> end text`) aptos para incrustar como subtítulos automáticos en plataformas de vídeo.
- Archivado y búsqueda de clases: al transcribir con puntuación y transliteración uniforme, el texto resultante se puede indexar y buscar por términos como "gemara" o "parsha" sin depender de la grafía original del ponente.
- Accesibilidad para contenido religioso: permite ofrecer transcripciones a personas con discapacidad auditiva en un dominio donde las herramientas genéricas fallan por la mezcla de idiomas.
- Investigación lingüística sobre code-switching: el modelo sirve como base para estudiar la mezcla inglés-hebreo-arameo en habla real, ya que normaliza la transliteración.
- Pipeline de publicación de transcripciones: con revisión humana posterior, el modelo acelera la producción de transcripciones de clases que antes se hacían manualmente, usando la variante Legacy en GPU de 6 GB o la Lightweight en GPU de 4 GB.
- Procesamiento por lotes en servidores modestos: la versión Legacy en CTranslate2 int8 (1,5 GB) y la Lightweight (1,5 GB en bf16) permiten desplegar transcripción en GPUs consumer de gama media.

## Benchmarks y rendimiento

La model card publica tasas de error por palabra (WER, menor es mejor) sobre 550 clips reservados de audio de shiur a 16 kHz de hablantes no vistos, tras normalización estándar de texto (se ignoran mayúsculas y puntuación).

**Transcripción plain**

| Modelo | WER |
|---|---|
| Legacy / whisper-torah-eng | 15,1% |
| Large / whisper-torah-eng | 15,3% |
| Lightweight / whisper-torah-eng | 18,8% |

**Modelos de subtítulos, decodificación con marcas de tiempo**

| Modelo | WER |
|---|---|
| Large / whisper-torah-eng-cc | 16,1% |
| Lightweight / whisper-torah-eng-cc | 18,4% |
| Legacy / whisper-torah-eng-cc | 18,9% |

**Por hablante, transcripción plain (WER %)**

| Hablante | Legacy | Large | Lightweight |
|---|---|---|---|
| Friedman | 8,9 | 9,0 | 10,8 |
| Glatstein | 8,1 | 9,2 | 10,5 |
| Hofstedter | 17,5 | 17,9 | 22,0 |
| Mansour | 10,4 | 11,0 | 14,4 |
| Reisman | 26,1 | 26,0 | 31,6 |
| Stefansky | 18,5 | 18,0 | 22,7 |
| Otros hablantes (450 clips) | 14,1 | 14,5 | 17,8 |

La model card advierte de que las transcripciones de referencia no fueron revisadas íntegramente por humanos, por lo que los WER frente a una referencia humana diferirán, y parte de lo contado como error es variación de grafía en la transliteración de hebreo y arameo. El modelo Large se midió con los ajustes de decodificación de su script auxiliar (límite de repetición de frases y 5 beams); con la decodificación por defecto de la librería puede quedarse repitiendo una frase en algunos clips, empeorando el WER del modelo plain en unos 2 puntos.

## Requisitos de hardware

- Legacy, `ct2-int8`: GPU NVIDIA con 6 GB o más de memoria, CUDA 12 y cuDNN 9; también funciona en CPU, mucho más lento que el tiempo real.
- Large: unos 4 GB de pesos; GPU NVIDIA con 8 GB o más de memoria.
- Lightweight: unos 1,5 GB de pesos; GPU NVIDIA con 4 GB o más de memoria.
- Cabe en GPUs consumer de gama media (por ejemplo, RTX 3060 de 12 GB o superior para Legacy y Large; GPUs de 4-6 GB para Lightweight).
- Opciones de despliegue: CTranslate2 mediante `faster-whisper` para Legacy; scripts auxiliares `transcribe.py` con `requirements.txt` para Large y Lightweight.
- Latencia y throughput: no disponible (la model card solo indica que en CPU es "mucho más lento que el tiempo real"; no da cifras de throughput).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | WER en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-torah (Legacy) | 1,5B | ~30 s por clip | 15,1% (su benchmark) | Apache 2.0 | Hugging Face |
| whisper-torah (Large) | 2B | ~30 s por clip | 15,3% (su benchmark) | Apache 2.0 | Hugging Face |
| whisper-torah (Lightweight) | 0,6B | ~30 s por clip | 18,8% (su benchmark) | Apache 2.0 | Hugging Face |
| Whisper estándar (OpenAI) | 0,039B–1,55B | ~30 s por clip | no disponible en este dominio | MIT | Hugging Face / OpenAI |

No se han publicado en la información disponible resultados de benchmarks frente a Whisper estándar ni frente a otros modelos ASR en el mismo dominio, por lo que la comparativa de rendimiento se limita a los propios modelos de la familia.

## Limitaciones y advertencias

- Solo inglés, ajustado a inglés de estilo yeshiví; no se ha probado con audio muy ruidoso, música, grabaciones de calidad telefónica ni clases impartidas mayoritariamente en hebreo, yiddish u otro idioma.
- La ortografía de los términos transliterados sigue una única convención y puede diferir de la que use el usuario.
- Como otros modelos de voz, pueden repetir o inventar texto en silencios largos o música.
- Las transcripciones deben revisarse antes de publicarse como texto autoritativo de un shiur.
- El modelo Large puede quedarse repitiendo una frase con la decodificación por defecto; requiere los ajustes del script auxiliar (límite de repetición y 5 beams).
- Las transcripciones de referencia del benchmark no están totalmente revisadas por humanos, por lo que los WER publicados son aproximados y parte del error corresponde a variación de grafía.
- Los clips deben ser de unos 30 segundos como máximo; audio más largo requiere segmentación previa por detección de actividad de voz.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones adicionales, pero conviene revisar las obligaciones de la licencia en producción.

## Enlaces

- Hugging Face: https://huggingface.co/shimonkolodny/whisper-torah
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
