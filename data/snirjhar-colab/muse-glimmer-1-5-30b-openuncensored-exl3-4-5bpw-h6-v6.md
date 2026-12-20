# snirjhar-colab/Muse-Glimmer-1.5-30B-OpenUncensored-EXL3-4.5bpw-H6-V6

## Resumen

Muse Glimmer 1.5 30B OpenUncensored EXL3 4.5bpw H6 V6 es una cuantizacion EXL3 (ExLlamaV3) del checkpoint BF16 de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que a su vez deriva de Meta Muse Glimmer 1.5 30B. El modelo original es un transformer multimodal de tipo image-text-to-text con 30.000 millones de parametros nominales; esta version contiene 9.659.111.808 parametros almacenados en pesos cuantizados a 4,5 bits por peso en el decodificador de lenguaje, con cabeza de salida y torre de vision a 6 bits y embeddings a 16 bits. El repositorio ocupa 19,3 GB en safetensors y se carga mediante la libreria exllamav3.

La relevancia de esta ficha es doble: por un lado documenta una cuantizacion de bajo bitrate reproducible (receta completa, revisiones fijadas, calibracion de 512.000 posiciones de token) pensada para reducir el coste de inferencia de un modelo de 30B; por otro, el checkpoint de origen incorpora una edicion direccional de eliminacion de rechazos realizada por OpenUncensored, lo que hace que el comportamiento de seguridad difiera del modelo original de Meta. La licencia declarada es Apache 2.0.

No hay informacion sobre longitud de contexto, idiomas soportados ni benchmarks publicados en los datos disponibles. El autor advierte explicitamente de que las cifras del BF16 o NVFP4 original no deben presentarse como mediciones de este checkpoint EXL3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (detalles internos no disponibles) |
| Parametros totales | 30B nominales; 9.659.111.808 parametros almacenados en los pesos cuantizados del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3) a 4,5 bits por peso en el decodificador de lenguaje; cabeza de salida a 6 bits; torre de vision a 6 bits; embeddings a 16 bits; codebook trellis `mul1` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout EXL3, requiere exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Meta que acepta entradas de imagen y texto y produce texto (pipeline `image-text-to-text`). La model card de esta cuantizacion no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni el corpus de entrenamiento del modelo original; esos datos corresponden a la ficha de Meta Muse Glimmer 1.5 30B, que no se incluye en la informacion proporcionada. Tampoco se documenta si hubo RLHF, DPO u otra fase de alineamiento en el modelo original.

Sobre el linaje: Meta Muse Glimmer 1.5 30B -> edicion de eliminacion direccional de rechazos de OpenUncensored en BF16 -> cuantizacion EXL3 de snirjhar-colab. El autor indica que no se realizo abliteration ni fine-tuning adicional durante la conversion. La cuantizacion usa ExLlamaV3 v1.7.5 (commit `030a1bd4e710207af7d1020d59dfc69eece2b337`) sobre la revision `c3dfca9ffb812d77a89ea5976565de8da79242dc` del checkpoint fuente, con Hessian escalado, regularizacion de Hessian de 0,025, escalas de salida en modo `auto`, limite de shard de 4096 MB y sin receta personalizada de tensores ni promocion HQ.

La calibracion del decodificador de lenguaje emplea 250 secuencias de 2048 tokens (512.000 posiciones) con una mezcla de 37 filas C4, 37 de codigo, 18 multilingues, 18 tecnicas, 92 de wiki, 9 de historias cortas y 39 de tokens aleatorios, con semilla 0 y sin autocalibracion. La torre de vision se cuantiza con `-vb 6` estandar, sin calibracion con imagenes, por lo que el autor advierte de que la calibracion de lenguaje no establece la calidad de vision. No hay componente MTP nativo ni asistente incluido; para decodificacion especulativa debe usarse un asistente Muse Glimmer 1.5 DFlash-2 separado. El modelo usa etiquetas think para razonamiento intermedio y un template de chat nativo con cabeceras `to=self`, `to=user` y de herramienta, con `<|eot|>` como terminador de turno y `<|eom|>` para cerrar mensajes intermedios de razonamiento o herramienta.

## Capacidades

- Generacion de texto conversacional multi-turno con template de chat nativo de Muse Glimmer.
- Entrada de imagen y texto (image-text-to-text): OCR, lectura de graficos, identificacion de formas y colores y descripcion de fotografias, segun los smoke checks del autor.
- Razonamiento con esfuerzo configurable mediante el parametro `reasoning_effort` y mensajes intermedios delimitados por etiquetas think.
- Soporte de tool calling mediante cabeceras de destinatario (`to=user`, `to=self`, destinatarios de herramienta) y cierre de mensajes de herramienta con `<|eom|>`.
- Generacion de codigo basica (se valido una funcion Python corta) y salida con estructura JSON.
- Aritmetica basica verificada en smoke checks.
- Decodificacion especulativa opcional si se empareja con un asistente Muse Glimmer 1.5 DFlash-2 externo.
- Comportamiento sin rechazos por la edicion de OpenUncensored (no es una capacidad tecnica adicional, sino un cambio de politica del checkpoint fuente).
- Capacidades multilingues: no disponible.

## Casos de uso

- Procesamiento de documentos con OCR y extraccion estructurada: el modelo acepta imagenes y texto, y en los smoke checks del autor resolvio OCR y salida con forma JSON, lo que permite usarlo en pipelines de digitalizacion de facturas o formularios con salida parseable.
- Analisis de graficos e informes: la validacion incluye lectura de graficos, por lo que es adecuado para extraer series o conclusiones de capturas de paneles y reportes en un flujo de analisis asistido.
- Asistente conversacional multimodal en local: con 4,5 bpw el checkpoint ocupa 19,3 GB, lo que permite desplegar un modelo de 30B con vision en una unica GPU de 24-32 GB mediante ExLlamaV3, sin depender de API externa.
- Generacion de codigo asistida en editor: el modelo produce funciones Python cortas y soporta tool calling, por lo que puede integrarse en un asistente de edicion que invoque herramientas locales (ejecucion de tests, lectura de ficheros) mediante las cabeceras de destinatario nativas.
- Flujos de agentes con razonamiento configurable: el parametro `reasoning_effort` y las etiquetas think permiten ajustar el coste de razonamiento por consulta en tareas de varios pasos con llamadas a herramientas.
- Clasificacion y descripcion de imagenes en lote: la torre de vision a 6 bits permite etiquetar fotografias (identificacion de fotos validada en smoke checks) en un servidor con ExLlamaV3 y procesamiento por lotes.
- Evaluacion de cuantizaciones: la receta reproducible (argumentos efectivos, hashes, log de conversion) sirve como referencia para comparar EXL3 a 4,5 bpw frente a otros bitrates convertidos desde el mismo BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los errores proxy del cuantizador son diagnosticos de conversion y no una medida independiente de perplejidad o calidad de tarea, y que las cifras de benchmarks o de tasas de rechazo del BF16/NVFP4 original no deben presentarse como mediciones de este checkpoint EXL3. Los smoke checks en GH200 (aritmetica, JSON, funcion Python corta, OCR, formas de colores, lectura de graficos, identificacion de fotos) son comprobaciones cortas, no un benchmark amplio, y no miden recuperacion en contexto largo, ejecucion real de herramientas ni velocidad en escritorio local.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 19,3 GB en disco; con overhead de contexto y buffers de ExLlamaV3 se situa aproximadamente en el rango de 20-24 GB, aunque el autor no publica una cifra medida.
- GPU recomendadas: el autor solo documenta smoke checks en GH200; no se indican recomendaciones para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: por tamano de pesos es compatible con GPUs de 24 GB (por ejemplo RTX 4090 o RTX 3090) y con GPUs de 32 GB, pero no hay medicion publicada de velocidad ni de estabilidad en esas tarjetas.
- Opciones de despliegue: ExLlamaV3 (libreria declarada, version probada 1.7.5 con Torch 2.10.0+cu128, FlashAttention 2.8.3, Tokenizers 0.22.2 y Transformers 4.57.6). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato EXL3 no es GGUF y requiere un loader compatible con exllamav3.
- Nota de tokenizer: la configuracion del tokenizer fuente usa la clase `TokenizersBackend`; el arnes de prueba cargo el JSON con `PreTrainedTokenizerFast.from_pretrained(model_dir, extra_special_tokens={})`. La validacion de vision uso Pillow 12.4.5 en un venv aislado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Muse Glimmer 1.5 30B OpenUncensored EXL3 4.5bpw) | 30B nominales; 9.659.111.808 almacenados | no disponible | safetensors EXL3, 4,5 bpw lenguaje / 6 bits vision y cabeza | apache-2.0 | Cuantizacion de snirjhar-colab sobre el BF16 de OpenUncensored |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | BF16 | no disponible en estos datos | Fuente directa de esta cuantizacion; incluye edicion de eliminacion de rechazos |
| Meta Muse Glimmer 1.5 30B | 30B | no disponible | no disponible | no disponible en estos datos | Modelo original de Meta; referencia de linaje |
| Otras cuantizaciones EXL3 de Muse Glimmer 1.5 (recetas Honkware y SharkQuant) | 30B | no disponible | EXL3 | no disponible | Mencionadas como informantes de las decisiones de precision por componente; no se usaron como pesos fuente |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento entre estas variantes; la comparativa se limita a linaje, formato y licencia.

## Limitaciones y advertencias

- El checkpoint fuente incorpora una edicion direccional de eliminacion de rechazos de OpenUncensored; el comportamiento de seguridad difiere del modelo original de Meta y no se han publicado mediciones de tasas de rechazo para esta cuantizacion.
- La cuantizacion a 4,5 bpw introduce degradacion no medida: no hay perplejidad ni benchmarks de tarea publicados, solo errores proxy de conversion y smoke checks cortos.
- La torre de vision se cuantizo a 6 bits sin calibracion con imagenes; la calidad de vision no esta establecida por la calibracion de lenguaje.
- La calibracion uso 512.000 posiciones de token con una mezcla concreta; el comportamiento en dominios alejados de esa mezcla (por ejemplo, contextos muy tecnicos o idiomas poco representados) no esta validado.
- No hay datos sobre longitud de contexto soportada ni sobre recuperacion en contexto largo.
- No hay datos sobre idiomas soportados; la mezcla de calibracion incluye 18 filas multilingues, pero no se especifica que idiomas cubre el modelo.
- El modelo no incluye componente MTP ni asistente DFlash; la decodificacion especulativa requiere descargar un asistente Muse Glimmer 1.5 DFlash-2 aparte.
- El tokenizer fuente usa una clase (`TokenizersBackend`) que puede requerir carga explicita del JSON en versiones de Transformers 4.x.
- La licencia declarada es Apache 2.0, pero la ficha no detalla las condiciones de la edicion de OpenUncensored ni de los pesos originales de Meta; conviene revisar ambas fichas antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo dia, por lo que no hay evidencia comunitaria de calidad ni de estabilidad.
- Una repeticion de la conversion en otra pila de software no garantiza pesos identicos bit a bit.
- El campo `mtp_bits` de los argumentos efectivos es un valor por defecto no usado; este objetivo no tiene componente MTP nativo.

## Enlaces

- Hugging Face: https://huggingface.co/snirjhar-colab/Muse-Glimmer-1.5-30B-OpenUncensored-EXL3-4.5bpw-H6-V6
- Modelo base (BF16): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- ExLlamaV3 (cuantizador y motor de inferencia): https://github.com/turboderp-org/exllamav3
- Ficheros de la receta en el repositorio: `quantization_config.json`, `conversion_recipe.json`, `effective_arguments.json`, `conversion_log.txt`, `environment.json`, `validation.json`, `SHA256SUMS.json`
