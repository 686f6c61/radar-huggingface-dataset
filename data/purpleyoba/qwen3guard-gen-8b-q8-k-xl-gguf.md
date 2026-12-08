# PurpleYoba/qwen3guard-gen-8b-q8-k-xl-gguf

## Resumen

Qwen3Guard-Gen-8B es un clasificador de seguridad generativo desarrollado por el equipo Qwen (Alibaba). A diferencia de los modelos de moderación tradicionales basados en cabezas de clasificación, este modelo formula la evaluación de seguridad como una tarea de generación de texto: recibe un prompt (o un prompt junto con su respuesta) y devuelve etiquetas estructuradas indicando si el contenido es seguro, inseguro o controvertido, junto con las categorías de riesgo y si la respuesta supone una negativa.

La ficha que nos ocupa no es el modelo original, sino una cuantización GGUF de 8 bits publicada por el usuario PurpleYoba bajo el identificador `PurpleYoba/qwen3guard-gen-8b-q8-k-xl-gguf`. El archivo replica la disposición por tensor de la cuantización `UD-Q8_K_XL` de Unsloth para Qwen3-8B (la arquitectura base), con 63 tensores en BF16, 191 en Q8_0 y 145 normas en F32, sumando 399 tensores en total. El objetivo es ofrecer una versión ejecutable en llama.cpp del clasificador de seguridad de Qwen, dado que Unsloth no publica cuantizaciones de este modelo concreto.

El modelo base cuenta con 8.190.735.360 parámetros (aproximadamente 8,19 mil millones) y se distribuye bajo licencia Apache 2.0. Esta cuantización ocupa 10,82 GB en disco y está pensada para su uso como juez de seguridad en pipelines de moderación, tanto de prompts como de respuestas completas. Es relevante porque permite desplegar un clasificador de seguridad de referencia en infraestructura local sin depender de APIs externas, aunque el autor advierte que no ha medido la divergencia de etiquetas respecto al modelo BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), cuantizado a GGUF |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 con overrides por tensor (63 BF16, 191 Q8_0, 145 F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico `Qwen3Guard-Gen-8B-Q8_K_XL.gguf`, 10,82 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3Guard-Gen-8B emplea la arquitectura transformer de la familia Qwen3, con 8,19 mil millones de parametros. La innovacion principal respecto a clasificadores de seguridad convencionales es que la moderacion se plantea como generacion: el modelo produce tres lineas de texto con el formato `Safety: (Safe|Unsafe|Controversial)`, `Categories: ...` y `Refusal: (Yes|No)`, que el consumidor debe parsear. Esto permite reutilizar el mismo motor de inferencia que un LLM generativo y ajustar el comportamiento mediante el template de chat.

La cuantizacion de PurpleYoba se genero a partir de los safetensors BF16 del modelo original en el commit `4505cb1a`, verificando el sha256 de cada archivo de pesos contra el registro del Hub antes de la conversion. El proceso consistio en `convert_hf_to_gguf.py` a BF16 y posteriormente `llama-quantize` a Q8_0 con overrides por tensor, usando llama.cpp en el commit `4066b9d4`. La disposicion por tensor copia exactamente la de `unsloth/Qwen3-8B-GGUF` en el commit `a6adef13`, manteniendo en BF16 el embedding de tokens, la cabeza de salida y 61 tensores de atencion y feed-forward. No se dispone de informacion sobre el dataset de entrenamiento, el volumen de tokens ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Clasificacion de seguridad de prompts: etiqueta un prompt de usuario como seguro, inseguro o controvertido.
- Moderacion de respuestas: evalua conjuntamente prompt y respuesta para determinar si el par es seguro.
- Deteccion de negativas: indica si la respuesta del modelo supone una negativa (`Refusal: Yes|No`).
- Categorizacion de riesgos: devuelve las categorias de riesgo asociadas al contenido evaluado.
- Generacion de texto estructurado: salida en formato de tres lineas parseable de forma determinista.
- Compatibilidad con llama.cpp: funciona con el template de chat embebido en el propio archivo GGUF.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible` en el Hub.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderacion de prompts en produccion: desplegar el modelo como filtro previo a un LLM generativo, clasificando cada entrada del usuario antes de enviarla al modelo principal. La salida estructurada permite descartar o marcar peticiones de forma automatizada.
- Moderacion de respuestas generadas: enviar el prompt y la respuesta del LLM como turnos de usuario y asistente respectivamente, obteniendo una etiqueta de seguridad y la deteccion de negativas. Util para auditar la salida de un modelo generativo antes de mostrarla al usuario final.
- Juez de negativas en sistemas RAG: verificar si el modelo ha rechazado responder y si esa negativa es correcta, integrandolo como componente de evaluacion en pipelines de recuperacion aumentada.
- Filtrado en plataformas de contenido generado por usuarios: clasificar comentarios, mensajes o publicaciones en categorias de riesgo para priorizar la revision humana.
- Evaluacion de datasets de entrenamiento: procesar grandes volumenes de pares prompt-respuesta para etiquetar su seguridad antes de incluirlos en un corpus de fine-tuning.
- Auditoria de seguridad de asistentes conversacionales: ejecutar el clasificador sobre transcripciones multi-turno para detectar respuestas problematicas y generar informes de cumplimiento.
- Gate de seguridad en pipelines de CI/CD para LLMs: integrar el modelo como paso de validacion en el despliegue de nuevos prompts de sistema o versiones de un asistente, bloqueando releases que produzcan respuestas inseguras en un conjunto de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor de la cuantizacion indica explicitamente que no ha medido la frecuencia con la que las etiquetas de este archivo de 8 bits difieren de las del modelo BF16 original.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 10,82 GB; se recomienda al menos 12 GB de VRAM para cargarlo completo en GPU, o mas si se reserva cache KV para contextos largos.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para inferencia en GPU; tambien puede ejecutarse en GPU consumer de 12-16 GB.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090). En GPUs con menos VRAM puede ejecutarse parcialmente en CPU mediante offloading.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y por extension cualquier frontend compatible con GGUF como Ollama o LM Studio. El autor documenta el uso con `llama-server -m Qwen3Guard-Gen-8B-Q8_K_XL.gguf`.
- Latencia y throughput estimados: no disponibles. Se recomienda decodificacion greedy segun las instrucciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PurpleYoba/qwen3guard-gen-8b-q8-k-xl-gguf | 8,19 B | no disponible | GGUF Q8 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3Guard-Gen-8B | 8,19 B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Qwen3-8B (base arquitectonica) | 8,19 B | no disponible | safetensors, GGUF | Apache 2.0 | Hugging Face |

La comparativa con otros clasificadores de seguridad de la misma categoria (por ejemplo, Llama Guard de Meta) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El autor no ha medido la divergencia entre las etiquetas de esta cuantizacion de 8 bits y las del modelo BF16 original; el impacto en precision es desconocido.
- El modelo base es un clasificador de seguridad, no un LLM de proposito general: no debe usarse para generacion de texto libre ni como asistente.
- La salida debe parsearse con expresiones regulares estrictas (`Safety: (Safe|Unsafe|Controversial)` y `Refusal: (Yes|No)`); variaciones en el formato pueden romper el pipeline.
- Se recomienda decodificacion greedy; otros parametros de muestreo pueden producir etiquetas inconsistentes.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un clasificador generativo, puede producir etiquetas fuera del conjunto esperado.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingue.
- Longitud de contexto: no disponible; no se especifica el maximo de tokens de entrada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no esta afiliado a Qwen ni a Unsloth y no ha sido avalado por ellos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del archivo.
- La disposicion por tensor copia la de Unsloth para Qwen3-8B, no una cuantizacion oficial de Qwen3Guard; posibles diferencias arquitectonicas entre ambos modelos no se han verificado mas alla de la coincidencia de tipos por tensor.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/PurpleYoba/qwen3guard-gen-8b-q8-k-xl-gguf
- Modelo base Qwen3Guard-Gen-8B: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Layout de referencia de Unsloth Qwen3-8B GGUF: https://huggingface.co/unsloth/Qwen3-8B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
