# nulliaukamk/nullabby1.5-uncensored-nullcode

## Resumen

nullabby1.5-uncensored-nullcode es un ajuste fino (finetune) publicado por el usuario nulliaukamk sobre su propio modelo nullabby1.5-uncensored, que a su vez se etiqueta con la arquitectura qwen3_5. El modelo se distribuye en formato safetensors con pesos de 9.409.813.744 parametros (aproximadamente 9,4 mil millones) y un repositorio de 18,8 GB, lo que sugiere pesos en precision bf16/fp16 sin cuantizar.

La model card es extremadamente escasa: se limita a indicar que es un "Uploaded finetuned model" entrenado con Unsloth y la libreria TRL de Hugging Face, con licencia Apache 2.0 e idioma declarado ingles. El pipeline declarado es image-text-to-text, aunque las etiquetas incluyen tambien text-generation-inference y conversational, lo que apunta a un modelo multimodal o a una configuracion heredada del modelo base.

Por su naturaleza de ajuste fino comunitario con pocas descargas (57 en el momento de la consulta) y sin documentacion tecnica publicada, debe tratarse como un modelo experimental. Su interes radica en explorar el comportamiento de un finetune "uncensored" orientado a codigo sobre una base de ~9,4B, pero carece de benchmarks, detalles de dataset y garantias de calidad verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, segun etiqueta del autor; detalles no disponibles) |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo (pesos safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se etiqueta como qwen3_5, lo que sugiere una arquitectura transformer derivada de la familia Qwen 3.5, pero la model card no aporta ningun detalle sobre numero de capas, dimensiones ocultas, mecanismo de atencion ni configuracion de cabezas. El pipeline image-text-to-text indica que la configuracion puede incluir un encoder visual, aunque no se confirma ni se documenta.

El entrenamiento se realizo con Unsloth y TRL, segun declara el autor, lo que implica un ajuste fino supervisado (SFT) tipico de flujos LoRA/QLoRA acelerados. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO, ni el proceso de filtrado de datos. El nombre "uncensored-nullcode" sugiere un enfasis en reducir rechazos del modelo y en tareas de codigo, pero no hay evidencia documentada de como se logro.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base nullabby1.5-uncensored.
- Orientacion a tareas de codigo por el sufijo "nullcode", sin benchmarks que lo respalden.
- Posible soporte multimodal imagen-texto segun el pipeline declarado (image-text-to-text), no verificado.
- Comportamiento "uncensored": menor tendencia a rechazar peticiones, segun la denominacion del autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles declarado.
- Modo thinking, vision o audio: no documentado.

## Casos de uso

- Prototipado de asistentes de codigo en ingles: el modelo puede generar snippets y explicaciones en un entorno de desarrollo, aprovechando su ajuste orientado a codigo, aunque requiere validacion manual por la ausencia de benchmarks.
- Experimentacion con modelos "uncensored": util para investigadores que estudian el efecto de reducir rechazos en la generacion, comparando respuestas frente al modelo base.
- Fine-tuning posterior: al estar en safetensors y licencia Apache 2.0, sirve como punto de partida para ajustes propios con Unsloth o TRL en tareas especificas.
- Generacion de texto creativo sin filtros estrictos: para proyectos donde se necesita menor tasa de rechazo en dominios como ficcion o guiones, con revision editorial posterior.
- Evaluacion de pipelines multimodales: si se confirma el soporte image-text-to-text, podria probarse en tareas de descripcion de imagenes o VQA en ingles dentro de entornos de laboratorio.
- Base para comparativas de finetunes comunitarios: util en estudios que miden la degradacion o mejora de un finetune respecto a su modelo base en tareas de codigo y conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 18,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion 8 bits: ~9,4 GB de pesos, con margen para cache; viable en GPUs de 16 GB.
- VRAM estimada en cuantizacion 4 bits: ~4,7-5 GB de pesos; viable en GPUs de 8-12 GB, aunque no se publican GGUF oficiales.
- GPUs recomendadas: A100 40/80 GB o H100 para inferencia en precision completa y lotes grandes; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 para 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16 y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: transformers (declarado), text-generation-inference (etiqueta), vLLM y llama.cpp/Ollama solo si se generan cuantizaciones propias, ya que el repo no las incluye.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nullabby1.5-uncensored-nullcode | ~9,4B | no disponible | apache-2.0 | Hugging Face (57 descargas) | Finetune comunitario sin benchmarks |
| nullabby1.5-uncensored (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo base del que deriva |
| Qwen2.5-7B-Instruct | ~7,6B | 32.768 tokens (ampliable) | apache-2.0 | Amplia, con GGUF y AWQ | Referencia de la familia Qwen con benchmarks publicos |
| Llama-3.1-8B-Instruct | ~8B | 128.000 tokens | Llama 3.1 Community License | Amplia, con GGUF y AWQ | Alternativa abierta con contexto largo y amplio ecosistema |

La comparativa con Qwen y Llama es orientativa por tamano y licencia; no existen datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publica de calidad en MMLU, HumanEval, GSM8K ni tareas multimodales.
- Model card minima: no se documentan dataset, hiperparametros, tokens de entrenamiento ni proceso de alineacion.
- Riesgo elevado de alucinacion y de comportamiento impredecible por el ajuste "uncensored" sin evaluacion.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo sin verificar la configuracion.
- Soporte multimodal incierto: el pipeline image-text-to-text no se confirma en la documentacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad sobre el contenido generado.
- Trazabilidad limitada: 57 descargas y 0 likes indican escasa validacion por la comunidad; no recomendable en produccion sin evaluacion propia.
- El caracter "uncensored" puede implicar la generacion de contenido sensible; conviene aplicar filtros y moderacion en cualquier despliegue publico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nulliaukamk/nullabby1.5-uncensored-nullcode
- Modelo base: https://huggingface.co/nulliaukamk/nullabby1.5-uncensored
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
