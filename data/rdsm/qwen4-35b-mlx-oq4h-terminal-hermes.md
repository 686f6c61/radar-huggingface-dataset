# rdsm/qwen4-35b-mlx-oq4h-terminal-hermes

## Resumen

Qwen4-35B-A3B Terminal Hermes v2 es una adaptación afinada mediante aprendizaje por refuerzo del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. Esta variante concreta, publicada por el usuario rdsm, aplica un LoRA entrenado con RL online multi-turno sobre el modelo base y lo fusiona en una cuantización MLX de 4 bits optimizada para Apple Silicon. El resultado es un checkpoint listo para ejecutarse en Macs con chip Apple, orientado a tareas de agente autónomo en terminal (uso de shell, edición de ficheros, razonamiento multi-paso).

La relevancia de esta ficha reside en su enfoque de entrenamiento: el autor declara que el modelo fue diseñado, entrenado, fusionado, parcheado y evaluado de forma autónoma mediante RL online, sin demostraciones SFT escritas por humanos ni jueces LLM externos. Incorpora innovaciones como descuentos de longitud en la recompensa, remuestreo autoadaptativo por tasa de acierto y fusión por SVD de bajo rango, además de conservar la decodificación especulativa MTP del modelo base.

El checkpoint pesa 32,79 GiB y conserva intactos (verificados por SHA-256) todos los tensores no objetivo del LoRA, incluidos los expertos enrutados del MoE, la tabla PLE, los tensores MTP y el codificador de visión. Solo se parchean 130 proyecciones de atención y Gated DeltaNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet, Qwen Sparse Attention, hyper-connections, MTP (decodificación especulativa) y codificador de visión |
| Parametros totales | 29.384.309.395 (~29,4 B según safetensors; el autor cita ~55 B en el checkpoint completo, discrepancia no aclarada) |
| Parametros activos | ~3 B (variante A3B, según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4h (MLX affine mixta, group_size=64, mode=affine, parcheado a bits=8 en las proyecciones objetivo); variantes oQ4e, GGUF Q4_K_M/Q6_K/Q8_0 y FP8 nativo en otros repos de la familia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 8 shards; también GGUF y FP8 en repos hermanos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atención híbrida: 30 capas con Gated DeltaNet (atención lineal de estado recurrente) y 10 capas con Qwen Sparse Attention, además de hyper-connections, una tabla PLE (n-gram) de 20,5 B parámetros y decodificación especulativa MTP. El checkpoint MLX conserva la cuantización mixta oQ4h del base, con 489 tensores de expertos MoE enrutados cuantizados y 2.990 tensores no modificados verificados bit a bit.

El entrenamiento de esta variante usa RL online multi-turno (sin SFT humano ni jueces LLM externos) con las técnicas GRPO, GSPO y RLVR, e introduce Terminal-RSI (arXiv:2610.22192). El LoRA (r=32, alpha=64, 28,51 M parámetros entrenables, 0,050 % del total) se aplica sobre 130 proyecciones BF16 de atención y Gated DeltaNet y se fusiona mediante parcheado directo BF16→Q8 con redondeo consciente de la rejilla, logrando una retención media del delta LoRA del 0,9924 y un error L2 relativo de recuantización de 0,006664. La receta incluye descuento multiplicativo de longitud (zona libre de 3.600 tokens de acción), remuestreo autoadaptativo por tasa de acierto y fusión por SVD de Eckart-Young (soup `v1_v2_hybrid_champ_soup1025`).

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas de agente.
- Ejecución de comandos de terminal, edición de ficheros y flujos de ingeniería de software (especialidad del afinado Terminal Hermes).
- Razonamiento con esfuerzo configurable (`effort=off` reduce la zona libre de longitud a 1.200 tokens).
- Capacidades de visión heredadas del codificador del modelo base (333 tensores de visión intactos).
- Decodificación especulativa MTP para acelerar la inferencia.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no confirmado explícitamente en la model card; el enfoque de agente de terminal sugiere interacción con herramientas, pero no se detalla el protocolo.

## Casos de uso

- Agente de terminal autónomo en macOS: el modelo puede encadenar comandos de shell, inspeccionar salidas y corregir errores en múltiples turnos, aprovechando la ventana de acción ampliada (hasta 10.000 tokens) del entrenamiento.
- Asistente de ingeniería de software local: edición y refactorización de ficheros en un Mac sin conexión a la nube, gracias a la cuantización oQ4h que cabe en memoria unificada de 32-64 GB.
- Automatización de tareas de administración de sistemas: ejecución de scripts, diagnóstico de logs y aplicación de parches en entornos de desarrollo locales.
- Prototipado de pipelines de RL para agentes: el repositorio incluye la receta reproducible (FDR/SPR, descuentos de longitud, SVD souping) útil para investigadores que quieran replicar el entrenamiento.
- Evaluación de modelos de agente en Apple Silicon: sirve como referencia para comparar el rendimiento de un MoE de ~3 B activos cuantizado frente a alternativas densas en hardware consumer.
- Investigación en visión-lenguaje local: el codificador de visión intacto permite experimentar con tareas multimodales básicas en Mac, aunque el afinado se centró en texto y terminal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de integridad del parcheado (retención LoRA, error de recuantización, verificación SHA-256), no resultados de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 32,79 GiB; se recomienda un Mac con al menos 48 GB de memoria unificada para dejar margen al contexto y al runtime MLX.
- GPU recomendadas: chips Apple Silicon de gama alta (M2/M3/M4 Max o Ultra). No está pensado para GPU NVIDIA en este formato; para CUDA existen los repos hermanos FP8 (60,2 GB) y GGUF.
- Cabe en GPU consumer: sí, en Macs con 48 GB o más de memoria unificada; en GPUs NVIDIA consumer no directamente por el formato MLX (usar la variante GGUF).
- Opciones de despliegue: MLX (librería `mlx`), `mlx-lm`; para otras plataformas, llama.cpp con los GGUF o vLLM/SGLang con el FP8 fusionado.
- Latencia y throughput: no disponibles; la decodificación especulativa MTP del base debería mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Terminal Hermes v2 (este) | ~29,4 B (≈3 B activos) | no disponible | Apache 2.0 | MLX, GGUF, FP8, LoRA | Afinado RL para agente de terminal |
| mlx-community/Qwen4-35B-A3B-oQ4h-mtp (base) | ~29,4 B (≈3 B activos) | no disponible | Apache 2.0 | MLX | Sin afinado de terminal |
| Qwen/Qwen4-35B-A3B-FP8 (base nativo) | ~29,4 B (≈3 B activos) | no disponible | Apache 2.0 | FP8, vLLM/SGLang | Pesos sin cuantizar MLX |
| Adaptador LoRA BF16 (repo hermano) | 28,51 M entrenables | no disponible | Apache 2.0 | safetensors | Para multi-LoRA serving |

## Limitaciones y advertencias

- El autor advierte explícitamente de que es una publicación de investigación autónoma: evaluar en tareas propias antes de usar en producción.
- Riesgo de alucinación y de sobreajuste al dominio de terminal; el propio autor señala que v1 sobrecomprimía el razonamiento en tareas de largo horizonte, corregido en v2 pero sin benchmarks públicos que lo confirmen.
- Idiomas soportados no documentados; no se garantiza calidad fuera del inglés técnico.
- Longitud de contexto no especificada en la información disponible.
- Discrepancia entre los 29,4 B de safetensors y los ~55 B citados en la model card; conviene verificar el conteo real antes de planificar memoria.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen4 conviene revisar los términos del modelo base y de los pesos MLX de mlx-community.
- Formato MLX limita el despliegue a Apple Silicon; para otros entornos hay que recurrir a los repos GGUF o FP8.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/rdsm/qwen4-35b-mlx-oq4h-terminal-hermes
- Variante MLX oQ4e: https://huggingface.co/rdsm/qwen4-35b-mlx-oq4e-terminal-hermes
- GGUF (llama.cpp): https://huggingface.co/rdsm/qwen4-35b-gguf-terminal-hermes
- FP8 fusionado nativo: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-merged
- Adaptador LoRA BF16: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora
- Base MLX upstream: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4h-mtp
- Modelo base nativo: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Paper Terminal-RSI: arXiv:2610.22192
- Paper GRPO: arXiv:2402.03300
- Paper GSPO: arXiv:2503.14476
- Paper RLVR: arXiv:2503.20783
- Paper relacionado: arXiv:2507.18071
- Paper relacionado: arXiv:2203.05482
