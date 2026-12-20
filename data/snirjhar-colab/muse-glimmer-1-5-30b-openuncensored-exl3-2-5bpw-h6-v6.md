# snirjhar-colab/Muse-Glimmer-1.5-30B-OpenUncensored-EXL3-2.5bpw-H6-V6

## Resumen

Muse Glimmer 1.5 30B OpenUncensored EXL3 2.5 bpw H6 V6 es una cuantizacion EXL3 (ExLlamaV3) del checkpoint BF16 sin censura de OpenUncensored, que a su vez deriva del modelo multimodal Muse Glimmer 1.5 30B de Meta. El repositorio, publicado por snirjhar-colab, no aporta entrenamiento ni edicion adicional: solo convierte los pesos a un formato de baja precision (objetivo de 2,5 bits por peso en el modulo de lenguaje) para reducir el espacio de almacenamiento y facilitar la inferencia en GPU.

El modelo es de tipo image-text-to-text (vision-lenguaje), con torre de vision cuantizada a 6 bits, cabeza de salida a 6 bits y embeddings a 16 bits. El repositorio ocupa 13,1 GB y declara 6.514.497.920 parametros en los metadatos del Hub, cifra que corresponde a los tensores almacenados tras la cuantizacion y no al modelo original de 30B. La licencia es Apache 2.0.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de la familia Muse Glimmer en hardware mas modesto que el BF16 original, manteniendo la plantilla de chat nativa, el soporte de razonamiento con `reasoning_effort` y la decodificacion especulativa mediante un asistente DFlash-2 separado. Es un checkpoint orientado a usuarios que necesitan inferencia local o de baja VRAM con ExLlamaV3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text de la familia Muse Glimmer; arquitectura interna no detallada en la informacion) |
| Parametros totales | 6.514.497.920 (pesos almacenados tras cuantizacion; el modelo base se denomina 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 2,5 bits por peso (lenguaje), 6 bits (cabeza de salida y torre de vision), 16 bits (embeddings de tokens), codebook trellis `mul1` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3), libreria `exllamav3` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original (tipo de transformer, atencion, capas, etc.). Se sabe que es un modelo multimodal de entrada imagen-texto y salida texto, con una torre de vision separada que en esta cuantizacion se almacena a 6 bits. El modelo base es Muse Glimmer 1.5 30B de Meta, sobre el que OpenUncensored aplico una edicion direccional de eliminacion de rechazos (refusal-removal) para producir su checkpoint BF16 sin censura.

La cuantizacion se realizo con ExLlamaV3 v1.7.5 a partir de la revision `c3dfca9ffb812d77a89ea5976565de8da79242dc` del checkpoint BF16 de OpenUncensored. La calibracion de lenguaje uso un corpus mixto de 250 secuencias de 2048 tokens (512.000 posiciones), compuesto por 37 filas C4, 37 de codigo, 18 multilingues, 18 tecnicas, 92 de wiki, 9 de historias cortas y 39 de tokens aleatorios, con semilla 0. Se activo el Hessian escalado con regularizacion 0,025 y escalas de salida en modo `auto`. No se realizo calibracion de imagenes para la torre de vision, por lo que la calidad visual no esta calibrada especificamente. El limite de shard fue de 4096 MB.

El repositorio incluye artefactos de reproducibilidad: `conversion_recipe.json`, `effective_arguments.json`, `conversion_log.txt`, `environment.json`, `validation.json` y `SHA256SUMS.json`. El stack probado fue ExLlamaV3 1.7.5, Torch 2.10.0+cu128, FlashAttention 2.8.3, Tokenizers 0.22.2 y Transformers 4.57.6. Para vision se uso Pillow 12.2.5 en un entorno aislado.

## Capacidades

- Generacion de texto conversacional multimodal (image-text-to-text): acepta imagenes y texto como entrada.
- Razonamiento con esfuerzo configurable mediante el parametro `reasoning_effort` en la plantilla de chat nativa.
- Soporte de tool calling y function calling mediante cabeceras de destinatario `to=self`, `to=user` y de herramienta.
- Cierre de turnos con `<|eot|>` y cierre de mensajes intermedios de razonamiento o herramienta con `<|eom|>`.
- Capacidades de vision verificadas en smoke checks: OCR de imagenes, identificacion de formas coloreadas, lectura de graficos e identificacion de fotos.
- Generacion de codigo basica (funcion Python corta verificada en smoke check).
- Salida en formato JSON (verificada en smoke check).
- Aritmetica basica (verificada en smoke check).
- Decodificacion especulativa compatible con un asistente Muse Glimmer 1.5 DFlash-2 separado (no incluido en estos pesos).
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Asistente multimodal local en GPU de consumo: al estar cuantizado a 2,5 bpw en el modulo de lenguaje, el checkpoint de 13,1 GB puede cargarse con ExLlamaV3 en GPUs con VRAM limitada, permitiendo conversaciones con imagenes sin depender de servicios en la nube.
- Procesamiento de documentos con OCR: el modelo puede extraer texto de imagenes y responder preguntas sobre el contenido, util para digitalizacion de facturas, formularios o capturas de pantalla en pipelines internos.
- Analisis de graficos y visualizaciones: los smoke checks confirman lectura de graficos, lo que permite integrarlo en flujos de generacion de informes donde se suben figuras y se pide una interpretacion textual.
- Generacion de codigo asistida en entornos locales: con soporte de tool calling y salida JSON, puede integrarse en editores o scripts que ejecutan funciones y devuelven resultados estructurados.
- Agentes conversacionales multi-turno con herramientas: las cabeceras `to=self`, `to=user` y de herramienta permiten construir agentes que alternan razonamiento, llamadas a funciones y respuestas al usuario, cerrando mensajes intermedios con `<|eom|>`.
- Clasificacion e identificacion de imagenes en flujos de moderacion o catalogacion: la capacidad de identificar fotos y formas coloreadas sirve para etiquetado preliminar de imagenes en lotes.
- Experimentacion con modelos sin censura: al derivar de un checkpoint con edicion direccional de refusal-removal, es adecuado para investigacion sobre comportamiento de rechazo y evaluacion de sesgos, siempre con las advertencias legales correspondientes.
- Inferencia acelerada con decodificacion especulativa: combinado con el asistente DFlash-2, reduce la latencia en generaciones largas en entornos ExLlamaV3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las cifras de benchmarks o rechazo del BF16/NVFP4 upstream no deben presentarse como mediciones de este checkpoint EXL3, y que los smoke checks realizados (aritmetica, JSON, funcion Python, OCR, formas coloreadas, lectura de graficos, identificacion de fotos) no constituyen un benchmark amplio de calidad ni miden tasas de rechazo, recuperacion en contexto largo, ejecucion de herramientas en vivo ni velocidad en escritorio local.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 13,1 GB en disco; la VRAM necesaria para inferencia sera algo superior por el cache KV y overhead de ExLlamaV3, aunque no se proporciona una cifra exacta.
- GPU recomendadas: no se especifican modelos concretos; los smoke checks se realizaron en una GH200.
- GPU de consumo: el tamano de 13,1 GB sugiere que puede caber en GPUs de 16 GB o superiores (por ejemplo, RTX 4080/4090 o A4000), aunque no se confirma en la informacion.
- Opciones de despliegue: ExLlamaV3 (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato EXL3 es especifico de ExLlamaV3.
- Latencia y throughput: no disponibles. La model card advierte que no se midio la velocidad en escritorio local.
- Decodificacion especulativa: requiere un asistente Muse Glimmer 1.5 DFlash-2 compatible, que es un modelo separado no incluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este checkpoint (EXL3 2.5 bpw) | 6.514.497.920 almacenados (base 30B) | no disponible | Apache 2.0 | safetensors EXL3 | Cuantizacion de OpenUncensored BF16; vision a 6 bits |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B (BF16) | no disponible | no disponible | BF16 | Fuente directa de esta cuantizacion; edicion de refusal-removal |
| Meta Muse Glimmer 1.5 30B | 30B | no disponible | no disponible | no disponible | Modelo original de Meta |
| Muse Glimmer 1.5 DFlash-2 assistant | no disponible | no disponible | no disponible | no disponible | Asistente para decodificacion especulativa, separado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado de un checkpoint "uncensored" con edicion direccional de refusal-removal: puede generar contenido que otros modelos rechazan; el usuario asume la responsabilidad legal y etica de su uso.
- La cuantizacion a 2,5 bpw introduce perdida de precision respecto al BF16; los errores proxy del cuantizador son diagnosticos de conversion, no benchmarks de calidad.
- La torre de vision se cuantizo a 6 bits sin calibracion de imagenes, por lo que la calidad visual no esta garantizada ni evaluada en profundidad.
- Los smoke checks realizados son pruebas cortas y no miden tasas de rechazo, recuperacion en contexto largo, ejecucion de herramientas en vivo ni velocidad local.
- No se dispone de informacion sobre longitud de contexto, idiomas soportados ni sesgos conocidos.
- La tokenizacion requiere atencion: la configuracion del tokenizer usa la clase `TokenizersBackend` y el harness de Transformers 4.x cargo el JSON explicitamente con `PreTrainedTokenizerFast.from_pretrained(model_dir, extra_special_tokens={})`; no se editaron la plantilla de chat ni el vocabulario.
- Es necesario preservar la plantilla de chat nativa y gestionar correctamente `<|eot|>`, `<|eom|>` y las cabeceras de destinatario para tool calling.
- El campo `mtp_bits` de los argumentos efectivos es un valor por defecto no usado; este checkpoint no tiene componente MTP nativo ni asistente incluido.
- Una ejecucion repetida en otro stack de software no garantiza pesos identicos bit a bit.
- La licencia Apache 2.0 aplica al repositorio de cuantizacion; deben revisarse las condiciones de los modelos base de Meta y OpenUncensored antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/snirjhar-colab/Muse-Glimmer-1.5-30B-OpenUncensored-EXL3-2.5bpw-H6-V6
- Modelo base (OpenUncensored BF16): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- ExLlamaV3 (repositorio del cuantizador y motor de inferencia): https://github.com/turboderp-org/exllamav3
