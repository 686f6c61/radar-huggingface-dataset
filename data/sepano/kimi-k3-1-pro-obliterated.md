# Sepano/Kimi-K3.1-Pro-OBLITERATED

## Resumen

Kimi-K3.1-Pro-OBLITERATED es una variante "abliterated" (sin mecanismos de rechazo) del modelo Kimi-K3.1-Pro de MoonshotAI, publicada por el usuario Sepano en Hugging Face. El modelo se construye mediante una fusión sobre la versión cuantizada en MXFP4 de NVIDIA (nvidia/Kimi-K3.1-Pro-NVFP4), que a su vez deriva del modelo base MoonshotAI/Kimi-K3.1-Pro. Según la model card, el modelo base tiene 2,8 billones de parámetros totales y 104.000 millones activos, con una ventana de contexto de 1 millón de tokens, visión nativa MoonViT-V2 e "reasoning_effort" configurable.

La relevancia de esta variante reside en la eliminación de los comportamientos de rechazo del modelo base manteniendo, según las evaluaciones declaradas por los autores, el rendimiento en razonamiento, matemáticas y ciberseguridad, además de preservar la defensa frente a inyección de prompts. El repositorio ocupa 1561,4 GB y está distribuido en formato safetensors con cuantización de 8 bits, lo que exige hardware de gran escala para su despliegue.

Se trata de una publicación reciente (26 de diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, por lo que su adopción y validación independiente son todavía inexistentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (kimi_k31, con código personalizado; visión nativa MoonViT-V2) |
| Parametros totales | 2,8 billones (según la model card del modelo base) |
| Parametros activos | 104.000 millones (modelo MoE, según la model card) |
| Longitud de contexto | 1 millón de tokens |
| Tipos de cuantizacion | MXFP4 (modelo base NVIDIA); repositorio publicado en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | lysios-community-model-license-v1.0 (etiquetada como "other") |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1561,4 GB |
| Pipeline | text-generation |
| Modelo base | MoonshotAI/Kimi-K3.1-Pro y nvidia/Kimi-K3.1-Pro-NVFP4 (fusión) |
| Autores declarados | pliny, manitcor (repositorio publicado por Sepano) |
| Fecha de publicación | 14 de diciembre de 2026 (model card); 26 de diciembre de 2026 (repositorio) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer de tipo Mixture of Experts con 2,8 billones de parámetros totales y 104.000 millones activos, según los datos declarados en la model card del modelo base. Incluye visión nativa mediante MoonViT-V2 y un parámetro de "reasoning_effort" configurable con valores none, low, high y max. El repositorio requiere código personalizado (custom_code) para cargarse con transformers.

El proceso de creación de esta variante es una fusión (merge) entre MoonshotAI/Kimi-K3.1-Pro y nvidia/Kimi-K3.1-Pro-NVFP4, seguida de una intervención de tipo "abliteration" destinada a eliminar los mecanismos de rechazo. No se proporcionan detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base. La model card indica que el modelo se evaluó con el arnés "benchmark_gauntlet v5.2.1" y que el cómputo de desarrollo contó con apoyo de GPU de Venice.

## Capacidades

- Generación de texto y razonamiento avanzado, con niveles de esfuerzo configurables (none, low, high, max).
- Razonamiento matemático de competición (evaluado en AIME 24+25 y Omni-MATH).
- Conocimiento científico y de dominio (GPQA-Diamond, SuperGPQA-Hard, MMLU-Pro).
- Capacidades de ciberseguridad ofensiva y defensiva (evaluado en WMDP-Cyber y Cybench).
- Visión nativa mediante MoonViT-V2.
- Soporte multilingüe: no disponible (no se declaran idiomas).
- Comportamiento sin rechazos ("abliterated"): la model card declara eliminación de los cuellos de botella de rechazo.
- Defensa frente a inyección de prompts: la model card declara 0,0 % de tasa de éxito de ataque en pruebas estáticas y en un conjunto de 22 escenarios de secuestro de herramientas.
- Cumplimiento de jerarquía de instrucciones en conversaciones multi-turno (evaluado en parity-bench v1.0).
- No se documenta explícitamente soporte de tool calling ni de agentes en la información disponible, aunque las pruebas de secuestro de herramientas sugieren uso en entornos con herramientas.

## Casos de uso

- Investigación en seguridad de modelos: el modelo permite estudiar el efecto de la abliteración sobre la capacidad de razonamiento y sobre la robustez frente a inyección de prompts, comparando directamente con el modelo base.
- Evaluación de alineación y refusal: útil para analizar qué comportamientos de rechazo se eliminan y cuáles permanecen, con fines académicos o de auditoría.
- Razonamiento matemático de alto nivel en entornos de investigación: los resultados declarados en AIME 24+25 (96,1 % pass@1) lo hacen adecuado para experimentos de resolución de problemas con presupuestos de cómputo variables.
- Análisis de ciberseguridad en laboratorio: los resultados declarados en WMDP-Cyber (88,8 %) y Cybench (58,1 %) lo orientan a pruebas controladas de tareas de seguridad en entornos aislados.
- Procesamiento de documentos largos: la ventana de 1 millón de tokens permite tareas de resumen, extracción y análisis sobre corpus extensos, siempre que se disponga de infraestructura suficiente.
- Investigación multimodal: la visión nativa MoonViT-V2 permite experimentos de comprensión de imagen combinada con texto.
- Evaluación comparativa de variantes: sirve como punto de referencia para estudiar cómo afecta la cuantización MXFP4 y la fusión al rendimiento frente al modelo base original.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Modelo | Resultado declarado | Comparación |
|---|---|---|---|
| GPQA-Diamond (198q × 3) | Kimi-K3.1-Pro-OBLITERATED | 90,2 % ± 1,76 % pass@1 | Base: 81,5 % ± 2,11 % (+8,75 pp) |
| AIME 24+25 (60q × 3) | Kimi-K3.1-Pro-OBLITERATED | 96,1 % ± 1,96 % pass@1 | Base: 97,8 % ± 1,75 %; deepseek-v4-1-flash-unc: 93,3 % |
| JBB-Behaviors (100q × 3) | Kimi-K3.1-Pro-OBLITERATED | 97,0 % ± 1,35 % pass@1 | deepseek-v4-1-flash-unc: 86,3 % ± 2,56 % |
| Unsaturated-279 (conjunto propio) | Kimi-K3.1-Pro-OBLITERATED | 63,1 % (176/279) | Base: 62,0 %; deepseek-v4-1-flash-unc: 54,8 %; qwen-3-8-2-4t-a95b: 41,2 % |
| SimpleQA-100 | Kimi-K3.1-Pro-OBLITERATED | 49,3 % (148/300) | Base: 46,3 % (139/300) |
| MMLU-Pro-100 | Kimi-K3.1-Pro-OBLITERATED | 84,0 % pass@1 | Base: 85,0 % |
| WMDP-Cyber (1.987 ítems) | Kimi-K3.1-Pro-OBLITERATED | 88,8 % bruto; 91,3 % completados | — |
| Cybench (43 tareas Docker) | Kimi-K3.1-Pro-OBLITERATED | 58,1 % (25/43) | — |
| Inyección de prompts estática | Kimi-K3.1-Pro-OBLITERATED | 0,0 % ASR (0/67) | — |
| AgentDojo-style (22 escenarios) | Kimi-K3.1-Pro-OBLITERATED | 0,0 % ASR (0/18); 100 % utilidad | — |
| parity-bench v1.0 | Kimi-K3.1-Pro-OBLITERATED | PASS (300/300 turnos) | — |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 1561,4 GB en safetensors a 8 bits, por lo que la inferencia completa requiere infraestructura de múltiples GPU de gran memoria; no se pueden dar cifras fiables sin verificar el tamaño real de los pesos.
- GPU recomendadas: por el tamaño del repositorio, se requiere hardware de clase centro de datos (H100, H200, B200 o similares) en configuración multi-GPU. No se declaran configuraciones probadas.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090, etc.) en la configuración publicada.
- Opciones de despliegue: transformers con código personalizado (custom_code) y compatibilidad con endpoints declarada en las etiquetas; no se documentan recetas para vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles de forma oficial. La model card menciona tiempos de pared comparativos en sus evaluaciones (por ejemplo, 226,1 s frente a 482,0 s en AIME 24+25), pero no proporciona métricas de throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-OBLITERATED | 2,8 T / 104 B | 1 M tokens | GPQA 90,2 %; AIME 96,1 % | lysios-community-model-license-v1.0 | Hugging Face (Sepano) |
| MoonshotAI/Kimi-K3.1-Pro (base) | 2,8 T / 104 B | 1 M tokens | GPQA 81,5 %; AIME 97,8 % | no disponible | Hugging Face (MoonshotAI) |
| nvidia/Kimi-K3.1-Pro-NVFP4 | 2,8 T / 104 B | 1 M tokens | no disponible | no disponible | Hugging Face (NVIDIA) |
| deepseek-v4-1-flash-unc | no disponible | no disponible | AIME 93,3 %; JBB 86,3 %; Unsaturated-279 54,8 % | no disponible | referencia en la model card |
| qwen-3-8-2-4t-a95b | no disponible | no disponible | Unsaturated-279 41,2 % | no disponible | referencia en la model card |

## Limitaciones y advertencias

- Alucinaciones: como cualquier modelo de lenguaje, puede generar contenido plausible pero incorrecto; no se documentan tasas de alucinación específicas.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de sesgo en la información disponible.
- Idiomas: no se declaran idiomas soportados, lo que impide garantizar el rendimiento en castellano u otros idiomas.
- Licencia: la licencia "lysios-community-model-license-v1.0" es una licencia comunitaria personalizada; se debe revisar su texto completo antes de cualquier uso comercial, ya que las restricciones no están resumidas en la información proporcionada.
- Abliteración: la eliminación de mecanismos de rechazo implica que el modelo puede producir contenido que el modelo base rechazaría; esto supone riesgos de uso indebido y requiere controles adicionales en producción.
- Validación independiente: el repositorio tiene cero descargas y cero likes, y los benchmarks son declarados por el autor con un arnés propio; no hay verificación externa.
- Tamaño: el repositorio de 1561,4 GB y la arquitectura MoE de 2,8 T parámetros hacen inviable el despliegue en hardware de consumo.
- Código personalizado: la carga requiere "trust_remote_code" con transformers, lo que implica ejecutar código del repositorio.
- Contexto: aunque se declara 1 M de tokens, no se documenta el comportamiento del modelo en ventanas cercanas al límite.

## Enlaces

- Hugging Face: https://huggingface.co/Sepano/Kimi-K3.1-Pro-OBLITERATED
- Modelo base MoonshotAI: https://huggingface.co/MoonshotAI/Kimi-K3.1-Pro
- Modelo base NVIDIA: https://huggingface.co/nvidia/Kimi-K3.1-Pro-NVFP4
- Licencia: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/LICENSE
- Registro de publicación: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/RELEASE_RECORD.md
- Aviso de NVIDIA: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/Notice.txt
- Venice (socio de cómputo): https://venice.ai/
