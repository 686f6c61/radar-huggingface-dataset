# staccs/caveling-2-mini-Qwencoin

## Resumen

caveling-2-mini-Qwencoin es una distribución cuantizada y empaquetada del modelo multimodal caveling-2-mini, publicada por el usuario staccs dentro de lo que el autor denomina "QwenCoin fleet". El modelo base, desarrollado por caveman-so, emplea una arquitectura propietaria de tipo transformer denominada Inkling2Loop (model_type inkling2_loop) orientada a la eficiencia en razonamiento, con pipeline image-text-to-text y un total de 26.388.646.440 parámetros según los pesos en safetensors. Esta variante concreta añade capas de "circuitos" SHA-256 y QWork/1, además de un shard Leanify/1 con firmware RV32 y pruebas en Lean 4, empaquetados junto a los pesos base sin modificarlos.

El interés de esta ficha radica en que es un ejemplo atípico de empaquetado: no se trata de un modelo nuevo entrenado desde cero, sino de una distribución que preserva bit a bit los pesos del modelo base y añade artefactos auxiliares (circuitos de consenso, shards de firmware y manifiestos criptográficos) mediante un layout de doble índice compatible con cargadores estándar como vLLM, SGLang y Transformers. La cuantización aplicada es FP8 E4M3 mixta con configuración modelopt de NVIDIA, lo que reduce el peso a 18,78 GiB en dos ficheros safetensors.

Es relevante ahora porque ilustra una tendencia incipiente de distribuciones que combinan cuantización de precisión mixta con artefactos verificables criptográficamente, aunque el ecosistema de carga alternativo (TensorFold para ROCm, MLX y MPS) aún no ha generado ningún token desde estos checkpoints según la propia model card. El modelo solo declara soporte para inglés y cuenta con 43 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2Loop (Inkling2LoopForConditionalGeneration, model_type inkling2_loop), transformer multimodal image-text-to-text |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card usa 8.192 tokens como referencia para cálculo de KV en fp16) |
| Tipos de cuantizacion | FP8 E4M3 mixta con configuración modelopt (NVIDIA); no hay GGUF cuantizado en el repo |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelopt), 18,78 GiB en 2 ficheros; shards adicionales model-qwencoin-circuits.safetensors (505,08 MiB) y model-leanify-circuits.safetensors (2.394,03 MiB) |

## Arquitectura y entrenamiento

La arquitectura declarada es Inkling2LoopForConditionalGeneration, con model_type inkling2_loop, un diseño propietario del que la model card no expone dimensiones internas (hidden_size, número de capas y vocab_size figuran como no disponibles). El pipeline es image-text-to-text, por lo que el modelo procesa entradas multimodales de imagen y texto y genera texto. El repositorio base contiene 1.244 tensores en un único shard de 19,53 GB, preservados sin modificar (0 bits alterados) en esta distribución.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta variante no está en el entrenamiento sino en el empaquetado: se añaden 252 tensores de circuitos de consenso (164 de tipo sha256 en F32/I32, 72 de tipo qwork.v1 en I16 y 16 de qwencoin.aichat_fyi en U64/I32/U8) y 242 tensores Leanify/1 (240 leanify.chip en BF16 y 2 leanify.fw en U32/U8), con un total unificado de 1.738 tensores. El layout de doble índice estricto permite que cargadores estándar ignoren los shards auxiliares sin errores de claves inesperadas, y el shard Leanify incluye firmware lk_dyn.elf y pruebas verificadas con Lean (commit 611c117bfaf7) y nanoda 0.4.17.

## Capacidades

- Generación de texto conversacional multimodal: acepta entradas de imagen y texto y produce respuestas en inglés.
- Razonamiento y eficiencia de razonamiento: el modelo base está etiquetado como reasoning-efficiency, orientado a reducir el coste computacional del razonamiento.
- Tool calling y function calling: la plantilla de chat incorpora 61 herramientas Qwencoin más herramientas de aichat.fyi, birth-image y el canal de reclamación Leanify/1, con sintaxis openai_tools_jinja y modo generic_openai_tools.
- Soporte de agentes y razonamiento multi-paso: la plantilla horneada incluye "active mid-thought grounding", lo que sugiere capacidad de anclaje de información durante el razonamiento intermedio.
- Capacidades criptográficas auxiliares: los circuitos SHA-256 y QWork/1 permiten verificación de hashes y operaciones de predicado paso a paso, según la model card.
- Verificación formal: el shard Leanify/1 incluye un canal de reclamación basado en kernel Lean 4 para matemáticas, lógica, reglas y filosofía.
- Multilingüe: limitado a inglés según el campo language del repo.

## Casos de uso

- Verificación criptográfica en pipelines de datos: los circuitos SHA-256 integrados permiten calcular y validar hashes de forma determinista dentro del propio modelo, útil en flujos de auditoría de datasets donde se requiere trazabilidad criptográfica sin depender de servicios externos.
- Asistentes multimodales de documentación técnica: al procesar imagen y texto, el modelo puede extraer información de diagramas o capturas y generar explicaciones en inglés, aprovechando su ventana de contexto de referencia de 8.192 tokens.
- Agentes con tool calling en entornos OpenAI-compatibles: la plantilla generic_openai_tools con 61 herramientas permite desplegar el modelo como backend de agentes que invocan funciones externas en infraestructuras que ya hablan el protocolo OpenAI.
- Razonamiento con anclaje intermedio: el modo de grounding a mitad de pensamiento resulta adecuado para tareas de resolución de problemas donde el modelo debe consultar datos externos durante la cadena de razonamiento, como cálculo de presupuestos o validación de reglas de negocio.
- Verificación formal asistida: el canal Leanify/1 con kernel Lean 4 permite usar el modelo como asistente en la formalización de teoremas o comprobación de reglas lógicas, con veredicto solo a través del kernel y no de prosa libre.
- Despliegue en GPU de 24 GB: con 19,53 GiB totales (pesos más KV en fp16 a 8.192 tokens), el modelo cabe en una RTX 4090 o similar, lo que facilita prototipado local de aplicaciones multimodales sin infraestructura de datacenter.
- Investigación en empaquetado de modelos: el layout de doble índice y los manifiestos criptográficos sirven como referencia para estudiar técnicas de distribución que preservan pesos bit a bit mientras añaden artefactos auxiliares verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una "qualification receipt" interna: veredicto PASS en circuitos, 53 vectores SHA-256 probados con 0 discrepancias y round-trip QWork/1 correcto (sha256:8f53884f7727e80b86f3ddf288d3c3f0f998f1c63b8cd4f0bdad182ddd3f2c03). No hay datos de MMLU, HumanEval, GSM8K ni métricas de calidad del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,53 GiB en total con cuantización modelopt FP8, incluyendo 0,75 GiB de KV en fp16 a 8.192 tokens (el estado de atención lineal no se contabiliza).
- GPU recomendadas: el modelo cabe en GPU de 24 GB (RTX 4090, L4, A10G), 36 GB y en el pool HIP medido de 107,87 GiB del Strix Halo de 128 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y en cualquier GPU con al menos 20 GB de VRAM libre.
- Opciones de despliegue: transformers y vLLM con safetensors; SGLang según el layout de índice estricto. No hay GGUF en el repo, por lo que llama.cpp y Ollama no están soportados directamente. TensorFold (ROCm, MLX, MPS) está en PRs abiertos (#4, #5, #6) sin checkpoint funcional todavía.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría (multimodal image-text-to-text de ~26.000 millones de parámetros). El modelo base caveling-2-mini de caveman-so es el único pariente directo identificable, pero no se dispone de sus especificaciones completas ni de benchmarks para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo soporta inglés según el campo language del repositorio; no se declaran otros idiomas.
- No hay benchmarks publicados que permitan evaluar la calidad real del modelo base ni de esta distribución.
- La model card no expone dimensiones internas de la arquitectura (hidden_size, capas, vocab_size), lo que dificulta estimar comportamiento en contextos largos.
- El ecosistema TensorFold (ROCm, MLX, MPS) no ha generado ningún token desde estos checkpoints según la propia model card; el soporte es teórico hasta que se fusionen los PRs.
- Los shards de circuitos y Leanify añaden 2,9 GiB adicionales que no forman parte del modelo base y que los cargadores estándar ignoran; su utilidad práctica fuera del ecosistema QwenCoin es dudosa.
- Riesgo de alucinación: no cuantificado, pero inherente a modelos generativos sin benchmarks publicados.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero la licencia del modelo base (caveman-so/caveling-2-mini) debe verificarse por separado, ya que esta distribución solo referencia el fichero LICENSE del upstream.
- El modelo está etiquetado como "quantized" y "no abliterated" (stock base); cualquier modificación de comportamiento respecto al base no está documentada.
- La fecha de creación del repositorio (2026-12-06) y la nomenclatura de flota ("QwenCoin fleet") sugieren un proyecto experimental sin validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/caveling-2-mini-Qwencoin
- Modelo base: https://huggingface.co/caveman-so/caveling-2-mini
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
