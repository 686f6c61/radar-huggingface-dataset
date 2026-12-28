# turkishai/faster-whisper-large-v3-turbo-turkish

## Resumen

`faster-whisper-large-v3-turbo-turkish` es una conversión a CTranslate2 del modelo `selimc/whisper-large-v3-turbo-turkish`, una adaptación al turco de Whisper Large V3 Turbo de OpenAI. Lo publica el usuario `turkishai` y su función es el reconocimiento automático del habla (ASR) en turco con la biblioteca faster-whisper, que acelera la inferencia respecto a la implementación original de Whisper.

El modelo base fue ajustado sobre el conjunto de datos Mozilla Common Voice 17.0 para transcripción en turco. Esta versión no reentrena los pesos: conserva los de `vincespeed/faster-whisper-large-v3-turbo-turkish` y solo los empaqueta en formato CTranslate2 (float16) para reducir latencia y consumo de memoria en producción.

Su relevancia práctica es que permite desplegar un Whisper Large V3 Turbo especializado en turco en entornos con recursos limitados (unos 1,6 GB de pesos) y con integración directa en herramientas basadas en CTranslate2, como Open WebUI, sin necesidad de convertir manualmente el checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) convertido a CTranslate2 |
| Parametros totales | no disponible (Whisper Large V3 Turbo; el repo ocupa ~1,6 GB en float16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | float16 en el repo; CTranslate2 admite otras cuantizaciones (int8, int8_float16, int4) en carga |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin y ficheros de tokenizer/vocabulario) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar de Whisper Large V3 Turbo: un encoder-decoder de tipo transformer que procesa espectrogramas de audio y genera tokens de texto, con la variante Turbo de OpenAI diseñada para reducir el número de capas del decoder y acelerar la inferencia. Esta versión es una conversión a CTranslate2 en float16 del checkpoint `selimc/whisper-large-v3-turbo-turkish`, que a su vez parte de Whisper Large V3 Turbo y se ajustó sobre Mozilla Common Voice 17.0 para turco.

No se dispone de datos sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO. La model card indica explícitamente que el crédito del entrenamiento original corresponde a `selimc` y que este repositorio solo aporta la conversión a CTranslate2 para faster-whisper; los pesos se conservan de `vincespeed/faster-whisper-large-v3-turbo-turkish`.

## Capacidades

- Transcripción de voz a texto en turco (ASR) a partir de ficheros de audio.
- Integración nativa con faster-whisper y proyectos basados en CTranslate2.
- Detección/forzado de idioma mediante el parámetro `language="tr"` en la API de faster-whisper.
- Generación de segmentos con marcas temporales por segmento, tal como expone la API de transcripción.
- Compatibilidad con Open WebUI y otros clientes que consuman modelos CTranslate2.
- No se documentan capacidades de visión, audio understanding, tool calling ni agentes: es exclusivamente un modelo de transcripción.

## Casos de uso

- Subtitulado automático de vídeo en turco: el modelo genera segmentos con marcas temporales que pueden convertirse a SRT/VTT en un pipeline de postproducción, aprovechando la velocidad de CTranslate2 frente a Whisper original.
- Transcripción de reuniones y llamadas en turco: con 1,6 GB de pesos en float16 puede ejecutarse en una GPU de gama media y procesar lotes de audio con faster-whisper.
- Indexación y búsqueda de archivos de audio: convertir grabaciones (podcasts, entrevistas) a texto para alimentar un motor de búsqueda o un RAG sobre documentos internos.
- Atención al cliente con voz: transcripción de llamadas grabadas para auditoría de calidad o generación de resúmenes posteriores.
- Integración en asistentes de escritorio o navegador mediante Open WebUI: el modelo se carga como backend de transcripción sin cambios de código adicionales.
- Investigación lingüística sobre turco hablado: transcripción de corpus de Common Voice u otros conjuntos para análisis fonético o de vocabulario.
- Accesibilidad: generación de transcripciones para contenido audiovisual dirigido a personas con discapacidad auditiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6 GB para los pesos en float16, más overhead de activaciones y buffers de CTranslate2; en la práctica se recomienda reservar 2-3 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funcionan RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo RTX 3050, RTX 3060, RTX 4060).
- Opciones de despliegue: faster-whisper (Python), Open WebUI, y cualquier proyecto basado en CTranslate2. También puede ejecutarse en CPU con cuantización int8 mediante CTranslate2, aunque la model card no documenta cifras de rendimiento en CPU.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| faster-whisper-large-v3-turbo-turkish (este) | no disponible (1,6 GB float16) | audio 30 s (Whisper) | tr | MIT | Hugging Face |
| selimc/whisper-large-v3-turbo-turkish | no disponible | audio 30 s (Whisper) | tr | no disponible en la informacion | Hugging Face |
| vincespeed/faster-whisper-large-v3-turbo-turkish | no disponible | audio 30 s (Whisper) | tr | no disponible en la informacion | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | audio 30 s (Whisper) | multilingue | MIT | Hugging Face / API OpenAI |

Los cuatro son variantes de Whisper Large V3 Turbo; las tres primeras están especializadas en turco y la cuarta es el modelo multilingüe original. No hay datos de benchmarks publicados para comparar rendimiento entre ellas en la información disponible.

## Limitaciones y advertencias

- Solo soporta turco; no debe usarse para otros idiomas salvo que se verifique empíricamente.
- Riesgo de alucinación en pasajes de audio con ruido, silencios largos o habla solapada, comportamiento intrínseco a Whisper.
- La model card no documenta sesgos específicos; al entrenarse sobre Common Voice 17.0, puede heredar los sesgos de ese corpus (acentos, edades y calidad de grabación).
- La licencia MIT permite uso comercial, pero el autor recomienda usar el trabajo original (`vincespeed/faster-whisper-large-v3-turbo-turkish` o `selimc/whisper-large-v3-turbo-turkish`) para citas y atribución.
- Es una conversión, no un reentrenamiento: cualquier limitación del modelo base se mantiene.
- No se publican métricas de precisión (WER) ni de throughput; conviene evaluar en el dominio objetivo antes de llevarlo a producción.
- La ventana de audio de Whisper es de 30 segundos; audios más largos requieren segmentación o el pipeline de chunking de faster-whisper.

## Enlaces

- Hugging Face: https://huggingface.co/turkishai/faster-whisper-large-v3-turbo-turkish
- Modelo base: https://huggingface.co/selimc/whisper-large-v3-turbo-turkish
- Réplica de pesos: https://huggingface.co/vincespeed/faster-whisper-large-v3-turbo-turkish
- Árbol de la réplica de pesos: https://huggingface.co/vincespeed/faster-whisper-large-v3-turbo-turkish/tree/9155d21dbb68f11ca836fb255af870f3f582723b
- faster-whisper (repositorio): https://github.com/SYSTRAN/faster-whisper
- Open WebUI: https://github.com/open-webui/open-webui
- Dataset Khan Academy turco: https://huggingface.co/datasets/ysdede/khanacademy-turkish
- Tarjeta de demostración: https://turkishai-blog.static.hf.space/kartlar/faster-whisper-large-v3-turbo-turkish.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-ses-verisi.html
- Listado de modelos del autor: https://turkishai-blog.static.hf.space/modeller.html
- Licencia MIT: https://opensource.org/license/mit
