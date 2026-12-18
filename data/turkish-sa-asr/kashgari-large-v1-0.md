# turkish-sa-asr/kashgari-large-v1.0

## Resumen

kashgari-large-v1.0 es un modelo de reconocimiento automatico del habla (ASR) para turco, desarrollado por el usuario turkish-sa-asr. Se trata de un ajuste fino (fine-tuning) del modelo openai/whisper-large-v3, la arquitectura encoder-decoder transformer de OpenAI para transcripcion de audio, especializada exclusivamente en el idioma turco. El modelo cuenta con 1.543.490.560 parametros (aproximadamente 1.54 mil millones) y un tamano de repositorio de 7.3 GB.

El modelo resuelve la tarea de transcripcion de voz a texto en turco con alta precision, segun los datos declarados por el autor: valores de WER (Word Error Rate) de 4.53 en el split test de FLEURS y 4.56 en el split validation de Common Voice 17.0. Su relevancia radica en que ofrece una alternativa especializada y afinada para turco frente al modelo base multilingue de Whisper, con soporte para despliegue mediante ctranslate2 y faster-whisper, lo que facilita su integracion en pipelines de produccion.

Es importante destacar que el modelo tiene acceso restringido (gated) en Hugging Face y una licencia de tipo research-evaluation, lo que condiciona su uso a propositos de investigacion y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos propia de Whisper) |
| Tipos de cuantizacion | no disponible (soporte via ctranslate2/faster-whisper) |
| Idiomas soportados | tr (turco) |
| Licencia | research-evaluation (research-only) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper large-v3 de OpenAI, un transformer encoder-decoder disenado para reconocimiento automatico del habla. El encoder procesa la representacion mel-espectrograma del audio y el decoder genera la transcripcion token a token. El modelo base openai/whisper-large-v3 fue entrenado por OpenAI con datos multilingues a gran escala; kashgari-large-v1.0 es un ajuste fino de ese modelo base orientado exclusivamente al turco.

Los datos de entrenamiento declarados en los metadatos incluyen los conjuntos google/fleurs (configuracion tr_tr), mozilla-foundation/common_voice_17_0 (configuracion tr) y disco-eth/WorldSpeech. No se dispone de informacion detallada sobre el numero total de tokens, la composicion exacta del dataset de ajuste fino, ni sobre el uso de tecnicas de RLHF o DPO. El modelo esta preparado para su conversion a ctranslate2 y su uso con faster-whisper, lo que indica compatibilidad con flujos de inferencia optimizados.

## Capacidades

- Transcripcion de voz a texto (ASR) en turco.
- Reconocimiento de audio con la ventana estandar de Whisper (segmentos de hasta 30 segundos).
- Compatibilidad con el pipeline automatic-speech-recognition de transformers.
- Soporte de despliegue mediante ctranslate2 y faster-whisper para inferencia acelerada.
- Compatibilidad con endpoints de Hugging Face (endpoints_compatible).
- No se declaran capacidades de vision, audio generativo, tool calling, agentes ni modo de razonamiento (thinking mode).

## Casos de uso

- Transcripcion de reuniones y actas en turco: el modelo puede convertir grabaciones de reuniones en texto para generar actas automaticas, aprovechando su WER de 4.53 en FLEURS test y su integracion con faster-whisper para procesar lotes de audio de forma eficiente.
- Subtitulado y transcripcion de contenido audiovisual turco: util para generar subtitulos en plataformas de video o archivos de medios, con la ventaja de un ajuste especifico al turco que reduce errores frente al modelo multilingue base.
- Sistemas de atencion al cliente por voz: integracion en IVR o call centers para transcribir llamadas en turco y alimentar sistemas de analisis de calidad o busqueda de texto en grabaciones.
- Documentacion clinica o legal dictada: transcripcion de notas dictadas por profesionales turcohablantes, donde el bajo WER en dominios formales (Common Voice y sesiones parlamentarias de WorldSpeech) resulta relevante.
- Accesibilidad y dictado por voz: implementacion en aplicaciones de escritorio o moviles que permitan dictar texto en turco, usando la API de transformers o faster-whisper en local.
- Analisis de discurso parlamentario y medios: el modelo fue evaluado en sesiones parlamentarias de WorldSpeech (WER 5.67), lo que lo hace adecuado para investigacion en ciencias sociales y analisis de discurso politico en turco.
- Pipeline de datos para entrenamiento de modelos de lenguaje en turco: transcripcion masiva de audio para construir corpus de texto turco, aprovechando el soporte de ctranslate2 para procesamiento por lotes.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Dataset | Config | Split | Metrica | Valor |
|---|---|---|---|---|
| google/fleurs | tr_tr | validation | WER (tr-norm-v1) | 5.27 |
| google/fleurs | tr_tr | test | WER (tr-norm-v1) | 4.53 |
| mozilla-foundation/common_voice_17_0 | tr | validation | WER (tr-norm-v1) | 4.56 |
| disco-eth/WorldSpeech (5 sesiones parlamentarias held-out) | tr_tr | dev | WER (tr-norm-v1) | 5.67 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.54 mil millones de parametros, en precision completa (fp32) se requeririan aproximadamente 6.2 GB solo para pesos, y en fp16 alrededor de 3.1 GB, mas memoria para activaciones y buffers de audio.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo es compatible con GPU de consumo como RTX 3090 o RTX 4090 en fp16, y con GPU de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en GPU con 8 GB o mas de VRAM en fp16, aunque no se declara un requisito minimo oficial.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), ctranslate2, faster-whisper, y endpoints de Hugging Face (endpoints_compatible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Rendimiento (turco) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kashgari-large-v1.0 | 1.543.490.560 | 30 s (Whisper) | WER 4.53 FLEURS test; 4.56 CV17 val | research-evaluation | Gated en Hugging Face |
| openai/whisper-large-v3 | ~1.55 mil millones | 30 s | no disponible en la informacion | MIT (modelo base) | Publico en Hugging Face |
| Otros modelos ASR en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base openai/whisper-large-v3 sirve como referencia arquitectonica directa, pero no se dispone de sus cifras de WER en turco en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia research-evaluation: el uso comercial no esta permitido sin autorizacion; el modelo esta etiquetado como research-only.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: como todo modelo ASR basado en Whisper, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados en el entrenamiento; no se aportan datos especificos.
- Limitaciones de contexto: la ventana de audio estandar de Whisper es de 30 segundos por segmento; audios mas largos requieren segmentacion.
- Limitaciones de idioma: el modelo esta afinado exclusivamente para turco (codigo tr); no se declara soporte para otros idiomas.
- Caveat para produccion: los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false); deben validarse en el dominio de despliegue antes de usar en produccion.
- No se dispone de informacion sobre cuantizaciones oficiales ni requisitos minimos de hardware declarados.

## Enlaces

- Hugging Face: https://huggingface.co/turkish-sa-asr/kashgari-large-v1.0
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper referenciado (arxiv:2605.09167): https://arxiv.org/abs/2605.09167
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset WorldSpeech: https://huggingface.co/datasets/disco-eth/WorldSpeech
