# Tohirju/sl-tulip

## Resumen

Tohirju/sl-tulip es un modelo de reconocimiento automatico del habla (ASR) publicado en Hugging Face por el usuario Tohirju, orientado especificamente al idioma tayiko (codigo ISO `tg`). El modelo aparece etiquetado con la arquitectura RNNT (Recurrent Neural Network Transducer), un esquema clasico de ASR end-to-end que combina un encoder acustico, un predictor de etiquetas y una red de unificacion para alinear audio y transcripcion sin necesidad de modelos de lenguaje externos. El repositorio ocupa 31 GB, un tamano considerable que sugiere pesos en precision alta (probablemente FP32) y posiblemente un checkpoint con estados de optimizador o multiples componentes.

El modelo es relevante por su caracter especializado: el tayiko es un idioma de bajos recursos con escasa representacion en los sistemas ASR comerciales, de modo que cualquier checkpoint dedicado cubre un hueco practico para transcripcion de audio en ese idioma. La licencia MIT facilita su reutilizacion, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face antes de la descarga.

No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto de audio, los datos de entrenamiento ni los resultados de evaluacion. La ficha se completa con los datos disponibles y se marcan explicitamente como "no disponible" los campos no documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (Recurrent Neural Network Transducer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; depende de la ventana de audio del encoder) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tayiko (`tg`) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 31 GB; presumiblemente checkpoints nativos del framework, sin confirmar) |

## Arquitectura y entrenamiento

La etiqueta `rnnt` indica una arquitectura Transducer, formada por un encoder (tipicamente convolucional o conformer sobre features acusticas), un predictor que modela la secuencia de tokens de salida y una red de unificacion que produce la distribucion conjunta sobre el vocabulario en cada paso temporal. Este diseno permite decodificacion streaming y no requiere un modelo de lenguaje externo, a diferencia de los sistemas hibridos CTC + LM.

No se ha publicado informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el uso de aumento de datos (speed perturbation, SpecAugment), ni sobre tecnicas de ajuste como RLHF o fine-tuning supervisado adicional. Tampoco se documenta el tokenizer ni el vocabulario utilizado. Todos estos datos deben considerarse "no disponible".

## Capacidades

- Reconocimiento automatico del habla en tayiko (`tg`).
- Transcripcion de audio a texto mediante decodificacion Transducer.
- Pipeline declarado en Hugging Face: `automatic-speech-recognition`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del tayiko.
- No se documenta vision, audio generativo, thinking mode ni otras capacidades especiales.
- No se documenta si soporta streaming en tiempo real, aunque la arquitectura RNNT lo permite en principio.

## Casos de uso

- Transcripcion de reuniones y entrevistas en tayiko: el modelo convierte grabaciones de audio en texto plano, util para actas y documentacion interna en organizaciones tayikoparlantes.
- Subtitulado de contenido audiovisual: generacion de subtitulos para videos, podcasts o material educativo en tayiko, con posterior revision humana por la ausencia de datos de calidad publicados.
- Digitalizacion de archivos orales: transcripcion de entrevistas etnograficas, grabaciones historicas o fondos de radio para su indexacion y busqueda textual.
- Atencion al cliente en centros de llamadas: conversion de grabaciones de llamadas en tayiko a transcripciones para analisis de calidad y cumplimiento, siempre con revision humana.
- Investigacion linguistica: generacion de corpus transcritos de tayiko para estudios de fonetica, morfologia o entrenamiento de modelos de lenguaje del idioma.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en entornos donde el tayiko es la lengua principal.
- Preprocesado para pipelines de NLP: transcripcion como primer paso antes de traduccion automatica, resumen o analisis de sentimiento sobre contenido hablado en tayiko.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de WER (Word Error Rate), CER (Character Error Rate) ni comparaciones con otros sistemas ASR para tayiko.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. El repositorio ocupa 31 GB, lo que sugiere pesos en FP32 y posiblemente artefactos adicionales; en FP16 la huella podria reducirse aproximadamente a la mitad, pero no se confirma.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es probable que requiera GPU con al menos 16-24 GB de VRAM en precision alta, aunque no hay confirmacion.
- Cabe en GPU de consumo: no confirmado. Una RTX 4090 (24 GB) podria ser suficiente si los pesos se convierten a FP16, pero no hay datos que lo verifiquen.
- Opciones de despliegue: no documentadas. Al ser un modelo RNNT, encaja de forma natural en frameworks como NVIDIA NeMo o torchaudio, pero la model card no especifica el framework de origen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tohirju/sl-tulip | Tayiko (`tg`) | RNNT | no disponible | no disponible | MIT | Gated en Hugging Face |
| Whisper (OpenAI) | Multilingue (incluye lenguas de bajos recursos) | Transformer encoder-decoder | 39M a 1.55B segun variante | 30 s de audio | MIT | Abierto |
| Wav2Vec2 / XLS-R (Meta) | Multilingue | CNN + Transformer | 300M a 2B | Variable | MIT / CC-BY-NC segun variante | Abierto |
| MMS (Meta) | Multilingue (1000+ idiomas) | CTC | ~300M por idioma | Variable | CC-BY-NC | Abierto |

Nota: la comparativa se basa en caracteristicas publicas de esos modelos; no hay datos de rendimiento del modelo Tohirju/sl-tulip que permitan una comparacion cuantitativa de WER.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre datos de entrenamiento, evaluacion y rendimiento: no es posible estimar la calidad real de las transcripciones.
- Riesgo de alucinacion y errores de transcripcion: sin benchmarks publicados, no se puede garantizar fidelidad en audio con ruido, acentos o vocabulario especializado.
- Sesgos desconocidos: al no documentarse la composicion del corpus, se desconoce si el modelo esta sesgado hacia determinados registros, dialectos o generos de hablantes.
- Cobertura limitada al tayiko: no se documenta soporte de otros idiomas ni de code-switching con ruso u otras lenguas presentes en Tayikistan.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado en pipelines.
- Licencia MIT: permite uso comercial y modificacion, pero conviene verificar las condiciones adicionales del acceso gated antes de desplegarlo en produccion.
- Sin garantias de mantenimiento: el modelo tiene 0 descargas y 0 likes, y no hay evidencia de soporte activo por parte del autor.
- Tamano del repositorio (31 GB): puede dificultar el despliegue en entornos con almacenamiento o ancho de banda limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Tohirju/sl-tulip
