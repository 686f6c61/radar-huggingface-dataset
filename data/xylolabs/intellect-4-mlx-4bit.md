# Xylolabs/INTELLECT-4-MLX-4bit

## Resumen

INTELLECT-4-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo PrimeIntellect/INTELLECT-4, publicada por Xylolabs para su ejecución en Apple silicon. INTELLECT-4 es un modelo Mixture-of-Experts (MoE) derivado de DeepSeek-V4-Flash-Base, con 284.000 millones de parámetros totales y 13.000 millones activos, entrenado de forma nativa como modelo de lenguaje recursivo (RLM) para tareas agénticas de largo horizonte.

El checkpoint ocupa 164,07 GB repartidos en 44 shards. Los expertos enrutados se cuantizan a 4 bits con tamaño de grupo 64, mientras que la atención y los expertos compartidos conservan los pesos MXFP8 del modelo original; los embeddings, `lm_head` y las proyecciones `wo_a` se mantienen en 8 bits. Esta cuantización permite ejecutar un modelo de 284B en un Mac con 256 GB o más de memoria unificada, algo inviable con los pesos en BF16 o MXFP8.

La relevancia de esta ficha radica en que combina una ventana de contexto de 1 millón de tokens, capacidades de agente nativas (escritura de código Python en un kernel persistente, delegación a subagentes y compactación de contexto) y una licencia MIT que permite uso comercial sin restricciones, todo ello ejecutable en hardware de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (DeepSeek-V4-Flash), formato `deepseek_v4` en `mlx-vlm` |
| Parametros totales | 284B |
| Parametros activos | 13B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 4 bits (expertos enrutados, grupo 64), 8 bits (embeddings, `lm_head`, `wo_a`), MXFP8 (atención y expertos compartidos) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (44 shards, 164,07 GB) |

## Arquitectura y entrenamiento

INTELLECT-4 es un transformer MoE post-entrenado a partir de DeepSeek-V4-Flash-Base por Prime Intellect. El modelo base tiene 284B parámetros totales con 13B activos por token, lo que permite un coste de inferencia mucho menor que un modelo denso equivalente. El post-entrenamiento se realizó con `prime-rl` y `verifiers` para convertir el modelo en un RLM (Recursive Language Model) nativo: el modelo actúa escribiendo Python en un kernel persistente, invoca herramientas desde código, compacta su propio contexto para superar la ventana y delega subtareas a subagentes.

El modelo soporta tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`) y utiliza un renderer propio del repositorio `renderers` en lugar de una plantilla Jinja. La cuantización de Xylolabs se evaluó frente a los pesos MXFP8 originales con una divergencia KL media de 0,030862 y una tasa de acuerdo Top-1 del 94,09% sobre WikiText-2, chat y texto held-out (8.176 tokens predichos por split).

## Capacidades

- Generación de texto y razonamiento con tres niveles de esfuerzo configurables (`low`, `high`, `max`).
- Ejecución de código Python en un kernel persistente como mecanismo de acción nativo.
- Llamada a herramientas desde código (tool calling) y orquestación de agentes multi-paso.
- Delegación de subtareas a subagentes.
- Compactación autónoma de contexto para operar más allá de la ventana de 1M tokens.
- Capacidad de trabajo agéntico de largo horizonte (long-horizon agentic work).
- Modalidad exclusivamente textual: no soporta visión ni audio.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas de ingeniería de software: el modelo puede escribir y ejecutar código Python en un kernel persistente, lo que permite clonar repositorios, ejecutar tests y corregir errores en un bucle autónomo dentro de un harness como Prime Agent.
- Análisis de repositorios y bases de código extensas: la ventana de 1M tokens permite cargar ficheros completos y mantener el contexto de múltiples módulos sin truncamiento, algo crítico en tareas de refactorización o auditoría de seguridad.
- Agentes de investigación de largo horizonte: el modelo puede delegar subtareas a subagentes y compactar su contexto, lo que lo hace adecuado para pipelines que requieren decenas de pasos de razonamiento encadenado.
- Generación de código en pipelines de CI/CD: al soportar tool calling desde código y ejecución de Python, puede integrarse como agente que inspecciona fallos de build, propone parches y los valida ejecutando la suite de tests.
- Atención al cliente con contexto masivo: la ventana de 1M tokens permite mantener el historial completo de una conversación o un expediente documental extenso sin resumir ni perder información.
- Ejecución local en Apple silicon para prototipado y evaluación: al estar en formato MLX con 164 GB, un equipo Mac Studio con 256 GB de memoria unificada puede ejecutar el modelo sin depender de GPU NVIDIA ni de servicios en la nube.
- Tareas de conocimiento intensivo (knowledge work): según la evaluación publicada por Prime Intellect, el modelo obtiene un 62,0% en esta categoría y un 54,3% global, lo que lo sitúa como candidato para flujos de análisis documental y síntesis.

## Benchmarks y rendimiento

La model card de Xylolabs publica métricas de fidelidad de la cuantización frente a los pesos MXFP8 originales:

| Metrica | Valor |
|---|---|
| Tamano | 164,07 GB |
| Wiki KL | 0,060628 |
| Chat KL | 0,013632 |
| Held-out KL | 0,018327 |
| Mean KL | 0,030862 |
| Mean Top-1 | 94,09% |

La model card del modelo base (PrimeIntellect/INTELLECT-4) menciona una puntuación global del 54,3%, un 43,2% en coding y un 62,0% en knowledge work, evaluado en su harness RLM nativo (Prime Agent). No se detallan los benchmarks individuales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 164,07 GB, por lo que se recomienda un Mac con 256 GB o más de memoria unificada.
- GPU recomendadas: Apple silicon de gama alta con memoria unificada de 256 GB o superior (por ejemplo, Mac Studio con chip M3 Ultra de 256 GB). No aplica a GPU NVIDIA porque el formato es MLX.
- Cabe en GPU consumer: no en tarjetas consumer convencionales (RTX 4090 con 24 GB, etc.); el tamaño de pesos lo impide. Solo es viable en Apple silicon con memoria unificada muy alta.
- Opciones de despliegue: `mlx-vlm` 0.8.5 o superior, mediante el comando `mlx_vlm.generate`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en el formato MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| INTELLECT-4-MLX-4bit (esta ficha) | 284B totales, 13B activos | 1M | MIT | MLX 4-bit, 164 GB, Apple silicon |
| PrimeIntellect/INTELLECT-4 (base, MXFP8) | 284B totales, 13B activos | 1M | MIT | MXFP8, Hugging Face |
| Xylolabs/INTELLECT-4-GGUF | 284B totales, 13B activos | 1M | MIT | GGUF (otro formato de Xylolabs) |
| Xylolabs/INTELLECT-4-NVFP4 | 284B totales, 13B activos | 1M | MIT | NVFP4 (otro formato de Xylolabs) |
| Xylolabs/INTELLECT-4-Strata-tt-model | 284B totales, 13B activos | 1M | MIT | Strata (otro formato de Xylolabs) |

La model card del base menciona comparaciones con GLM-5.3 Flash, DeepSeek-V4-Flash-0731, Inkling 2 y Beam 1.0, pero no se aportan sus parámetros, contexto ni licencias en la información disponible.

## Limitaciones y advertencias

- Es una cuantización de 4 bits de los expertos enrutados: aunque el acuerdo Top-1 es del 94,09%, existe una divergencia KL media de 0,030862 frente a los pesos MXFP8, lo que implica una pérdida de fidelidad frente al modelo original.
- El modelo es exclusivamente textual: no soporta visión, audio ni otras modalidades.
- Los idiomas soportados no están documentados en la información disponible; no se puede asumir cobertura multilingüe sin verificación.
- Riesgo de alucinación: no se han publicado tasas de alucinación específicas para esta cuantización; el modelo base es un LLM de 284B y, como tal, es susceptible de generar contenido incorrecto.
- Requiere un harness específico (Prime Agent) y un renderer propio; no usa una plantilla Jinja estándar, lo que complica la integración con frameworks de chat convencionales.
- El formato MLX limita el despliegue a Apple silicon; no es ejecutable en GPU NVIDIA ni en servidores Linux con CUDA sin reconvertir los pesos.
- La licencia MIT permite uso comercial sin restricciones, pero se recomienda revisar el fichero `NOTICE` que lista los cambios respecto al modelo original.
- La cuantización fue realizada por Xylolabs y evaluada con 8.176 tokens por split; los resultados de fidelidad pueden variar en dominios distintos a WikiText-2, chat y texto held-out.
- El tamaño de 164 GB exige hardware de gama muy alta (256 GB de memoria unificada), lo que restringe su uso a entornos de prototipado o evaluación, no a producción en clústeres convencionales.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/INTELLECT-4-MLX-4bit
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Versión BF16 del base: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- Modelo DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Informe técnico: https://www.primeintellect.ai/papers/intellect-4.pdf
- Blog de Prime Intellect: https://www.primeintellect.ai/blog/intellect-4
- Repositorio prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
- Repositorio verifiers: https://github.com/PrimeIntellect-ai/verifiers
- Harness Prime Agent: https://github.com/PrimeIntellect-ai/prime-agent
- Repositorio de renderers: https://github.com/PrimeIntellect-ai/renderers
- Otros formatos de Xylolabs: GGUF (https://huggingface.co/Xylolabs/INTELLECT-4-GGUF), NVFP4 (https://huggingface.co/Xylolabs/INTELLECT-4-NVFP4), Strata (https://huggingface.co/Xylolabs/INTELLECT-4-Strata-tt-model)
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
