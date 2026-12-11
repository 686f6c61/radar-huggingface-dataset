# ZHICHENG7/BIMAI-9B-Pro-v2-GGUF

## Resumen

BIMAI-9B-Pro v2 es un modelo multimodal de 9.197 millones de parámetros desarrollado por ZHICHENG7, especializado en diseño de instalaciones de edificios (BIM) para el mercado chino, concretamente en el flujo de trabajo Revit MEP (climatización, fontanería, instalación eléctrica y protección contra incendios). Se distribuye como fine-tune del modelo base Qwen3.5-9B y está empaquetado en formato GGUF para su ejecución local con llama.cpp, incluyendo además los binarios del motor de inferencia para Windows dentro del propio repositorio.

El modelo resuelve un problema muy concreto: la automatización del cálculo de cantidades según la norma china GB/T 50856-2024, la verificación de normativa y la detección de colisiones espaciales entre conductos en proyectos de instalaciones. Para ello combina un codificador visual nativo con herramientas de function calling específicas de Revit (según la model card, 65 herramientas), y se integra con el plugin MepDeepen para Revit 2018-2024.

Es relevante por su enfoque vertical: un modelo pequeño (9B) optimizado para un dominio técnico estrecho, con cuantizaciones calibradas mediante importancia (imatrix) sobre corpus de ingeniería en chino y con licencia Apache 2.0 que permite uso comercial. La fecha de creación del repositorio (diciembre de 2026) y la referencia a Qwen3.5-9B sitúan el modelo en un contexto temporal que conviene verificar antes de su adopción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B, codificador visual nativo) |
| Parámetros totales | 9.197.093.888 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuración recomendada en llama-server; máximo nativo no disponible) |
| Tipos de cuantización | Q8_0, Q4_K_M (calibrada con imatrix), IQ4_XS (calibrada con imatrix), mmproj en F16, LoRA en GGUF |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors para el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso con codificador visual nativo y capacidad de tool calling de contexto largo. Sobre esa base se aplica un fine-tune LoRA en BF16 sobre todas las capas lineales, fusionado posteriormente mediante DARE-TIES Model Soup a partir de varios checkpoints intermedios. El autor declara alineamiento de preferencias con Verified-DPO y SDPO orientado a la conformidad estricta de esquemas JSON para las 65 herramientas de Revit, así como un bucle de refuerzo (RL) sobre un entorno físico de colisiones y restricciones de altura libre denominado Live BIM-Gym con resolución de 1 ms.

La innovación diferencial es el alineamiento multimodal "Spatial Radar VLM": 240 pares reales de secciones X-Z de conductos y mapas topológicos de distancias libres X-Y, que permiten al modelo interpretar imágenes de secciones de instalaciones y decidir desplazamientos para evitar colisiones. Las cuantizaciones Q4_K_M e IQ4_XS se calibraron con una matriz de importancia (llama-imatrix) construida sobre normativa y corpus de mediciones en chino. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento técnico en chino e inglés.
- Comprensión de imágenes (image-text-to-text): interpretación de secciones de instalaciones y mapas de distancias libres mediante la herramienta `inspect_spatial_radar`.
- Tool calling / function calling estricto sobre 65 herramientas de Revit MEP, con validación de esquema JSON (99,78 % de conformidad en Q4_K_M y 100 % en Q8_0 según la model card).
- Razonamiento multi-paso para cálculo de cantidades (EQS), consulta de modelos, cotas, alturas libres y decisiones de evitación de colisiones.
- Recuperación y verificación de normativa (RAFT) sobre el estándar GB/T 50856-2024.
- Capacidad de "Skill-to-LoRA": internalización de procedimientos operativos sin necesidad de largos prompts (90 % de acierto con 56,6 tokens de media según el autor).
- No se declaran capacidades de audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Cálculo automático de cantidades en proyectos de instalaciones: el modelo aplica los criterios de medición de GB/T 50856-2024 sobre listados de conductos, tuberías, aislamientos y tasas de pérdida, generando partidas listas para presupuesto.
- Detección y resolución de colisiones en coordinación de instalaciones: a partir de imágenes de secciones y mapas de distancias, propone desplazamientos de conductos que respetan alturas libres mínimas antes de validar en Revit.
- Automatización de tareas repetitivas en Revit: mediante las 65 herramientas expuestas, ejecuta consultas de familias, niveles, cotas y parámetros, reduciendo la interacción manual del proyectista.
- Verificación de normativa en fase de diseño: responde consultas sobre requisitos de protección contra incendios, ventilación o instalación eléctrica citando el artículo correspondiente, útil como primera revisión antes de la firma del ingeniero.
- Asistente de oficina técnica en local: al ejecutarse con llama.cpp en una estación de trabajo con GPU de 8-16 GB, permite trabajar con datos de proyecto confidenciales sin enviarlos a la nube.
- Soporte a la formación interna: explica criterios de dimensionado y buenas prácticas de coordinación de instalaciones a técnicos junior a partir de casos reales del estudio.
- Preprocesado de documentación de proyecto: extrae y estructura información de planos y secciones para alimentar sistemas de gestión documental del despacho.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto CN-BIM-Bench v2 (450 preguntas), ejecutados en RTX 4080 SUPER 16 GB con llama.cpp b13145 y aceleración especulativa ngram-mod:

| Dimensión | Q4_K_M-imatrix | Q8_0 |
|---|---:|---:|
| Conformidad de formato JSON de herramientas | 99,78 % | 100,00 % |
| Precisión en herramientas núcleo v1 | 95,45 % | 93,51 % |
| CostBuddy (medición GB/T 50856) | 100,00 % | 100,00 % |
| Cálculo de cantidades (EQS) | 72,00 % | 80,00 % |
| Razonamiento normativo RAFT | 62,50 % | 77,50 % |
| Tasa de cero defectos en radar espacial 1-shot | 48,00 % | 36,0 → 38,0 % |
| Internalización Skill-to-LoRA | 90,0 % (56,6 tok) | 85,0 % |
| Throughput medio (450 preguntas) | 146,32 tok/s | 113,04 tok/s |

No se han publicado resultados en benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 + mmproj F16 ocupa 9,97 GB; Q4_K_M + mmproj F16, 6,29 GB; IQ4_XS + mmproj F16, 5,87 GB.
- GPU recomendadas: RTX 4080/4090/3090 (≥16 GB) para Q8_0; RTX 4060/4070/3060 (8-12 GB) para Q4_K_M; GPU de portátil con 6 GB para IQ4_XS con `--no-mmproj-offload`.
- Cabe en GPU de consumo: sí, desde 6 GB de VRAM en la cuantización IQ4_XS.
- Despliegue: llama.cpp (llama-server), con binarios CUDA 12.4, Vulkan y CPU incluidos en el repositorio; compatible con endpoints OpenAI (`/v1/chat/completions`).
- Rendimiento declarado: 92-146 tok/s y TTFT de 64-140 ms en RTX 4080 SUPER con aceleración especulativa ngram-mod; +8,6 % de mejora frente a ejecución sin aceleración.
- El plugin MepDeepen reserva 2 GB de VRAM para el visor de Revit y selecciona automáticamente el nivel de cuantización según la memoria disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| BIMAI-9B-Pro v2 | 9,2B | 16.384 (recomendado) | BIM/Revit MEP, multimodal | Apache 2.0 | GGUF |
| Qwen3.5-9B (base) | 9B | no disponible | Generalista multimodal | Apache 2.0 | safetensors, GGUF |
| Modelos generalistas de 7-9B (p. ej. Llama 3.1 8B, Qwen2.5-7B) | 7-9B | 32K-128K | Generalista texto/código | licencias variables | safetensors, GGUF |

La comparación directa con alternativas verticales de BIM no está disponible en la información proporcionada. Frente a los modelos generalistas, BIMAI-9B-Pro v2 sacrifica amplitud de dominio a cambio de precisión en herramientas de Revit y normativa china; conviene evaluar su rendimiento real en tareas fuera de ese dominio antes de usarlo como modelo general.

## Limitaciones y advertencias

- Dominio muy restringido: el fine-tune está orientado a instalaciones MEP bajo normativa china; su rendimiento en otros dominios o normativas (por ejemplo, UNE o EN) no está documentado.
- Idiomas limitados a chino e inglés; no se declara soporte de castellano.
- Riesgo de alucinación en cálculos normativos: la tasa de acierto en RAFT es del 62,5 % en Q4_K_M, insuficiente para uso autónomo en producción sin revisión humana.
- La resolución de colisiones espaciales tiene una tasa de cero defectos del 48 % en Q4_K_M, por lo que requiere validación en Revit.
- El autor advierte explícitamente que los resultados son辅助 (de apoyo) y que los planos y artículos normativos deben ser revisados por un ingeniero colegiado.
- La fecha de creación del repositorio (2026-12-11) y la referencia al modelo base Qwen3.5-9B deben verificarse; el modelo tiene 0 descargas y 0 likes, sin validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe cumplir también su propia licencia (no verificada en la información disponible).
- La aceleración ngram-mod y los parámetros de muestreo DRY son específicos de llama.cpp b13145; otras versiones pueden no reproducir el rendimiento declarado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZHICHENG7/BIMAI-9B-Pro-v2-GGUF
- Modelo base en ModelScope: https://modelscope.cn/models/Qwen
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
