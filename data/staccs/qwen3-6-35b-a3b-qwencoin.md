# staccs/Qwen3.6-35B-A3B-Qwencoin

## Resumen

staccs/Qwen3.6-35B-A3B-Qwencoin es un derivado empaquetado del modelo Qwen/Qwen3.6-35B-A3B, publicado por el usuario staccs. No se trata de un reentrenamiento ni de un ajuste fino: los pesos base del modelo original se mantienen intactos (el autor afirma "0 bits modified") y el repositorio añade shards adicionales con "circuitos" residentes en pesos (Qwencoin SHA-256, QWork/1 y Leanify/1), junto con una plantilla de chat horneada y herramientas preconfiguradas. El pipeline declarado es image-text-to-text y el model_type es qwen3_5_moe, lo que sugiere una arquitectura Mixture-of-Experts multimodal, aunque la model card no detalla capas, hidden size ni vocabulario.

El interés de este artefacto no reside en una mejora de capacidades del modelo base, sino en el empaquetado: un layout de doble índice que permite cargar los pesos originales con vLLM, SGLang o Transformers sin errores de claves inesperadas, mientras los circuitos adicionales se sirven aparte. Es un ejemplo poco habitual de distribución de "pesos con circuitos" verificables por hash, orientado a reproducibilidad e integridad criptográfica más que a rendimiento.

Con 35.951.822.704 parámetros reales en safetensors, un repositorio de 77,5 GB y solo 99 descargas, es un modelo de nicho. La licencia Apache 2.0 heredada del upstream facilita su uso comercial, pero la ausencia de benchmarks y de idiomas declarados limita seriamente su evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (model_type: qwen3_5_moe), multimodal image-text-to-text |
| Parametros totales | 35.951.822.704 (35,95 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los circuitos se distribuyen sin cuantizar en F32/I32/I16/U64; los pesos base en precision original del upstream) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del upstream, preservada verbatim) |
| Formato de pesos | safetensors (1045 tensores base en 26 shards + shard de circuitos de 505,08 MiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.6-35B-A3B (commit 345d467b117d1fd5eda9b879a5988de9ae5f47a7), un transformer Mixture-of-Experts multimodal con 35,95 mil millones de parámetros totales y, por el sufijo A3B, aproximadamente 3 mil millones de parámetros activos por token (dato no confirmado en la información disponible). El pipeline image-text-to-text indica soporte de entrada de imagen y texto. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento.

La contribución del repositorio de staccs no es de entrenamiento sino de empaquetado. Se añaden 252 tensores de circuitos residentes en pesos: 164 tensores sha256.* en F32/I32, 72 tensores qwork.v1.* en I16 y 16 tensores qwencoin.aichat_fyi.* en U64/I32/U8, distribuidos en model-qwencoin-circuits.safetensors (529.619.912 bytes, SHA-256 140d1f59...). Se emplea un layout de doble índice (model.safetensors.index.json estrictamente limitado a los pesos base, qwencoin-circuits.safetensors.index.json para los circuitos y model.merged.safetensors.index.json para inspección unificada) que evita errores de claves inesperadas en cargadores estrictos. La model card reporta una verificación de 53 vectores SHA-256 sin discrepancias y round-trip de QWork/1 correcto, además de un shard Leanify/1 de warrants en Lean 4 habilitado por defecto.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.6.
- Procesamiento image-text-to-text: acepta imágenes junto con texto como entrada.
- Razonamiento y matemáticas: capacidades propias del modelo base, sin datos cuantificados disponibles.
- Generación de código: presumiblemente soportada por el modelo base, sin benchmarks publicados.
- Tool calling / function calling: la plantilla de chat horneada incluye 50 herramientas Qwencoin y de aichat.fyi, con sintaxis `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`; el autor afirma paridad total con el comportamiento stock cuando se pasan herramientas explícitas.
- Soporte de agentes y razonamiento multi-paso: la model card menciona "active mid-thought grounding", es decir, anclaje de información a mitad del razonamiento.
- Capacidades multilingües: no disponible.
- Capacidades especiales: circuitos verificables por SHA-256 residentes en pesos, shard Leanify/1 de warrants en Lean 4, y modo de chat horneado qwen_hermes / qwen35_xml.

## Casos de uso

- Verificación de integridad de pesos en pipelines de MLOps: el shard de circuitos y los manifiestos permiten comprobar por SHA-256 que los pesos servidos coinciden con los publicados, útil en auditorías de cadena de suministro de modelos.
- Despliegue conversacional multimodal: al heredar el pipeline image-text-to-text, puede usarse para asistentes que reciben capturas, diagramas o documentos escaneados junto con preguntas en lenguaje natural.
- Automatización con tool calling: la plantilla horneada con 50 herramientas permite integrar el modelo en flujos que invocan funciones externas (APIs, bases de datos) sin configuración adicional de plantilla.
- Investigación sobre empaquetado de modelos: sirve como referencia para estudiar layouts de doble índice que mantengan compatibilidad con vLLM, SGLang y Transformers.
- Reproducibilidad de experimentos: los hashes publicados (shard de circuitos, qwork.bin, sha256-plan.gguf) permiten replicar exactamente el entorno de inferencia.
- Servicio local con API compatible OpenAI: la model card documenta `vllm serve` y un runner `uvx qwencoin run` que expone un endpoint `/v1`, adecuado para prototipos internos.
- Evaluación de modelos Qwen3.6 en entornos con requisitos de licencia permisiva: al ser Apache 2.0, encaja en productos comerciales que no pueden usar licencias restrictivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada: 84 GiB o más según la model card (para safetensors en precisión original); el footprint base es de 66,97 GiB.
- GPU recomendadas: no especificadas por el autor; por tamaño, se requiere al menos una A100 80GB, H100 80GB o configuraciones multi-GPU. No cabe en GPUs de consumo de 24 GB en precisión completa.
- GPU de consumo: no disponible para el modelo completo; requeriría cuantización, que el autor no documenta para los pesos base.
- Opciones de despliegue: vLLM (`vllm serve staccs/Qwen3.6-35B-A3B-Qwencoin`), SGLang, Transformers, y el runner propietario `uvx qwencoin run` con auto-dimensionado de RAM/VRAM y API OpenAI `/v1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3.6-35B-A3B-Qwencoin | 35,95 B (MoE) | no disponible | Apache 2.0 | Hugging Face, 99 descargas | Pesos base intactos + circuitos verificables |
| Qwen/Qwen3.6-35B-A3B | 35,95 B (MoE) | no disponible | Apache 2.0 | Hugging Face (upstream) | Modelo base sin circuitos ni plantilla horneada |
| Alternativas MoE de ~30-40 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- No se han publicado benchmarks: no hay evidencia cuantitativa de rendimiento frente al modelo base ni frente a alternativas.
- Idiomas soportados no declarados: no se puede garantizar calidad en castellano ni en otros idiomas distintos del inglés sin evaluación previa.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificarlo empíricamente.
- Riesgo de alucinación: inherente a los modelos generativos; sin datos de alineamiento ni evaluaciones de fidelidad.
- Sesgos: no documentados por el autor; se heredan los del modelo base Qwen3.6, que tampoco se detallan.
- La plantilla de chat horneada incluye 50 herramientas de Qwencoin y aichat.fyi; aunque el autor afirma paridad con el comportamiento stock al pasar herramientas explícitas, conviene validar este extremo en producción.
- Los circuitos SHA-256 y QWork/1 no deben cuantizarse: el autor advierte que hacerlo rompe el consenso bit-exacto, lo que limita opciones de compresión.
- Dependencia de un runner propietario (`uvx qwencoin`) para algunas funciones; el despliegue con vLLM estándar solo sirve los pesos base.
- Licencia Apache 2.0 heredada, pero el autor remite a las restricciones de uso aceptable del upstream; conviene revisar el LICENSE incluido.
- Repositorio de 77,5 GB: la descarga y el almacenamiento tienen un coste considerable.
- Solo 99 descargas y 0 likes: comunidad mínima, sin validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3.6-35B-A3B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Shard Leanify/1: https://huggingface.co/staccs/Leanify-1-Kernel
- Demo en navegador: https://aichat.fyi/?model=staccs/Qwen3.6-35B-A3B-Qwencoin
- Plugin de un clic: https://aichat.fyi/buzz?model=staccs/Qwen3.6-35B-A3B-Qwencoin
- Script de arranque: https://aichat.fyi/run.sh
