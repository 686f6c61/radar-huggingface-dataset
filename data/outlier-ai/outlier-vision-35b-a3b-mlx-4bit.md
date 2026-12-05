# Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit

## Resumen

Outlier Vision 35B-A3B (MLX 4-bit) es una cuantización de 4 bits en formato MLX del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por Outlier-Ai. Se trata de un modelo de mezcla de expertos (MoE) con 35.107.181.936 parámetros totales y aproximadamente 3.600 millones de parámetros activos por token, que acepta entrada conjunta de imagen y texto (pipeline image-text-to-text) y está pensado para ejecutarse localmente en Apple Silicon mediante Metal y la librería mlx-lm / mlx_vlm.

El modelo resuelve el problema de desplegar un modelo multimodal de gran tamaño en hardware de consumo macOS sin conexión a la nube, manteniendo razonamiento, tool calling y capacidades multilingües en 13 idiomas. Su relevancia actual radica en que combina una arquitectura MoE eficiente en cómputo con cuantización 4-bit y un peso de repositorio de 20,4 GB, lo que lo hace viable en equipos con memoria unificada de gama alta (Mac Studio, MacBook Pro con M-series Pro/Max).

Es importante señalar que el autor lo etiqueta explícitamente como *research checkpoint*: no forma parte del lineup comercial de la app Outlier y las cifras de benchmarks proceden de experimentos internos, no de tests de release. La licencia es Apache 2.0, heredada del modelo base, y la conversión es un artefacto técnico cuyos pesos subyacentes se rigen por la licencia del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal, tipo qwen3_5_moe |
| Parámetros totales | 35.107.181.936 |
| Parámetros activos | ~3.600 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (MLX), pesos en safetensors |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (MLX 4-bit) |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Librería | mlx (mlx-lm, mlx_vlm) |
| Tamaño del repositorio | 20,4 GB |
| Pipeline | image-text-to-text |
| Fecha de creación | 2026-04-30 |
| Última actualización | 2026-11-20 |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) de tipo transformer con capacidades multimodales, identificada en los tags como `qwen3_5_moe`, derivada del modelo base Qwen3.6-35B-A3B. Con 35.107 millones de parámetros totales y unos 3.600 millones activos por token, el modelo mantiene un coste de cómputo por token comparable al de un modelo denso de tamaño medio, lo que explica su viabilidad en hardware de consumo. La componente multimodal permite entrada de imagen y texto, con salida de texto (image-to-text, visual question answering).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación; estos datos no están disponibles en la información proporcionada. La model card menciona capacidades de razonamiento y modo thinking (etiquetas think), así como soporte de tool calling, pero no detalla el proceso de entrenamiento. La presente publicación es una conversión a 4 bits en formato MLX del modelo base, no un reentrenamiento; el autor la describe como "conversion artifact only", por lo que las innovaciones técnicas de arquitectura corresponden al modelo Qwen original y no se documentan aquí.

## Capacidades

- Generación de texto y razonamiento, incluyendo modo thinking (etiquetas think) según los tags del modelo.
- Comprensión de imágenes y texto combinados: image-to-text, visual question answering (VQA) y análisis de imágenes.
- Soporte de tool calling / function calling, según los tags `function-calling` y `tool-use`.
- Capacidades multilingües en 13 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita y tailandés.
- Orientación a conversación multi-turno (tags `chat`, `conversational`, `instruct`).
- Ejecución local y sin conexión (offline, no-cloud, on-device, private-ai).
- Optimizado para análisis de imagen y texto; el autor indica explícitamente que no está optimizado para generación de código y recomienda sus modelos Core o Code para flujos de programación.

## Casos de uso

- Análisis de documentos e imágenes en local: el modelo acepta imagen y texto y puede responder preguntas sobre capturas, diagramas o fotografías sin enviar datos a la nube, lo que encaja en flujos con requisitos de privacidad.
- Asistente de escritorio privado en macOS: integrado mediante mlx-lm o la app Outlier, permite conversaciones multi-turno con contexto de imagen y texto en un Mac con Apple Silicon, sin cuotas de tokens ni conexión.
- Extracción de información de capturas y formularios: usando entrada image-text-to-text, se puede interrogar al modelo sobre el contenido de una imagen para extraer campos o resumir información visual.
- Automatización con tool calling: los tags de function calling permiten conectarlo a herramientas locales (scripts, APIs internas) para flujos de agente de un solo paso o multi-paso.
- Atención al cliente o asistencia interna multilingüe: con soporte de 13 idiomas, puede gestionar consultas en español, inglés, francés, alemán, etc., en despliegues on-premise.
- Prototipado e investigación en visión-lenguaje: al ser un research checkpoint con licencia Apache 2.0, es adecuado para experimentar con VQA y razonamiento multimodal en entornos de laboratorio sobre hardware Apple.
- Evaluación de modelos MoE multimodales en edge: sirve para medir latencia y calidad de un MoE de 35B en memoria unificada de Apple Silicon antes de decidir un despliegue mayor.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados, `verified: false`):

| Benchmark | Métrica | Valor |
|---|---|---|
| MMLU (5-shot, n=14042, config all, split test) | accuracy | 0,8352 |
| HumanEval (split test) | pass@1 | 0,6098 |

Nota: el resultado de HumanEval aparece asociado en la model card a la tarea image-text-to-text / Visual Question Answering, lo que constituye una inconsistencia de etiquetado del propio autor. El autor remite a outlier.host/benchmarks para cifras con procedencia completa (fichero fuente, comando, n, error estándar y fecha). No se han publicado en la información disponible resultados de GSM8K ni de otros benchmarks adicionales.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 20,4 GB en 4-bit; se recomienda al menos ~24 GB de memoria unificada para cargar los pesos con margen para el contexto y el procesamiento de imágenes.
- Hardware objetivo: exclusivamente Apple Silicon (M1, M2, M3, M4), incluyendo MacBook Air, MacBook Pro, Mac mini y Mac Studio, según los tags del modelo.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este artefacto, que está en formato MLX para Metal; para esas GPUs habría que usar los pesos del modelo base en otro formato.
- Despliegue: mlx-lm y mlx_vlm (Python), o la app Outlier para macOS mediante `brew install --cask outlier-host/tap/outlier`. No aplica vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto.
- Latencia y throughput: no disponibles en la información proporcionada; el autor remite a outlier.host/benchmarks para cifras de velocidad de inferencia en Mac.
- Ejemplo de carga: `python -m mlx_lm.generate --model Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit --prompt "..." --max-tokens 512`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Outlier Vision 35B-A3B MLX 4-bit | 35,1B | ~3,6B | no disponible | Apache 2.0 | MLX 4-bit, Apple Silicon |
| Outlier Quick 26B-A4B MoE | 26B | ~4B | no disponible | Apache 2.0 | MLX 4-bit, Apple Silicon |
| Outlier Core 27B | 27B | denso | no disponible | Apache 2.0 | MLX 4-bit, Apple Silicon |
| Outlier Code 27B | 27B | denso | no disponible | Apache 2.0 | MLX 4-bit, Apple Silicon |

Los tres modelos alternativos pertenecen al mismo autor y lineup; no se dispone de datos de benchmarks comparativos entre ellos en la información proporcionada. Frente a Outlier Quick 26B-A4B (también MoE), la diferencia principal es el tamaño total (35B frente a 26B) y la entrada multimodal de imagen, ausente en los otros tiers según la model card. No se dispone de comparativas con modelos de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- Es un *research checkpoint*: el autor indica que no se distribuye en la app Outlier y que las cifras proceden de experimentos internos, no de tests de release.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y presentan una inconsistencia de etiquetado (HumanEval asociado a una tarea de VQA).
- No está optimizado para generación de código; el autor recomienda sus modelos Core o Code para esos flujos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto: no disponible, lo que limita la planificación de cargas con documentos o conversaciones largas.
- Restricción de plataforma: solo Apple Silicon con MLX; no es desplegable en GPUs NVIDIA ni en CPU x86 con este artefacto.
- Licencia Apache 2.0 heredada del modelo base; al ser un artefacto de conversión, los pesos subyacentes se rigen por la licencia de Qwen/Qwen3.6-35B-A3B, que conviene revisar antes de uso comercial.
- El modelo se publica sin likes ni tracción relevante (142 descargas en la fecha indicada), por lo que el soporte de la comunidad es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- App Outlier: https://outlier.host/
- Benchmarks del autor: https://outlier.host/benchmarks
- Captura del selector de tiers: https://outlier.host/screenshots/tier-picker.png
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Code 27B: https://huggingface.co/Outlier-Ai/Outlier-Code-27B-MLX-4bit
