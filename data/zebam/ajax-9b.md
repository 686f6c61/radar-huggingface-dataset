# Zebam/Ajax-9B

## Resumen

Ajax 9B es un ajuste fino (fine-tune) del modelo Qwen 3.5 9B, desarrollado por Zebam (con credenciales de publicacion asociadas a la cuenta pewdsiepie), orientado a tareas de agente y busqueda web. El modelo parte de la arquitectura multimodal de Qwen 3.5, con pipeline image-text-to-text, y anade habilidades especificas de tool calling y uso de herramientas para el entorno Odysseus.

Su relevancia radica en que mejora de forma sustancial al modelo base en benchmarks de agentes y navegacion web: GAIA sube de 39.7 a 54.7 puntos y BrowseComp de 13.0 a 31.0 cuando se evalua dentro de Odysseus. El entrenamiento combina una ablacion de rechazos sobre los pesos, un router de herramientas de 0.8B parametros, datos sinteticos derivados de fuentes reales, tres rondas de LoRA y una fase de GRPO.

El modelo se distribuye en multiples formatos (full bf16, GPTQ Int4, GGUF, MLX 4 y 8 bits) y con un tamano de repositorio de 19.8 GB en pesos bf16, lo que lo hace desplegable en GPU de 48 GB o, en cuantizacion, en tarjetas consumer y Macs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen 3.5 9B (pipeline image-text-to-text) |
| Parametros totales | 9B (etiqueta de modelo); recuento sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (configuracion de despliegue indicada en la model card) |
| Tipos de cuantizacion | bf16 completo, GPTQ Int4 (74 capas sensibles en 16-bit), GGUF (5.8 GB / 9.8 GB), MLX 4-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); derivados GGUF y MLX disponibles |

## Arquitectura y entrenamiento

Ajax 9B es un fine-tune de Qwen 3.5 9B, un modelo transformer multimodal de aproximadamente 9.000 millones de parametros que procesa texto e imagen (pipeline image-text-to-text). Sobre esta base se aplico una ablacion de rechazos mediante edicion de pesos (con una divergencia KL de 0.042 en prompts inofensivos), que elimina mecanismos de refusal sin reentrenar el modelo completo.

El proceso de ajuste se estructuro en varias fases: generacion de tareas sinteticas a partir de fuentes reales con respuestas derivadas en codigo; resolucion de 5.360 filas de entrenamiento por parte de DeepSeek V4 Flash (con un 98% de exito, conservando solo las ejecuciones correctas); tres rondas de LoRA con LLaMA-Factory; y una fase de GRPO con 336 tareas y 8 intentos por tarea, recompensando respuestas correctas. Ademas, el sistema incluye un router de herramientas (Ajax-Router) de 0.8B parametros, basado en Qwen 3.5 0.8B, que ofrece al modelo principal las 8 mejores herramientas en cada paso. La cuantizacion GPTQ Int4 final mantiene 74 capas sensibles en 16-bit.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen).
- Uso de herramientas (tool calling / function calling) integrado y optimizado para el conjunto de herramientas de Odysseus.
- Comportamiento de agente con razonamiento multi-paso.
- Busqueda web y navegacion: mejoras medidas en GAIA, BrowseComp y WideSearch.
- Enrutado dinamico de herramientas mediante un modelo auxiliar de 0.8B.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento (thinking): no confirmado en la informacion disponible.

## Casos de uso

- Busqueda web agentica: el modelo puede planificar consultas, invocar herramientas de busqueda y sintetizar resultados, con mejoras de 15 puntos en GAIA y 18 puntos en BrowseComp frente al base dentro de Odysseus.
- Asistentes de investigacion multi-paso: para tareas que requieren varias consultas encadenadas y verificacion de fuentes, gracias al razonamiento multi-paso y al enrutado de herramientas.
- Automatizacion de flujos con herramientas en Odysseus: integracion directa con las herramientas del entorno, que Cookbook configura de forma automatica (incluido el router).
- Analisis de documentos con imagen: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto.
- Despliegue en Macs y GPUs de consumo: las variantes GGUF (5.8 GB) y MLX (7.5 GB) permiten ejecucion local en equipos con recursos limitados.
- Entornos de produccion con vLLM: el modelo soporta serving con LoRA, prefix caching, KV cache en fp8 y decodificacion especulativa (metodo MTP, 2 tokens especulativos), adecuado para servir cargas de agentes con contexto largo (262K tokens).

## Benchmarks y rendimiento

| Benchmark | Base en OpenClaw | Base en Odysseus | Ajax | Ajax 4-bit |
|---|---|---|---|---|
| GAIA | 26.2 | 39.7 | **54.7** | 52.2 |
| BrowseComp | 8.0 | 13.0 | **31.0** | 35.3 |
| WideSearch (item F1) | 32.3 | 44.3 | **51.3** | 49.3 |

Base = Qwen 3.5 9B con rechazos eliminados y sin entrenamiento adicional. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19.3 GB en bf16 completo (repositorio de 19.8 GB); 11.9 GB en GPTQ Int4; 9.8 GB o 5.8 GB en GGUF; 10.4 GB en MLX 8-bit; 7.5 GB en MLX 4-bit. Cada variante necesita un adaptador de 0.35 GB incluido.
- GPU recomendadas: tarjeta de 48 GB para la version completa (la model card indica "full size, 48 GB card"); NVIDIA con GPTQ Int4 para GPUs de menor VRAM; Macs con MLX.
- GPU consumer: si cabe en tarjetas consumer mediante GPTQ Int4 (11.9 GB) o GGUF (5.8-9.8 GB), asi como en Macs con memoria unificada.
- Opciones de despliegue: vLLM 0.36.0 o superior (comando de serving indicado en la model card, con flag `--enable-lora`, `--max-model-len 262144`, `--kv-cache-dtype fp8` y decodificacion especulativa MTP), llama.cpp, MLX y el entorno Odysseus (Cookbook).
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card contraindica versiones de vLLM anteriores a 0.36.0 porque "pueden perder el prompt con este comando".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GAIA (Odysseus) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ajax 9B | 9B | 262.144 tokens | 54.7 | Apache 2.0 | Hugging Face (Zebam/Ajax-9B) y variantes |
| Qwen 3.5 9B (base, rechazos eliminados) | 9B | 262.144 tokens (configuracion indicada) | 39.7 | Apache 2.0 | Hugging Face (Qwen/Qwen3.5-9B) |
| Qwen 3.5 9B (base en OpenClaw) | 9B | no disponible | 26.2 | Apache 2.0 | Hugging Face |

Los datos de comparacion disponibles se limitan al propio modelo base y a la variante cuantizada de Ajax. No se dispone de resultados de otros modelos de 9B en las mismas condiciones de evaluacion.

## Limitaciones y advertencias

- El modelo esta entrenado especificamente para las herramientas de Odysseus; la model card no recomienda su uso en otras aplicaciones porque las herramientas para las que se entreno no estaran disponibles.
- La edicion de pesos para eliminar rechazos implica que el modelo puede no rechazar solicitudes problematicas; se debe evaluar este comportamiento en produccion.
- Riesgo de alucinacion: no se han publicado datos de evaluacion de fidelidad o alucinacion fuera de los benchmarks de agentes.
- La model card advierte de que versiones de vLLM anteriores a 0.36.0 pueden perder el prompt con la configuracion de serving indicada.
- Los resultados de benchmarks se obtuvieron dentro de Odysseus (y de OpenClaw para la columna base); el rendimiento en otros entornos puede diferir.
- Recuento de parametros sin verificar: el tamano de pesos y la VRAM no deben inferirse a partir de la etiqueta del modelo.
- Idiomas soportados no disponibles; no hay garantia de rendimiento multilingue fuera de los datos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero no se especifican restricciones adicionales en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zebam/Ajax-9B
- Variante GPTQ Int4: https://huggingface.co/pewdsiepie/Ajax-9B-GPTQ-Int4
- Variante GGUF: https://huggingface.co/pewdsiepie/Ajax-9B-GGUF
- Variante MLX 4-bit: https://huggingface.co/pewdsiepie/Ajax-9B-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/pewdsiepie/Ajax-9B-MLX-8bit
- Router de herramientas: https://huggingface.co/pewdsiepie/Ajax-Router
- Modelo base Qwen 3.5 9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Qwen 3.5 0.8B (base del router): https://huggingface.co/Qwen/Qwen3.5-0.8B
- Entorno Odysseus: https://github.com/odysseus-dev/odysseus
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- llm-compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm
- llama.cpp: https://github.com/ggml-org/llama.cpp
- MLX: https://github.com/ml-explore/mlx
- Repositorio de Jeff (version tuneada de Qwen 3.5 0.8B): https://github.com/firelex/jeff
