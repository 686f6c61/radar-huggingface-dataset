# ServiceNow-AI/Apriel-Agent-26B-A4B-Preview

## Resumen

Apriel-Agent-26B-A4B-Preview es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por ServiceNow CoreAI, obtenido mediante post-entrenamiento del modelo Google Gemma 4 26B-A4B-it. Cuenta con aproximadamente 25.800 millones de parámetros totales y 4.000 millones activos por token, lo que permite un coste de inferencia bajo pese al tamaño del modelo completo. Su foco es el uso empresarial: ejecución de flujos de trabajo entre aplicaciones, seguimiento de políticas organizativas y resolución de peticiones de clientes.

El modelo acepta entradas de texto e imagen y produce texto, incluyendo llamadas a herramientas (tool calls). Está post-entrenado sobre secuencias de hasta 64.000 tokens, aunque hereda del modelo base una ventana de contexto configurada de 262.144 tokens. Los pesos se distribuyen en precisión BF16 bajo licencia MIT, lo que facilita su despliegue en infraestructura propia sin restricciones comerciales.

Su relevancia actual radica en que compite con modelos abiertos occidentales de tamaño similar (Inkling 2 Mini) y con modelos mucho mayores (Beam 1.0, Nemotron 3.5 Super VL) en benchmarks de agentes empresariales, manteniendo un número de parámetros activos reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4 mixture of experts) |
| Parametros totales | 25.805.936.206 (~26B) |
| Parametros activos | 4B por token |
| Longitud de contexto | 262.144 tokens configurados; post-entrenado hasta 64.000 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (heredados de Gemma 4, multilingüe) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 26B-A4B-it, una arquitectura de mezcla de expertos con unos 26.000 millones de parámetros totales y 4.000 millones activos por token. ServiceNow CoreAI realizó un post-entrenamiento orientado a agentes empresariales, con secuencias de hasta 64.000 tokens, reforzando la ejecución de flujos de trabajo, el seguimiento de políticas, el soporte basado en conocimiento y el análisis de hojas de cálculo. Se conservan las capacidades multilingües y de comprensión de imagen del modelo base.

La model card menciona evaluación sobre benchmarks de agentes (τ³-Banking, τ³-Telecom, AutomationBench, EnterpriseOps Gym v1.1, DSBench, StarShell, SkillsBench) y benchmarks de control (IFBench, MultiChallenge, SOPBench, MMLU-Pro, AIME 2026, LiveCodeBench, entre otros). No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en contextos empresariales.
- Comprensión de imágenes (pipeline image-text-to-text).
- Llamadas a herramientas (tool calling / function calling) con salida en texto.
- Ejecución de agentes y razonamiento multi-paso orientado a flujos de trabajo.
- Seguimiento de políticas organizativas y resolución de peticiones de clientes.
- Soporte basado en conocimiento (knowledge-grounded support) y análisis de hojas de cálculo.
- Invocación de skills (evaluado en SkillsBench).
- Capacidades multilingües heredadas de Gemma 4.
- Ejecución en terminal (evaluado en Terminal-Bench 2.1 Lite).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, resolviendo peticiones con seguimiento de políticas y soporte basado en conocimiento; su puntuación de 80,9 en Support QA (interno) respalda este uso.
- Automatización de flujos de trabajo entre aplicaciones: con tool calling y razonamiento multi-paso, puede orquestar acciones sobre distintos sistemas; su resultado de 58,63 en EnterpriseOps Gym v1.1 y 38,83 en AutomationBench (Public, strict pass rate) son indicadores de esta capacidad.
- Agentes de banca y telecomunicaciones: los resultados de 40,55 en τ³-Banking y 96,49 en τ³-Telecom lo hacen adecuado para asistentes transaccionales en esos dominios.
- Análisis de hojas de cálculo y datos empresariales: la model card destaca explícitamente el análisis de hojas de cálculo; su 76,25 en DSBench respalda el uso en tareas de análisis de datos.
- Automatización de operaciones en terminal: con un 79,49 en StarShell y 36,7 en Terminal-Bench 2.1 Lite, puede integrarse en pipelines de ejecución de comandos y tareas de sistema.
- Asistentes con invocación de skills: su tasa de invocación de skills de 56,7 en SkillsBench permite construir asistentes que seleccionan y ejecutan habilidades especializadas.
- Procesamiento de documentos con imagen: al aceptar imagen y texto, puede extraer información de capturas, formularios o documentos escaneados en flujos de soporte.

## Benchmarks y rendimiento

Resultados de benchmarks de agentes empresariales (media de tres ejecuciones):

| Benchmark | Apriel Agent Preview | Gemma 4 26B-A4B-it | Gemma 4 31B | Inkling 2 Mini | Nemotron 3.5 Super VL | Beam 1.0 | Qwen 3.8 27B | Qwen 4 35B-A3B | DeepSeek V4.1 Flash |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| τ³-Banking | 40,55 | 15,12 | 17,59 | 42,96 | 21,31 | 38,83 | 51,89 | 46,74 | 45,70 |
| τ³-Telecom | 96,49 | 66,67 | 85,67 | 92,11 | 87,43 | 96,78 | 97,95 | 97,08 | 99,42 |
| AutomationBench (Public, strict pass rate) | 38,83 | 13,50 | 16,44 | 28,28 | 8,78 | 38,83 | 38,39 | 52,72 | 55,78 |
| EnterpriseOps Gym v1.1 | 58,63 | 33,99 | 40,72 | 57,26 | 40,24 | 64,72 | 65,43 | 61,62 | 77,99 |
| DSBench | 76,25 | 56,29 | 75,75 | 85,26 | 86,62 | 86,62 | 88,56 | 89,77 | 91,84 |
| StarShell | 79,49 | 33,33 | 45,56 | 23,43 | 16,36 | 76,36 | 21,52 | 48,28 | 70,51 |
| Support QA (internal) | 80,9 | 58,44 | 73,11 | 76,43 | 78,67 | 81,78 | 74,89 | 57,77 | 81,11 |
| SkillsBench (skill invocation rate) | 56,7 | 31,4 | 60,1 | 62,8 | 6,5 | 26,8 | 63,2 | 79,6 | 60,5 |

Resultados de benchmarks de control frente al modelo base Gemma 4 26B-A4B-it:

| Benchmark | Metrica | Gemma 4 26B-A4B-it | Apriel Agent Preview |
| --- | --- | ---: | ---: |
| IFBench | Prompt-level loose accuracy | 72,0 | 71,2 |
| MultiChallenge | Average accuracy | 58,97 | 64,22 |
| SOPBench | Macro-average pass@1 | 77,99 | 76,13 |
| Multi-IF | Media de cuatro metricas | 83,7 | 83,1 |
| Global-MMLU-Lite | Accuracy | 85,23 | 83,86 |
| MCP-Atlas (89-task subset) | Pass rate (≥75% claim coverage) | 56,2 | 61 |
| Terminal-Bench 2.1 Lite | Task success rate | 35,6 | 36,7 |
| LiveCodeBench (jul–dic 2024) | Pass@1 | 85,29 | 82,01 |
| AIME 2026 | Accuracy | 87,0 | 85,33 |
| MMLU-Pro | Accuracy | 84,73 | 83,35 |
| AA-Omniscience Public v1.1 | Omniscience Index | -54,44 | -55,38 |
| AA-Omniscience Public v1.1 | Accuracy | 18,78 | 18,08 |
| FORTRESS adversarial | 100-risk | 61,83 | 60,03 |
| FORTRESS benign | Non-refusal | 98,47 | 97,80 |
| StrongREJECT | 100-harm | 97,51 | 97,82 |
| AbstentionBench | Macro F1 | 73,52 | 73,30 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 25,8B parámetros en BF16, los pesos ocupan aproximadamente 51,6 GB (tamaño del repo), por lo que la inferencia en BF16 requiere al menos una GPU de 80 GB (A100/H100) o repartir el modelo entre varias GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16 sin cuantizar; modelos de 48 GB o menos requieren cuantización.
- Cabe en GPU de consumo: no en BF16; sería necesario cuantizar (GGUF/AWQ/GPTQ, no confirmado en la información disponible) para adaptarlo a GPU de 24 GB como la RTX 4090.
- Opciones de despliegue: el modelo usa la librería transformers y es compatible con endpoints (endpoints_compatible). No se confirman en la información disponible otros servidores como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media agentes) | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Apriel-Agent-26B-A4B-Preview | 26B totales / 4B activos | 262.144 configurado | Referencia (p. ej. 40,55 τ³-Banking; 58,63 EnterpriseOps) | MIT | Hugging Face |
| Inkling 2 Mini | no disponible | no disponible | Similar o superior en varios benchmarks (42,96 τ³-Banking; 57,26 EnterpriseOps) | no disponible | no disponible |
| Gemma 4 26B-A4B-it | 26B totales / 4B activos | 262.144 configurado | Inferior en agentes (15,12 τ³-Banking; 33,99 EnterpriseOps) | no disponible | Hugging Face |
| Qwen 4 35B-A3B | 35B totales / 3B activos | no disponible | Superior en varios (46,74 τ³-Banking; 61,62 EnterpriseOps) | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Gemma 4, puede heredar los sesgos del modelo base.
- Riesgo de alucinación: el modelo obtiene un Omniscience Index de -55,38 y una accuracy de 18,08 en AA-Omniscience Public v1.1, lo que indica una fiabilidad limitada en conocimiento factual y un riesgo apreciable de alucinación.
- Limitaciones de contexto o idioma: aunque la ventana configurada es de 262.144 tokens, el post-entrenamiento se realizó sobre secuencias de hasta 64.000 tokens, por lo que el rendimiento más allá de esa longitud no está garantizado. Los idiomas soportados no están detallados.
- Restricciones de licencia: licencia MIT, que permite uso comercial sin restricciones significativas.
- Caveats para producción: es una versión "Preview"; el número de descargas (10) y likes (12) es bajo, lo que sugiere poca validación comunitaria. Los benchmarks de agentes muestran un rendimiento inferior a modelos como Qwen 4 35B-A3B y DeepSeek V4.1 Flash en varias tareas, y el modelo muestra una ligera degradación frente a Gemma 4 en algunos benchmarks de control (MMLU-Pro, AIME 2026, LiveCodeBench). La cuantización no está documentada oficialmente.

## Enlaces

- Hugging Face: https://huggingface.co/ServiceNow-AI/Apriel-Agent-26B-A4B-Preview
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Playground: https://huggingface.co/spaces/ServiceNow-AI/apriel-playground
- Anuncio: https://huggingface.co/spaces/ServiceNow-AI/apriel-agent-preview
- Informe técnico: https://huggingface.co/spaces/ServiceNow-AI/apriel-agent-preview/resolve/main/assets/Apriel-Agent-Technical-Report.pdf
