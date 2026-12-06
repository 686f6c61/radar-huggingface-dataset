# Ragingcowman/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje y visión de tipo denso (27.781 millones de parámetros según los pesos en safetensors) publicado en el repositorio de Hugging Face `Ragingcowman/Qwen3.8-27B`. La model card se presenta como la tercera iteración de la familia Qwen3.x, construida sobre la base arquitectónica de Qwen3.5 y orientada a tareas de programación, trabajo profesional, investigación y flujos agénticos de largo recorrido. El modelo se distribuye como pesos en formato Transformers y declara compatibilidad con vLLM, SGLang y TokenSpeed.

Técnicamente se trata de un modelo causal con codificador de visión, con una arquitectura híbrida que combina capas de atención lineal (Gated DeltaNet) con capas de atención con compuerta (Gated Attention) en un patrón repetido de 16 bloques. Incorpora predicción multi-token (MTP) y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.000.000. Su relevancia radica en que, si los datos de la model card se confirman, ofrecería capacidades multimodales y agénticas en un tamaño desplegable en una sola GPU de gama alta.

No obstante, conviene señalar que el repositorio presenta señales de baja madurez: cero descargas, cero likes, fecha de creación en diciembre de 2026 y ausencia de datos verificables sobre el autor. La ficha siguiente recoge exclusivamente lo declarado en la información disponible y marca como "no disponible" todo aquello que no puede confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión; 16 bloques de (3 × Gated DeltaNet → FFN) + (1 × Gated Attention → FFN) |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión original; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); repo de 55,6 GB |

Otros parámetros declarados en la model card: dimensión oculta 5120, embedding de tokens 248.320 (con padding), 64 capas, FFN con dimensión intermedia 17.408, Gated DeltaNet con 48 cabezas lineales para V y 16 para QK (dimensión de cabeza 128), Gated Attention con 24 cabezas Q y 4 KV (dimensión de cabeza 256, RoPE de 64), y MTP entrenado con múltiples pasos.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal híbrido que intercala capas de atención lineal (Gated DeltaNet) con capas de atención tradicional con compuerta (Gated Attention). El patrón declarado es 16 repeticiones de tres bloques DeltaNet seguidos de un bloque de atención con compuerta, lo que reduce el coste computacional en contextos largos frente a un transformer de atención completa. La inclusión de un codificador de visión y de MTP (Multi-Token Prediction) entrenado con varios pasos sugiere un diseño orientado tanto a multimodalidad como a velocidad de decodificación. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos figuran como no disponibles.

Sí se declara que el modelo ha pasado por preentrenamiento y postentrenamiento, y que incorpora control flexible del modo de razonamiento: el modo thinking está activado por defecto, puede desactivarse por petición, la profundidad de razonamiento se ajusta mediante `reasoning_effort` y el contexto de razonamiento histórico se conserva mediante `preserve_thinking`. Estos nombres de parámetro aparecen en la model card como funcionalidades del modelo, aunque no se especifica la API exacta ni los valores admitidos.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable (activado por defecto, desactivable por petición y con profundidad ajustable).
- Comprensión nativa de imágenes y vídeos, incluyendo diagramas STEM, documentos y vídeos de hasta una hora según la model card.
- Programación y tareas de terminal agénticas (la model card cita Terminal Bench 2.1 como benchmark de referencia).
- Ejecución agéntica: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de varios pasos.
- Compatibilidad con harnesses y herramientas de desarrollo populares, según la model card.
- Soporte declarado de tool calling / function calling: la model card menciona "official built-in tools" en la versión alojada, pero no detalla el esquema de herramientas para los pesos abiertos.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Capacidades de audio: no disponible.

## Casos de uso

- Automatización de tareas de terminal y CI/CD: el modelo puede operar sobre entornos de línea de comandos para ejecutar comandos, interpretar salidas y corregir errores, aprovechando su entrenamiento en Terminal Bench y su ventana de contexto de 262.144 tokens para mantener el estado de sesiones largas.
- Análisis de documentación técnica y diagramas: al ser un modelo visión-lenguaje nativo, puede procesar capturas de pantalla, diagramas de arquitectura y PDFs escaneados junto con el texto de la consulta, útil en tareas de soporte técnico y revisión de especificaciones.
- Revisión de código en pipelines de integración: con soporte declarado para harnesses y herramientas de desarrollo, puede integrarse en flujos de revisión automática de pull requests, aunque la ausencia de benchmarks verificables obliga a validar su calidad en el dominio concreto antes de producción.
- Procesamiento de vídeo de larga duración: la model card declara comprensión de vídeos de hasta una hora, lo que permite resumir reuniones, extraer acciones de grabaciones o auditar contenido audiovisual en un solo paso de inferencia.
- Agentes de investigación multi-paso: la planificación autónoma y el manejo de retroalimentación del entorno permiten construir agentes que consultan fuentes, sintetizan resultados y verifican hipótesis en tareas de investigación documental.
- Asistencia en tareas profesionales con razonamiento ajustable: el parámetro `reasoning_effort` permite usar el modelo en modo rápido para consultas triviales y en modo profundo para análisis complejos, reduciendo coste en despliegues con presupuesto de cómputo limitado.
- Despliegue en una sola GPU de gama alta: con 27,78 B de parámetros y pesos en safetensors de 55,6 GB, el modelo es candidato a inferencia en una A100 80 GB o H100 80 GB en precisión original, o en GPUs de consumo mediante cuantización (aunque no se publican variantes cuantizadas).

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, pero el contenido de las celdas de resultados no está disponible en la información proporcionada (la tabla aparece truncada). Por tanto, no se pueden reproducir cifras concretas.

| Benchmark | Qwen3.8-27B | Referencia |
|---|---|---|
| Terminal Bench 2.1 (Terminus) | no disponible | tabla truncada en la model card |
| Resto de benchmarks de texto y visión | no disponible | tabla truncada en la model card |

No se han publicado resultados de benchmarks verificables en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (bf16/fp16): aproximadamente 55,6 GB solo para pesos, más overhead de KV cache; en la práctica requiere GPUs de 80 GB (A100 80 GB, H100 80 GB) para contextos moderados.
- Contexto largo: con 262.144 tokens nativos, la KV cache puede crecer de forma significativa; las capas de atención lineal (Gated DeltaNet) mitigan parte de ese coste, pero no se publican cifras de memoria por token.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en precisión original; requeriría cuantización a 4 bits (no publicada en el repo) para intentar encajar en 24 GB, con pérdida de calidad no evaluada.
- Opciones de despliegue declaradas: Hugging Face Transformers, vLLM, SGLang y TokenSpeed. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card cita como comparables Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, pero no se dispone de sus especificaciones ni de los resultados numéricos de la comparación.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27,78 B (denso) | 262.144 nativos / 1 M extensible | Apache 2.0 | Pesos en HF (repo con 0 descargas) |
| Qwen3.6-27B | no disponible | no disponible | no disponible | no disponible |
| Qwen3.7-Plus | no disponible | no disponible | no disponible | no disponible |
| Muse Glimmer-30B | no disponible | no disponible | no disponible | no disponible |
| Opus4.6 Max | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Repositorio sin tracción verificable: cero descargas y cero likes en el momento de la consulta, creado en diciembre de 2026, lo que impide confirmar que los pesos correspondan realmente a la familia Qwen3.8 descrita.
- La model card incluye enlaces a un servicio "Qwen Cloud" y a una página de modelo que no pueden verificarse desde la información disponible; trátese como material promocional no confirmado.
- No se especifican idiomas soportados, por lo que el rendimiento en castellano es desconocido y debe evaluarse empíricamente.
- No se publican datos de entrenamiento (tokens, composición, RLHF/DPO), lo que dificulta evaluar sesgos y riesgo de alucinación.
- No se publican variantes cuantizadas ni resultados de benchmarks reproducibles; las cifras de la tabla comparativa están truncadas.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de verificación del origen de los pesos aconseja auditoría previa a producción.
- El modo thinking activado por defecto incrementa el coste de inferencia y la latencia; debe desactivarse explícitamente en cargas sensibles a latencia.
- El contexto extensible a 1.000.000 de tokens se anuncia para la versión alojada en Qwen Cloud; no se confirma que los pesos abiertos lo soporten sin técnicas adicionales de extensión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ragingcowman/Qwen3.8-27B
- Qwen Cloud (mencionado en la model card): https://www.qwencloud.com
- Página del modelo en Qwen Cloud (mencionada en la model card): https://www.qwencloud.com/models/qwen3.8-27b
