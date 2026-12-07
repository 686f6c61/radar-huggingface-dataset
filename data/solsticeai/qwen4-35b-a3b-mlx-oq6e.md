# SolsticeAI/Qwen4-35B-A3B-MLX-oQ6e

## Resumen

Qwen4-35B-A3B-MLX-oQ6e es una cuantizacion de precision mixta en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y cuantizado por SolsticeAI. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades de vision y texto, pensado para ejecutarse en entornos Apple Silicon mediante la libreria MLX. La cuantizacion oQ6e aplica una asignacion de bits por sensibilidad de capa medida, con refit de escalas por minimos cuadrados ponderados y refinamiento de codigo tipo Hessian, manteniendo la cabeza MTP (multi-token prediction).

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 56.823.261.843 parametros totales, de los cuales solo una fraccion se activa por token (segun la nomenclatura A3B, aproximadamente 3 mil millones de parametros activos). Esta cuantizacion concreta ocupa 48,72 GB distribuidos en 10 shards y 3260 tensores, y esta pensada para inferencia local en hardware Apple con suficiente memoria unificada.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal MoE de gran tamano en formato MLX con licencia Apache-2.0, algo poco habitual en el ecosistema de cuantizaciones para Apple Silicon. No obstante, la model card advierte que no se han publicado resultados de benchmarks de calidad de generacion para esta cuantizacion concreta, solo pruebas de humo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal, transformer con vision; familia Qwen4 |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | aproximadamente 3 mil millones (nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e (precision mixta, 6 bits efectivos, MTP conservado) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, 3260 tensores, 48,72 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE y capacidad multimodal (image-text-to-text). La nomenclatura A3B indica que, pese a los aproximadamente 56,8 mil millones de parametros totales, solo alrededor de 3 mil millones se activan por token, lo que reduce el coste computacional en inferencia. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion oQ6e de SolsticeAI aplica un esquema de precision mixta con asignacion de bits guiada por sensibilidad de capa medida, refit de escalas mediante minimos cuadrados ponderados y refinamiento de codigo tipo Hessian. La tabla n-gram se cuantiza con su propia politica (minimo 4 bits) y se conserva la cabeza MTP (`preserve_mtp`). El proceso se realizo en Linux con GPU NVIDIA usando el backend CUDA de MLX, portando el kernel de refinamiento de Metal a `mx.fast.cuda_kernel` y verificandolo byte a byte contra una implementacion de referencia. La calibracion uso 128 muestras de 512 tokens (adaptativo hasta 1024) sobre los pesos BF16 reales.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Comprension de imagenes y texto (pipeline image-text-to-text).
- Capacidad multimodal: entrada conjunta de imagen y texto.
- Cabeza MTP (multi-token prediction) conservada en esta cuantizacion.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a en y zh segun los metadatos.
- Modo de razonamiento extendido (thinking): no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamano de 48,72 GB permiten ejecutar el modelo en Macs con memoria unificada elevada (por ejemplo, configuraciones de 64 GB o superiores), sin depender de GPUs dedicadas.
- Analisis de imagenes y documentos: al ser un modelo image-text-to-text, puede emplearse para describir imagenes, extraer informacion de capturas o responder preguntas sobre contenido visual en un flujo local.
- Prototipado de asistentes multimodales: util para desarrolladores que quieran construir demos de conversacion con imagen y texto en entornos macOS, usando `mlx_vlm.load` directamente desde el repositorio.
- Procesamiento de contenido en chino e ingles: adecuado para tareas de traduccion, resumen o generacion en esos dos idiomas, dado el soporte declarado.
- Experimentacion con modelos MoE cuantizados: sirve como banco de pruebas para estudiar el impacto de la cuantizacion oQ6e en un MoE multimodal, comparando con el modelo base BF16.
- Integracion en pipelines de investigacion: al conservar la cabeza MTP, permite estudiar decodificacion especulativa o multi-token prediction en un entorno MLX.
- Despliegue en herramientas tipo LM Studio: los pesos estan en la raiz del repositorio, por lo que cargadores estilo LM Studio o `mlx_vlm.load` los localizan directamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de benchmarks de calidad de generacion para esta cuantizacion; solo se realizo una comprobacion de integridad (CHECK_OK) y una prueba de humo (respuesta "France → Paris" y un fragmento de Fibonacci correcto). Tampoco se dispone de datos de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 48,72 GB, por lo que se necesita un equipo con al menos esa cantidad de memoria disponible mas el overhead de inferencia (contexto, cache KV). En la practica, se recomienda 64 GB o mas de memoria unificada.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (series M1/M2/M3/M4 con memoria unificada suficiente). No esta pensado para GPUs NVIDIA o AMD convencionales en su formato actual.
- Cabe en GPU de consumo: no en GPUs de consumo con 24 GB o menos; si en configuraciones Apple de gama alta con 64 GB o mas.
- Opciones de despliegue: MLX y `mlx_vlm` (carga directa desde el repositorio), runtime con soporte Qwen4 de oMLX, cargadores estilo LM Studio. Requiere `trust_remote_code` porque el codigo del tokenizer Qwen4 se incluye en el repositorio. Existe una version GGUF (llama.cpp) en otro repositorio del mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-oQ6e (esta ficha) | 56,8 mil millones (MoE, ~3B activos) | no disponible | apache-2.0 | MLX safetensors | Cuantizacion oQ6e, MTP conservado |
| Qwen/Qwen4-35B-A3B (base) | 56,8 mil millones (MoE, ~3B activos) | no disponible | apache-2.0 | safetensors BF16 | Modelo original sin cuantizar |
| SolsticeAI/Qwen4-35B-A3B-GGUF | no disponible | no disponible | apache-2.0 | GGUF | Misma base, formato llama.cpp |
| SolsticeAI/Qwen4-35B-A3B-MLX (multi-quant) | no disponible | no disponible | apache-2.0 | MLX safetensors | Repositorio con varias cuantizaciones MLX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks de calidad de generacion para esta cuantizacion; solo pruebas de humo, por lo que el impacto real de la cuantizacion oQ6e en la calidad no esta cuantificado.
- Idiomas limitados a ingles y chino segun los metadatos; el rendimiento en castellano no esta documentado.
- El modelo requiere `trust_remote_code` por incluir codigo del tokenizer, lo que implica ejecutar codigo del repositorio.
- El formato MLX limita su uso a entornos Apple Silicon; no es directamente portable a CUDA sin conversion.
- La longitud de contexto no esta especificada, lo que dificulta planificar casos de uso con ventanas largas.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 1 like, y fue creado y actualizado el mismo dia (7 de diciembre de 2026), lo que sugiere escasa validacion por parte de la comunidad.
- La construccion se realizo en Linux/NVIDIA con un port del kernel de refinamiento, no en un Mac; aunque se verifico byte a byte, es un punto a considerar para reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX-oQ6e
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio multi-quant MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Version GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- oMLX (GitHub): https://github.com/jundot/omlx
- GitHub de Solstice-Labs: https://github.com/Solstice-Labs
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- Sitio web: https://solsticeai.ml
