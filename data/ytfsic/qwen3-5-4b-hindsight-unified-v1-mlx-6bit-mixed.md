# ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed

## Resumen

Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed es una cuantizacion en formato MLX de 6 bits mixtos del modelo Qwen3.5-4B-Hindsight-Unified-v1, un ajuste fino de Qwen3.5-4B orientado especificamente a tareas de memoria de agentes. Lo publica el usuario ytfsic bajo licencia Apache-2.0 y esta pensado para ejecutarse en Apple Silicon mediante mlx-lm o vllm-mlx. El modelo resuelve un problema concreto: sustituir multiples llamadas a LLM pesados dentro del pipeline de memoria Hindsight (extraccion de hechos y entidades, consolidacion, deduplicacion, actualizacion de modelos mentales y enrutamiento de reflexion) por un unico modelo local de 4B que devuelve JSON estricto.

La arquitectura subyacente es Qwen3.5 con atencion hibrida DeltaNet (Gated DeltaNet), una variante que combina capas de atencion lineal con proyecciones de compuerta. El modelo tiene 4.205.751.296 parametros totales (aproximadamente 4,2 mil millones) y esta entrenado para operar en ingles y portugues. Su relevancia actual radica en que permite desplegar un pipeline de memoria de agentes completamente local en un Mac de 16 GB de RAM, sin depender de APIs externas ni de GPUs de datacenter.

Esta version concreta es una cuantizacion mixta: mantiene embeddings, lm_head y proyecciones de atencion lineal en 8 bits, las capas MLP en 6 bits, y las 48 proyecciones de compuerta in_proj_{a,b} de Gated DeltaNet en BF16 sin cuantizar. El resultado es un peso de 3,60 GiB que conserva la precision critica para la salida JSON estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (atencion lineal) y capas de atencion estandar, base Qwen3.5 |
| Parametros totales | 4.205.751.296 (aprox. 4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 6-bit mixto (group_size=64): 8 bits en embeddings, lm_head y proyecciones de atencion; 6 bits en MLP; BF16 sin cuantizar en las 48 proyecciones de compuerta in_proj_{a,b} de DeltaNet |
| Idiomas soportados | Ingles (en), portugues (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repo | 3,9 GB (pesos cuantizados 3,60 GiB) |
| Modelo base | ytfsic/Qwen3.5-4B-Hindsight-Unified-v1 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer con atencion hibrida que incorpora capas Gated DeltaNet (atencion lineal con compuertas) junto a capas de atencion estandar. La cuantizacion MLX aplicada emplea un quant_predicate personalizado que preserva en alta precision los componentes mas sensibles: embeddings, lm_head, proyecciones de atencion y las 48 proyecciones de compuerta in_proj_{a,b} de DeltaNet, que se mantienen en BF16. Las capas MLP se cuantizan a 6 bits con group_size=64. Esta estrategia mixta busca mantener la fidelidad de la salida estructurada (JSON estricto) minimizando el uso de memoria.

El ajuste fino del modelo base esta orientado a las tareas del pipeline Hindsight: extraccion de hechos y entidades con etiquetas de entidad (ENTITY LABELS), consolidacion de memoria, deduplicacion, actualizacion y retraccion de modelos mentales, y enrutamiento de reflexion con llamadas a herramientas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card recomienda mantener el modo thinking desactivado (enable_thinking=false) y usar penalizaciones de muestreo neutras (repeat_penalty=1.0, presence_penalty=0.0) para las tareas de extraccion.

## Capacidades

- Extraccion de hechos y entidades a partir de texto conversacional, con etiquetas de entidad (ENTITY LABELS) y salida en JSON estricto.
- Consolidacion de memoria: sintesis y fusion de recuerdos dispersos en representaciones consolidadas.
- Deduplicacion de entradas de memoria.
- Actualizacion y retraccion de modelos mentales (mental models) de agentes.
- Enrutamiento de reflexion (Reflect routing) y generacion de llamadas a herramientas (tool calls) en formato estructurado.
- Generacion de texto conversacional y salida estructurada JSON validable contra esquema.
- Capacidades bilingues en ingles y portugues.
- Integracion con el pipeline Hindsight de vectorize-io mediante API compatible con OpenAI.
- Soporte de modo thinking (etiquetas think) desactivable; la model card recomienda desactivarlo para tareas de extraccion.

## Casos de uso

- Pipeline de memoria de agentes con Hindsight: el modelo sustituye todas las llamadas generativas del pipeline (Retain, Consolidation, Mental Models, Reflect) por un unico modelo local de 4B, reduciendo coste y latencia frente a multiples LLM pesados.
- Extraccion de hechos en produccion: procesar transcripciones de conversaciones para extraer hechos y entidades en JSON estricto, integrable en un servidor vllm-mlx con response_format json_schema.
- Consolidacion nocturna de memoria: ejecutar trabajos por lotes que fusionan y deduplican recuerdos almacenados, aprovechando la ventana de contexto y la salida estructurada del modelo.
- Asistente personal local en Mac: desplegar un agente con memoria persistente en un Apple Silicon de 16 GB usando la cuantizacion de 3,60 GiB, sin conexion a servicios externos.
- Enrutamiento de herramientas en agentes: decidir que herramienta invocar y generar la llamada en JSON, con la opcion de derivar consultas pesadas a un modelo mayor mediante el enrutamiento hibrido por operacion de Hindsight.
- Procesamiento bilingue EN/PT: atender flujos de extraccion y consolidacion en ingles y portugues dentro de la misma infraestructura local.
- Prototipado e investigacion en memoria de agentes: experimentar con tecnicas de consolidacion y retraccion de memoria usando pesos abiertos Apache-2.0 y re-cuantizables desde el modelo BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 3,60 GiB de pesos en esta cuantizacion MLX 6-bit mixta; el repo completo ocupa 3,9 GB.
- GPU recomendadas: Apple Silicon (M-series) con 16-24 GB o mas de memoria unificada; la model card indica que esta variante esta pensada para Macs de 16 GB con RAM ajustada.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 16 GB o superior. Para GPUs NVIDIA/AMD se recomienda la variante GGUF (UD-Q5_K_XL para GPU de 8 GB o mas, UD-Q4_K_XL para GPU de 6 GB).
- Opciones de despliegue: vllm-mlx (>= 0.5.0, API OpenAI con JSON Schema estricto), mlx-lm (>= 0.32.2), llama.cpp/Ollama/LM Studio con la variante GGUF. Se recomienda almacenar los pesos en el SSD interno del Mac.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La configuracion sugerida para vllm-mlx usa --max-num-seqs 1 y --disable-prefix-cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed (este) | 4,2 B | no disponible | MLX safetensors 6-bit mixto | Apache-2.0 | Optimizado para Apple Silicon, 3,60 GiB, tareas Hindsight |
| Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit | 4,2 B | no disponible | MLX 8-bit | Apache-2.0 | Referencia de calidad nativa MLX, 4,17 GiB, mismas tareas |
| Qwen3.5-4B-Hindsight-Unified-v1-GGUF | 4,2 B | no disponible | GGUF (imatrix + DeltaNet-safe) | Apache-2.0 | Multiplataforma (llama.cpp, Ollama, LM Studio), 2,71-4,18 GiB |
| Qwen3.5-4B-Hindsight-Unified-v1 (BF16) | 4,2 B | no disponible | safetensors BF16 | Apache-2.0 | Pesos completos, 7,83 GiB, para vLLM/SGLang/Transformers y re-cuantizacion |

## Limitaciones y advertencias

- El modelo esta ajustado especificamente para tareas del pipeline Hindsight; su rendimiento en tareas genericas de proposito general no esta documentado y puede ser inferior al de Qwen3.5-4B sin ajustar.
- Solo soporta ingles y portugues de forma declarada; el uso en otros idiomas no esta garantizado.
- Riesgo de alucinacion en la extraccion de hechos y entidades: en produccion conviene validar la salida JSON contra esquema y aplicar verificacion posterior.
- El servidor estandar mlx_lm.server no impone restricciones de gramatica para response_format json_schema; para JSON estricto en produccion hay que usar vllm-mlx o llama-server Metal con LLGuidance.
- La model card recomienda mantener el modo thinking desactivado y penalizaciones neutras; desviarse de esta configuracion puede degradar la calidad de la salida estructurada.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribucion correspondiente.
- La cuantizacion a 6 bits puede introducir perdida de precision frente a la variante de 8 bits o BF16; para maxima fidelidad se recomienda la variante MLX 8-bit o BF16.
- No se dispone de datos de benchmarks ni de evaluacion independiente del rendimiento en tareas de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-6bit-mixed
- Modelo base BF16: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1
- Variante MLX 8-bit: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-MLX-8bit
- Variante GGUF: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-GGUF
- Coleccion Hindsight Unified v1: https://huggingface.co/collections/ytfsic/hindsight-unified-v1-local-memory-models-qwen35-4b-6b133eb81bdcb8bbbf1a44cc
- Repositorio Hindsight (vectorize-io): https://github.com/vectorize-io/hindsight
- Modelo de embeddings Hindsight: https://huggingface.co/hindsight-ai/hs-embed-1
- Modelo de reranking Hindsight: https://huggingface.co/hindsight-ai/hs-rerank-1
