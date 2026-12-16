# TechnoBaptist/loyal-6gb

## Resumen

Loyal 6GB es un modelo de lenguaje de 27B parámetros (26,90B según los metadatos del Hub) derivado de Qwen3.8-27B y publicado por TechnoBaptist. Su rasgo diferencial es que prácticamente todos los pesos del decodificador están cuantizados en formato ternario (valores -1, 0 y +1, tipo TQ1_0 en GGUF), lo que reduce el archivo completo a 6,16 GB frente a los 53,8 GB que ocuparía el mismo modelo en 16 bits, una compresión de 8,7x. El objetivo declarado es ejecutar un asistente personal local en un portátil, manteniendo la ventana de contexto completa de 262.144 tokens.

El modelo está orientado a tareas conversacionales con uso de herramientas (tool calling), seguimiento de instrucciones y razonamiento de varios pasos, con modo de pensamiento activado por defecto y etiquetas think. La model card indica que se trata del primer checkpoint y que el entrenamiento continúa, por lo que su rendimiento debe considerarse provisional.

La relevancia actual radica en la combinación de tres factores poco habituales: tamaño efectivo de 27B, cuantización ternaria extrema y licencia Apache 2.0, lo que permite despliegue local con requisitos de memoria muy reducidos sin las restricciones de licencia de muchos modelos comparables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.8-27B (atención híbrida: lineal y completa) |
| Parámetros totales | 26.895.998.464 (26,90B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Ternaria (TQ1_0) en pesos del decodificador; Q3_K en la cabeza de salida; Q2_K en embeddings de tokens |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `loyal-6gb.gguf`, 6.163.839.520 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B, descrita en la model card como híbrida con atención lineal y atención completa. Sobre esa base, los pesos del decodificador se almacenan en un formato ternario (TQ1_0) en el que casi todos los valores son -1, 0 o +1. La cabeza de salida se cuantiza en Q3_K (0,55 GB) y los embeddings de tokens en Q2_K (0,42 GB), mientras que el decodificador ternario ocupa 5,13 GB del total de 6,16 GB.

Un detalle técnico relevante es que los pesos ternarios se almacenan en una base rotada, por lo que requieren una compilación de llama.cpp que aplique la transformación correspondiente en tiempo de carga. La model card proporciona un commit base y un parche (`runtime/llama-cpp-explicit-post.patch`) para construir el runtime necesario. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona que el modelo "piensa antes de responder" y que las llamadas a herramientas siguen el formato de Loyal, pero no se especifica el proceso de alineamiento.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262.144 tokens.
- Modo de razonamiento (thinking) activado por defecto, con etiquetas think; se puede desactivar mediante `chat_template_kwargs` con `enable_thinking: false`.
- Tool calling / function calling con formato compatible con la API de OpenAI (`/v1/chat/completions`).
- Razonamiento de varios pasos y finalización de tareas complejas (evaluado con τ²-bench y τ³-bench).
- Seguimiento de instrucciones, incluido el cumplimiento de reglas nuevas (IFEval, IFBench).
- Memoria y detección de irrelevancia en el uso de herramientas (BFCL v4).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente personal local en portátil: el archivo de 6,16 GB cabe junto a otras aplicaciones en un equipo con 8-16 GB de RAM o VRAM, permitiendo conversaciones privadas sin salida de datos a la nube. La ventana de 262K tokens permite mantener contexto extenso de la sesión.
- Automatización de atención al cliente con herramientas: el modelo puede gestionar conversaciones multi-turno e invocar funciones (consultar estado de pedidos, bases de datos) mediante la API compatible con OpenAI, con un rendimiento de 82,4 en τ²-bench según la model card.
- Agentes de automatización de tareas: con 84,2 en τ³-bench, es adecuado para flujos de varios pasos donde el modelo debe encadenar llamadas a herramientas y verificar resultados intermedios.
- Integración en pipelines de desarrollo con function calling: el soporte de BFCL v3 (76,2) y BFCL v4 (75,0) permite usarlo como componente de agentes de código que invocan herramientas de compilación, pruebas o consultas a repositorios.
- Procesamiento de documentos largos: los 262K tokens de contexto permiten resumir, extraer información o responder preguntas sobre contratos, informes o codebases completas en una sola pasada.
- Despliegue en entornos con restricciones de memoria: al ocupar 6,16 GB, puede ejecutarse en GPU de consumo (por ejemplo, RTX 3060 de 12 GB o RTX 4090) o incluso en CPU con llama.cpp, algo inviable para un modelo de 27B en 16 bits.
- Evaluación de seguimiento de instrucciones estrictas: con 91,8 en IFEval y 75,9 en IFBench, es útil en aplicaciones donde el formato de salida debe cumplir reglas nuevas no vistas en entrenamiento.

## Benchmarks y rendimiento

La model card publica resultados comparativos frente a Qwen 3.8 27B (16 bits) y Bonsai 2.5 27B (otro modelo ternario de 27B):

| Capacidad | Benchmark | Qwen 3.8 27B | Bonsai 2.5 27B | Loyal 6GB |
|---|---|---:|---:|---:|
| Seguimiento de instrucciones | IFEval | 91,3 | 90,8 | 91,8 |
| Seguimiento de instrucciones (reglas nuevas) | IFBench | 71,0 | 71,0 | 75,9 |
| Resolución de problemas del usuario | τ²-bench | 80,6 | 82,0 | 82,4 |
| Tool calling | BFCL v3 | 71,2 | 72,6 | 76,2 |
| Herramientas y memoria | BFCL v4 | 70,8 | 67,2 | 75,0 |
| Finalización de tareas | τ³-bench | 72,8 | 73,9 | 84,2 |

Desglose de BFCL v4 para Loyal 6GB:

| Test | Loyal 6GB |
|---|---:|
| Non-live AST | 84,4 |
| Live | 78,2 |
| Irrelevance detection | 77,9 |
| Multi-turn | 53,0 |
| Memory | 69,3 |

No se han publicado en la información disponible resultados de benchmarks de conocimiento general (MMLU), código (HumanEval) o matemáticas (GSM8K).

## Requisitos de hardware

- VRAM para pesos: 6,16 GB para el archivo GGUF completo; el decodificador ternario ocupa 5,13 GB, la cabeza de salida 0,55 GB y los embeddings 0,42 GB.
- VRAM adicional para la caché KV: no cuantificada en la información disponible; con contexto de 262.144 tokens puede ser significativa y la model card recomienda reducir `--ctx-size` si no cabe.
- GPU recomendadas: la model card no especifica modelos concretos; por tamaño, cabe en GPU de consumo con 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPU de datacenter (A100, H100) con margen amplio.
- Ejecución en CPU: posible compilando llama.cpp sin CUDA y usando `--gpu-layers 0`.
- Opciones de despliegue: llama.cpp (compilación específica con el parche `runtime/llama-cpp-explicit-post.patch` y el commit base indicado), servidor `llama-server` con API compatible con OpenAI. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loyal 6GB | 26,90B (ternario) | 262.144 | IFEval 91,8; BFCL v3 76,2; τ³-bench 84,2 | Apache 2.0 | GGUF en Hugging Face (TechnoBaptist/loyal-6gb) |
| Qwen 3.8 27B | 27B (16 bits) | no disponible | IFEval 91,3; BFCL v3 71,2; τ³-bench 72,8 | Apache 2.0 | Modelo base de Qwen |
| Bonsai 2.5 27B | 27B (ternario) | no disponible | IFEval 90,8; BFCL v3 72,6; τ³-bench 73,9 | no disponible | no disponible |

Loyal 6GB supera a ambos comparables en los benchmarks publicados por la model card, con especial ventaja en τ³-bench (84,2 frente a 73,9 de Bonsai y 72,8 de Qwen) y en BFCL v3 (76,2 frente a 72,6 y 71,2). Los datos de Qwen 3.8 27B y Bonsai 2.5 27B provienen de la propia model card de Loyal 6GB, por lo que no son verificables de forma independiente en la información disponible.

## Limitaciones y advertencias

- Es el primer checkpoint y el entrenamiento continúa, según la model card; el rendimiento puede cambiar en versiones posteriores y la estabilidad en producción no está garantizada.
- Requiere una compilación específica de llama.cpp con un parche y un commit base concretos; no funciona con builds estándar de llama.cpp ni, presumiblemente, con otros runtimes sin adaptación.
- La cuantización ternaria extrema (TQ1_0) puede degradar la precisión en tareas no evaluadas; los benchmarks publicados solo cubren seguimiento de instrucciones y uso de herramientas.
- La model card recomienda una penalización de presencia de 1,5 para conversaciones con tool calls, pero advierte de que puede hacer que el modelo altere nombres, IDs o código que debe repetir exactamente; hay que bajarla hacia 0 en esos casos.
- El rendimiento en BFCL v4 multi-turn (53,0) es notablemente inferior al resto de métricas, lo que sugiere debilidad en conversaciones encadenadas con herramientas.
- No se especifican los idiomas soportados; no hay garantía de rendimiento multilingüe más allá de lo que herede de Qwen3.8-27B.
- No se dispone de información sobre sesgos, tasas de alucinación ni datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B también es Apache 2.0 según la model card; conviene verificar los términos del modelo base antes de producción.
- El contexto de 262.144 tokens puede no caber en GPU de consumo junto con los pesos si la caché KV no se cuantiza; la model card recomienda reducir `--ctx-size` en ese caso.

## Enlaces

- Hugging Face: https://huggingface.co/TechnoBaptist/loyal-6gb
- Descarga del GGUF (enlace de la model card): https://huggingface.co/LoyalAI/loyal-6gb/resolve/main/loyal-6gb.gguf
- Sitio del proyecto (enlace de la model card): https://loyal.ai/6gb
- Licencia Apache 2.0 (enlace de la model card): https://huggingface.co/LoyalAI/loyal-6gb/blob/main/LICENSE
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- τ²-bench: https://github.com/sierra-research/tau2-bench/tree/v0.2.0
- τ³-bench: https://github.com/sierra-research/tau2-bench/tree/v1.0.1
