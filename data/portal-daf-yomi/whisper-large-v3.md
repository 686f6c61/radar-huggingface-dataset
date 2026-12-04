# portal-daf-yomi/whisper-large-v3

## Resumen

portal-daf-yomi/whisper-large-v3 es un ajuste fino (fine-tune) del modelo de reconocimiento automatico del habla Whisper large-v3, especializado en hebreo y orientado especificamente a la transcripcion de clases y grabaciones del Talmud en el marco del estudio del Daf Yomi. Lo publica el usuario portal-daf-yomi sobre la base de ivrit-ai/whisper-large-v3, un Whisper large-v3 ya adaptado al hebreo, y anade una capa de especializacion sobre vocabulario talmudico, terminologia arameo-hebrea y el registro oral particular de las shiurim (clases).

El modelo resuelve un problema concreto: los sistemas ASR genericos en hebreo fallan con frecuencia ante la mezcla de hebreo y arameo, los nombres de tratados, los terminos halajicos y el habla espontanea con muletillas y citas textuales que caracteriza a este tipo de contenido. Al partir de un Whisper large-v3 (1.543 millones de parametros, encoder-decoder transformer) y afinarlo sobre un corpus especifico, se busca reducir la tasa de error en ese dominio sin renunciar a la robustez acustica del modelo original.

Es relevante ahora porque la digitalizacion y accesibilidad del corpus talmudico depende cada vez mas de transcripciones automaticas de calidad, y porque demuestra una estrategia habitual y eficiente: reutilizar un ASR grande multilingue, pasarlo por un ajuste intermedio de idioma y rematarlo con un fine-tune de dominio. La ficha se basa unicamente en los metadatos publicos del repositorio; no se dispone de model card detallada ni de resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (Whisper large-v3 procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors) |
| Idiomas soportados | Hebreo (he) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,2 GB |
| Modelo base | ivrit-ai/whisper-large-v3 |
| Tarea | Reconocimiento automatico del habla (automatic-speech-recognition) |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3: un transformer encoder-decoder con aproximadamente 1.543 millones de parametros, entrenado originalmente por OpenAI para transcripcion y traduccion de voz multilingue. El encoder procesa espectrogramas mel de ventanas de 30 segundos y el decoder genera tokens de texto de forma autoregresiva, con tokens especiales de idioma y de tarea. Sobre esta base, ivrit-ai/whisper-large-v3 ya introdujo un ajuste orientado al hebreo, y este modelo anade un segundo fine-tune sobre el dataset portal-daf-yomi/portal-daf-yomi-whisper-talmud-dataset.

No se dispone en la informacion proporcionada del numero de horas de audio, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos, especaugment o decodificacion especulativa. Tampoco se documenta si hubo etapas de RLHF o DPO, algo poco habitual en ASR. La innovacion tecnica destacable es, por tanto, la especializacion de dominio sobre un corpus de contenido talmudico en hebreo, no un cambio arquitectonico.

## Capacidades

- Transcripcion de voz a texto en hebreo, con especial atencion al vocabulario talmudico y arameo.
- Reconocimiento de terminologia halajica, nombres de tratados y expresiones propias del estudio del Daf Yomi.
- Manejo de habla espontanea de clase (shiurim): citas, repeticiones y cambios de registro.
- Procesamiento de audio en ventanas de 30 segundos segun el diseno estandar de Whisper.
- Integracion con la libreria transformers y con endpoints compatibles (tag endpoints_compatible).
- No se documentan capacidades de traduccion, diarizacion de hablantes, tool calling ni modo de razonamiento; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de clases de Daf Yomi: convertir grabaciones de shiurim en texto buscable, aprovechando el ajuste sobre vocabulario talmudico para reducir errores en terminos especializados.
- Generacion de subtitulos para videos de estudio: producir subtitulos en hebreo para plataformas de difusion de contenido religioso, con la ventaja de que el modelo conoce el registro oral de estas clases.
- Indexacion y busqueda de archivos de audio: transcribir grandes archivos historicos para permitir busqueda por texto en bibliotecas de grabaciones.
- Creacion de corpus textuales para investigacion: alimentar proyectos de humanidades digitales que estudian el lenguaje del Talmud y su transmision oral.
- Asistencia a estudiantes: transcribir una clase para generar apuntes o resumenes posteriores, partiendo de una transcripcion de mayor fidelidad terminologica.
- Accesibilidad: dotar de texto a contenidos de audio para personas con discapacidad auditiva dentro de comunidades de estudio en hebreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de WER (word error rate), comparaciones con el modelo base ni evaluaciones sobre conjuntos de prueba. No se deben asumir mejoras cuantificadas respecto a ivrit-ai/whisper-large-v3 sin datos publicados.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): en torno a 3-4 GB para los pesos del modelo, mas overhead de activaciones y del encoder de audio; en la practica, 6-8 GB suele ser suficiente.
- GPU recomendadas: A100, H100 o L40S para procesamiento por lotes de alto volumen; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en fp16; con cuantizacion int8 podria reducirse el requisito, aunque no se documentan variantes cuantizadas en el repositorio.
- Opciones de despliegue: transformers (pipeline de automatic-speech-recognition), endpoints compatibles, y potencialmente vLLM o TGI no aplican de forma estandar a Whisper; para CPU, herramientas derivadas de whisper.cpp requeririan conversion de pesos, no documentada aqui.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependen del hardware, del tamano del audio y del uso de beam search.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| portal-daf-yomi/whisper-large-v3 | 1.543 M | Hebreo | CC-BY-4.0 | Fine-tune de dominio talmudico; acceso restringido |
| ivrit-ai/whisper-large-v3 | 1.543 M | Hebreo | No disponible en la informacion | Modelo base de este fine-tune; orientado a hebreo general |
| openai/whisper-large-v3 | 1.543 M | Multilingue (99 idiomas) | MIT (modelo original) | Referencia general; menor especializacion en hebreo talmudico |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, idioma y licencia.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Solo hebreo: el modelo esta ajustado a un unico idioma y no debe esperarse buen rendimiento en otras lenguas.
- Dominio muy especifico: el fine-tune esta orientado a contenido talmudico; su comportamiento en hebreo general puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como todo modelo generativo de ASR, puede producir texto plausible pero incorrecto, especialmente en pasajes con ruido, solapamiento de hablantes o terminos poco frecuentes.
- Sin datos de evaluacion: no hay metricas publicadas de WER que permitan cuantificar la mejora real frente al modelo base.
- Sesgos: no documentados; al derivar de Whisper, puede heredar sesgos del corpus original de entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene verificar las condiciones del modelo base ivrit-ai/whisper-large-v3 y del acceso gated antes de desplegarlo en produccion.
- Sin soporte documentado de diarizacion, marcas temporales finas ni traduccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/portal-daf-yomi/whisper-large-v3
- Modelo base: https://huggingface.co/ivrit-ai/whisper-large-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/portal-daf-yomi/portal-daf-yomi-whisper-talmud-dataset
- Whisper large-v3 original (OpenAI): https://huggingface.co/openai/whisper-large-v3
