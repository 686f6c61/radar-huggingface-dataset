# tahmaz/TahmazASR

## Resumen

TahmazASR es un modelo de reconocimiento automático del habla (ASR) para azerbaiyano (`azj`), publicado por el usuario tahmaz en Hugging Face. Está construido sobre la base de SeamlessM4T v2 Large, pero con el encoder de voz podado de 24 a 12 capas, lo que reduce el coste computacional de la parte acústica manteniendo el decodificador de texto completo de 24 capas Transformer. El modelo se distribuye en un único fichero `model.safetensors` de 3,5 GB y suma aproximadamente 1,21 B de parámetros según la model card (el Hub informa de 1.736.175.680 parámetros totales en el repo).

El modelo resuelve la transcripción de audio en azerbaiyano, un idioma con poca cobertura en los sistemas ASR comerciales, mediante una arquitectura encoder-decoder de tipo transformer multimodal adaptada al reconocimiento puro de voz. La pieza clave es el uso de un encoder recortado a la mitad, que hace viable ejecutar la inferencia en hardware más modesto que el SeamlessM4T v2 Large original (encoders de 24 capas e infraestructura multilingüe completa).

Es relevante ahora por dos motivos: primero, porque ofrece una alternativa ligera para un idioma con recursos limitados; segundo, porque el despliegue no requiere dependencias específicas de un pipeline de conversión, sino cargar el checkpoint con la clase `SeamlessM4Tv2Model` de `transformers` ajustando `speech_encoder_layers=12`. El repositorio no presenta descargas ni likes en el momento de la captura, lo que indica un proyecto reciente y poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer tipo SeamlessM4T v2 (speech encoder de 12 capas + adapter + intermediate_ffn + feature_projection + text decoder de 24 capas + shared embedding con lm_head) |
| Parametros totales | ~1,21 B según la model card; 1.736.175.680 parámetros reportados por el Hub (metadatos del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de ASR; la ventana depende del feature extractor y del número máximo de tokens de salida) |
| Tipos de cuantizacion | No disponible de forma explícita; el checkpoint se publica en safetensors y la model card usa `bfloat16` en GPU y `float32` en CPU |
| Idiomas soportados | Azerbaiyano (`az` / `azj`); no se declaran otros idiomas |
| Licencia | `other` (licencia personalizada; debe consultarse el fichero de licencia del repo antes de cualquier uso comercial) |
| Formato de pesos | `safetensors` (`model.safetensors`, ~3,5 GB en el repo) |

Conviene reseñar la discrepancia: la model card habla de ~1,21 B de parámetros, mientras que los metadatos del Hub reportan ~1,736 B. La cifra de la model card parece referirse a los módulos efectivamente usados tras podar el encoder; el total del Hub puede incluir pesos extra o el fichero tal cual se serializó. No hay información para desambiguarlo.

## Arquitectura y entrenamiento

TahmazASR reutiliza la arquitectura SeamlessM4T v2 de Meta en su variante grande, pero retirando el encoder de voz estándar de 24 capas y sustituyéndolo por uno de 12 capas. La model card detalla los componentes: speech encoder de 12 capas con `adapter`, `intermediate_ffn` y `feature_projection`, un `shared.weight` compartido con `lm_head` y un text decoder de 24 capas Transformer. El script de inferencia indica cómo instanciar el modelo: se carga `config.json`, se fuerzan `speech_encoder_layers=12` y `encoder_layers=12`, se construye `SeamlessM4Tv2Model` y se reemplazan los pesos desde `model.safetensors` con `strict=False`, de modo que se usan los módulos `shared`, `speech_encoder`, `text_decoder` y `lm_head`. La decodificación en el script es autoregresiva token a token sin caché (`use_cache=False`), con `decoder_start_token_id` y `eos_token_id` tomados de la configuración.

No hay información en la model card sobre datos de entrenamiento: número de tokens, horas de audio en azerbaiyano, composición del dataset, uso de RLHF/DPO o técnicas de alineación, ni sobre procesos de poda o destilación empleados para reducir el encoder. Tampoco se indica si se congeló el decoder durante el ajuste al idioma ni si se aplicó cuantización mixta en la conversión. Todo ello debe considerarse "no disponible".

## Capacidades

- Reconocimiento automático del habla en azerbaiyano a partir de audio mono a 16 kHz, con normalización de PCM int16 a flotante en [-1, 1].
- Generación de transcripciones de texto con decodificación autoregresiva y límite explícito de tokens (`max_new_tokens` en el ejemplo de uso).
- Procesamiento por lotes: el feature extractor recibe una lista de audios y devuelve `padding=True`, lo que permite inferencia con batches y máscara de atención.
- Integración nativa con `AutoProcessor` y `SeamlessM4Tv2Model` de `transformers`, lo que permite reutilizar pipelines ya existentes.
- No se documentan capacidades de traducción simultánea, texto a voz, visión, tool calling ni razonamiento multi-paso; la model card solo declara la tarea ASR y el idioma azerbaiyano.

## Casos de uso

- **Transcripción de reuniones internas en azerbaiyano**: el modelo transcribe audio mono a 16 kHz sin requerir servicios en la nube, lo que resulta útil en entornos con requisitos de confidencialidad. El ejemplo de la model card muestra el flujo completo con un fichero WAV local.
- **Generación de subtítulos y actas**: para un canal de audio en azerbaiyano puede procesarse un fichero en lotes y generar texto plano que después se segmenta en pistas SRT. La ventaja es el idioma soportado sin depender de APIs multilingües.
- **Centros de contacto públicos en Azerbaiyán**: el modelo permite transcribir llamadas grabadas para búsqueda, clasificación o cumplimiento normativo; al ejecutarse con `SeamlessM4Tv2Model` y pesos locales, no se envía audio a terceros.
- **Investigación en asr de bajos recursos**: TahmazASR sirve de línea base ligera para experimentos con azerbaiyano; la poda del encoder a la mitad reduce drásticamente el coste frente a usar SeamlessM4T v2 Large completo.
- **Archivo y subtitulado de material audiovisual**: podcasts, conferencias y vídeos en azerbaiyano pueden transcribirse offline en una estación de trabajo con una GPU de gama media; el decoder de 24 capas mantiene capacidad expresiva mientras el encoder se aligera.
- **Prototipado de aplicaciones de accesibilidad**: dictado y asistencia para personas con dificultades de escritura, con inferencia local y sin dependencia de servicios externos que puedan no cubrir azerbaiyano con calidad.
- **Preprocesado para pipeline de minado de datos**: generación automática de transcripciones para anotar audio y construir datasets de texto hablado en azerbaiyano, siempre que se valide la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye evaluaciones con WER, CER, MMLU, HumanEval ni comparativas cuantitativas frente a otros sistemas ASR.

## Requisitos de hardware

- **VRAM estimada**: el checkpoint ronda 1,2 B de parámetros efectivos según la model card. En `bfloat16` son ~2,4 GB de pesos; en `float32` ~4,8 GB. Con activaciones y buffers de decodificación autoregresiva conviene reservar 4-6 GB en `bfloat16` y 6-8 GB en `float32`. El tamaño del repo (3,5 GB) incluye tokenizer, processor y posibles ficheros extra.
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4090, A10G, L4 y A100 son suficientes. Las tarjetas de 8 GB pueden funcionar en `bfloat16` con holgura ajustada, dependiendo de la longitud del audio y de `max_new_tokens`.
- **Consumer GPU**: sí; cabe en tarjetas de 8-12 GB en `bfloat16`, incluso en Apple Silicon por CPU/MPS si se usa `float32`.
- **CPU**: viable en `float32`, con latencia mayor al no usar caché y decodificar token a token.
- **Opciones de despliegue**: el script de la model card instancia `SeamlessM4Tv2Model` de `transformers` y carga los safetensors manualmente. No hay información sobre exportación a GGUF, ONNX, TensorRT ni compilación con `torch.compile`. vLLM, TGI y llama.cpp no se mencionan en la model card; no se pueden dar por soportados.
- **Latencia y throughput**: no disponibles. El código de referencia desactiva `use_cache`, por lo que la decodificación es más lenta que con caché activada; el usuario puede activarla si los pesos lo permiten.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TahmazASR | ~1,21 B (encoder 12 capas + decoder 24) | Audio mono 16 kHz | Azerbaiyano | `other` | Hugging Face, pesos safetensors |
| SeamlessM4T v2 Large (base original) | ~2,3 B (encoder 24 capas + decoder 24) | Audio mono 16 kHz | Multilingüe (decenas de idiomas) | Uso comunitario con condiciones | Hugging Face, transformers |
| Whisper large-v3 | ~1,55 B | Audio 16 kHz | ~99 idiomas, azerbaiyano no listado | MIT | Hugging Face, whisper.cpp, faster-whisper |
| MMS (Massively Multilingual Speech) | Según variante (300 M – 1,2 B) | Audio 16 kHz | Más de 1000 idiomas, incluye `azj` en catálogo | CC-BY-NC 4.0 (uso no comercial) | Hugging Face, transformers |

La comparativa es orientativa: la información proporcionada solo describe TahmazASR; los datos de los modelos alternativos se incluyen como referencia de contexto y deberían verificarse en sus respectivas model cards. No hay benchmarks que permitan comparar calidad entre ellos.

## Limitaciones y advertencias

- No hay evaluación pública de WER/CER, por lo que la calidad real en azerbaiyano es desconocida.
- La licencia es `other`; no se publican condiciones en la información disponible, así que cualquier uso comercial exige revisar el fichero de licencia del repo.
- Solo se declara azerbaiyano; audios en otros idiomas o con acentos marcados pueden producir transcripciones incorrectas sin aviso.
- El script de la model card desactiva `use_cache=False`: la inferencia es autoregresiva sobre el texto generado completo en cada paso, con coste cuadrático en longitud; si se activa, debe comprobarse compatibilidad.
- La implementación de referencia no incluye bloques de normalización, segmentación de audio largo ni gestión de `attention_mask` en el decoder, y el `eos_token_id` se toma con valor por defecto 3; en producción conviene ajustar estos detalles.
- No hay información sobre sesgos, alucinación o comportamiento en audio con ruido, música o múltiples hablantes.
- La discrepancia entre parámetros declarados (~1,21 B) y los del Hub (~1,736 B) no está documentada; supone un riesgo a la hora de estimar huella de memoria y latencia.
- El uso de una base SeamlessM4T v2 puede arrastrar sesgos multilingües y lingüísticos del modelo original; no se ha verificado la adaptación específica al azerbaiyano.
- El repositorio tiene 0 descargas y 0 likes en el momento de la captura; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tahmaz/TahmazASR
- Modelo base SeamlessM4T v2 (referencia para la arquitectura): no disponible en la información proporcionada
- Paper SeamlessM4T v2: no disponible en la información proporcionada
- Repositorios de código o demos: no disponibles en la información proporcionada
