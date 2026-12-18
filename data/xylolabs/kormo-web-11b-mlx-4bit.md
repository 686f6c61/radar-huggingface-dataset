# Xylolabs/KORMo-Web-11B-MLX-4bit

## Resumen

KORMo-Web-11B-MLX-4bit es una cuantización en 4 bits del modelo de lenguaje KORMo-Web-11B (originalmente publicado por KORMo-VL), realizada por Xylolabs en formato MLX para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base es un decoder de estilo Llama con 10,76 mil millones de parámetros; esta versión conserva únicamente la torre de lenguaje y elimina la torre de visión y el proyector de imagen del modelo multimodal original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 11B en equipos con memoria unificada moderada (el repositorio ocupa 6,6 GB) con una pérdida de precisión medida y documentada frente a BF16. Está orientado a generación de texto conversacional en coreano e inglés, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (transformer) |
| Parametros totales | 10,76B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe variante 8-bit del mismo autor |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizado 4-bit |

## Arquitectura y entrenamiento

El modelo base KORMo-Web-11B es un decoder transformer de estilo Llama con 10,76B parámetros. La versión aquí descrita es una conversión a MLX 4-bit del bloque de lenguaje, sin la torre de visión ni el proyector de imagen del modelo multimodal original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta ficha es la cuantización MLX 4-bit con métricas de fidelidad publicadas frente a BF16: divergencia KL de 0,048 en WikiText-2 (top-1 del 90,3%), 0,102 en chat (top-1 del 90,1%) y 0,038 en texto largo (top-1 del 91,1%). El autor también publica una variante 8-bit con pérdidas mucho menores (KL de 0,00065 en WikiText-2, top-1 del 98,7%).

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y respuesta a instrucciones en formato chat.
- Procesamiento de textos largos (se reportan métricas específicas de "long-text").
- Capacidad multilingüe limitada a coreano e inglés.
- No incluye capacidades de visión en esta versión (torre de visión eliminada).
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Asistente conversacional en coreano para atención al cliente: el modelo puede mantener diálogos multi-turno en coreano e inglés, adecuado para mercados coreanos donde se requiere fluidez nativa.
- Generación de contenido en coreano: redacción de textos, resúmenes y respuestas en aplicaciones locales en Mac con Apple Silicon.
- Prototipado rápido en portátiles Apple: al ocupar 6,6 GB en 4-bit, permite iterar sobre prompts y flujos conversacionales sin GPU dedicada.
- Procesamiento de documentos largos en coreano: las métricas de long-text sugieren estabilidad en contextos extensos, útil para resumen y extracción.
- Chatbot embebido en aplicaciones de escritorio macOS: integración mediante `mlx-lm` en apps nativas con memoria unificada.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de 4-bit frente a 8-bit o BF16 en tareas de generación.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (según la model card):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Long-text KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 6,56 GB | 0,048169 | 90,309% | 0,101587 | 90,059% | 0,037632 | 91,113% |
| MLX 8-bit | 11,43 GB | 0,000651 | 98,740% | 0,001227 | 98,804% | 0,000587 | 98,900% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~6,6 GB para los pesos en 4-bit, más overhead de contexto y KV cache.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4) con memoria unificada; la librería MLX no está pensada para GPU NVIDIA.
- Cabe en Mac con 16 GB de memoria unificada; en 8 GB puede ser ajustado según longitud de contexto.
- Despliegue: `mlx-lm` (versión 0.32.2 recomendada por el autor) mediante `mlx_lm.generate` y `mlx_lm.chat`.
- No compatible directamente con vLLM, llama.cpp, Ollama ni TGI en su formato MLX actual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KORMo-Web-11B-MLX-4bit | 10,76B | No disponible | Apache 2.0 | MLX 4-bit | Solo texto, coreano/ingles |
| KORMo-Web-11B-MLX-8bit | 10,76B | No disponible | Apache 2.0 | MLX 8-bit | Mayor fidelidad, 11,4 GB |
| KORMo-Web-11B (base) | 10,76B | No disponible | Apache 2.0 | safetensors | Multimodal original (con vision) |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Elimina la torre de visión y el proyector: no puede procesar imágenes.
- Cuantización 4-bit con pérdida medible: top-1 del ~90% frente a BF16, lo que implica degradación en tareas sensibles a precisión.
- Idiomas limitados a coreano e inglés; no hay soporte documentado de español.
- No se documenta tool calling, agentes ni modo razonamiento, lo que limita su uso en pipelines agénticos.
- Longitud de contexto no especificada: no se puede garantizar comportamiento en ventanas muy largas.
- Dependencia exclusiva de MLX y Apple Silicon: no hay despliegue estándar en servidores NVIDIA.
- Riesgo de alucinación no cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el aviso del autor sobre la conversión.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Variante 8-bit: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
