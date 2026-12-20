# snirjhar-colab/Muse-Glimmer-1.5-30B-OpenUncensored-EXL3-3.0bpw-H6-V6

## Resumen

Muse Glimmer 1.5 30B OpenUncensored EXL3 3.0 bpw H6 V6 es una cuantizacion de 3 bits por peso (bpw) en formato EXL3 (ExLlamaV3) del checkpoint BF16 Muse Glimmer 1.5 30B Uncensored, publicado por el usuario snirjhar-colab. El modelo original procede de Meta (Muse Glimmer 1.5 30B) y fue editado por OpenUncensored para eliminar los mecanismos de rechazo direccional (refusal-removal); esta version no aplica abliteracion ni fine-tuning adicional, solo cuantizacion. El pipeline declarado es image-text-to-text, es decir, un modelo multimodal con torre de vision.

La relevancia practica de esta ficha es de tipo operativo: permite ejecutar un modelo de 30B con vision en GPUs de consumo o de gama media reduciendo el peso a ~14,6 GB en disco, con cabezal de salida y torre de vision a 6 bits y embeddings a 16 bits. La cuantizacion se genero con ExLlamaV3 v1.7.5 sobre una revision fijada del checkpoint fuente y con un corpus de calibracion propio de 512.000 posiciones de token.

No obstante, la informacion disponible es escasa: no hay datos de benchmarks, ni idiomas declarados, ni evaluaciones de tasa de rechazo o de calidad en contexto largo. Las comprobaciones publicadas son smoke tests cortos en GH200 (aritmetica, JSON, una funcion Python, OCR, lectura de graficos e identificacion de fotos), no una evaluacion amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision; detalles internos no disponibles |
| Parametros totales | 30B nominales (nombre del modelo); 7.300.864.384 parametros reportados en metadatos del Hub para los pesos almacenados |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 3.0 bpw objetivo en el modulo de lenguaje; cabezal de salida 6 bits; torre de vision 6 bits; embeddings 16 bits; codebook trellis `mul1` |
| Idiomas soportados | no disponible (el corpus de calibracion incluye 18 filas multilingues de 250 x 2048 tokens, pero no se declara lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con configuracion EXL3 (libreria exllamav3) |
| Tamano del repositorio | 14,6 GB (shards de 4096 MB) |
| Modelo base | OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (revision `c3dfca9ffb812d77a89ea5976565de8da79242dc`) |
| Cuantizador | ExLlamaV3 v1.7.5 (`030a1bd4e710207af7d1020d59dfc69eece2b337`) |
| Calibracion | 250 x 2048 tokens (512.000 posiciones): 37 C4, 37 code, 18 multilingual, 18 technical, 92 wiki, 9 tiny-story, 39 random-token; seed 0 |
| Hessian | Escalado activado, regularizacion 0.025 |
| Descargas / likes | 2 / 0 |

## Arquitectura y entrenamiento

La ficha describe un modelo de la familia Muse Glimmer 1.5 de Meta, en su variante de 30B con capacidad de vision y salida de texto (image-text-to-text). No se proporcionan detalles sobre el numero de capas, dimensiones ocultas, tipo de atencion, funcion de activacion ni sobre el dataset de preentrenamiento, el numero de tokens vistos o si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documenta la arquitectura interna de la torre de vision.

Lo que si esta documentado es el proceso de cuantizacion, que constituye la innovacion tecnica de este repositorio. Se parte del checkpoint BF16 de OpenUncensored (que a su vez aplica una edicion de eliminacion de rechazo direccional sobre el modelo de Meta) y se convierte de forma independiente con ExLlamaV3 a 3.0 bpw en el modulo de lenguaje, 6 bits en el cabezal de salida y en la torre de vision, y 16 bits en los embeddings de token. Se usa codebook trellis `mul1`, escalado de Hessian con regularizacion 0.025 y escalas de salida en modo `auto`. La calibracion del modulo de lenguaje emplea un corpus mixto empaquetado de 250 secuencias de 2048 tokens (512.000 posiciones), con mezcla de C4, codigo, multilingue, tecnico, wiki, relatos cortos y tokens aleatorios. No se realizo calibracion de imagenes ni autocalibracion, por lo que la calidad de la torre de vision a 6 bits no esta validada especificamente.

El autor advierte explicitamente de que el objetivo de 3.0 bpw es la tasa del cuantizador de lenguaje y no la precision media de todos los componentes almacenados: cabezal, vision, embeddings, normas y metadatos tienen sus propios costes. Tambien indica que la cuantizacion de vision estandar con `-vb 6` no usa calibracion de imagenes. Para decodificacion especulativa se requiere un asistente Muse Glimmer 1.5 DFlash-2 separado, no incluido en estos pesos; el campo `mtp_bits` de los argumentos efectivos es un valor por defecto no utilizado y este checkpoint no tiene componente MTP nativo.

## Capacidades

- Generacion de texto conversacional con plantilla de chat nativa de Muse Glimmer y control del parametro `reasoning_effort`.
- Procesamiento de imagen y texto (image-text-to-text): OCR, identificacion de objetos y lectura de graficos, segun los smoke tests publicados.
- Razonamiento aritmetico y generacion de codigo basico (se valido una funcion Python corta).
- Salida con formato estructurado, incluido JSON.
- Soporte de encabezados de destinatario `to=self`, `to=user` y de herramienta, lo que habilita tool calling y mensajes intermedios de razonamiento o herramienta cerrados con `<|eom|>`.
- Terminacion de turno mediante `<|eot|>`.
- Capacidad multilingue no declarada formalmente; solo consta que el corpus de calibracion incluye filas multilingues.
- Modo de razonamiento configurable mediante `reasoning_effort` (etiquetas think gestionadas por la plantilla nativa).
- Decodificacion especulativa posible con un asistente DFlash-2 compatible, no incluido.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagen y texto en la misma conversacion, por lo que puede gestionar consultas con capturas de pantalla, fotos de productos o documentos escaneados. La ventana de contexto no esta documentada, asi que habria que medirla antes de disenar flujos multi-turno largos.
- Extraccion de datos de documentos: OCR y salida JSON validada en smoke tests permiten construir pipelines de extraccion de campos desde facturas, formularios o graficos, con el modelo como primer eslabon y un validador de esquema detras.
- Asistente de codigo ligero en local: la generacion de funciones Python cortas y la salida JSON lo hacen util para autocompletado o generacion de scripts en entornos sin acceso a API externa, siempre con revision humana.
- Agentes con tool calling: los encabezados `to=user` y de herramienta permiten integrar el modelo en un bucle de agente que llame a funciones locales; el smoke test no valido ejecucion real de herramientas, por lo que requiere pruebas propias.
- Analisis de graficos e informes: lectura de charts e identificacion de fotos sirven para resumir paneles de datos o clasificar imagenes en flujos internos, con la cautela de que la torre de vision se cuantizo a 6 bits sin calibracion de imagenes.
- Despliegue en estacion de trabajo con GPU de consumo: al ocupar ~14,6 GB en disco y 3 bpw en el modulo de lenguaje, cabe en GPUs de 24 GB y permite prototipado local de un modelo de 30B con vision sin infraestructura de servidor.
- Investigacion sobre edicion de rechazo: al proceder de un checkpoint con refusal-removal direccional, es util para estudiar el efecto de la cuantizacion de 3 bits sobre comportamientos de rechazo, aunque el autor no publica tasas de rechazo de este checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor indica explicitamente que las cifras de benchmarks o de rechazo del BF16 o del NVFP4 upstream no deben presentarse como mediciones de este checkpoint EXL3. Las unicas comprobaciones publicadas son smoke tests en GH200: aritmetica, salida con forma JSON, una funcion Python corta, OCR, formas de colores, lectura de graficos e identificacion de fotos. No hay mediciones de recuperacion en contexto largo, ejecucion de herramientas en vivo, velocidad en escritorio local ni tasas de rechazo. Los errores proxy del cuantizador son diagnosticos de conversion, no una evaluacion de perplexidad o de calidad de tarea.

## Requisitos de hardware

- VRAM estimada: aproximadamente 14,6 GB solo para pesos; con overhead de contexto y buffers de inferencia, el consumo real sera mayor y no esta medido en la informacion disponible.
- GPU recomendadas: el autor valido en GH200; no se publican requisitos minimos ni pruebas en otras GPU.
- GPU de consumo: por tamano de pesos, encaja teoricamente en tarjetas de 24 GB (por ejemplo RTX 4090) y en algunas de 16 GB con margen ajustado, pero no hay validacion publicada en esas tarjetas.
- Opciones de despliegue: exclusivamente ExLlamaV3 (libreria `exllamav3`); no se mencionan vLLM, llama.cpp, Ollama ni TGI. El stack probado es ExLlamaV3 1.7.5, Torch 2.10.0+cu128, FlashAttention 2.8.3, Tokenizers 0.22.2 y Transformers 4.57.6.
- Nota de tokenizer: la configuracion del tokenizer fuente usa la clase `TokenizersBackend`; el arnes de prueba de Transformers 4.x cargo el JSON con `PreTrainedTokenizerFast.from_pretrained(model_dir, extra_special_tokens={})`.
- Vision: la validacion de imagenes uso Pillow 12.3.0 en un venv aislado por incompatibilidades con extensiones NumPy del sistema.
- Latencia y throughput: no disponibles; el autor aclara que no se midio velocidad en escritorio local.
- Decodificacion especulativa: requiere un asistente Muse Glimmer 1.5 DFlash-2 compatible, que es un modelo separado no incluido.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este checkpoint ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Muse Glimmer 1.5 30B OpenUncensored EXL3 3.0 bpw) | 30B nominales; 7.300.864.384 en metadatos | no disponible | EXL3 3.0 bpw, vision 6 bits, head 6 bits | apache-2.0 | Hugging Face, 2 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B nominales | no disponible | BF16 | no disponible | Hugging Face (fuente directa) |
| Meta Muse Glimmer 1.5 30B | 30B nominales | no disponible | BF16 / NVFP4 (mencionados) | no disponible | Hugging Face (original) |
| Muse Glimmer 1.5 DFlash-2 assistant | no disponible | no disponible | no disponible | no disponible | separado, no incluido |

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay MMLU, HumanEval, GSM8K ni evaluaciones de vision publicadas para este checkpoint; las cifras del modelo BF16 o NVFP4 no son trasladables.
- La cuantizacion a 3 bpw degrada la precision respecto al BF16; el autor no publica perplexidad ni comparacion de calidad.
- La torre de vision se cuantizo a 6 bits sin calibracion de imagenes, por lo que la calidad multimodal no esta establecida.
- El modelo deriva de una edicion de refusal-removal (OpenUncensored); no se documentan tasas de rechazo ni evaluaciones de seguridad de este checkpoint, y el comportamiento puede diferir del modelo original de Meta.
- Licencia apache-2.0 declarada en el repositorio; conviene verificar las condiciones del modelo base de Meta antes de uso comercial, ya que la informacion disponible no detalla la licencia del original.
- Idioma y contexto no declarados: no se puede asumir soporte multilingue amplio ni una ventana de contexto concreta.
- Dependencia estricta de ExLlamaV3: no hay pesos GGUF ni safetensors estandar utilizables por otros motores de inferencia.
- Requiere preservar la plantilla de chat nativa y manejar correctamente `<|eot|>`, `<|eom|>` y los encabezados de destinatario; un manejo incorrecto rompe el formato de turnos y herramientas.
- La decodificacion especulativa no funciona sin el asistente DFlash-2 separado; este checkpoint no tiene componente MTP nativo.
- Reproducibilidad: el autor advierte de que una ejecucion repetida en otro stack de software no garantiza pesos identicos bit a bit.
- Riesgo de alucinacion no evaluado; los smoke tests son demasiado cortos para caracterizarlo.
- El repositorio tiene 2 descargas y 0 likes, sin evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/snirjhar-colab/Muse-Glimmer-1.5-30B-OpenUncensored-EXL3-3.0bpw-H6-V6
- Modelo base (OpenUncensored BF16): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- ExLlamaV3 (repositorio del cuantizador y motor de inferencia): https://github.com/turboderp-org/exllamav3
- Artefactos de reproducibilidad citados en la model card: `quantization_config.json`, `conversion_recipe.json`, `effective_arguments.json`, `conversion_log.txt`, `environment.json`, `validation.json`, `SHA256SUMS.json` (en el repositorio de Hugging Face)
