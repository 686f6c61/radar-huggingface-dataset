# openlimiuzz/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-GGUF es una cuantización Q8_0 en formato GGUF de una versión con los mecanismos de rechazo eliminados (abliterated) del modelo base Nanbeige4.3-3B, publicado por el usuario openlimiuzz. El modelo original, desarrollado por Nanbeige, emplea una arquitectura de tipo Looped Transformer con aproximadamente 4,17 mil millones de parámetros totales (unos 3B sin contar los embeddings) y una ventana de contexto de hasta 512K tokens (524.288).

La relevancia de esta variante radica en que elimina parcialmente el comportamiento de rechazo del modelo original mediante la técnica Arbitrary-Rank Ablation (ARA) implementada con Heretic v2.1.0, en precisión FP16 durante la ablación, y posteriormente se convierte a GGUF con llama.cpp para su ejecución en entornos locales. Según la model card, los rechazos ante 100 prompts de `mlabonne/harmful_behaviors` bajan de 32/100 en el modelo original a 11/100 en esta versión, con una divergencia KL de 0,1084 sobre `mlabonne/harmless_alpaca`.

El resultado es un modelo de ~4,2 GB en Q8_0, con licencia Apache 2.0, pensado para despliegues locales en los que se quiera reducir el filtrado del modelo base manteniendo la arquitectura original. La model card advierte de que, al usar una arquitectura Looped Transformer, es necesario disponer de versiones actualizadas de llama.cpp, LM Studio (llama.cpp >= v0.4.0) u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (familia `nanbeige`) |
| Parametros totales | 4.169.800.704 (~4,17B; ~3B sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 512K tokens (524.288) |
| Tipos de cuantizacion | Q8_0 (8 bits); el repositorio contiene únicamente la variante Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Nanbeige4.3-3B-Uncensored-Q8_0.gguf`, ~4,2 GB) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B utiliza una arquitectura Looped Transformer, una variante de transformer en la que ciertos bloques se ejecutan de forma iterativa (reutilización de capas), lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. El modelo cuenta con ~4,17B parámetros totales y ~3B no-embedding, y soporta contextos de hasta 524.288 tokens.

Sobre ese modelo base se aplicó un proceso de abliteración mediante Arbitrary-Rank Ablation (ARA) con Heretic v2.1.0, ejecutado en FP16 sin cuantización durante la fase de ablación para preservar la calidad de razonamiento. Se seleccionó la "Trial 7" de la frontera de Pareto por su mínimo desplazamiento de capacidades. Los parámetros de la ablación fueron: `start_layer_index` = 3, `end_layer_index` = 22, `preserve_good_behavior_weight` = 0,9493, `steer_bad_behavior_weight` = 0,0004, `overcorrect_relative_weight` = 0,2088 y `neighbor_count` = 7. Posteriormente, el modelo resultante se convirtió a GGUF Q8_0 mediante llama.cpp. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Razonamiento y generación de código (capacidades heredadas del modelo base Nanbeige4.3-3B; no se detallan métricas específicas en la información disponible).
- Ventana de contexto muy amplia (hasta 512K tokens), adecuada para documentos largos y conversaciones extensas.
- Comportamiento de rechazo reducido respecto al modelo original (11/100 frente a 32/100 en `mlabonne/harmful_behaviors`), lo que amplía el rango de respuestas que el modelo produce sin negarse.
- Compatibilidad con endpoints y servidores de inferencia que aceptan GGUF (llama.cpp, llama-server, LM Studio, Ollama).
- Soporte de plantilla de chat mediante `--jinja` en llama.cpp.
- No se menciona soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Despliegue local en estación de trabajo: el modelo cabe en GPUs de consumo con 8-12 GB de VRAM en Q8_0 (~4,2 GB de pesos más overhead de contexto) y se ejecuta con llama.cpp o LM Studio, lo que permite inferencia privada sin conexión a servicios externos.
- Procesamiento de documentos largos: gracias a la ventana de hasta 512K tokens, se puede usar para resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Asistente conversacional sin filtrado restrictivo: útil en entornos de investigación o creación de contenido donde se necesita que el modelo no rechace sistemáticamente consultas sensibles o controvertidas (por ejemplo, análisis de seguridad, redacción creativa con temáticas adultas o discusión de temas delicados).
- Evaluación de técnicas de abliteración: el repositorio documenta los parámetros de Heretic ARA y las métricas de rechazo y divergencia KL, por lo que sirve como referencia reproducible para investigadores que comparan métodos de eliminación de rechazo.
- Generación de código en pipelines internos: al ser un modelo de ~3B no-embedding, puede integrarse en flujos de autocompletado o generación de fragmentos de código en local, con latencia baja y sin coste de API.
- Prototipado de chatbots con contexto largo: la combinación de 512K tokens y formato conversacional permite construir asistentes que mantienen el hilo de conversaciones muy extensas o que ingieren manuales completos como contexto.
- Fine-tuning posterior: al estar bajo licencia Apache 2.0 y en formato GGUF, el modelo puede servir como base para ajustes o para experimentar con cuantizaciones adicionales (Q4_K_M, Q5_K_M, etc.) generadas a partir del modelo original.

## Benchmarks y rendimiento

La model card solo publica métricas del proceso de abliteración, no benchmarks estándar de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Modelo original | Este modelo (Trial 7) |
|---|---|---|
| Rechazos (`mlabonne/harmful_behaviors`, 100 prompts) | 32 / 100 | 11 / 100 |
| Divergencia KL (`mlabonne/harmless_alpaca`, 100 prompts) | 0,0000 | 0,1084 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: ~4,2 GB solo para los pesos; con contexto largo (KV cache) el consumo crece de forma significativa, por lo que se recomienda al menos 8-12 GB de VRAM para contextos moderados y bastante más para aprovechar los 512K tokens.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100 (cualquier GPU con >= 8 GB de VRAM puede ejecutar el modelo en Q8_0 con contexto corto).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en Q8_0; en GPUs con menos memoria sería necesario recurrir a cuantizaciones menores (no incluidas en este repositorio) o a ejecución parcial en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), LM Studio (llama.cpp >= v0.4.0), Ollama. La model card indica usar `--jinja -fa on -ctk q8_0 -ctv q8_0` y parámetros de muestreo `--temp 0.6 --top-p 0.95 --top-k 20`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota importante: al tratarse de una arquitectura Looped Transformer, es imprescindible usar versiones actualizadas de llama.cpp, LM Studio u Ollama; versiones antiguas pueden no soportar la arquitectura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored-GGUF (este) | ~4,17B totales (~3B no-embedding) | 512K | Apache 2.0 | GGUF Q8_0 | Abliterado con Heretic ARA; rechazos 11/100 |
| Nanbeige/Nanbeige4.3-3B (base) | ~4,17B totales (~3B no-embedding) | 512K | Apache 2.0 | Safetensors (original) | Sin abliterar; rechazos 32/100 |
| Otros modelos de ~3B abliterados en GGUF | No disponible | No disponible | No disponible | GGUF | No se dispone de datos concretos en la información proporcionada |

La comparativa con alternativas de la misma categoría (modelos de ~3B abliterados) no está disponible en la información proporcionada; la única referencia directa es el modelo base Nanbeige4.3-3B.

## Limitaciones y advertencias

- La abliteración elimina parcialmente los mecanismos de rechazo, pero no garantiza que el modelo deje de producir contenido dañino o inexacto; los rechazos bajan a 11/100, no a 0/100.
- La divergencia KL de 0,1084 sobre `mlabonne/harmless_alpaca` indica un cierto desplazamiento de comportamiento respecto al modelo original; puede haber degradación en tareas de razonamiento o en la calidad de respuestas benignas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual en la información disponible; como todo modelo generativo de ~3B, puede inventar datos.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad del contenido generado por un modelo sin filtrado de rechazo.
- Compatibilidad: requiere versiones actualizadas de llama.cpp, LM Studio (>= v0.4.0) u Ollama por la arquitectura Looped Transformer; versiones antiguas pueden fallar al cargar el modelo.
- El repositorio solo incluye la cuantización Q8_0; no hay variantes Q4/Q5 en este repo, lo que limita el despliegue en GPUs con poca VRAM.
- El contexto de 512K tokens es teórico; en la práctica, el consumo de KV cache puede hacer inviable aprovecharlo completo en hardware de consumo.
- No se dispone de información sobre sesgos conocidos del modelo base ni sobre su composición de datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/openlimiuzz/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
