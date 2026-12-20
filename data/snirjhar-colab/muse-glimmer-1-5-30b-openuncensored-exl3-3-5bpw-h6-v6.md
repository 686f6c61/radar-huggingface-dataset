# snirjhar-colab/Muse-Glimmer-1.5-30B-OpenUncensored-EXL3-3.5bpw-H6-V6

## Resumen

Muse Glimmer 1.5 30B OpenUncensored EXL3 3.5 bpw H6 V6 es una cuantizacion EXL3 (ExLlamaV3) del checkpoint BF16 Muse Glimmer 1.5 30B Uncensored publicado por OpenUncensored, que a su vez deriva del Muse Glimmer 1.5 30B original de Meta. El modelo es multimodal de tipo image-text-to-text, con torre de vision, y esta pensado para inferencia conversacional en GPUs con memoria limitada gracias a su cuantizacion de 3,5 bits por peso en el bloque de lenguaje.

La relevancia de esta ficha radica en que documenta una cadena de derivacion completa y reproducible: Meta → edicion de eliminacion direccional de rechazos de OpenUncensored → cuantizacion EXL3 de snirjhar-colab. El autor proporciona los argumentos exactos del conversor, el corpus de calibracion (250 secuencias de 2048 tokens, mezcla de C4, codigo, multilingue, tecnico, wiki, relatos cortos y tokens aleatorios), las versiones de software y los hashes, lo que permite auditar el proceso.

El checkpoint ocupa 16,2 GB en el repositorio y declara 8.087.230.848 parametros en los metadatos del Hub, cifra que no concuerda con la denominacion "30B" del nombre del modelo; se recomienda consultar `quantization_config.json` para el desglose real por tensor. La licencia declarada es Apache 2.0 y la libreria de inferencia es exllamav3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (bloque de lenguaje + torre de vision); detalles internos no disponibles |
| Parametros totales | 8.087.230.848 segun metadatos del Hub (el nombre indica 30B; discrepancia no resuelta) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3,5 bits por peso (lenguaje), cabeza de salida 6 bits, torre de vision 6 bits, embeddings 16 bits, codebook trellis `mul1` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3/EXL3), shards de hasta 4096 MB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint BF16 `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` (revision `c3dfca9ffb812d77a89ea5976565de8da79242dc`), que a su vez incorpora una edicion de eliminacion direccional de rechazos sobre el Muse Glimmer 1.5 30B de Meta. El conversor empleado es ExLlamaV3 v1.7.5 (commit `030a1bd4e710207af7d1020d59dfc69eece2b337`), con cuantizacion escalada de Hessian activada, regularizacion de Hessian 0,025 y escalas de salida en modo `auto`. No se aplico promocion HQ ni receta personalizada de tensores.

La calibracion del bloque de lenguaje uso un corpus empaquetado de 250 secuencias de 2048 tokens (512.000 posiciones en total), con 37 filas de C4, 37 de codigo, 18 multilingues, 18 tecnicas, 92 de wiki, 9 de relatos cortos y 39 de tokens aleatorios, con semilla 0. No se realizo autocalibracion ni calibracion de imagenes: la conversion estandar de la torre de vision a 6 bits no preprocesa imagenes de calibracion, por lo que la calidad visual no queda avalada por la calibracion del lenguaje. Cada tasa de bits se convierte de forma independiente desde el mismo origen BF16 con pasadas de calibracion nuevas.

El autor advierte explicitamente de que los errores proxy del cuantizador son diagnosticos de conversion y no una medida independiente de perplexity o de calidad en tareas, y de que una ejecucion repetida sobre otra pila de software no garantiza pesos identicos bit a bit. El campo `mtp_bits` de los argumentos efectivos es un valor por defecto no usado: este checkpoint no tiene componente MTP nativo ni asistente incluido. Para decodificacion especulativa se requiere un asistente Muse Glimmer 1.5 DFlash-2 compatible, que es un modelo aparte.

## Capacidades

- Generacion de texto conversacional con plantilla de chat nativa de Muse Glimmer.
- Entrada de imagen y texto (pipeline `image-text-to-text`): OCR, lectura de graficos, identificacion de formas coloreadas y reconocimiento de fotos segun las comprobaciones de humo del autor.
- Razonamiento configurable mediante el parametro `reasoning_effort` de la plantilla nativa.
- Cierre de turnos con el token `<|eot|>` y manejo de cabeceras de destinatario `to=self`, `to=user` y de herramienta.
- Mensajes intermedios de razonamiento o de herramienta cerrables con `<|eom|>`.
- Soporte de formato de salida estructurado tipo JSON (verificado en smoke check).
- Generacion de codigo basica (funcion Python corta verificada en smoke check).
- Multilingue: no disponible; la calibracion incluyo un 18 % de filas multilingues, pero no se declaran idiomas soportados.
- Decodificacion especulativa: posible solo con un asistente DFlash-2 externo compatible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas o fotos del producto junto con texto y responder en conversacion multi-turno respetando la plantilla nativa y los cierres `<|eot|>`. La ventana de contexto real no esta documentada, por lo que habria que medirla antes de fijar politicas de historial.
- Procesamiento de documentos con OCR: extraccion de texto de imagenes y lectura de graficos, util para digitalizar facturas o informes escaneados en un pipeline local con ExLlamaV3.
- Asistente de codigo en local: generacion de funciones cortas y salida JSON estructurada para integrarse en scripts de automatizacion o en un pipeline de CI que valide el JSON antes de aplicarlo.
- Moderacion y generacion sin rechazos en dominios creativos: la edicion de OpenUncensored elimina rechazos direccionales, lo que resulta adecuado para ficcion, guiones o contenidos editoriales donde los filtros estandar bloquean temas legitimos; requiere politica de uso propia porque Apache 2.0 no impone restricciones de contenido.
- Analisis de imagenes en estaciones de trabajo con GPU unica: al ocupar 16,2 GB en disco con 3,5 bpw en el bloque de lenguaje, cabe en GPUs de 24 GB y permite clasificacion de fotos y lectura de graficos sin depender de API externa.
- Razonamiento con esfuerzo ajustable: el parametro `reasoning_effort` permite reducir o ampliar el razonamiento intermedio segun el coste de latencia aceptable, util en tareas de matematicas o planificacion multi-paso.
- Evaluacion de cuantizaciones: el repositorio incluye `conversion_recipe.json`, `effective_arguments.json`, `conversion_log.txt`, `environment.json` y `SHA256SUMS.json`, lo que lo convierte en un caso de estudio reproducible para comparar EXL3 3,5 bpw frente a otros bitrates del mismo origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las cifras de benchmark o de rechazo del BF16/NVFP4 original no deben presentarse como medidas de este checkpoint EXL3. Las unicas comprobaciones son smoke checks nativos en GH200: aritmetica, salida con forma JSON, una funcion Python corta, OCR de imagen, formas coloreadas, lectura de graficos e identificacion de fotos. No son un benchmark amplio de calidad ni miden tasas de rechazo, recuperacion en contexto largo, ejecucion real de herramientas ni velocidad en escritorio local.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 16,2 GB en disco; con overhead de contexto y buffers de ExLlamaV3 se puede estimar en torno a 17-20 GB, aunque no hay medicion publicada.
- GPU recomendadas: no disponible en la informacion; el autor solo reporta smoke checks en GH200.
- Cabe en GPU de consumo: por tamano de pesos, encajaria en GPUs de 24 GB (RTX 3090, RTX 4090) y en algunas de 20 GB, siempre que el contexto no sea muy largo; sin medicion confirmada.
- Opciones de despliegue: ExLlamaV3 (libreria declarada, version probada 1.7.5 con Torch 2.10.0+cu128, FlashAttention 2.8.3, Tokenizers 0.22.2 y Transformers 4.57.6). No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Carga del tokenizer: el autor indica que la configuracion del origen usa la clase `TokenizersBackend` y que su arnes con Transformers 4.x cargo el JSON explicitamente con `PreTrainedTokenizerFast.from_pretrained(model_dir, extra_special_tokens={})`.
- Validacion de vision: requiere Pillow 12.3.5 en un entorno virtual aislado por incompatibilidades con extensiones NumPy del sistema y por la API `Image.Resampling`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (EXL3 3,5 bpw) | 8.087.230.848 segun metadatos del Hub | no disponible | EXL3 3,5 bpw lenguaje / 6 bits vision y cabeza | Apache 2.0 | Hugging Face, 1 descarga, 0 likes |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | no disponible (BF16, nombre 30B) | no disponible | BF16 | no disponible en esta ficha | Hugging Face, modelo base |
| Meta Muse-Glimmer-1.5-30B | no disponible (nombre 30B) | no disponible | BF16 original | no disponible en esta ficha | Hugging Face, modelo original |
| Recetas Honkware y SharkQuant Glimmer | no disponible | no disponible | cuantizaciones de componentes | no disponible | mencionadas como referencia de receta |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada; la comparativa se limita a la relacion de linaje y a las tasas de bits declaradas.

## Limitaciones y advertencias

- Discrepancia de tamano: los metadatos del Hub declaran 8.087.230.848 parametros mientras el nombre indica 30B; hay que verificar el desglose real en `quantization_config.json` antes de planificar memoria.
- La cuantizacion a 3,5 bpw introduce perdida de precision frente al BF16 de origen; no hay medicion publicada de perplexity ni de calidad en tareas para este checkpoint.
- La torre de vision se convirtio a 6 bits sin calibracion de imagenes, por lo que la calidad visual no esta respaldada por la calibracion del lenguaje.
- El modelo incorpora una edicion de eliminacion direccional de rechazos de OpenUncensored; puede producir contenido que otros modelos rechazarian. La licencia Apache 2.0 no restringe el uso, por lo que la responsabilidad de politica de contenido recae en el desplegador.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los smoke checks no lo evaluan.
- Longitud de contexto no documentada: no se debe asumir una ventana concreta sin medirla.
- Idiomas soportados no declarados.
- La decodificacion especulativa exige un asistente DFlash-2 externo compatible; no esta incluido.
- El campo `mtp_bits` es un valor por defecto sin efecto; no hay componente MTP nativo.
- Los errores proxy del cuantizador son diagnosticos de conversion, no una evaluacion de calidad.
- Reproducibilidad: una ejecucion del conversor en otra pila de software no garantiza pesos identicos bit a bit.
- El repositorio tiene 1 descarga y 0 likes; no hay evidencia comunitaria de uso en produccion.
- La model card cita un asistente "Hermes" en una seccion truncada; no hay informacion suficiente para evaluar esa integracion.

## Enlaces

- Hugging Face: https://huggingface.co/snirjhar-colab/Muse-Glimmer-1.5-30B-OpenUncensored-EXL3-3.5bpw-H6-V6
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- ExLlamaV3 (repositorio del cuantizador y motor de inferencia): https://github.com/turboderp-org/exllamav3
