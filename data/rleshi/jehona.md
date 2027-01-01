# rleshi/jehona

## Resumen

Jehona es un modelo de reconocimiento automático del habla (ASR) especializado en albanés, desarrollado por Rejnald Lleshi en el contexto del movimiento de protesta Flamingo Revolution. Se trata de un ajuste fino de Cohere Transcribe 2.0 —un modelo que originalmente no conocía el albanés— sobre 882 horas de grabaciones públicas con transcripciones y 4 horas adicionales transcritas palabra por palabra por unos 50 voluntarios. El modelo convierte voz en texto con marcas de tiempo por palabra y está pensado tanto para narración limpia como para grabaciones ruidosas de calle.

Con 2.147 millones de parámetros (aproximadamente 2,15 B) y un tamaño de repositorio de 8,6 GB en formato safetensors, Jehona se distribuye bajo la librería `transformers` y la pipeline `automatic-speech-recognition`. Su relevancia radica en que reduce la tasa de error de palabras (WER) en albanés de un 21,4 % (antes del ajuste fino sobre clips propios) a un 16,9 % en un conjunto de evaluación de 322 clips, superando ampliamente a Whisper large-v3 (54,7 %) y a Omnilingual ASR 7B (34,5 %) en ese mismo conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (finetune de CohereLabs/cohere-transcribe-2.0, familia Cohere ASR v2) |
| Parametros totales | 2.147.268.983 (~2,15 B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible (segmentos de hasta 30 s en uso directo con Transformers; el paquete `jehona` admite audio de cualquier duración) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | albanés (códigos `sq`, `aln` —guego— y `aae` —arbëreshë) |
| Licencia | MIT con condiciones (`mit-with-conditions`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Jehona parte de Cohere Transcribe 2.0, un modelo ASR que no incluía albanés en su entrenamiento. El ajuste se realizó en dos pasadas sobre 882 horas de grabaciones públicas con transcripciones, seguidas de un ajuste fino sobre 4 horas transcritas palabra por palabra por voluntarios. La segunda pasada y el ajuste fino se ejecutaron tres veces cada uno y se promediaron los pesos de las tres ejecuciones. La composición de datos incluye 512 horas del Parlamento de Albania emparejadas con transcripciones oficiales, 296 horas de WorldSpeech (parlamentos de Albania y Kosovo), 35 horas de Common Voice (albanés estándar y guego espontáneo, usadas tres veces), 30 horas de vídeos de YouTube con subtítulos humanos y 9 horas del corpus Omnilingual ASR (arbëreshë y guego).

La innovación técnica destacable es el uso del paquete `jehona`, que procesa grabaciones de cualquier duración y detiene la generación cuando el modelo empieza a repetirse (mitigando un fallo típico de los modelos ASR en audio largo, que Transformers por sí solo no corrige en clips de más de 30 segundos). No se han publicado detalles sobre si hubo RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en albanés estándar, guego y arbëreshë, con marcas de tiempo a nivel de palabra.
- Manejo de audio limpio y de grabaciones ruidosas de televisión, vídeo en línea y calle.
- Procesamiento de grabaciones de cualquier duración mediante el paquete `jehona` (con detección de bucles de repetición).
- Funciona con la API estándar de `transformers` (`AutoModelForSpeechSeq2Seq` y `AutoProcessor`) para clips de hasta 30 segundos.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No ofrece diarización de hablantes ni transcripción en tiempo real (solo audio ya grabado).
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio além del ASR.

## Casos de uso

- **Subtitulado de vídeos en albanés**: generar subtítulos con marcas de tiempo por palabra para contenido de televisión y YouTube, aprovechando que el modelo se ha afinado precisamente sobre ese tipo de clips (WER del 23 % en shows y entrevistas de YouTube).
- **Transcripción de sesiones parlamentarias**: procesar horas de grabaciones del Parlamento de Albania y Kosovo, un dominio presente en el 808 de las 882 horas de entrenamiento, lo que da alta cobertura léxica en vocabulario político-institucional.
- **Indexación y buscabilidad de archivos sonoros**: convertir entrevistas y grabaciones de calle en texto con timestamps para búsqueda semántica dentro del archivo de medios.
- **Documentación de testimonios en entornos con ruido**: transcribir grabaciones de calle o de protestas con ruido ambiental, un caso para el que el modelo se ha evaluado específicamente.
- **Investigación lingüística sobre variedades del albanés**: estudios de guego y arbëreshë, que el modelo cubre con datos de Common Voice y Omnilingual ASR.
- **Accesibilidad para contenido en albanés**: generar transcripciones y subtítulos en un sector dondeWhisper large-v3 y modelos multilingües genéricos tienen tasas de error muy altas (54,7 % y 34,5 % respectivamente).
- **Procesamiento por lotes en servidores**: el paquete `jehona` permite automatizar transcripciones largas de forma robusta sin que el modelo entre en Bucles de repetición.

## Benchmarks y rendimiento

Tasa de error de palabras (WER, menor es mejor) sobre 322 clips de televisión, vídeo en línea y grabaciones de calle:

| Modelo | Error rate |
|---|---:|
| **Jehona** | **16,9 %** |
| Jehona Nano | 20,1 % |
| Jehona antes del ajuste fino sobre clips propios | 21,4 % |
| Rapsod Small | 32,0 % |
| Omnilingual ASR 7B | 34,5 % |
| Whisper large-v3 | 54,7 % |

El autor advierte que los modelos públicos se muestran en su mejor versión pero no habían visto clips de este tipo, por lo que la comparación más justa es con la tercera fila (21,4 %). Además, los clips participaron en la selección de modelos y ajustes, por lo que cabe esperar algo más de errores en otras grabaciones. No hay datos publicados de benchmarks estándar como MMLU, HumanEval o GSM8K (no aplicables a ASR); el único meta exacta disponible es el WER en este conjunto.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. Con 2,15 B parámetros en safetensors (8,6 GB de repositorio), conviene presupuestar varias veces los 4-5 GB de pesos en fp16/bf16 según el entorno.
- **GPU recomendadas**: se menciona explícitamente una RTX 5090 para rendimiento alto. No hay recomendaciones formales del autor para A100, H100 u otras.
- **Rendimiento medido**: una hora de audio tarda 39 segundos en una RTX 5090 y aproximadamente 40 minutos en un procesador de portátil.
- **¿Cabe en GPU de consumo?**: no disponible; no se indica VRAM mínima ni configuraciones con cuantización. Con 2,15 B parámetros es plausible en GPUs de consumo con 8 GB o más, pero no está verificado.
- **Opciones de despliegue**: `transformers` (>=5.27, con `torch` y `audio`), paquete `jehona` (requiere `ffmpeg`), y endpoints de Hugging Face. No hay datos sobre vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: según el dato del autor, ~92,3 × tiempo real en RTX 5090 y ~1,5 × tiempo real en CPU de portátil.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (conjunto del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Jehona** | ~2,15 B | no disponible | 16,9 % | MIT con condiciones | Hub, paquete `jehona`, Space |
| Jehona Nano | no disponible | no disponible | 20,1 % | no disponible | Hub (`rleshi/jehona-nano`) |
| Omnilingual ASR 7B | 7 B (por el nombre) | no disponible | 34,5 % | no disponible | Hub (facebook/omnilingual-asr-corpus como dataset) |
| Whisper large-v3 | no disponible en la info | no disponible | 54,7 % | no disponible en la info | Hub |
| Rapsod Small | no disponible | no disponible | 32,0 % | no disponible | no disponible |

Todas las cifras de WER provienen del mismo conjunto de evaluación de 322 clips y no son comparables con otros benchmarks. Para familias de ASR clásicas (Whisper, etc.) no se dispone de parámetros ni licencias en la documentación consultada.

## Limitaciones y advertencias

- **Desempeño desigual por dominio**: narración limpia con ~4 % de errores, pero shows, películas y entrevistas de YouTube llegan al 23 %.
- **Sin tiempo real ni diarización**: necesita grabaciones finalizadas; no identifica quién habla.
- **Alucinaciones en silencio**: puede inventar palabras donde nadie habla.
- **Dialectos**: se transcriben tal como se hablan, pero la mayor parte de los datos es albanés estándar; guego y arbëreshë pueden sufrir más errores.
- **Nombres y palabras raras**: pueden aparecer mal escritos; se recomienda revisar antes de citar a alguien.
- **Licencia restrictiva**: licencia MIT con tres condiciones. Es gratuita también para uso comercial, pero exige atribución visible con enlace a GitHub cuando se use en un producto o servicio (los textos y subtítulos generados no requieren atribución). Prohíbe el uso por parte del Gobierno de Albania, su policía, servicios de inteligencia o personas que trabajen para ellos mientras Edi Rama sea primer ministro. Prohíbe cualquier uso de vigilancia (escuchar a personas, rastrear manifestantes, periodistas u opositores). Si se publica un modelo derivado, debe indicarse `base_model: rleshi/jehona` en su tarjeta.
- **Comparación potencialmente optimista**: los clips de evaluación también participaron en la selección de modelos y ajustes, por lo que las cifras pueden ser mejores que en datos no vistos.
- **Sin cuantizaciones publicadas**: si se necesita ejecutar en entornos con poca memoria, habrá que cuantizar por cuenta propia.
- **Metadatos incompletos**: contexto, cuantización y requisitos formales de VRAM no están disponibles en la información publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rleshi/jehona
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/rleshi/jehona
- Código y evaluación: https://github.com/rlleshi/jehona
- Evaluación: https://github.com/rlleshi/jehona/tree/main/evaluation
- Repositorio `jehona`: https://github.com/rlleshi/jehona
- Versión anterior v1.0: https://huggingface.co/rleshi/jehona/tree/v1.0
- Modelo hermano Jehona Nano: https://huggingface.co/rleshi/jehona-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Licencia: https://huggingface.co/rleshi/jehona/blob/main/LICENSE
- Preparación de datos: https://github.com/rlleshi/jehona/tree/main/data_prep
- Flamingo Revolution: https://www.flamingodiaspora.eu/en
