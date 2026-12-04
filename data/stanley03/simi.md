# Stanley03/simi

## Resumen

Simi es una versión "abliterated" (sin censura) del modelo multimodal Qwen/Qwen3.5-9B, publicada por el usuario Stanley03 en Hugging Face. El modelo conserva la arquitectura y los pesos del Qwen3.5-9B original, pero se ha modificado mediante la técnica de ablación de direcciones de activación para eliminar los comportamientos de rechazo (refusals) del modelo base. Según la model card, pasa de 100/100 rechazos en el modelo original a 0/100 en esta versión, con una divergencia KL de 0,5279 respecto al original.

El modelo base Qwen3.5-9B es un modelo causal con codificador de visión desarrollado por el equipo Qwen (Alibaba), con 9.000 millones de parámetros, una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000, y una arquitectura híbrida que combina Gated DeltaNet (atención lineal) con atención con puertas y capas de mezcla dispersa de expertos. Soporta 201 idiomas y dialectos, y está entrenado con fusión temprana de tokens multimodales.

La relevancia de Simi radica en que ofrece una variante sin restricciones de contenido de un modelo multimodal de última generación, con pesos en safetensors y GGUF, y con un proceso de reproducción documentado. Está pensado para investigadores que necesitan estudiar el comportamiento del modelo sin los sesgos de rechazo introducidos por el alineamiento, aunque su uso conlleva riesgos importantes que se detallan más abajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión; Gated DeltaNet (atención lineal) + Gated Attention + FFN, con MoE disperso |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantización | GGUF Q4_K_M (~5,68 GB), GGUF Q8_0 (~9,53 GB); safetensors en precisión original |
| Idiomas soportados | 201 idiomas y dialectos (según el modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida con 32 capas organizadas en 8 bloques de la forma 3 × (Gated DeltaNet → FFN) seguido de 1 × (Gated Attention → FFN). La dimensión oculta es 4096, la dimensión intermedia de la FFN es 12288 y el vocabulario tiene 248.320 tokens (con padding). Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Gated Attention usa 16 cabezas para Q y 4 para KV con dimensión de cabeza 256 y RoPE de dimensión 64. El modelo incluye un módulo MTP (multi-token prediction) entrenado con múltiples pasos.

El entrenamiento del modelo base combina preentrenamiento y postentrenamiento, con fusión temprana de tokens multimodales y RL escalado en entornos de millones de agentes. Simi se obtiene aplicando Heretic v2.2.0.dev0, una herramienta de ablación de direcciones de activación con rango arbitrario (ARA). Los parámetros de la ablación son: índice de capa inicial 8, índice de capa final 26, peso de preservación de buen comportamiento 0,4175, peso de direccionamiento de mal comportamiento 0,0288, peso relativo de sobrecorrección 0,9964 y número de vecinos 13. El proceso es reproducible y el repositorio incluye un directorio `reproduce` con instrucciones.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (hasta 262.144 tokens nativos).
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias al codificador de visión del modelo base.
- Generación de código y resolución de problemas matemáticos.
- Soporte de tool calling y function calling (heredado del modelo base).
- Razonamiento agéntico y multi-step reasoning.
- Capacidades multilingües en 201 idiomas y dialectos.
- Modo de pensamiento (thinking mode) con etiquetas think, según el modelo base.
- Comportamiento sin rechazos (0/100 en la evaluación de la model card), orientado a investigación sobre alineamiento.

## Casos de uso

- Investigación sobre alineamiento y seguridad: permite estudiar cómo cambia el comportamiento de un modelo multimodal al eliminar las direcciones de rechazo, comparando respuestas con el modelo base y midiendo la divergencia KL.
- Generación de contenido creativo sin restricciones temáticas: útil para escritura de ficción, guiones o narrativa que aborde temas sensibles sin bloqueos automáticos, con revisión humana posterior.
- Análisis de imágenes en entornos de investigación: al conservar el codificador de visión, puede describir y razonar sobre imágenes en tareas de catalogación o análisis documental.
- Evaluación de sesgos y robustez: sirve como contraste para medir hasta qué punto el alineamiento del modelo base filtra contenido y qué tipo de respuestas emergen sin él.
- Desarrollo de agentes conversacionales multi-turno: su ventana de contexto de 262.144 tokens permite mantener historiales largos y tool calling en pipelines de automatización.
- Reproducción de experimentos de ablación: el repositorio incluye el proceso reproducible con Heretic, lo que permite replicar o variar los parámetros ARA en un entorno controlado.
- Procesamiento de documentos largos con componente visual: combinación de contexto extenso y entrada de imagen para tareas de extracción de información en informes escaneados.

## Benchmarks y rendimiento

La model card de Simi solo reporta métricas de la ablación, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Métrica | Simi | Qwen/Qwen3.5-9B |
|---|---|---|
| Rechazos | 0/100 | 100/100 |
| Divergencia KL | 0,5279 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar en la información disponible para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,68 GB con GGUF Q4_K_M; ~9,53 GB con GGUF Q8_0; el peso completo en safetensors ocupa 34,1 GB en el repositorio (incluye múltiples formatos).
- GPU recomendadas: para Q4_K_M basta una GPU consumer con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); para Q8_0 se recomienda 16 GB o más (RTX 4080, RTX 4090, A100).
- Cabe en GPU consumer: sí, con cuantización Q4_K_M en GPUs de 8 GB o más; el modelo completo sin cuantizar requiere aproximadamente 19 GB en FP16.
- Opciones de despliegue: Ollama (`ollama run hf.co/Stanley03/simi:Q4_K_M`), LM Studio, Jan, llama.cpp, KoboldCpp, vLLM, SGLang, KTransformers y Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Simi (este modelo) | 9,4 B | 262.144 (ext. 1.010.000) | Apache 2.0 | Variante abliterated de Qwen3.5-9B, multimodal, sin rechazos |
| Qwen/Qwen3.5-9B | 9 B | 262.144 (ext. 1.010.000) | Apache 2.0 | Modelo base original, multimodal, con alineamiento completo |
| GPT-OSS-20B | 20 B | no disponible | no disponible | Referencia de la model card del modelo base; mayor tamaño |
| GPT-OSS-120B | 120 B | no disponible | no disponible | Referencia de la model card del modelo base; mucho mayor tamaño |

No se dispone de datos de rendimiento comparativo en benchmarks estándar entre Simi y estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo elimina los mecanismos de rechazo, lo que puede producir contenido dañino, ofensivo o ilegal sin filtro; no es apto para producción sin moderación externa.
- La divergencia KL de 0,5279 respecto al modelo base indica que la ablación altera el comportamiento más allá de los rechazos, con posible degradación en tareas que dependían del alineamiento.
- Riesgo elevado de alucinación, especialmente en temas sensibles donde el modelo ya no se niega a responder aunque no tenga información fiable.
- La model card no documenta los idiomas efectivamente soportados tras la ablación; se hereda la cobertura de 201 idiomas del modelo base, pero no hay evaluación específica.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre el cumplimiento normativo en aplicaciones reales.
- El modelo tiene solo 13 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.
- El repositorio ocupa 34,1 GB e incluye múltiples formatos; conviene descargar solo el archivo GGUF necesario.
- No se han publicado evaluaciones de sesgo, toxicidad ni robustez para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stanley03/simi
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Heretic: https://heretic-project.org
- Espacio de demostración (ZeroGPU Chat): https://huggingface.co/spaces/Stanley03/simi
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Descarga GGUF Q4_K_M: https://huggingface.co/Stanley03/simi/resolve/main/simi-Q4_K_M.gguf
- Descarga GGUF Q8_0: https://huggingface.co/Stanley03/simi/resolve/main/simi-Q8_0.gguf
