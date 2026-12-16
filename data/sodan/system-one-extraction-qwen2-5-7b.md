# sodan/system-one-extraction-qwen2.5-7b

## Resumen

`sodan/system-one-extraction-qwen2.5-7b` es un ajuste fino mediante LoRA de `Qwen/Qwen2.5-7B-Instruct` orientado a la extraccion de datos estructurados: el modelo recibe un contexto y un esquema JSON y devuelve un unico objeto JSON minificado, sin prosa ni bloques de codigo. Lo publica el usuario `sodan` en Hugging Face como participante del System One Extraction Challenge, una competicion centrada en la extraccion de registros estructurados a partir de texto.

El checkpoint deriva de un modelo denso de 7.615.616.512 parametros (7,6B) con arquitectura Transformer Qwen2, ajustado con LoRA de rango 16 sobre las siete proyecciones y fusionado a bf16 para su distribucion en safetensors. El repositorio ocupa 15,2 GB y se carga con `transformers` estandar, sin necesidad de `trust_remote_code` ni de configuracion de cuantizacion.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un pipeline de extraccion schema-constrained con un modelo abierto de licencia Apache 2.0, y documenta de forma transparente que, en el unico conjunto de evaluacion disponible (30 registros de hilos de correo), no supera a su modelo base. Es un caso de estudio util sobre como evaluar y reportar honestamente un fine-tune de extraccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (familia Qwen2.5) |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens de longitud maxima de secuencia durante el entrenamiento |
| Tipos de cuantizacion | no disponible en el repositorio (pesos en bf16; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | ingles unicamente (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en bf16, fragmentados en shards de 4 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-7B-Instruct`, un Transformer denso de 7,6B parametros con atencion causal estandar, y aplica un ajuste fino LoRA con rango 16, alpha 32, dropout 0,05 sobre las siete proyecciones de atencion y MLP. El adaptador se fusiona en los pesos base y se exporta en bf16, de modo que la inferencia no requiere cargar adaptadores ni librerias adicionales.

Los datos de entrenamiento son registros sinteticos de extraccion escritos en el formato del esquema SOB; la model card indica explicitamente que no se usaron registros SOB reales para entrenar este checkpoint. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El ajuste se realizo antes de que se confirmaran las cadenas exactas de prompt del reto, por lo que el formato esperado se aproxima al del evaluador pero no es identico byte a byte.

El repositorio incluye `chat_template.jinja`, identico byte a byte a la plantilla de `tokenizer_config.json`, y un `generation_config.json` que fija `eos_token_id` al token de fin de turno del chat (`<|im_end|>`, id 151645), `max_new_tokens` a 2048 y `do_sample` a `false`, de forma que una llamada a `model.generate()` sin argumentos produce una respuesta determinista que se detiene al cerrar el turno del asistente. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto con salida restringida a un unico objeto JSON minificado, sin prosa ni vallas de codigo.
- Extraccion de campos conforme a un esquema JSON proporcionado en el prompt (schema-constrained extraction).
- Modo conversacional mediante plantilla de chat con roles system, user y assistant.
- Generacion determinista por defecto (`do_sample=false`), adecuada para tareas de extraccion donde la reproducibilidad importa.
- Procesamiento de entradas de hasta 8192 tokens.
- No soporta vision ni audio: consume texto OCR y transcripciones, no imagenes ni audio.
- No se documenta soporte de tool calling, function calling, modo de razonamiento extendido ni capacidades de agentes multi-paso.
- Capacidad multilingue no disponible: la model card declara ingles unicamente.

## Casos de uso

- Extraccion de entidades y campos desde hilos de correo: el modelo recibe el texto del hilo y un esquema JSON y devuelve un objeto con los campos solicitados, util para poblar bases de datos o CRMs a partir de bandejas de entrada.
- Procesamiento de documentos con OCR: al consumir texto OCR, puede extraer campos estructurados de facturas, contratos o formularios digitalizados una vez aplicado el OCR aguas arriba.
- Normalizacion de transcripciones: a partir de transcripciones de reuniones o llamadas, genera registros JSON con acuerdos, participantes o acciones, siempre que la transcripcion se suministre como texto.
- Pipelines de ingesta de datos: integrado en un ETL que llame al modelo por lotes y valide la salida con un parser JSON, con reintento o descarte cuando el parseo falle.
- Generacion de datasets sinteticos etiquetados: el modelo puede producir registros estructurados a partir de contextos de ejemplo para construir conjuntos de entrenamiento o evaluacion de otros extractores.
- Evaluacion comparativa de fine-tunes: sirve como linea base reproducible en experimentos sobre extraccion schema-constrained, dado que la model card publica tasas de parseo y precision de valores frente al modelo base.
- Prototipado de asistentes de consulta estructurada: en un chat con system prompt que exija JSON, puede responder preguntas sobre un contexto devolviendo la respuesta en un esquema fijo para consumo programatico.

## Benchmarks y rendimiento

Los unicos datos publicados son los registrados durante el entrenamiento del adaptador, medidos antes del trabajo posterior de formato de prompt, sobre un split de practica de 30 registros de hilos de correo. La precision de valores se define como coincidencia exacta a nivel de hoja.

| Split | Registros | Tasa de parseo JSON | Precision de valores | Respuesta perfecta |
|---|---|---|---|---|
| Practice set, solo hilos de correo | 30 | 0,500 | 0,245 | 0,033 |
| Qwen2.5-7B-Instruct base (mismos 30 registros) | 30 | 0,567 | 0,263 | no disponible |

La model card advierte que la diferencia entre 0,245 y 0,263 esta dentro del ruido para un conjunto de ese tamano y que este checkpoint no supera a su modelo base en el split de practica. No hay resultados publicados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB de pesos mas el overhead de activaciones y cache KV, en torno a 16-18 GB para secuencias moderadas; con cuantizacion de 8 bits baja a unos 8-9 GB y con 4 bits a unos 5-6 GB, aunque el repositorio no publica checkpoints cuantizados.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para bf16 con contexto largo; una RTX 4090 de 24 GB es suficiente para bf16 con secuencias cortas y para cuantizacion en 8 o 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con margen ajustado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: `transformers` (metodo documentado en la model card), vLLM (soportado segun la model card), y en principio llama.cpp, Ollama o TGI tras convertir los pesos a GGUF o al formato del servidor, aunque estos ultimos no estan documentados por el autor. El tag `text-generation-inference` y `endpoints_compatible` figura en los metadatos del Hub.
- Latencia y throughput: no disponibles. La generacion por defecto es determinista con `max_new_tokens=2048`, lo que acota el coste maximo por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sodan/system-one-extraction-qwen2.5-7b | 7,6B | 8192 tokens (entrenamiento) | Fine-tune LoRA para extraccion JSON schema-constrained | Apache 2.0 | Hugging Face, 138 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32768 tokens (modelo base de la familia Qwen2.5) | Instrucciones generales, sin especializacion en extraccion | Apache 2.0 | Hugging Face |
| Modelos de extraccion JSON de la familia Qwen2.5 ajustados por terceros | 7B tipicamente | variable | Fine-tunes comunitarios para salida estructurada | variable | Hugging Face |

La comparacion directa disponible es con su propio modelo base: en los 30 registros de practica, el fine-tune obtiene 0,500 de parseo JSON y 0,245 de precision de valores frente a 0,567 y 0,263 del base, es decir, no mejora al base en esa medicion. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint se entreno antes de confirmar las cadenas exactas de prompt del reto, por lo que espera un formato de prompt cercano pero no identico al que envia el evaluador; esto puede degradar el rendimiento en produccion si no se replica el formato de entrenamiento.
- El unico dato held-out es el split de practica de 30 registros, insuficiente para conclusiones estadisticas solidas; la propia model card reconoce que la diferencia con el modelo base esta dentro del ruido.
- Solo ingles y solo texto: no procesa imagenes ni audio, y no se garantiza comportamiento en otros idiomas.
- Las entradas de mas de 8192 tokens se truncan en el runner, no en los pesos; los registros largos pueden perder informacion relevante.
- Riesgo de alucinacion en campos del esquema: la extraccion puede rellenar valores plausibles pero incorrectos, y la tasa de respuesta perfecta medida es de 0,033, muy baja.
- La tasa de parseo JSON de 0,500 implica que la mitad de las salidas no son JSON valido en el split medido; cualquier uso en produccion requiere validacion y reintentos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del reto y del modelo base Qwen2.5-7B-Instruct, tambien Apache 2.0.
- El modelo no documenta soporte de tool calling ni de agentes; no debe asumirse su funcionamiento en flujos que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sodan/system-one-extraction-qwen2.5-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este checkpoint.
