# qpaig-mit/AtArray-2

## Resumen

AtArray-2 es un adaptador LoRA de atención (268 MB, r=128, lora_alpha=256, 70,0 millones de parámetros entrenables) construido sobre el modelo base thinkingmachines/Inkling-2-Mini (26,4B parámetros, MoE con bucle, NVFP4+MXFP8, ViT nativo). Lo desarrolla el MIT Quantum Photonics & AI Group (QPAIG) y está orientado a control óptimo verificable de átomos neutros y a la interpretación visual de gráficas de laboratorio, un nicho de IA científica dentro de la física AMO (atomic, molecular and optical).

El modelo resuelve dos problemas concretos: generar pulsos de Rydberg inversos que puedan validarse de forma automática, y leer e interpretar gráficas experimentales de átomos neutros (histogramas de fluorescencia, curvas de umbral QEC, bloqueo C6 de Rydberg, curvas Rabi y layouts DPQA). Es relevante porque demuestra que un adaptador LoRA de menos de 300 MB puede mejorar de forma sustancial tareas científicas especializadas sin degradar la retención de capacidades generales del modelo base.

Se entrenó con nonlocally/operator sobre GPU NVIDIA Blackwell y se publica bajo licencia Apache-2.0. El autor ya ha publicado un modelo posterior, AtArray-3, que corrige la regresión en derivación a libro cerrado de AtArray-2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA de atención sobre transformer MoE con bucle (base: thinkingmachines/Inkling-2-Mini, ViT nativo) |
| Parámetros totales | 70,0M entrenables en el adaptador (268 MB); base de 26,4B parámetros |
| Parámetros activos | no disponible (el modelo base es MoE, pero no se detalla el número de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el base usa NVFP4+MXFP8) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

AtArray-2 no es un modelo completo, sino un adaptador PEFT/LoRA que se aplica únicamente a las capas de atención del modelo base Inkling-2-Mini, un MoE con bucle de 26,4B parámetros en formato NVFP4+MXFP8 con codificador visual ViT nativo. El adaptador tiene rango r=128 y lora_alpha=256, con 70,0 millones de parámetros entrenables y un tamaño en disco de 268 MB. El repositorio completo ocupa 0,6 GB.

El entrenamiento se realizó con la herramienta nonlocally/operator sobre GPU NVIDIA Blackwell, empleando GRPO (Group Relative Policy Optimization) como método de optimización, según las etiquetas del modelo. El autor indica que la selección de hiperparámetros se realizó estrictamente sobre el split de desarrollo (`--split dev`) antes de ejecutar una única evaluación ciega sobre `locked_test` y `Hard-StressTest-40` en una NVIDIA RTX PRO 6000 de 96 GB con temperatura T=0,0. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento científico especializado en física AMO (átomos neutros, control óptimo, pulsos de Rydberg).
- Generación de código verificable para control óptimo inverso de pulsos de Rydberg.
- Interpretación visual de gráficas experimentales: histogramas de fluorescencia, curvas de umbral QEC, bloqueo C6 de Rydberg, curvas Rabi y layouts DPQA (Dynamic Quantum Photonic Array).
- Soporte multimodal imagen-texto (pipeline image-text-to-text) con hasta 4 imágenes por turno según la demo en vivo.
- Tool calling nativo y ejecución en sandbox de `run_python` en entornos agénticos multi-turno (6 turnos).
- Síntesis de literatura científica con recuperación BM25 sobre 4.889 artículos.
- Capacidades multilingües limitadas al inglés.
- Retención de capacidades generales del modelo base (96,7% en General-Retention-60).

## Casos de uso

- Diseño de pulsos de Rydberg para compuertas cuánticas: el modelo genera secuencias de control óptimo inverso que pueden validarse automáticamente contra un simulador, con una tasa de acierto del 50% en el conjunto ciego Hard-StressTest-40 (frente al 0% del modelo base). Es adecuado porque combina generación de código y razonamiento físico verificable.
- Interpretación automática de gráficas de laboratorio: el modelo lee histogramas de fluorescencia, curvas de umbral QEC y curvas de bloqueo C6 con un 84% de precisión en AtArray-Vision-100, lo que permite automatizar la revisión de resultados experimentales en laboratorios de átomos neutros.
- Asistente de investigación con recuperación documental: integrado con BM25 sobre 4.889 artículos, el modelo logra un 100% en AtArray-TwinBench-12 (síntesis de literatura y Python), lo que lo hace útil para responder preguntas fundamentadas con citas.
- Automatización de flujos agénticos multi-turno: con tool calling y ejecución de Python en sandbox, el modelo resuelve tareas de simulación novel en 6 turnos (83,3% en AtArray-NovelSim-24), adecuado para pipelines de experimentación automatizada.
- Generación de código para control de hardware cuántico: el modelo produce scripts de control verificables que pueden integrarse en pipelines de CI/CD para validar pulsos antes de enviarlos al hardware.
- Análisis de layouts DPQA: aunque con rendimiento limitado (45% en visión y 1/5 en AtArray-Hard-30), el modelo puede asistir en la revisión preliminar de disposiciones de arrays dinámicos de átomos neutros.
- Evaluación comparativa de modelos científicos: el adaptador sirve como referencia para medir cuánto puede especializarse un LoRA pequeño sobre un modelo base grande sin perder capacidades generales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), evaluados en 1× NVIDIA RTX PRO 6000 (96 GB) con T=0,0:

| Suite | Base | AtArray-2 | Delta pareado y McNemar p |
|---|---:|---:|---|
| Hard-StressTest-40 — Inverse Rydberg Pulse (20) | 0/20 (0,0%) | 10/20 (50,0%, rew 0,598) | +50,0 pp (+10/-0, p=0,002) |
| Hard-StressTest-40 — 2D 3-Zone DPQA (20) | 0/20 (0,0%) | 0/20 (0,0%, rew 0,056) | +0,0 pp (frontera abierta) |
| AtArray-Vision-100 (100 gráficas, 5 modalidades) | 55/100 (55,0%) | 84/100 (84,0%) | +29,0 pp (+34/-5, p=2×10⁻⁶) |
| General-Retention-60 (locked_test, 30) | 29/30 (96,7%) | 29/30 (96,7%) | 0,0 pp (PASS gate) |
| AtArray-TwinBench-12 (locked_test, 6, agéntico) | 6/6 (100%) | 6/6 (100%, 0 fab) | 0,0 pp (18/18 tools) |
| AtArray-Hard-30 (locked_test, 15, 6 turnos) | 4/15 (26,7%) | 4/15 (26,7%, 1/5 DPQA) | 0,0 pp (1er solve DPQA) |
| AtArray-NovelSim-24 (locked_test, 12, 6 turnos) | 12/12 (100%) | 10/12 (83,3%) | -16,7 pp (p=0,50, ns) |
| AtArray-GPQA-Hard-v2-40 (locked_test, 20, sin herramientas) | 17/20 (85,0%) | 8/20 (40,0%) | -45,0 pp (p=0,012) |

Desglose de modalidades de visión: 100% (20/20) en histogramas de fluorescencia, curvas de umbral QEC y bloqueo C6 de Rydberg; 75% en Rabi; 45% en layouts DPQA.

Hallazgos complementarios del autor: la recuperación BM25 sobre 4.889 artículos mejora la QA de literatura en +35 a +37 pp (Recall@3 = 100%); la ejecución de `run_python` en sandbox a 6 turnos mejora AtArray-NovelSim-24 en +33 a +42 pp (p ≤ 0,008).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 268 MB y el modelo base tiene 26,4B parámetros en NVFP4+MXFP8, por lo que la VRAM vendrá dominada por el base (no se detalla).
- GPU recomendadas: el autor evaluó sobre 1× NVIDIA RTX PRO 6000 (96 GB). El entrenamiento se realizó en GPU NVIDIA Blackwell.
- Cabe en GPU consumer: no disponible (el base de 26,4B en NVFP4+MXFP8 podría requerir más de 24 GB, pero no se confirma).
- Opciones de despliegue: no disponible explícitamente; al ser un adaptador PEFT sobre safetensors, es compatible con el stack de Hugging Face/PEFT. La demo en vivo en mit.nonlocally.org ofrece Workspace Terminal, Vision y tool calling nativo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El único modelo relacionado mencionado es el propio modelo base thinkingmachines/Inkling-2-Mini (26,4B, MoE con bucle, ViT nativo), frente al cual AtArray-2 mejora +50 pp en pulsos de Rydberg inversos y +29 pp en visión de gráficas, con una regresión de -45 pp en GPQA-Hard-v2-40. También se menciona el sucesor AtArray-3, que corrige esa regresión (40% → 80% en GPQA-Hard-v2, 15% → 90% en GPQA-Hard-v3-20), eleva la precisión de pulsos de Rydberg a 80,0% y alcanza 100% (30/30) en retención general.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AtArray-2 | 70,0M LoRA sobre base 26,4B | no disponible | Apache-2.0 | Hugging Face (qpaig-mit/AtArray-2) |
| Inkling-2-Mini (base) | 26,4B MoE | no disponible | no disponible | Hugging Face (thinkingmachines) |
| AtArray-3 | no disponible | no disponible | no disponible | Hugging Face (qpaig-mit/AtArray-3) |

## Limitaciones y advertencias

- Regresión significativa en derivación a libro cerrado sin herramientas: 40,0% en GPQA-Hard-v2-40 frente al 85,0% del modelo base (-45,0 pp, p=0,012). El autor recomienda usar AtArray-3 para ese caso de uso.
- Rendimiento nulo en layouts DPQA 2D 3-Zone (0/20 en Hard-StressTest-40) y bajo en visión de layouts DPQA (45%).
- Ligera caída en simulación novel multi-turno: 83,3% frente al 100% del base (-16,7 pp, no significativa).
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado; el modelo puede fabricar datos en tareas agénticas (el autor reporta 0 fabricaciones en TwinBench-12, pero no hay garantía general).
- Limitaciones de idioma: solo inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Inkling-2-Mini tiene su propia licencia no detallada en la información disponible; conviene verificar la compatibilidad antes de uso comercial.
- Todos los resultados de benchmarks están marcados como `verified: false` en el model-index; son datos declarados por el autor y no verificados de forma independiente.
- El modelo se seleccionó sobre `--split dev` antes de una única evaluación ciega; no se reportan múltiples semillas para los benchmarks principales (solo se menciona un ruido de 5 semillas en B200 para pulsos y visión).
- El modelo es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base thinkingmachines/Inkling-2-Mini en la revisión b85c3cfa615fc413cc9af3379f491b963f3b586a.

## Enlaces

- Hugging Face: https://huggingface.co/qpaig-mit/AtArray-2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sucesor AtArray-3: https://huggingface.co/qpaig-mit/AtArray-3
- Colección Atom Array Models: https://huggingface.co/collections/qpaig-mit/atom-array-models
- Demo en vivo: https://mit.nonlocally.org
- Repositorio de entrenamiento: https://github.com/nonlocally/operator
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
