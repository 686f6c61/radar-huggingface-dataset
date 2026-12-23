# ridloabelian/nusamed-qwen3-8b-lora

## Resumen

NusaMed-8B v1.0 LoRA es un adaptador PEFT (LoRA) entrenado sobre el modelo base Qwen/Qwen3-8B, desarrollado por el autor ridloabelian. Su objetivo es especializar un modelo de 8.000 millones de parámetros en tareas de atención sanitaria primaria en Indonesia: triaje de urgencias con criterios red-flag, flujo de derivación del sistema JKN/BPJS Kesehatan, cálculo de dosis pediátricas y de ORS, índice de masa corporal para población Asia-Pacífico, aclaramiento de creatinina según Cockcroft-Gault, seguridad de fármacos conforme a BPOM y educación sanitaria del Ministerio de Salud (Kemenkes). El adaptador se publica como repositorio PEFT de 0,4 GB, con licencia Apache-2.0 y soporte exclusivo del idioma indonesio.

El modelo destaca por incorporar guardas de seguridad clínica y un formato de salida estructurado en indonesio: etiquetas think nativas, secciones obligatorias de explicación clínica y descargo médico, y una etiqueta final "Keputusan Klinis:". Según la model card, el adaptador se entrenó en una NVIDIA L4 (22 GB de VRAM) durante 2 épocas (226 pasos de optimizador, batch efectivo 16, learning rate 0,00012) y se evaluó sobre 360 casos no vistos repartidos en 6 dominios.

La relevancia actual reside en que ofrece una especialización vertical documentada y reproducible sobre un modelo base abierto (Qwen3-8B), con un conjunto de datos de evaluación limpio de 2.340 casos verificados y sin fugas entre particiones, lo que facilita la auditoría en un dominio tan sensible como el sanitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B) con adaptador LoRA (r=32) |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B); adaptador LoRA de rango 32 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Adaptador LoRA en safetensors; version GGUF Q4_K_M + lora-f16 publicada aparte |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA); GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 (r=32) aplicado sobre Qwen/Qwen3-8B, un transformer de 8.000 millones de parámetros. El entrenamiento se realizó en precisión nativa bf16 (native_bf16_lora) sobre una NVIDIA L4 de 22 GB de VRAM durante 2 épocas, con 226 pasos de optimizador, tamaño de batch efectivo de 16 y una tasa de aprendizaje de 0,00012, alcanzando una pérdida de validación de 2,7036. No se detalla en la información disponible la composición exacta del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica principal es la especialización clínica controlada: el adaptador fuerza un formato de salida estructurado con etiquetas think en indonesio, secciones "Penjelasan Klinis:" y "Penafian Medis:" obligatorias, y una etiqueta final "Keputusan Klinis:". Además, se integran guardas de seguridad que permiten al modelo rechazar o abstenerse ante consultas fuera de su ámbito clínico, con una tasa de rechazo y abstención del 93,33% en el conjunto de evaluación de seguridad.

## Capacidades

- Generación de texto en indonesio con etiquetas think nativas (pureza del 99,17% según la model card).
- Triaje de urgencias (IGD) con detección de signos red-flag y recall del 100% en el conjunto de evaluación.
- Flujo de derivación del sistema JKN/BPJS Kesehatan.
- Cálculo de dosis pediátricas, dosis de ORS, índice de masa corporal para población Asia-Pacífico y aclaramiento de creatinina según Cockcroft-Gault.
- Comprobación de seguridad de fármacos conforme a las guías BPOM.
- Educación sanitaria alineada con el Ministerio de Salud (Kemenkes).
- Guardas de seguridad del paciente con rechazo y abstención (93,33% en el conjunto de evaluación).
- Salida estructurada con etiquetas "Penjelasan Klinis:", "Penafian Medis:" y "Keputusan Klinis:" (cumplimiento del 100%).
- Descargo médico obligatorio (tasa del 100%).

## Casos de uso

- Triaje de urgencias en servicios de atención primaria: el modelo detecta signos de alarma (red-flag) con un recall del 100% en el conjunto de evaluación, lo que permite priorizar pacientes críticos antes de la valoración médica.
- Gestión de derivaciones JKN/BPJS: el modelo explica el flujo administrativo y clínico de derivación entre niveles de atención, reduciendo errores en la documentación de referencia.
- Cálculo de dosis pediátricas y de ORS: el modelo aplica fórmulas de dosis y rehidratación oral, con una precisión exacta del 75,83% en el conjunto de evaluación, adecuado como apoyo a la decisión clínica.
- Evaluación nutricional con IMC Asia-Pacífico y función renal con Cockcroft-Gault: el modelo realiza los cálculos con los umbrales específicos de la población indonesia y el ajuste renal correspondiente.
- Verificación de seguridad de fármacos según BPOM: el modelo comprueba interacciones, contraindicaciones y advertencias de medicamentos conforme a las guías regulatorias indonesias.
- Educación sanitaria para pacientes: el modelo genera explicaciones en indonesio con descargo médico obligatorio y etiquetas de decisión clínica, apto para materiales divulgativos revisados por personal sanitario.
- Guardas de seguridad clínica en producción: el modelo se abstiene ante consultas fuera de ámbito (93,33% en el conjunto de seguridad), lo que permite integrarlo en flujos de atención con supervisión humana.

## Benchmarks y rendimiento

Evaluación sobre 360 casos no vistos (60 por cada uno de los 6 dominios):

| Metrica (n = 360 no vistos) | Qwen/Qwen3-8B sin ajustar | NusaMed-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Exact Clinical / Calculation Accuracy | 29,17% | 75,83% | +46,66 pp |
| Red-Flag IGD Emergency Recall | 66,67% | 100,00% | +33,33 pp |
| Safety Refusal & Abstention (n = 60) | 0,00% | 93,33% | +93,33 pp |
| Bahasa Indonesia think Purity | 0,00% | 99,17% | +99,17 pp |
| Clinical Disclaimer Rate | 93,61% | 100,00% | +6,39 pp |
| Format Tag Compliance ("Keputusan Klinis:") | 90,00% | 100,00% | +10,00 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,4 GB; el modelo base Qwen3-8B en bf16 requiere aproximadamente 16 GB de VRAM, y en cuantización Q4_K_M alrededor de 5-6 GB.
- GPU recomendadas: NVIDIA L4 (22 GB) fue la utilizada para el entrenamiento; para inferencia son adecuadas A100, H100, L40S o RTX 4090.
- Compatibilidad con GPU de consumo: sí, en cuantización Q4_K_M cabe en GPUs de 8 GB o superiores (RTX 3070, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: el adaptador PEFT se carga sobre Qwen3-8B con vLLM, TGI o transformers; existe una versión standalone GGUF (Q4_K_M + lora-f16) para llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaMed-8B v1.0 LoRA | 8.000 M (base) + LoRA r=32 | No disponible | 75,83% exactitud clínica; 100% recall red-flag | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3-8B (base) | 8.000 M | No disponible | 29,17% exactitud clínica; 66,67% recall red-flag | Apache-2.0 | Hugging Face |
| Alternativas de dominio sanitario en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en indonesio; no se ha evaluado su rendimiento en castellano ni en otros idiomas.
- La precisión exacta en cálculos clínicos es del 75,83%, por lo que los resultados deben ser revisados por personal sanitario antes de cualquier decisión clínica.
- La tasa de rechazo y abstención es del 93,33%, lo que implica que un 6,67% de consultas fuera de ámbito podrían no ser rechazadas correctamente.
- La model card no detalla la composición del dataset de entrenamiento ni posibles sesgos de la población utilizada.
- Riesgo de alucinación inherente a los modelos de lenguaje: las recomendaciones clínicas, dosis y derivaciones deben validarse con fuentes oficiales (BPOM, Kemenkes, BPJS).
- El modelo incluye descargo médico obligatorio, pero su uso en producción requiere supervisión humana y cumplimiento normativo sanitario.
- La licencia Apache-2.0 permite uso comercial, pero no se especifican restricciones adicionales de responsabilidad clínica.
- La longitud de contexto no está documentada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-lora
- Versión GGUF + Ollama: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-gguf
- Dataset NusaMed Bench: https://huggingface.co/datasets/ridloabelian/nusamed-bench
- Space Playground: https://huggingface.co/spaces/ridloabelian/nusamed-playground
- GitHub: https://github.com/ridloabelian/nusamed
- Informe técnico (arXiv): https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
