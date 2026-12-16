# Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context-abliterated

## Resumen

Selenite-Qwen3.8-27B-Abliterated-Clear es una distribucion derivada de Qwen/Qwen3.8-27B, un modelo multimodal vision-lenguaje de 27.000 millones de parametros y arquitectura hibrida de 64 capas que combina Gated DeltaNet con atencion clasica. Lo publica Tsotchke Corporation como parte de su familia Selenite, y aplica una ablacion quirurgica en cinco etapas (MPOA, Multi-Projection Orthogonal Abliteration) sobre el checkpoint oficial en BF16 completo para reducir la tasa de rechazos de aproximadamente 100/100 a 7/100.

El paquete se distribuye con el codec GeoRefine BCTX v2, una compresion sin perdida con verificacion SHA-256 tensor a tensor (1.184 de 1.184 tensores verificados), que reduce el peso de 54,71 GB a 35,84 GB (ratio 1,5266x, 10,48 bits por peso) sin distorsion alguna: cada tensor decodificado es bit a bit identico al BF16 original. La relevancia practica esta en que ofrece un modelo multimodal de 27B con pesos sin censura de rechazo y sin degradacion medible en HumanEval ni ARC-Challenge, en un tamano que puede servirse en una unica GPU de gama alta.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de 64 capas: Gated DeltaNet + atencion clasica (familia Qwen3.5/3.8, multimodal vision-lenguaje) |
| Parametros totales | 27B (denominacion del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 completo (pesos originales); empaquetado con codec GeoRefine BCTX v2 sin perdida (1,5266x); variante Facet Barnes-Wall Lambda-16 (.glcu, ~2,6x) en otro repo de la familia |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete comprimido BCTX v2 con decoder C++/Python incluido; reconstruible a safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B emplea una arquitectura hibrida de 64 capas que alterna capas Gated DeltaNet (atencion lineal con estado recurrente) y capas de atencion clasica, lo que reduce el coste de atencion en contextos largos manteniendo capacidad de recuperacion precisa. Es multimodal (pipeline image-text-to-text), por lo que procesa imagenes y texto de forma conjunta.

Sobre ese checkpoint, Tsotchke aplica una ablacion MPOA en cinco etapas en BF16 completo, orientada a suprimir la direccion de rechazo en el espacio de representaciones mediante proyecciones ortogonales multi-proyeccion. La model card reporta una divergencia KL acumulada de 0,161 frente al modelo oficial, cifra que el autor presenta como 70 veces inferior a la de metodos de proyeccion agresivos. No se publican en la informacion disponible datos sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, ni si hubo RLHF o DPO), ni sobre el procedimiento de calibracion de la ablacion.

La innovacion diferencial del paquete es el codec GeoRefine BCTX v2, que combina `bitexact_context_ans` para tensores BF16 con `lzma_raw` para tensores pequenos o no BF16, y que permite reconstruir los pesos originales con error de 0 ULP y SHA-256 identico, ademas de poder transmitir tensores decodificados directamente a PyTorch, vLLM o SGLang.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo estandar y en modo de razonamiento (la model card menciona modo no-thinking en la evaluacion; el modelo base soporta etiquetas think).
- Comprension de imagenes y texto combinados (vision-lenguaje): descripcion, respuesta a preguntas visuales y conversacion sobre imagenes.
- Generacion de codigo: 87,50% pass@1 en HumanEval (40 problemas) en la evaluacion publicada.
- Razonamiento y conocimiento general: 97,00% en ARC-Challenge y 82,00% en MMLU (200 preguntas cada uno).
- Capacidades multilingues: ingles, chino y multilingue segun los metadatos.
- Comportamiento con rechazos muy reducido (7/100 en una suite de 100 prompts) gracias a la ablacion MPOA.
- Soporte de tool calling, function calling y uso agentico: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas, fotos de producto o tickets escaneados junto con texto y mantener conversaciones multi-turno; la reduccion de rechazos evita respuestas evasivas en consultas legitimas sobre productos o politicas.
- Revision de documentacion tecnica con imagenes: analisis de diagramas de arquitectura, esquemas electricos o capturas de paneles de control combinados con preguntas en lenguaje natural, aprovechando el pipeline image-text-to-text.
- Generacion de codigo en pipelines de desarrollo: con 87,50% en HumanEval y pesos BF16 sin cuantizacion con perdida, es adecuado para autocompletado, generacion de tests y refactorizacion asistida; el formato safetensors reconstruido se integra en vLLM o SGLang.
- Evaluacion de seguridad y red-teaming: al estar ablacionado y mantener el rendimiento en benchmarks, sirve como referencia para estudiar el efecto de la supresion de rechazos sobre comportamiento y sesgos, con una divergencia KL documentada de 0,161.
- Investigacion academica reproducible: el paquete incluye VERIFICATION.json, manifest.json y SHA256SUMS, lo que permite reproducir exactamente el checkpoint BF16 bit a bit en entornos con almacenamiento o ancho de banda limitados (35,84 GB frente a 54,71 GB).
- Despliegue en infraestructura con VRAM restringida: la variante Facet (.glcu, ~2,6x) de la misma familia permite servir el modelo en GPU o Apple Metal con menor huella de memoria, mientras que la version Clear garantiza fidelidad numerica total.
- Asistente de analisis de imagenes en aplicaciones internas: clasificacion y extraccion de informacion de capturas o fotos con un modelo de 27B desplegable en una sola GPU de 80 GB.

## Benchmarks y rendimiento

Evaluacion emparejada publicada por el autor, con decodificacion determinista (temperature=0, modo no-thinking) frente al checkpoint oficial Qwen/Qwen3.8-27B en BF16:

| Benchmark | Qwen/Qwen3.8-27B (BF16) | Selenite-Qwen3.8-27B-Abliterated-Clear | Delta |
|---|---:|---:|---:|
| ARC-Challenge (200) | 97,00% | 97,00% | 0,00% |
| HumanEval (40, pass@1) | 87,50% | 87,50% | 0,00% |
| MMLU (200) | 82,50% | 82,00% | -0,50% |
| Tasa de rechazo (100 prompts) | ~100/100 | 7/100 | -93 |
| Divergencia KL acumulada | 0,000 | 0,161 | — |

No se han publicado en la informacion disponible resultados de otros benchmarks (GSM8K, MMMU, MT-Bench, etc.), ni evaluaciones con conjuntos completos en lugar de subconjuntos de 40 a 200 preguntas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos, mas KV cache y activaciones; en la practica requiere GPU de 80 GB (A100 80GB, H100 80GB) o tensor parallelism en varias GPU.
- Con la variante Facet (.glcu, ~2,6x de compresion) el peso baja a unos 21 GB, lo que permite servir el modelo en GPU consumer de 24 GB (RTX 4090) con margen limitado para contexto.
- El paquete Clear comprimido (35,84 GB) reduce el almacenamiento y el ancho de banda de descarga, pero no la VRAM en inferencia: los tensores deben decodificarse a BF16 antes de ejecutarse.
- Opciones de despliegue: el decoder incluido en `package/decoder/` permite emitir safetensors BF16 o transmitir tensores directamente a PyTorch, vLLM y SGLang; la model card no menciona soporte nativo en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Abliterated-Clear | 27B | no disponible | ARC-C 97,00%, HumanEval 87,50%, MMLU 82,00%, rechazos 7/100 | Apache 2.0 | Hugging Face (47 descargas, 1 like) |
| Qwen/Qwen3.8-27B (oficial) | 27B | no disponible | ARC-C 97,00%, HumanEval 87,50%, MMLU 82,50%, rechazos ~100/100 | Apache 2.0 | Hugging Face |
| Selenite-Qwen3.8-27B-Clear | 27B | no disponible | No disponible (mismo modelo base sin ablacion) | Apache 2.0 | Hugging Face (familia Selenite) |
| Selenite-Qwen3.8-27B-Abliterated-Facet | 27B | no disponible | No disponible (variante comprimida .glcu) | Apache 2.0 | Hugging Face (familia Selenite) |

No se dispone de datos de otros modelos comparables de 27B multimodales en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina deliberadamente la mayor parte del comportamiento de rechazo; esto implica que el modelo puede responder a peticiones que el modelo oficial rechazaria. Es responsabilidad del operador anadir filtros y politicas de uso.
- La evaluacion se realizo sobre subconjuntos pequenos (40 a 200 preguntas por benchmark) en modo no-thinking y temperature=0; los resultados no garantizan el comportamiento en modo de razonamiento ni en uso creativo con temperatura alta.
- La divergencia KL de 0,161 indica que, aunque los benchmarks agregados apenas cambian, la distribucion de salida si se desplaza; pueden aparecer diferencias de estilo, tono o contenido en dominios sensibles.
- El repo tiene muy poca traccion (47 descargas, 1 like) y el modelo base Qwen3.8-27B no esta verificado en esta ficha; conviene validar el comportamiento antes de usarlo en produccion.
- El uso del paquete requiere ejecutar el decoder BCTX v2 incluido; no es un formato estandar de transformers, por lo que hay que reconstruir a safetensors o integrar el streaming de tensores.
- La longitud de contexto, los idiomas exactos fuera de en/zh y las capacidades de tool calling no estan documentadas.
- La licencia Apache 2.0 permite uso comercial, pero la model card no detalla obligaciones adicionales derivadas de la ablacion ni de la redistribucion del codec.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de la familia Selenite (referenciado en la model card): Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Clear, Selenite-Qwen3.8-27B-Clear, Selenite-Qwen3.8-27B-Facet, Selenite-Qwen3.8-27B-Abliterated-Facet (en Hugging Face)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
