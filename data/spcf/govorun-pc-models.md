# spcf/govorun-pc-models

## Resumen

`spcf/govorun-pc-models` es un repositorio de Hugging Face que empaqueta modelos ONNX para reconocimiento automático de voz (ASR) en ruso y detección de actividad de voz (VAD), orientados a su ejecución en local mediante el runtime sherpa-onnx. El componente principal es una exportación a ONNX del modelo GigaAM v3 en configuración end-to-end RNNT (encoder, decoder y joint), desarrollado por Sber (ai-sage), acompañado del detector Silero VAD. El repositorio lo publica el usuario `spcf` bajo licencia MIT y ocupa aproximadamente 0,6 GB.

El interés práctico del paquete reside en que agrupa en un único artefacto todos los ficheros necesarios (incluido el vocabulario `tokens.txt` y el VAD) para montar un pipeline de transcripción de audio en ruso sobre CPU o GPU sin depender de servicios en la nube. No es un modelo de lenguaje generativo ni un modelo multimodal: es un sistema de reconocimiento de voz especializado en un solo idioma.

No se dispone de información sobre el pipeline declarado en Hugging Face, el número de parámetros, la longitud de contexto de audio soportada ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder RNNT (transducer) exportado a ONNX; componente adicional de VAD (Silero) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio no especificada) |
| Tipos de cuantizacion | INT8 en el encoder (`gigaam_v3_e2e_rnnt_encoder_int8.onnx`); el resto de ficheros sin cuantizacion indicada |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder_int8.onnx`, `decoder.onnx`, `joint.onnx`, `silero_vad.onnx`) y vocabulario en texto (`tokens.txt`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transducer end-to-end (RNNT, Recurrent Neural Network Transducer) dividida en tres grafos ONNX independientes: un encoder que procesa las características acústicas de entrada, un decoder que modela la secuencia de tokens previa y un joint network que combina ambas representaciones para emitir la siguiente unidad de vocabulario. El encoder se distribuye cuantizado a INT8, lo que reduce el tamaño y acelera la inferencia en CPU a costa de una posible pérdida menor de precisión. El vocabulario se proporciona como fichero de texto plano (`tokens.txt`), formato habitual de sherpa-onnx.

El paquete se completa con Silero VAD en ONNX, procedente de los releases de k2-fsa/sherpa-onnx, que permite segmentar el audio y filtrar silencios antes de pasarlo al reconocedor. La model card únicamente documenta los ficheros incluidos y sus hashes SHA-256, junto con las licencias de GigaAM v3 (Sber, ai-sage, MIT) y Silero VAD (MIT). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de aumento de datos ni si hubo ajuste con RLHF o DPO, algo por otra parte poco habitual en modelos ASR.

## Capacidades

- Reconocimiento automático de voz en ruso con salida de texto a partir de audio.
- Decodificación end-to-end mediante RNNT, sin necesidad de un modelo de lenguaje externo para el pipeline básico.
- Detección de actividad de voz (VAD) mediante Silero, para segmentar audio y descartar silencios.
- Ejecución local mediante ONNX Runtime y sherpa-onnx, sin dependencia de API externas.
- Inferencia en CPU gracias a la cuantización INT8 del encoder.
- No se documentan capacidades de traducción, diarización de hablantes, puntuación automática, timestamps por palabra ni tool calling.

## Casos de uso

- Transcripción de reuniones y notas de voz en ruso: el pipeline combina Silero VAD para trocear el audio en segmentos con voz y el RNNT para transcribir cada segmento, todo ejecutable en local sin enviar datos a terceros.
- Subtitulado de vídeo en ruso: se puede integrar en una cadena de procesamiento por lotes que extrae el audio con ffmpeg, lo pasa por sherpa-onnx y genera ficheros de subtítulos; la licencia MIT facilita su uso en herramientas internas.
- Atención al cliente con grabaciones telefónicas: el VAD descarta silencios y música de espera, y el reconocedor transcribe solo las intervenciones, reduciendo coste de cómputo frente a transcribir la llamada completa.
- Búsqueda y archivado de audio corporativo: transcripción masiva de archivos de audio en ruso para indexarlos en un motor de búsqueda de texto, aprovechando la inferencia en CPU para desplegar en servidores sin GPU.
- Aplicaciones de escritorio o embebidas: al distribuirse como ficheros ONNX con encoder INT8, el paquete cabe en equipos modestos y puede integrarse en aplicaciones locales de dictado o asistentes de voz sin conexión.
- Evaluación y prototipado de ASR: el repositorio sirve como punto de partida reproducible (hashes SHA-256 incluidos) para comparar configuraciones de sherpa-onnx o medir latencia en distintos hardware antes de adoptar un modelo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa aproximadamente 0,6 GB, por lo que el modelo cabe holgadamente en memoria de cualquier equipo moderno.
- El encoder está cuantizado a INT8, lo que permite inferencia en CPU con un consumo de memoria del orden de cientos de megabytes; no se dispone de cifras exactas de VRAM ni de RAM.
- Al estar en formato ONNX, puede ejecutarse en CPU sin GPU; el uso de GPU (por ejemplo, mediante el backend CUDA de ONNX Runtime) es opcional y no se documenta en la información disponible.
- Opciones de despliegue: sherpa-onnx (runtime previsto por el autor, según la model card), ONNX Runtime directamente y cualquier framework que acepte grafos ONNX.
- No se dispone de datos de latencia ni de throughput (RTF, palabras por segundo) en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spcf/govorun-pc-models (GigaAM v3 RNNT + Silero VAD) | ASR RNNT + VAD | Ruso | ONNX (encoder INT8) | MIT | Hugging Face, 0 descargas |
| GigaAM v3 original (Sber, ai-sage) | ASR | Ruso | Pesos originales (no detallado) | MIT | Repositorio del autor original |
| Whisper (OpenAI) | ASR encoder-decoder | Multilingüe | Varios (incl. ONNX comunitario) | MIT | Amplia disponibilidad |
| Silero VAD | VAD | Independiente del idioma | ONNX | MIT | Incluido en este repo |

La comparativa se limita a características estructurales: no hay datos de benchmarks en la información disponible para comparar precisión entre estos modelos. Frente a Whisper, este paquete está especializado en ruso y optimizado para sherpa-onnx, mientras que Whisper cubre más idiomas con un modelo de mayor tamaño típico.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en ruso; no se documenta soporte para otros idiomas.
- Al ser un modelo ASR y no un modelo de lenguaje, no genera texto libre ni responde preguntas; su única salida es la transcripción.
- La cuantización INT8 del encoder puede introducir una degradación de precisión frente a los pesos originales de GigaAM v3; no se aportan métricas que la cuantifiquen.
- No se documentan condiciones de audio recomendadas (frecuencia de muestreo, duración máxima, ruido de fondo) ni el rendimiento en audio telefónico o con acentos marcados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no consta pipeline declarado en Hugging Face; conviene verificar la integridad de los ficheros con los hashes SHA-256 incluidos antes de usarlo en producción.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones de las licencias originales de GigaAM v3 y Silero VAD citadas en la model card.
- No se dispone de información sobre sesgos, tasas de alucinación en transcripción ni comportamiento con audio de baja calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/spcf/govorun-pc-models
- sherpa-onnx (runtime previsto y origen del fichero Silero VAD): https://github.com/k2-fsa/sherpa-onnx
- Silero VAD (silero-models): https://github.com/snakers4/silero-vad
- GigaAM (Sber, ai-sage): no se ha encontrado enlace directo en la búsqueda web proporcionada
- Los resultados de búsqueda web recibidos (spcf-elec.fr, spcflearning.com, societe.com, proshares.com) no guardan relación con este modelo y se descartan.
