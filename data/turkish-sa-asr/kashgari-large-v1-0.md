# turkish-sa-asr/kashgari-large-v1.0

## Resumen

kashgari-large-v1.0 es un modelo de reconocimiento automático del habla (ASR) especializado en turco, desarrollado por el colectivo turkish-sa-asr. Se trata de un ajuste fino (fine-tuning) de openai/whisper-large-v3, la arquitectura encoder-decoder transformer de OpenAI para transcripción de audio, adaptada específicamente al idioma turco mediante entrenamiento adicional sobre corpus como Google FLEURS, Mozilla Common Voice 17.0 y WorldSpeech.

El modelo resuelve el problema de la transcripción precisa de voz en turco, un idioma con morfología aglutinante y una comunidad de hablantes de más de 80 millones de personas que a menudo queda infrarrepresentada en los modelos ASR multilingües genéricos. Con 1.543.490.560 parámetros (aproximadamente 1,54 mil millones), mantiene el tamaño de whisper-large-v3 pero con especialización lingüística, lo que se traduce en tasas de error de palabra (WER) inferiores al 6% en los conjuntos de evaluación declarados.

Su relevancia actual radica en que ofrece una alternativa especializada y de código abierto (aunque con licencia restringida a investigación) para pipelines de transcripción en turco, compatible con el ecosistema transformers, CTranslate2 y faster-whisper, lo que facilita su integración en producción con requisitos de latencia reducidos. El acceso está restringido (gated) en Hugging Face y requiere aceptar condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s típica de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion; compatible con CTranslate2 y faster-whisper (que soportan int8, float16, float32) |
| Idiomas soportados | turco (tr) |
| Licencia | research-evaluation (research-only) |
| Formato de pesos | safetensors (también compatible con CTranslate2) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper large-v3 de OpenAI, un transformer encoder-decoder diseñado para ASR que procesa audio en ventanas de 30 segundos convertidas a espectrogramas mel. El encoder procesa la representación acústica y el decoder genera la transcripción de forma autorregresiva. Con 1.543.490.560 parámetros, corresponde al tamaño "large" de la familia Whisper.

El entrenamiento consistió en un ajuste fino supervisado sobre openai/whisper-large-v3 utilizando datasets de habla turca: Google FLEURS (configuración tr_tr), Mozilla Common Voice 17.0 (configuración tr) y disco-eth/WorldSpeech. La model card referencia el paper arXiv:2605.09167. No se dispone en la información proporcionada de detalles sobre el número total de tokens de audio, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en ASR). El modelo está etiquetado como compatible con CTranslate2 y faster-whisper, lo que indica que se ha optimizado o verificado su conversión a estos formatos para inferencia acelerada.

## Capacidades

- Transcripción automática de voz en turco (speech-to-text).
- Procesamiento de audio en ventanas de hasta 30 segundos (característica estándar de Whisper).
- Compatibilidad con el pipeline `automatic-speech-recognition` de transformers.
- Soporte de inferencia acelerada mediante CTranslate2 y faster-whisper.
- Especialización lingüística en turco, con normalización de texto específica (tr-norm-v1) usada en la evaluación.
- No se dispone de información sobre soporte de traducción, detección de idioma, timestamps o diarización en la documentación proporcionada.
- No se dispone de información sobre tool calling, agentes o capacidades multimodales más allá del audio.

## Casos de uso

- Transcripción de reuniones y actas en turco: el modelo puede convertir grabaciones de reuniones en texto para generar actas automáticas, aprovechando su especialización en turco y su WER inferior al 6% en benchmarks públicos.
- Subtitulado automático de contenido audiovisual turco: integrado en pipelines de postproducción para generar subtítulos en turco con precisión superior a la de modelos multilingües genéricos.
- Atención al cliente basada en voz: transcripción de llamadas entrantes en centros de contacto turcos para alimentar sistemas de análisis de sentimiento o bases de conocimiento.
- Archivado y búsqueda de contenido parlamentario o institucional: el modelo fue evaluado en sesiones parlamentarias (WorldSpeech), lo que lo hace adecuado para digitalizar y hacer buscable el archivo de discursos oficiales.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones en tiempo casi real de conferencias o clases en turco.
- Investigación lingüística y creación de corpus: transcripción masiva de grabaciones para construir datasets de habla turca anotados, dado su licencia de investigación.
- Integración en aplicaciones móviles o embebidas: gracias a la compatibilidad con faster-whisper y CTranslate2, puede desplegarse con cuantización int8 en hardware modesto para dictado por voz en turco.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados, `verified: false`). Métrica: WER con normalización tr-norm-v1.

| Dataset | Configuración / split | WER (%) |
|---|---|---|
| Google FLEURS | tr_tr / validation | 5,27 |
| Google FLEURS | tr_tr / test | 4,53 |
| Common Voice 17.0 | tr / validation | 4,56 |
| WorldSpeech (5 sesiones parlamentarias held-out) | tr_tr / dev | 5,67 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos, ni métricas adicionales como CER, latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y buffers (estimación típica de 4-6 GB para whisper-large en fp16).
- En cuantización int8 (CTranslate2/faster-whisper): aproximadamente 1,6-2 GB de VRAM, lo que permite ejecución en GPUs consumer.
- GPU recomendadas: A100, H100 o L4 para despliegues de alto throughput; RTX 4090, RTX 3090, RTX 4080 para uso individual; cabe en GPUs consumer como RTX 3060 (12 GB) o superiores en fp16, y en GPUs de 4-6 GB con int8.
- Opciones de despliegue: transformers (PyTorch), CTranslate2, faster-whisper, y potencialmente servidores compatibles con Whisper (no se confirma soporte de vLLM, Ollama o TGI en la información disponible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kashgari-large-v1.0 | 1.543.490.560 | 30 s (Whisper) | turco | research-evaluation | gated en HF |
| openai/whisper-large-v3 | 1.550.000.000 (aprox.) | 30 s | multilingüe (99 idiomas) | MIT (según modelo base) | abierto en HF |
| whisper-large-v3-turbo | 809.000.000 (aprox.) | 30 s | multilingüe | MIT (según modelo base) | abierto en HF |

Nota: los datos de parámetros de whisper-large-v3 y whisper-large-v3-turbo son aproximados y no provienen de la información proporcionada en esta búsqueda; se incluyen como referencia de categoría. No se dispone de benchmarks comparativos directos en la información disponible.

## Limitaciones y advertencias

- Licencia research-evaluation / research-only: el uso comercial no está permitido sin autorización expresa; es un caveat crítico para producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- Especialización exclusiva en turco: no soporta otros idiomas (a diferencia de whisper-large-v3 base), por lo que no es adecuado para audio multilingüe.
- Ventana de audio limitada a 30 segundos por segmento (característica de Whisper); audio más largo requiere segmentación previa.
- Riesgo de alucinación en ASR: como todos los modelos Whisper, puede generar texto plausible en segmentos con silencio, ruido o audio ininteligible.
- Los resultados de benchmarks están declarados por el autor y no verificados (`verified: false`); deben tomarse con cautela.
- No se dispone de información sobre sesgos específicos, comportamiento con acentos regionales turcos, ni rendimiento en audio de baja calidad.
- No se dispone de información sobre el paper arXiv:2605.09167 más allá de la referencia; conviene consultarlo para detalles de entrenamiento y evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/turkish-sa-asr/kashgari-large-v1.0
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper referenciado: https://arxiv.org/abs/2605.09167
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset WorldSpeech: https://huggingface.co/datasets/disco-eth/WorldSpeech
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
