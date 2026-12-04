# stde/scoder

## Resumen

scoder es un modelo de lenguaje publicado por el usuario stde en Hugging Face, distribuido exclusivamente como cuantización GGUF q4_k_m de aproximadamente 9 GB. No se trata de un modelo entrenado desde cero, sino de una cuantización del modelo base Qwen2.5-Coder-14B-Instruct, orientada a un caso de uso muy concreto: el análisis de configuraciones de 1C 8.3 integrado en Ollama, según se describe en la model card.

El modelo está pensado para servir como motor de un asistente de "IA-analista" sobre el ERP ruso 1C, ejecutándose en local mediante Ollama. La model card indica que hay planes de un futuro ajuste fino sobre BSL (el lenguaje de 1C), pero en el momento de la publicación no se ha realizado ningún entrenamiento adicional: los pesos corresponden al modelo Instruct original de Qwen, únicamente recomprimidos.

Por su tamaño (14.770.033.664 parámetros, unos 14,8 mil millones) y su contexto recomendado de 32.768 tokens, encaja en el segmento de modelos de código de tamaño medio que pueden desplegarse en una sola GPU de consumo alta o en estaciones de trabajo con suficiente VRAM. Su relevancia es de nicho: no aporta innovaciones de arquitectura ni benchmarks propios, sino un artefacto listo para usar con Ollama en un dominio específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-14B-Instruct) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (num_ctx recomendado en la model card) |
| Tipos de cuantizacion | q4_k_m (GGUF); la model card menciona solo esta |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-14B-Instruct, un transformer decoder-only denso con 14,8 mil millones de parámetros, atención con RoPE y soporte nativo de contexto largo. El autor no ha publicado detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO); esos datos corresponden a la documentación oficial de Qwen y no se reproducen en la model card de scoder.

La única intervención documentada por el autor es la cuantización a q4_k_m en formato GGUF, con el tag `imatrix` en los metadatos de Hugging Face, lo que sugiere el uso de una matriz de importancia para la cuantización. La model card anuncia un futuro ajuste fino sobre BSL, pero no hay evidencia de que se haya ejecutado. No hay innovaciones técnicas propias (decodificación especulativa, atención lineal, etc.) atribuibles a este artefacto.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo Instruct de Qwen2.5-Coder.
- Generación y comprensión de código en múltiples lenguajes de programación, con especial énfasis en tareas de análisis y explicación.
- Capacidad conversacional multi-turno, según el tag `conversational` del repositorio.
- Soporte de contexto largo hasta 32.768 tokens con la configuración recomendada (`num_ctx 32768`).
- Integración directa con Ollama mediante `ollama pull hf.co/stde/scoder`, con compatibilidad de endpoints (`endpoints_compatible`).
- Capacidades multilingües: no disponibles de forma explícita en la información proporcionada.
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada.

## Casos de uso

- Análisis de configuraciones de 1C 8.3: es el propósito declarado del modelo; se usaría como motor de un asistente que interpreta y explica configuraciones del ERP, desplegado en local con Ollama.
- Asistencia a desarrolladores de 1C/BSL: el modelo puede revisar y explicar fragmentos de código y configuración, aunque sin ajuste específico sobre BSL (el autor lo anuncia como trabajo futuro).
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse vía Ollama en una máquina propia, permite procesar código y datos de configuración sin enviarlos a servicios externos.
- Generación y revisión de código en lenguajes convencionales: al derivar de Qwen2.5-Coder, sirve para tareas habituales de autocompletado, explicación y refactorización en pipelines de desarrollo.
- Documentación técnica asistida: puede resumir y redactar documentación a partir de fragmentos de configuración o código, aprovechando la ventana de 32k tokens.
- Prototipado rápido de asistentes conversacionales: la disponibilidad en GGUF y su integración con Ollama permiten montar un chatbot técnico en pocos minutos sobre hardware de gama alta de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas propias y, al ser una cuantización, el rendimiento sería el del modelo base Qwen2.5-Coder-14B-Instruct con la degradación propia de q4_k_m, que tampoco se cuantifica en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9 GB para los pesos en q4_k_m, más overhead de contexto; con `num_ctx 32768` la caché KV puede añadir varios GB adicionales.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, una GPU con 16-24 GB de VRAM (por ejemplo, RTX 4090, RTX 3090, A100 40 GB) sería el entorno natural, aunque esto es una estimación y no un dato del autor.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 16 GB o más de VRAM en q4_k_m, siempre que se ajuste el contexto para no agotar memoria.
- Opciones de despliegue: Ollama es el método documentado (`ollama pull hf.co/stde/scoder`); al ser GGUF, también sería compatible con llama.cpp y otros runners GGUF, aunque no se documenta explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| scoder (este) | 14,8 B | 32.768 (recomendado) | Apache 2.0 | GGUF q4_k_m | Cuantización de Qwen2.5-Coder-14B-Instruct orientada a 1C |
| Qwen2.5-Coder-14B-Instruct | 14,8 B | hasta 32.768 (según documentación del modelo base) | Apache 2.0 | safetensors, GGUF | Modelo original; scoder deriva de él |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | hasta 32.768 (según documentación del modelo base) | Apache 2.0 | safetensors, GGUF | Alternativa más ligera del mismo fabricante |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado específicamente para 1C/BSL: el ajuste fino sobre BSL está anunciado como plan futuro, no ejecutado.
- Al ser una cuantización q4_k_m, existe una pérdida de precisión respecto al modelo original en safetensors, no cuantificada por el autor.
- Riesgo de alucinación inherente a los modelos de lenguaje; en un dominio tan específico como las configuraciones de 1C el riesgo es mayor sin ajuste fino.
- Idiomas soportados no documentados; la model card está en ruso y el caso de uso apunta a ese idioma, pero no se garantiza un rendimiento multilingüe equilibrado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad para el caso de uso declarado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-Coder-14B-Instruct, también Apache 2.0 según la información disponible.
- El repositorio tiene muy poca tracción (325 descargas, 0 likes) y una única revisión documentada; no hay garantía de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/stde/scoder
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Publicación en Infostart mencionada en la model card: no disponible (no se incluye la URL)
