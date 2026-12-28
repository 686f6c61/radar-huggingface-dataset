# turkishai/turkish

## Resumen

`turkishai/turkish` es una réplica en el Hub del modelo BuzzASR Turkish, un sistema de reconocimiento automático del habla (ASR) monolingüe especializado en turco. Deriva de una adaptación por ajuste fino de `openai/whisper-large-v3` y forma parte de BuzzASR, una familia de 102 modelos ASR especializados por idioma presentada en el artículo arXiv:2609.09554 (Findings de EMNLP 2026). El modelo original lo desarrolla el equipo BuzzASR (Lemn Lab), mientras que esta copia ha sido preparada por Turkish AI conservando los pesos originales.

La especialización monolingüe permite eliminar la detección de idioma y fijar el prompt de idioma y tarea directamente en la configuración de generación, lo que reduce errores entre idiomas y simplifica la integración en producción. Según la model card, en la unión de FLEURS y Common Voice alcanza un CER del 4,0 %, inferior al 4,21 % del Whisper-large-v3 zero-shot.

Con 1.543.490.560 parámetros (unos 1,54 mil millones), arquitectura encoder-decoder tipo transformer y pesos en safetensors, el modelo está pensado para transcripción de audio turco de calidad en entornos con GPU. Su licencia MIT facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | Ventana de audio de 30 s por segmento (propia de Whisper large-v3); no disponible como longitud de contexto textual |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; al ser un transformer con soporte de transformers, admite las cuantizaciones habituales de la libreria, pero no se documentan en la ficha) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 3,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de `openai/whisper-large-v3`: un encoder que procesa espectrogramas log-Mel de 16 kHz y un decoder autorregresivo que genera tokens de texto, con el tokenizador original de Whisper. No se ha cambiado el vocabulario ni el esquema de tokens; el ajuste es de "simple fine-tuning", únicamente ASR.

Los datos de entrenamiento son la parte turca de FLEURS más el *Common Voice Corpus 25.0* de Mozilla (marzo de 2025), con un límite por conjunto indicado en el artículo. También se emplearon datos solo de texto del corpus Goldfish (Chang et al., 2026). No se documenta en la ficha el número exacto de horas de audio, la composición porcentual del dataset ni si hubo etapas de RLHF o DPO; al ser un ajuste de ASR supervisado, no se mencionan.

Detalle operativo relevante: el prompt de idioma y tarea está incluido en la configuración de generación, de modo que no es necesario pasar el argumento `language` al invocar `generate`. En el ejemplo de uso se recomienda `num_beams=1`, `no_repeat_ngram_size=3` y `repetition_penalty=1.2`, con precisión fp16 y audio mono a 16 kHz.

## Capacidades

- Reconocimiento automático del habla en turco sobre audio de 16 kHz en formato mono.
- Transcripción segmentada en ventanas de 30 s propias de Whisper.
- Idioma y tarea preconfigurados; no requiere detección de idioma ni argumento `language=` en la generación.
- Decodificación con parámetros recomendados (beam search simple, control de repetición de n-gramas y penalización de repetición).
- Optimizado exclusivamente para turco; no cubre otras lenguas.
- No se documenta soporte de traducción, *timestamping* forzado, *diarización* ni *tool calling*; no disponible.
- No se documentan capacidades multimodales más allá del audio.

## Casos de uso

- Transcripción de reuniones y llamadas en turco: el modelo puede procesar segmentos de 30 s y encadenarlos para obtener actas completas, con la ventaja de no necesitar detección de idioma al estar fijado el turco.
- Subtitulado de contenido audiovisual turco: integrado en un pipeline de extracción de audio a 16 kHz monocanal, permite generar transcripciones con un CER de referencia del 4,0 % en la unión de FLEURS y Common Voice.
- Atención al cliente automatizada: transcripción de grabaciones de soporte telefónico en turco para alimentar sistemas de análisis de calidad y búsqueda semántica sobre las conversaciones.
- Documentación clínica o administrativa: dictado por voz en turco transcrito a texto que después se valida con reglas o revisión humana; el modelo corrige parte de los errores del Whisper zero-shot.
- Búsqueda y análisis de archivos de audio: indexación de podcasts, boletines o archivos históricos en turco mediante transcripción previa y almacenamiento en un índice de texto.
- Investigación en ASR turco: el modelo sirve como línea base monolingüe para comparaciones con Whisper-large-v3, MMS u Omnilingual, con métricas reportadas en FLEURS y Common Voice 25.
- Integración en aplicaciones móviles o de escritorio con backend GPU: al ser un modelo de ~1,54 mil millones de parámetros en fp16 y con licencia MIT, es viable desplegarlo en servidores modestos o instancias con GPU consumer de gama alta.

## Benchmarks y rendimiento

Resultados publicados en la model card en CER y WER normalizados, expresados en porcentaje:

| Test set | CER | WER | Whisper-large-v3 zero-shot CER |
|---|---|---|---|
| FLEURS | 2,0 | 7,99 | 2,42 |
| Common Voice 25 | 4,67 | 13,91 | 5,15 |
| Combined | 4,0 | 12,44 | 4,21 |

La model card indica que en el conjunto combinado FLEURS + Common Voice alcanza el CER más bajo entre los sistemas abiertos comparados (Whisper-large-v3, Omnilingual 1B/7B, MMS, Qwen3-ASR y Cohere Transcribe), pero no incluye la tabla numérica de esos competidores en la información disponible. La reducción aproximada frente a Whisper zero-shot en el conjunto combinado es de factor 1,1 sobre el CER.

## Requisitos de hardware

- VRAM estimada en fp16: unos 3,1 GB solo para los pesos; en la práctica se recomienda reservar entre 4 y 6 GB para activaciones y el audio de entrada.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; adecuadas A100, H100, L40S, RTX 4090, RTX 3090, RTX A5000 y similares.
- GPU consumer: cabe en RTX 4090, RTX 3090, RTX 4090 Ti y, ajustadamente, en RTX 3060 12 GB y RTX 4070 12 GB; con cuantización a 8 bits o 4 bits las necesidades de VRAM bajarían a unos 1,5-2 GB, aunque el autor no documenta cuantizaciones oficiales.
- Opciones de despliegue: `transformers` (ejemplo oficial con `WhisperForConditionalGeneration` y `WhisperProcessor`), servidores tipo TGI o vLLM con soporte para modelos de audio, y librerías que cargan Whisper en formato safetensors u ONNX. No se documenta GGUF ni despliegue con llama.cpp u Ollama.
- Latencia y rendimiento: no disponible; no se publican tiempos de transcripción ni كثاف/throughput en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | CER en turco | Disponibilidad |
|---|---|---|---|---|---|
| turkishai/turkish (BuzzASR Turkish) | ~1,54 M | Turco | MIT | 4,0 (FLEURS + CV combined) | Hugging Face |
| openai/whisper-large-v3 | ~1,55 M | Multilingue | MIT | 4,21 (zero-shot combinado) | Hugging Face |
| Omnilingual 1B / 7B | 1 B / 7 B | Multilingue | no disponible | no disponible en la ficha | Hugging Face |
| MMS | no disponible | Multilingue | no disponible | no disponible en la ficha | Hugging Face |
| Qwen3-ASR | no disponible | Multilingue | no disponible | no disponible en la ficha | ecosistema Qwen |
| Cohere Transcribe | no disponible | Multilingue | no disponible | no disponible en la ficha | servicio/empresa |

La model card afirma superioridad en CER frente a todos ellos, pero solo publica los números de Whisper-large-v3; las cifras exactas del resto no están en la información disponible.

## Limitaciones y advertencias

- Modelo monolingüe: solo transcribe turco; no cubre otros idiomas ni traducción.
- Las métricas provienen únicamente de los splits de test de FLEURS y Common Voice 25; el rendimiento en otros dominios, acentos o dialectos del turco puede diferir y no está medido en la información disponible.
- Riesgo de alucinación en audio ruidoso o con silencios largos, típico de modelos Whisper; conviene aplicar control de repetición y revisar salidas vacías o repetitivas.
- Sensibilidad a la distancia a los 30 s por segmento y a audio no muestreado a 16 kHz; el ejemplo oficial insiste en audio mono de 16 kHz.
- Licencia MIT: uso comercial permitido, pero el modelo es una copia de BuzzASR/turkish y la model card pide citar el trabajo original (BuzzASR, arXiv:2609.09554).
- Esta réplica es de Turkish AI, no del equipo original: no se garantiza la trazabilidad de futuras actualizaciones y la copia no tiene descargas ni validaciones significativas (36 descargas en la fecha de consulta).
- No se documentan sesgos específicos más allá de los atribuibles a FLEURS y Common Voice; no disponible en detalle.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turkishai/turkish
- Versión original: https://huggingface.co/BuzzASR/turkish
- Revisión concreta de la copia: https://huggingface.co/BuzzASR/turkish/tree/928b47596e31776dab9daf1e606ecf76234b9ecd
- Artículo: https://arxiv.org/abs/2609.09554
- Página del proyecto BuzzASR: https://lemn-lab.github.io/buzz-asr/
- Organización BuzzASR en Hugging Face: https://huggingface.co/BuzzASR
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Common Voice de Mozilla: https://commonvoice.mozilla.org/en/datasets
- Tarjeta de demostración de la réplica: https://turkishai-blog.static.hf.space/kartlar/turkish.html
- Blog asociado: https://turkishai-blog.static.hf.space/posts/turkce-ses-verisi.html
- Licencia MIT: https://opensource.org/license/mit
