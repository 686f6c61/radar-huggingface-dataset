# ussoewwin/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP

## Resumen

Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP es un derivado del modelo Qwen3.5-9B del equipo Qwen, publicado por el usuario ussoewwin en Hugging Face. Se trata de un modelo hibrido vision-lenguaje de 9.000 millones de parametros al que se le han aplicado tecnicas de abliteration y fine-tuning "uncensored" (etiquetado como heretic) por parte del autor upstream h3fn3r, eliminando o modificando los mecanismos de rechazo y seguridad del modelo original. Este repositorio concreto no aporta nuevos pesos entrenados, sino que unifica los ficheros divididos del checkpoint original en un unico fichero BF16 y anade una copia cuantizada en INT8 mediante el pipeline HSWQ ConvRot.

El modelo base emplea una arquitectura hibrida que combina capas GatedDeltaNet (atencion lineal con estado recurrente) y GatedAttention (atencion completa), ademas de una cabeza MTP (multi-token prediction) pensada para decodificacion especulativa. Es multimodal: acepta imagen y texto como entrada y genera texto, lo que lo situa en la categoria image-text-to-text. Su relevancia actual es limitada pero concreta: sirve como referencia para quienes necesitan un modelo de 9B sin filtros de seguridad, y como ejemplo practico de cuantizacion INT8 con el formato HSWQ ConvRot para despliegue en ComfyUI.

La licencia declarada es Apache-2.0, heredada del modelo base, aunque el pipeline de cuantizacion HSWQ se distribuye bajo AGPL-3.0. El repositorio ocupa 38,7 GB e incluye tanto los pesos BF16 fusionados como la version INT8. No hay datos publicados de benchmarks ni de composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido vision-lenguaje: GatedDeltaNet + GatedAttention, con cabeza MTP (multi-token prediction) |
| Parametros totales | 9.000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos fusionados), INT8 (HSWQ ConvRot) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (pesos); AGPL-3.0 (herramientas de cuantizacion HSWQ) |
| Formato de pesos | safetensors (BF16 fusionado e INT8 ConvRot) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida que alterna capas de atencion lineal con estado (GatedDeltaNet) y capas de atencion completa (GatedAttention), un diseno orientado a reducir el coste computacional en contextos largos manteniendo la calidad de recuperacion de informacion. Incorpora ademas una cabeza MTP (multi-token prediction), que permite predecir varios tokens por paso y habilita tecnicas de decodificacion especulativa para acelerar la inferencia. Al ser un modelo vision-lenguaje, incluye un codificador visual que proyecta las imagenes al espacio de embeddings del modelo de lenguaje.

Sobre el entrenamiento del checkpoint original no hay informacion disponible en la model card: no se indica el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. El autor upstream h3fn3r aplico un proceso de abliteration y fine-tuning heretic para modificar los mecanismos de rechazo, seguido de un merge multi-etapa. El repositorio de ussoewwin se limita a fusionar los ficheros divididos en un unico safetensors BF16 y a generar una copia INT8 con el pipeline HSWQ ConvRot, que aplica cuantizacion ponderada por sensibilidad por capa y una rotacion de canales (ConvRot) para preservar la precision. Segun la model card, la copia INT8 ocupa 9.217,9 MB frente a los 18.411,9 MB del BF16, una reduccion del 49,9 % en disco.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Comprension de imagenes y respuesta en texto (image-text-to-text): descripcion, respuesta a preguntas visuales y extraccion de informacion de imagenes.
- Generacion de codigo y matematicas, heredada de las capacidades del Qwen3.5-9B base.
- Decodificacion especulativa mediante la cabeza MTP, que puede acelerar la generacion en frameworks que la soporten.
- Conversacion multi-turno con contexto extendido (longitud exacta no disponible).
- Modo sin filtros de seguridad: el proceso de abliteration elimina los rechazos ante peticiones que el modelo original declinaria.
- Integracion en ComfyUI como encoder de texto/vision mediante el nodo CLIPLoader, con ejecucion nativa de operaciones INT8 Tensor Core.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del Qwen3.5-9B original en conjuntos de prompts de rechazo, util para medir cuanto se degrada o se altera el comportamiento de seguridad tras el fine-tuning heretic.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas que el modelo base rechazaria, aprovechando la eliminacion de los mecanismos de rechazo.
- Procesamiento de imagenes en pipelines de ComfyUI: el fichero INT8 ConvRot se carga directamente en `ComfyUI/models/clip/` con el nodo CLIPLoader y se usa como encoder multimodal en flujos de generacion de imagen, sin necesidad de config.json ni tokenizer adicionales.
- Despliegue en hardware con VRAM limitada: la version INT8 de 9,2 GB permite ejecutar un modelo de 9B multimodal en GPUs de 12-16 GB, frente a los aproximadamente 18,4 GB que exige el BF16.
- Experimentos de cuantizacion: sirve como caso de estudio del pipeline HSWQ ConvRot, comparando la perplejidad y la calidad de salida entre BF16 e INT8 sobre el mismo checkpoint para evaluar la perdida introducida por la cuantizacion.
- Prototipado de asistentes visuales en ingles y chino: respuesta a preguntas sobre capturas de pantalla, documentos escaneados o fotografias en un entorno controlado y sin requisitos de moderacion.
- Evaluacion de robustez multilingue: analisis del comportamiento del modelo en ingles y chino tras la abliteration, comprobando si la eliminacion de rechazos afecta de forma distinta segun el idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 18,4 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica requiere 24 GB o mas.
- VRAM estimada para INT8 ConvRot: aproximadamente 9,2 GB para pesos; con activaciones y cache, un entorno de 12-16 GB es viable.
- GPU recomendadas para BF16: A100 40/80 GB, H100, RTX 4090 (24 GB, justo), L40S.
- GPU recomendadas para INT8: RTX 4090, RTX 4080, RTX 3090, A10G, L4; en GPUs consumer de 12 GB puede requerir offloading parcial.
- Cabe en GPU consumer: si, en RTX 4090/3090 con BF16 y en RTX 4080/4070 Ti Super con INT8.
- Opciones de despliegue: transformers (libreria declarada), ComfyUI mediante CLIPLoader para el fichero INT8. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada en la informacion disponible.
- Latencia y throughput: no disponibles. La cabeza MTP puede mejorar el throughput en frameworks que implementen decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (ussoewwin) | 9B | no disponible | Imagen + texto | Apache-2.0 | Abliterated, INT8 ConvRot, MTP |
| Qwen3.5-9B (base) | 9B | no disponible | Imagen + texto | Apache-2.0 | Modelo original con filtros de seguridad |
| h3fn3r/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP | 9B | no disponible | Imagen + texto | Apache-2.0 | Checkpoint upstream en ficheros divididos, sin cuantizar |
| Qwen2.5-VL-7B | 7B | 128K (segun documentacion publica del modelo base) | Imagen + texto | Apache-2.0 | Alternativa multimodal de tamano similar con filtros intactos |

La comparativa con modelos de otras familias no esta disponible en la informacion proporcionada; los datos de contexto y rendimiento del Qwen3.5-9B base no se detallan en la model card.

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo han sido modificados deliberadamente. No es adecuado para aplicaciones en produccion que requieran moderacion o cumplimiento de politicas de contenido.
- Riesgo elevado de generar contenido danino, ofensivo o legalmente problemático; la ausencia de filtros traslada toda la responsabilidad de moderacion al integrador.
- Sesgos conocidos: no documentados en la model card; cabe esperar los sesgos heredados del corpus de entrenamiento de Qwen3.5, no mitigados por el proceso heretic.
- Riesgo de alucinacion: no cuantificado; sin benchmarks publicados no hay evidencia sobre la degradacion de la fidelidad factual tras la abliteration y la cuantizacion.
- Cobertura idiomatica limitada a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada: no se puede planificar su uso en tareas de contexto largo sin verificacion previa.
- La cuantizacion INT8 ConvRot puede introducir perdida de calidad respecto al BF16; la model card no aporta metricas de degradacion.
- La licencia Apache-2.0 cubre los pesos, pero las herramientas HSWQ se distribuyen bajo AGPL-3.0, lo que puede afectar a la redistribucion del pipeline de cuantizacion en productos derivados.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay validacion comunitaria ni auditoria independiente mas alla de la auditoria de backdoor declarada por el propio autor.
- El modelo upstream declara un merge multi-etapa cuyo detalle no se documenta; la trazabilidad del proceso de entrenamiento es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ussoewwin/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint upstream de h3fn3r: https://huggingface.co/h3fn3r/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Ficheros divididos originales: https://huggingface.co/h3fn3r/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP/tree/main
- Repositorio del pipeline HSWQ: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization
- Guia tecnica de impacto ConvRot INT8: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/Qwen35_9B_ConvRot_INT8_Impact_Technical_Guide.md
- Auditoria de backdoor: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/backdoor/Backdoor_Audit_Verdicts.md
