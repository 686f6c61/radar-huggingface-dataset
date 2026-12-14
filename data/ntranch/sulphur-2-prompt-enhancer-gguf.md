# NTRanch/Sulphur-2-prompt-enhancer-GGUF

## Resumen

Sulphur-2 prompt enhancer (GGUF) es un espejo no modificado de un par de ficheros GGUF publicados originalmente en el repositorio SulphurAI/Sulphur-2-base. El modelo es un ajuste fino (fine-tune) de Qwen3.5-9B orientado a la mejora de prompts: recibe una instruccion del usuario y la reescribe o enriquece antes de pasarla a un modelo generador. El espejo lo mantiene el usuario NTRanch bajo el identificador NTRanch/Sulphur-2-prompt-enhancer-GGUF, con el objetivo declarado de servir como copia de archivo para su redescarga.

El paquete incluye dos ficheros: el modelo cuantizado en Q8_0 (`sulphur_prompt_enhancer_model-q8_0.gguf`) y el proyector multimodal en BF16 (`mmproj-BF16.gguf`), lo que indica que el modelo base Qwen3.5-9B conserva capacidad de vision. Los pesos completos declarados en los metadatos del Hub son 8.953.803.264 parametros (aproximadamente 8,95 mil millones), coherentes con un transformer denso de la familia Qwen3.5 de 9B. El repositorio ocupa 10,4 GB.

La relevancia de este modelo es acotada: no es un modelo generalista, sino una herramienta especializada de preprocesado de prompts, distribuida en formato GGUF para inferencia local. Su licencia declarada es Apache-2.0, aunque el autor del espejo advierte de que el publicador original no declara licencia explicita para estos ficheros concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tune de Qwen3.5-9B); no se detalla la variante exacta en la informacion disponible |
| Parametros totales | 8.953.803.264 (aprox. 8,95 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (modelo); BF16 (proyector multimodal mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (declarada); el espejo advierte de que el publicador original no declara licencia para estos ficheros |
| Formato de pesos | GGUF (modelo y mmproj) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3.5-9B, un transformer denso de aproximadamente 8,95 mil millones de parametros. La presencia del fichero `mmproj-BF16.gguf` confirma que el modelo conserva la torre de vision del base y que el espejo incluye el proyector multimodal necesario para inferencia con imagenes en llama.cpp y derivados. El espejo verifica que este mmproj es byte-identico al publicado por Unsloth para Qwen3.5-9B, lo que sugiere que el fine-tune no altero el proyector.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La model card original no detalla el proceso de entrenamiento mas alla de identificar el modelo base y el proposito (mejora de prompts). Tampoco se documentan innovaciones tecnicas especificas del fine-tune.

## Capacidades

- Mejora y reescritura de prompts: la funcion principal del modelo es transformar una instruccion breve o ambigua en un prompt mas detallado y estructurado.
- Generacion de texto conversacional: la etiqueta `conversational` del Hub indica soporte de dialogos multi-turno.
- Procesamiento de imagenes: la inclusion del proyector multimodal BF16 sugiere capacidad de vision heredada de Qwen3.5-9B, aunque no se documenta su uso en la tarea de mejora de prompts.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el repositorio puede servirse mediante la infraestructura de endpoints de Hugging Face.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes y razonamiento multi-paso: no documentados para este fine-tune concreto.

## Casos de uso

- Preprocesado de prompts en pipelines de generacion: el modelo se situaria como primera etapa que reescribe la consulta del usuario antes de enviarla a un LLM mayor, mejorando la especificidad de la instruccion sin coste adicional de un modelo grande.
- Herramienta local de mejora de prompts para desarrolladores: al distribuirse en GGUF Q8_0, puede ejecutarse en estaciones de trabajo con llama.cpp u Ollama, permitiendo a un desarrollador refinar prompts sin enviar datos a servicios externos.
- Integracion en asistentes conversacionales: la etiqueta `conversational` y el contexto multi-turno permiten usar el modelo para reformular peticiones dentro de un dialogo antes de la respuesta final.
- Experimentacion con vision y prompts: el proyector multimodal permite probar la mejora de prompts que incluyen imagenes, por ejemplo para describir una captura y generar una instruccion de edicion.
- Archivado y reproducibilidad: el espejo sirve para re-descargar los ficheros originales si el repositorio upstream desaparece, util en entornos de investigacion que requieren reproducibilidad a largo plazo.
- Prototipado rapido de agentes: al ser compatible con endpoints y con formatos GGUF, puede integrarse en prototipos de agentes que necesiten una etapa ligera de normalizacion de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 de ~9B parametros ocupa aproximadamente 9,5 GB, por lo que requiere del orden de 10-12 GB de VRAM o memoria unificada para cargar el modelo; el mmproj BF16 anade unos cientos de megabytes.
- GPU recomendadas: tarjetas con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100). En GPUs de 8 GB seria necesario recurrir a cuantizaciones menores no incluidas en este repositorio.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM; en Apple Silicon con memoria unificada de 16 GB o superior tambien es viable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere tambien despliegue via Hugging Face Endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sulphur-2 prompt enhancer (este) | ~8,95 B | No disponible | Apache-2.0 (declarada) | GGUF Q8_0 + mmproj BF16 | Fine-tune especializado en mejora de prompts |
| Qwen3.5-9B (base) | ~9 B | No disponible | Apache-2.0 | Safetensors, GGUF | Modelo generalista multimodal del que deriva |
| Otros GGUF de ~9B para prompts | Variable | Variable | Variable | GGUF | No se dispone de datos verificables para comparar rendimiento |

No se dispone de benchmarks ni de modelos comparables con datos verificables en la informacion proporcionada; la comparativa se limita a la relacion con el modelo base.

## Limitaciones y advertencias

- Ambiguedad de licencia: el publicador original no declara licencia para estos ficheros concretos; el espejo asume Apache-2.0 por herencia del base Qwen3.5-9B, pero esta posicion no esta confirmada por el autor original. Verificar antes de uso comercial.
- Especializacion estrecha: es un fine-tune para mejora de prompts, no un modelo generalista; su rendimiento en tareas genericas no esta documentado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo LLM, puede introducir contenido no solicitado al reescribir prompts.
- Sesgos: no documentados.
- Contexto e idiomas: no disponibles; se desconoce la ventana de contexto efectiva tras el fine-tune y la cobertura linguistica.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- Dependencia del upstream: al ser un espejo, la integridad y continuidad dependen de la verificacion sha256 documentada por el autor del espejo.

## Enlaces

- Repositorio del espejo: https://huggingface.co/NTRanch/Sulphur-2-prompt-enhancer-GGUF
- Repositorio upstream: https://huggingface.co/SulphurAI/Sulphur-2-base
- Proyector multimodal de referencia (Unsloth Qwen3.5-9B): no disponible como enlace directo en la informacion proporcionada
