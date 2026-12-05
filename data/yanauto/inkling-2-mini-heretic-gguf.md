# yanauto/Inkling-2-Mini-heretic-GGUF

## Resumen

Inkling-2-Mini-heretic-GGUF es una versión cuantizada en formato GGUF del modelo yanauto/Inkling-2-Mini-heretic, que a su vez es una variante "abliterated" (decensored) del Inkling 2 Mini original desarrollado por Thinking Machines. Se trata de un modelo de arquitectura MoE con un total de 26.070 millones de parámetros y aproximadamente 3.400 millones de parámetros activos por token, diseñado para tareas de texto e imagen. La modificación heretic tiene como objetivo eliminar los rechazos del modelo original: según la model card, las negativas pasan de 100/100 a 6/100, con una caída de MMLU de 78,7% a 78,0% y una divergencia KL de 0,049.

El modelo resuelve el problema de los rechazos innecesarios en aplicaciones donde el modelo original se niega a responder peticiones legítimas, manteniendo prácticamente intacto el rendimiento en benchmarks. La versión GGUF está pensada para su despliegue con llama.cpp y ofrece cuantizaciones Q4_K_M, Q8_0 y BF16, además de un proyector de visión separado (mmproj) para entrada de imágenes.

Es relevante ahora porque permite ejecutar un MoE de 26B con capacidades multimodales en hardware de consumo (24 GB de VRAM con Q4_K_M) y porque introduce un modo de razonamiento previo a la respuesta ("thinking") por defecto, igual que el modelo original. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con bucles (looped MoE), transformer; texto + imagen |
| Parámetros totales | 26.070.385.152 (~26,1B) |
| Parámetros activos | ~3,4B |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantización | Q4_K_M (17,5 GB), Q8_0 (27,8 GB), BF16 (52,2 GB); proyector de visión F16 (0,64 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un MoE con mecanismo de bucles (looped MoE) de 26,4B parámetros totales y 3,4B activos, con soporte de texto e imagen. La variante heretic se generó mediante Heretic ARA (Ablation of Refusal Activations), una técnica de abliteration que modifica las activaciones internas para eliminar el comportamiento de rechazo sin reentrenar. Los expertos del modelo fuente estaban en NVFP4/MXFP8; para la versión GGUF se desquantizaron a BF16 y se requantizaron, de modo que el archivo BF16 es sin pérdidas respecto al origen y Q8_0 es efectivamente sin pérdidas.

Las cuantizaciones se generaron con una importance matrix (imatrix.gguf, entrenada sobre wikitext-2 con 200 chunks) usando llama.cpp build b12600 (commit 29b52d3). El modelo conserva el modo de razonamiento previo a la respuesta del original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" previo a la respuesta por defecto.
- Procesamiento de imágenes mediante el proyector de visión mmproj (F16), necesario para entrada multimodal.
- Capacidades de código y matemáticas inherentes al modelo base (no cuantificadas en la información disponible).
- Soporte de conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking lo hace plausible.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de 24 GB: el archivo Q4_K_M (17,5 GB) cabe en 24 GB de VRAM o en 32 GB de memoria unificada en un Mac, permitiendo inferencia de un MoE de 26B con contexto de 32K tokens.
- Asistentes conversacionales sin rechazos: para aplicaciones donde el modelo original se niega a responder peticiones legítimas (escritura creativa, análisis de contenido sensible), la variante heretic reduce las negativas de 100/100 a 6/100 manteniendo MMLU en 78,0%.
- Procesamiento de documentos con imágenes: usando el proyector mmproj junto con el modelo principal, se pueden analizar capturas, diagramas o documentos escaneados en un pipeline local con llama-server.
- Prototipado e investigación en seguridad de IA: permite estudiar el comportamiento de modelos abliterated y comparar su rendimiento (perplejidad 6,879 en Q4_K_M sobre wikitext-2) frente al original.
- Inferencia en servidor con llama.cpp: el flag `--jinja` y la compatibilidad con endpoints permiten exponer el modelo como API compatible con OpenAI para integraciones existentes.
- Evaluación de cuantizaciones: los tres archivos (Q4_K_M, Q8_0, BF16) con perplejidades muy próximas (6,879 / 6,816 / 6,834) permiten medir el impacto de la cuantización en tareas concretas antes de decidir el despliegue en producción.

## Benchmarks y rendimiento

| Métrica | Modelo original | Inkling-2-Mini-heretic |
|---|---|---|
| Rechazos | 100/100 | 6/100 |
| MMLU | 78,7% | 78,0% |
| Divergencia KL | — | 0,049 |

| Archivo GGUF | Tamaño | Perplejidad (wikitext-2, 40 chunks) |
|---|---|---|
| Q4_K_M | 17,5 GB | 6,879 |
| Q8_0 | 27,8 GB | 6,816 |
| BF16 | 52,2 GB | 6,834 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere ~17,5 GB de pesos más contexto (cabe en 24 GB de VRAM); Q8_0 requiere ~27,8 GB; BF16 requiere ~52,2 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M; A100 40/80 GB o H100 para Q8_0 y BF16.
- Cabe en GPU de consumo: sí, con Q4_K_M en RTX 3090/4090 (24 GB) o en Mac con 32 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (build con soporte de Inkling 2, p. ej. b12600), llama-server con `--jinja -ngl 99 -c 32768`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-heretic-GGUF | 26,1B | ~3,4B | no disponible | Apache 2.0 | Decensored, multimodal, GGUF |
| Inkling 2 Mini (original) | 26,4B | 3,4B | no disponible | no disponible | Rechazos 100/100, MMLU 78,7% |
| Qwen4-35B-A3B-Heretic (del mismo autor) | 35B | 3B | 1M | no disponible | Vision nativa, MTP, HumanEval 94,5% |

No se dispone de datos de benchmarks comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza; el usuario es responsable del uso y del cumplimiento legal y de la política de uso aceptable de Thinking Machines.
- La abliteration puede degradar sutilmente la calidad en tareas sensibles: MMLU cae 0,7 puntos y la divergencia KL es 0,049.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingüe óptimo.
- Las cuantizaciones Q4_K_M y Q8_0 introducen pequeñas diferencias de perplejidad respecto a BF16.
- Requiere una build de llama.cpp con soporte específico de Inkling 2; versiones anteriores no cargarán el modelo.
- La licencia Apache 2.0 del repositorio GGUF debe contrastarse con la licencia y política de uso del modelo base original.
- La fecha de creación del repositorio (2026-11-21) y la referencia a un modelo "Qwen4" en la model card deben tratarse con cautela; no se han verificado de forma independiente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/yanauto/Inkling-2-Mini-heretic-GGUF
- Modelo base heretic: https://huggingface.co/yanauto/Inkling-2-Mini-heretic
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Qwen4-35B-A3B-Heretic (BF16 & imatrix GGUFs): https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Qwen4-35B-A3B-Heretic NVFP4 Dense8: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-NVFP4-Dense8-Infernix
- Qwen4-35B-A3B-Heretic NVFP4 (SGLang/vLLM): https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-NVFP4
