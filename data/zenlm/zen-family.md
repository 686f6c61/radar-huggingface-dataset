# zenlm/zen-family

## Resumen

Zen LM es una familia de modelos abiertos de pesos públicos desarrollada por Hanzo AI, Inc. y Zoo Labs Foundation, publicada bajo licencia Apache 2.0. El repositorio `zenlm/zen-family` actúa como catálogo maestro de la línea Zen 7, compuesta por cuatro familias diferenciadas construidas sobre una arquitectura MoE dispersa de 35B parámetros totales y aproximadamente 3B activos (`35B-A3B`): Zen 7 (flagship multimodal con soporte MCP), Zen 7 Mini (modelo compacto de borde con cuantización ternaria Hadamard de 1,75 bits / 2 bits KL-QAT), Zen 7 Coder (especialista en código y SWE agéntico) y Zen 7 Cyber (ciberseguridad defensiva con doble puerta Kai NIO).

La propuesta técnica se centra en inferencia local soberana, programación agéntica, ciberseguridad defensiva y despliegue en borde. La arquitectura combina atención híbrida con proporción 3:1 entre Gated DeltaNet (atención lineal) y QSA (atención completa dispersa), una recurrencia interna de tres pasadas integrada en las capas 12 a 27 (`zen7_loop`), enrutamiento top-8 sobre 256 expertos más un experto compartido denso, y una autopista de conexiones hiper-residuales de cuatro flujos. Incluye soporte nativo de llamadas a herramientas sobre 19 herramientas MCP canónicas de Hanzo y ejecución con arnés mínimo Freehand.

Su relevancia actual radica en la disponibilidad de artefactos en múltiples formatos y precisiones —BF16, NVFP4 para Blackwell, GGUF de Q2_K a Q8_0 con PLE-Q8_0 y MLX de 2 a 8 bits— que permiten desplegar el mismo modelo desde estaciones Apple Silicon hasta aceleradores NVIDIA Blackwell, sin adaptadores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE dispersa; atención 3:1 Gated DeltaNet (lineal) + QSA (completa dispersa), recurrencia interna de 3 pasadas (`zen7_loop`) y Hyper-Connection de 4 flujos |
| Parametros totales | 35B (35B-A3B) según la model card; los metadatos del Hub para este repositorio indican 8.190.735.360 parámetros de pesos completos |
| Parametros activos | ~3B (256 expertos enrutados, top-8 + experto compartido denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, NVFP4 (Blackwell, ModelOpt 0.48.0), GGUF Q2_K / Q3_K_M / Q4_K_M / Q6_K / Q8_0 con PLE-Q8_0, MLX 2/3/4/6/8 bits, ternaria Hadamard selectiva 1,75 bits y 2 bits KL-QAT (Zen 7 Mini) |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y NVFP4), GGUF, MLX |

## Arquitectura y entrenamiento

Zen 7 se construye sobre una arquitectura MoE dispersa de 35B parámetros totales con aproximadamente 3B activos por token. El bloque de atención es híbrido en proporción 3:1: tres capas de Gated DeltaNet con atención lineal y recurrencia de estado, seguidas de una capa de QSA con atención completa dispersa, distribuidas en 40 capas híbridas. El enrutamiento MoE selecciona top-8 de 256 expertos enrutados y suma un experto compartido denso. Sobre esa base se añade una recurrencia interna de tres pasadas embebida en las capas 12 a 27 (`zen7_loop`, con pesos en `zen7_loop_weights.safetensors` y configuración en `config.json["zen7_loop"]`) y una autopista de conexiones hiper-residuales de cuatro flujos. Las capacidades de identidad, conocimiento del ecosistema Hanzo/Lux/Zoo y alineamiento calibrado de rechazo (`zen7_align`) están integradas en los pesos, sin adaptadores externos.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Sí documenta entrenamiento especializado por familia: Zen 7 Coder se entrena con múltiples profesores para código y SWE agéntico, y Zen 7 Mini emplea cuantización ternaria Hadamard selectiva de 1,75 bits y KL-QAT de 2 bits. En el plano de la inferencia, la familia incorpora kernels Metal de Hanzo Engine, GEMM NVFP4 W4A4 para Tensor Cores de Blackwell, prefill MoE con agrupación por GPU y decodificación especulativa DFlash 2.

## Capacidades

- Generación de texto conversacional y razonamiento multimodal en el modelo flagship Zen 7.
- Programación y SWE agéntico en Zen 7 Coder, con un 83,33% de pass@1 en ejecución independiente según la model card.
- Ciberseguridad defensiva en Zen 7 Cyber, con doble puerta Kai NIO y resultados declarados de 60/60 bloqueos adversariales y 16/16 respuestas defensivas útiles.
- Llamadas a herramientas nativas mediante etiquetas tool_call sobre 19 herramientas MCP canónicas de Hanzo: `fs`, `code`, `exec`, `git`, `fetch`, `workspace`, `browser`, `computer`, `ui`, `kai`, `think`, `plan`, `memory`, `tasks`, `tracker`, `coding`, `research`, `skills` y `hanzo`.
- Ejecución agéntica con arnés mínimo Freehand y razonamiento multi-paso.
- Multilingüismo con foco en inglés y chino.
- Identidad Zen 7 sin system prompt y alineamiento calibrado de rechazo integrado en pesos.
- Aceleración nativa en Metal (Apple Silicon) y CUDA Blackwell, con decodificación especulativa DFlash 2.

## Casos de uso

- Programación agéntica en producción: Zen 7 Coder puede ejecutar tareas de SWE de extremo a extremo con pass@1 del 83,33% declarado, integrándose en pipelines mediante las herramientas `code`, `git` y `exec` expuestas por MCP.
- Asistente de repositorio con acceso a sistema de archivos: las herramientas `fs`, `workspace` y `tracker` permiten al modelo inspeccionar, editar y rastrear cambios en un proyecto local sin arnés externo complejo.
- Automatización de navegador y escritorio: las herramientas `browser`, `computer` y `ui` habilitan flujos de automatización de interfaz sobre el modelo flagship Zen 7.
- Ciberseguridad defensiva en SOC: Zen 7 Cyber ofrece una doble puerta Kai NIO que bloquea 60/60 intentos adversariales y responde a 16/16 consultas defensivas, adecuado para triaje de alertas y asistencia a analistas.
- Inferencia local soberana en Apple Silicon: los pesos MLX de 4 bits (31,5 GB) se sirven con Hanzo Engine o `mlx-lm` mediante API compatible con `/v1/chat/completions`, cubriendo despliegues donde los datos no pueden salir del equipo.
- Despliegue en borde con recursos limitados: Zen 7 Mini en cuantización ternaria Hadamard de 1,75 bits o KL-QAT de 2 bits reduce la huella para entornos con poca memoria.
- Orquestación de agentes con memoria y planificación: las herramientas `plan`, `memory`, `tasks` y `research` permiten construir bucles agénticos con estado persistente.
- Servicio de inferencia en clúster NVIDIA Blackwell: la variante NVFP4 (44 GiB) explota GEMM W4A4 en Tensor Cores y prefill MoE agrupado por GPU.

## Benchmarks y rendimiento

La model card solo publica dos métricas de familias especializadas; no hay resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

| Modelo | Metrica | Resultado |
|---|---|---|
| Zen 7 Coder | Pass@1 en ejecución independiente | 83,33% |
| Zen 7 Cyber | Intentos adversariales bloqueados | 60/60 |
| Zen 7 Cyber | Consultas defensivas respondidas útilmente | 16/16 |
| Zen 7 flagship | MMLU, HumanEval, GSM8K y similares | no disponible |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Zen 7 BF16: 113,7 GB de pesos; requiere al menos dos aceleradores de 80 GB o una configuración multi-GPU.
- Zen 7 NVFP4: 44 GiB; orientado a NVIDIA Blackwell (SM100/SM) con soporte de Tensor Core W4A4.
- Zen 7 GGUF: rango de 13,5 a 38,2 GB según cuantización (Q2_K a Q8_0 con PLE-Q8_0); la variante Q4_K_M cabe en GPUs consumer de 24 GB.
- Zen 7 MLX 4 bits: 31,5 GB, recomendado para Mac con Apple Silicon de memoria unificada amplia; las variantes de 2 y 3 bits reducen la huella para equipos más pequeños.
- Opciones de despliegue documentadas: Hanzo Engine (API compatible con OpenAI en el puerto 36900), `mlx-lm`, vLLM (Blackwell SM100/SM), GGUF para llama.cpp y derivados, y Transformers con text-generation-inference.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 7 (35B-A3B) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors BF16, NVFP4, GGUF, MLX |
| Zen 7 Mini | 35B-A3B con cuantización ternaria 1,75 bits / KL-QAT 2 bits | no disponible | Apache 2.0 | MLX 2 bits |
| Zen 7 Coder | 35B-A3B | no disponible | Apache 2.0 | MLX 4 bits, NVFP4 |
| Zen 7 Cyber | 35B-A3B | no disponible | Apache 2.0 | NVFP4 |
| Modelo de referencia Qwen3 | no disponible | no disponible | no disponible | etiqueta qwen3 en el repositorio |

La comparativa con modelos externos de la misma categoría no está disponible en la información proporcionada. El repositorio incluye la etiqueta `qwen3`, lo que sugiere una relación de linaje o compatibilidad con esa familia, pero no se documentan detalles.

## Limitaciones y advertencias

- La model card no especifica la longitud de contexto soportada, dato crítico para planificar despliegues de conversación larga o análisis de repositorios.
- Los benchmarks publicados se limitan a dos métricas de familias especializadas; no hay evaluación independiente de MMLU, HumanEval, GSM8K ni pruebas de alucinación.
- La discrepancia entre los 35B declarados en la model card y los 8,19B de pesos completos registrados en los metadatos del Hub debe verificarse antes de dimensionar hardware.
- La cobertura idiomática documentada se limita a inglés, chino y multilingüe sin detalle; no hay evidencia de rendimiento en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el alineamiento de rechazo integrado en pesos (`zen7_align`) y la doble puerta Kai NIO de Zen 7 Cyber pueden restringir respuestas en dominios sensibles.
- El modelo flagship declara capacidades multimodales, pero no se detallan los tipos de entrada admitidos ni su evaluación.
- Las afirmaciones de rendimiento (83,33% pass@1, 60/60 bloqueos) proceden únicamente del autor y no están verificadas de forma independiente.
- El despliegue de las variantes BF16 y NVFP4 exige hardware de gama alta; el uso en GPUs consumer queda condicionado a cuantizaciones GGUF o MLX de menor precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenlm/zen-family
- Colección Zen 7: https://huggingface.co/collections/zenlm/zen-7-6b1de04f6d47a5d13bd198da
- Colección Zen 7 Mini: https://huggingface.co/collections/zenlm/zen-7-mini-6b1de202242099bd8d9061e0
- Colección Zen 7 Coder: https://huggingface.co/collections/zenlm/zen-7-coder-6b1de2022f605fa9e9e9eeae
- Colección Zen 7 Cyber: https://huggingface.co/collections/zenlm/zen-7-cyber-6b1de202f5980c9eed74561e
- Zen 7 BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- Zen 7 NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Zen 7 GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Zen 7 MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Zen 7 MLX 8-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Zen 7 MLX 6-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- Zen 7 MLX 3-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Zen 7 MLX 2-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit
- Zen 7 Mini MLX 2-bit: https://huggingface.co/zenlm/zen7-mini-35b-a3b-mlx-2bit
- Zen 7 Coder MLX 4-bit: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Zen 7 Coder NVFP4: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Zen 7 Cyber NVFP4: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Hanzo Engine: https://github.com/hanzoai/engine
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
