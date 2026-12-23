# ponzles/Ronin-Coder-35B-A3B

## Resumen
Ronin-Coder-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) publicado por el usuario ponzles en Hugging Face, obtenido mediante la fusión (merge) de más de veinte modelos derivados de la familia Qwen4-35B-A3B. El resultado es un checkpoint orientado a programación, razonamiento y uso agéntico, con la particularidad de haber sido ensamblado combinando adaptadores LoRA, adaptadores de harness y checkpoints completos mediante técnicas de fusión como TIES merge y LoRA merge.

El modelo se apoya en la arquitectura Qwen4 MoE (etiqueta `qwen4_moe`), con un total de 56.823.261.843 parámetros según los metadatos del Hub, aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. El repositorio ocupa 113,7 GB en formato safetensors y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que agrupa en un único checkpoint contribuciones de modelos especializados en código (Fable-5-Coder, DeepSeek-V4.1-Flash-Coding-Distilled, Kimi-K3-Coding-Distilled), razonamiento (ThinkingCap), adaptadores de harness para agentes (codex, dsh, omp, opencode, pi) y variantes "uncensored", lo que lo convierte en un candidato para pipelines de generación de código y agentes autónomos que requieren un modelo base único.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`) |
| Parámetros totales | 56.823.261.843 (metadatos del Hub); nomenclatura 35B-A3B |
| Parámetros activos | no disponible (la nomenclatura A3B sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo en safetensors BF16/FP16; los modelos base incluyen variantes GGUF) |
| Idiomas soportados | inglés (etiqueta `en`); no disponibles otros |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen4 MoE de su base principal, Qwen/Qwen4-35B-A3B, caracterizada por un diseño de mezcla de expertos con activación dispersa. No se dispone de información detallada sobre el número de capas, dimensión oculta, número de expertos ni longitud de contexto nativa en la información proporcionada.

El entrenamiento de Ronin-Coder-35B-A3B no es un entrenamiento desde cero, sino una fusión de modelos. Los checkpoints de origen incluyen Qwen4-35B-A3B (base), WarCollarIndustries/Qwen4-35B-A3B-Chiseled, AEON-7/AEON4-35B-A3B-LIBERATED-BF16, bottlecapai/ThinkingCap-Qwen4-35B-A3B, Rumiii/Qwen4-35B-A3B-Fable-5-Coder, Blackfrost-AI/Cyber-Frost-35B, joshuaswarren/SelfForge-35B, tres variantes destiladas de código (DeepSeek-V4.1-Flash, Fable-5 y Kimi-K3), adaptadores LoRA (Kvark-Sparkle-2.1, SatellaCortex, FreeHand, Pi-Hermes-Concise), adaptadores de harness (codex, dsh, omp, opencode, pi), AtomicChat/Qwen4-35B-A3B-Unlooped-Hermes-GGUF, aicodeking2/PanDesign-1 y jstarks/Qwen4-35B-A3B-Weight-Space-Programming.

Las técnicas de fusión declaradas en las etiquetas son `ties-merge` y `lora-merge`, lo que indica que se combinaron pesos completos mediante TIES (Trim, Elect Sign, Merge) y adaptadores LoRA mediante fusión directa. No se especifican hiperparámetros de fusión, pesos por modelo ni metodología de validación.

## Capacidades
- Generación de texto en inglés con orientación a código y razonamiento.
- Programación: la inclusión de checkpoints destilados de DeepSeek-V4.1-Flash, Fable-5 y Kimi-K3 sugiere capacidad reforzada en tareas de código.
- Razonamiento: incorpora ThinkingCap-Qwen4-35B-A3B, lo que apunta a soporte de modo de razonamiento extendido (etiquetas think).
- Uso agéntico: los adaptadores de harness (codex, dsh, omp, opencode, pi) indican ajuste para flujos de agentes y tool calling.
- Comportamiento "uncensored": la etiqueta `uncensored` y el modelo AEON4-LIBERATED sugieren menor rechazo en peticiones sensibles.
- Fusión de adaptadores de programación en espacio de pesos (Weight-Space-Programming).
- Capacidades multilingües: no disponibles más allá del inglés declarado.
- Visión y audio: no disponibles.

## Casos de uso
- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para autocompletar, refactorizar o generar tests, aprovechando los checkpoints destilados de código incluidos en la fusión.
- Agentes autónomos de programación: los adaptadores de harness (codex, opencode, pi) lo hacen adecuado para entornos tipo IDE agéntico o CLI de codificación con tool calling.
- Asistencia a la revisión de código: puede analizar diffs y sugerir correcciones en inglés, con menor tasa de rechazos gracias a la variante uncensored.
- Razonamiento multi-paso para depuración: el componente ThinkingCap permite cadenas de razonamiento extendidas para diagnosticar fallos complejos.
- Chat técnico especializado: atención a desarrolladores con contexto de documentación y APIs, siempre que se valide la ventana de contexto real (no disponible).
- Experimentación en investigación sobre merging: es un caso de estudio útil para estudiar el efecto de TIES merge y LoRA merge sobre modelos MoE.
- Despliegue en entornos con restricciones de licencia permisiva: al ser Apache 2.0, puede usarse comercialmente sin restricciones adicionales conocidas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Con 56.823 millones de parámetros en BF16, el peso completo ronda los 113 GB, por lo que la inferencia en precisión completa requiere múltiples GPU (por ejemplo, 2×H100 80 GB o 4×A100 40 GB). En cuantización de 8 bits el peso se reduce a ~57 GB y en 4 bits a ~28-30 GB, aunque estos cálculos son estimaciones y no datos publicados.
- GPU recomendadas: H100, A100 80 GB, o configuraciones multi-GPU para BF16. En consumer, una RTX 4090 (24 GB) solo sería viable con cuantizaciones agresivas (4 bits o inferiores) y offloading, no verificado.
- Cabe en consumer GPU: no confirmado; probablemente solo con cuantización de 4 bits y gestión de memoria por capas.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan cuantizaciones GGUF (los modelos base incluyen variantes GGUF, pero este checkpoint solo publica safetensors).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ronin-Coder-35B-A3B | 56,8B totales (MoE) | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fusión de ~22 modelos, orientado a código y agentes |
| Qwen/Qwen4-35B-A3B | ~35B (MoE, A3B) | no disponible | no disponible en la información | Hugging Face | Base oficial del ecosistema Qwen4 |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | ~35B (MoE) | no disponible | no disponible | Hugging Face | Enfoque en razonamiento extendido |
| Rumiii/Qwen4-35B-A3B-Fable-5-Coder | ~35B (MoE) | no disponible | no disponible | Hugging Face | Especializado en código |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; al ser una fusión de modelos comunitarios, los sesgos pueden ser la suma de los de cada componente.
- Riesgo de alucinación: no evaluado; los modelos fusionados sin benchmarks publicados tienen riesgo desconocido.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide garantizar ventanas largas en producción.
- Idioma: solo se declara inglés; el rendimiento en castellano no está verificado.
- Licencia: Apache 2.0 permite uso comercial, pero los modelos base pueden tener condiciones propias que conviene revisar antes de producción.
- Caveat de producción: el modelo tiene 0 descargas y 1 like en el Hub, sin benchmarks ni validación comunitaria; se recomienda evaluarlo internamente antes de adoptarlo.
- La fusión de más de veinte checkpoints puede degradar capacidades específicas por interferencia entre pesos; no hay evidencia publicada de que la fusión preserve todas las habilidades de los modelos de origen.
- El tamaño real (56,8B parámetros) difiere de la nomenclatura "35B", lo que puede afectar a los requisitos de memoria esperados.

## Enlaces
- Hugging Face: https://huggingface.co/ponzles/Ronin-Coder-35B-A3B
- Modelo base principal: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ThinkingCap-Qwen4-35B-A3B: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Fable-5-Coder: https://huggingface.co/Rumiii/Qwen4-35B-A3B-Fable-5-Coder
- AEON4-35B-A3B-LIBERATED-BF16: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16
- Chiseled: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- SelfForge-35B: https://huggingface.co/joshuaswarren/SelfForge-35B
- Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- DeepSeek-V4.1-Flash-Coding-Distilled-GGUF: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-DeepSeek-V4.1-Flash-Coding-Distilled-GGUF
- Fable-5-Coding-Distilled-GGUF: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Kimi-K3-Coding-Distilled-GGUF: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Kimi-K3-Coding-Distilled-GGUF
- Unlooped-Hermes-GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Unlooped-Hermes-GGUF
- PanDesign-1: https://huggingface.co/aicodeking2/PanDesign-1
- Weight-Space-Programming: https://huggingface.co/jstarks/Qwen4-35B-A3B-Weight-Space-Programming
