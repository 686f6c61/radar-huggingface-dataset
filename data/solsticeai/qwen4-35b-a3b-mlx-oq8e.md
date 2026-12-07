# SolsticeAI/Qwen4-35B-A3B-MLX-oQ8e

## Resumen

Qwen4-35B-A3B-MLX-oQ8e es una cuantizacion de 8 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y cuantizado por SolsticeAI. Se trata de un modelo de mezcla de expertos (MoE) con capacidades de vision y texto (pipeline image-text-to-text), pensado para ejecutarse en entornos Apple Silicon mediante la libreria MLX y el runtime oMLX. La cuantizacion emplea el esquema oQ de oMLX, que asigna bits por capa segun su sensibilidad medida y conserva la cabeza MTP (multi-token prediction).

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamano en hardware con memoria unificada limitada, manteniendo una calidad cercana al BF16 original gracias a la refitizacion de escalas y el refinamiento tipo Hessian. Es relevante porque permite ejecutar localmente un modelo de vision-lenguaje con licencia Apache-2.0, algo poco habitual en esta categoria de tamano.

El repo contiene 62,05 GB de pesos en 13 shards (3260 tensores), con los ficheros en la raiz para que herramientas tipo LM Studio o `mlx_vlm.load` lo carguen directamente. La cuantizacion se construyo en Linux con GPU NVIDIA usando el backend CUDA de MLX, no en un Mac, portando el kernel de refinamiento Metal a `mx.fast.cuda_kernel`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer con vision encoder (qwen4_moe) |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 mil millones activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8 bits mixto, imatrix-weighted, MTP conservado) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 13 shards, 62,05 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidad multimodal (image-text-to-text), segun los tags `qwen4_moe`, `multimodal` y `vision`. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; estos datos no estan disponibles en la model card consultada.

La innovacion tecnica de esta ficha reside en la cuantizacion: el esquema oQ de oMLX combina redondeo ponderado por imatrix (128 muestras x 512 tokens, adaptativo hasta 1024), refitizacion de escalas por minimos cuadrados ponderados y refinamiento de codigo tipo Hessian. Los bits se asignan por sensibilidad de capa medida, y la tabla n-gram se cuantiza con su propia politica (minimo 4 bits). Se conserva la cabeza MTP (multi-token prediction), lo que habilita decodificacion especulativa en el runtime. La calibracion se hizo sobre los pesos BF16 reales en streaming, y el informe de imatrix esta en `oq_imatrix_report.json`.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Capacidad multimodal de vision integrada (tag `vision`, libreria `mlx-vlm`).
- Decodificacion especulativa mediante la cabeza MTP conservada.
- Compatibilidad con tokenizer Jinja en `tokenizer-compat/`.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Capacidades especiales de thinking mode o audio: no disponibles en la informacion.

## Casos de uso

- Asistente multimodal local en Mac: el modelo procesa imagenes y texto en un unico flujo, adecuado para analizar capturas, documentos escaneados o fotos con preguntas en lenguaje natural, aprovechando la memoria unificada de Apple Silicon.
- Descripcion y analisis de imagenes en pipelines de accesibilidad: generar texto alternativo o descripciones detalladas de contenido visual en aplicaciones que corren en local sin enviar datos a la nube.
- Procesamiento de documentos con OCR semantico: extraer y razonar sobre texto contenido en imagenes (facturas, formularios) combinando el encoder visual con el decoder de lenguaje.
- Prototipado de agentes vision-lenguaje en investigacion: usar el modelo como base para experimentos de razonamiento multi-paso sobre entradas visuales, gracias a la licencia Apache-2.0 y a la disponibilidad de pesos abiertos.
- Despliegue en estaciones de trabajo Apple Silicon: servir el modelo con oMLX o `mlx_vlm` en equipos con memoria unificada amplia, evitando GPUs dedicadas.
- Evaluacion comparativa de cuantizaciones: servir de referencia oQ8e frente a otras cuantizaciones del mismo repo multi-quant para medir el impacto de la precision en tareas de vision-lenguaje.
- Generacion de codigo asistida con contexto visual: dado que el modelo base es de proposito general, puede emplearse para tareas de programacion a partir de diagramas o capturas de pantalla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de generacion para esta cuantizacion en la informacion disponible. La model card solo reporta una prueba de humo (smoke test): respuesta correcta a "France → Paris" y un fragmento de Fibonacci correcto, ademas de una comprobacion de integridad (CHECK_OK) del layout frente a la referencia oQ4e-mtp.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 62,05 GB en disco; en inferencia se necesita memoria unificada o VRAM suficiente para cargar los 13 shards (del orden de 62 GB mas overhead de activaciones y cache KV).
- GPU recomendadas: no cabe en GPUs de consumo de 24 GB (RTX 4090) ni en la mayoria de consumer GPU; requiere hardware con 64 GB o mas de memoria, como Apple Silicon de gama alta (M2/M3/M4 Ultra con 64-192 GB) o GPUs profesionales (A100 80 GB, H100).
- Cabe en consumer GPU: no, salvo configuraciones con memoria unificada muy amplia en Mac.
- Opciones de despliegue: oMLX (runtime recomendado, con soporte Qwen4), `mlx_vlm.load`, cargadores estilo LM Studio; el repo GGUF hermano permite usar llama.cpp.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,8 mil millones | no disponible | Apache-2.0 | BF16 safetensors | Referencia de calidad sin cuantizar |
| Qwen4-35B-A3B-MLX-oQ8e (este) | 56,8 mil millones | no disponible | Apache-2.0 | MLX safetensors oQ8e | 62 GB, MTP conservado |
| Qwen4-35B-A3B-GGUF (SolsticeAI) | 56,8 mil millones | no disponible | Apache-2.0 | GGUF | Alternativa para llama.cpp |
| Qwen4-35B-A3B-MLX (multi-quant) | 56,8 mil millones | no disponible | Apache-2.0 | MLX | Repo con varias cuantizaciones |

## Limitaciones y advertencias

- Solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta verificado.
- No hay benchmarks de calidad para esta cuantizacion concreta; el unico test es una prueba de humo, por lo que la degradacion frente a BF16 es desconocida.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado de forma documentada.
- Sesgos conocidos: no documentados en la informacion disponible.
- Requiere `trust_remote_code` porque el codigo del tokenizer de Qwen4 se incluye en el repo; conviene auditar ese codigo antes de usarlo en produccion.
- Requiere un runtime con soporte especifico de Qwen4 (oMLX); otros runtimes MLX pueden no cargarlo correctamente.
- El consumo de memoria (62 GB) limita su despliegue a hardware de gama alta; no es viable en GPUs de consumo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y sus terminos deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX-oQ8e
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- oMLX (GitHub): https://github.com/jundot/omlx
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub Solstice-Labs: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
