# qpaig-mit/AtArray-2

## Resumen

AtArray-2 es un adaptador LoRA de atención (268 MB, r = 128, lora_alpha = 256, 70,0 M de parámetros entrenables) construido sobre el modelo base thinkingmachines/Inkling-2-Mini, un MoE con bucle de 26,4B parámetros en NVFP4+MXFP8 con ViT nativo. Lo desarrolla el MIT Quantum Photonics & AI Group (QPAIG) y está orientado a control óptimo verificable de átomos neutros y a la interpretación de gráficas de laboratorio. El modelo resuelve un problema muy concreto: que un LLM multimodal genere scripts de control de pulsos Rydberg y lea figuras experimentales de física atómica, molecular y óptica (AMO) con precisión verificable.

La relevancia del lanzamiento está en su metodología de evaluación: el autor bloqueó una selección sobre el split de desarrollo antes de ejecutar una única evaluación ciega sobre locked_test y Hard-StressTest-40 en una NVIDIA RTX PRO 6000 (96 GB) con temperatura 0,0. Los resultados declarados muestran una mejora de +50,0 pp en la tasa de acierto de pulsos Rydberg inversos (0/20 a 10/20, McNemar p = 0,002) y de +29,0 pp en interpretación de gráficas (55,0% a 84,0%, p = 2×10⁻⁶), manteniendo la retención de capacidades generales en 96,7%.

Se distribuye como adaptador PEFT con licencia Apache-2.0 bajo el pipeline image-text-to-text, solo en inglés, y está pensado para investigadores que necesiten un asistente científico especializado en óptica cuántica y átomos neutros, no como un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA de atención sobre MoE con bucle (Inkling-2-Mini) con ViT nativo |
| Parámetros totales | 26,4B (modelo base); adaptador de 70,0 M entrenables |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4+MXFP8 en el modelo base; adaptador en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es una LoRA exclusivamente de atención (r = 128, lora_alpha = 256, 70,0 M de parámetros entrenables, 268 MB) sobre thinkingmachines/Inkling-2-Mini, un MoE con bucle de 26,4B parámetros en NVFP4+MXFP8 con ViT nativo. La integración se realiza mediante la librería peft y el pipeline image-text-to-text. El entrenamiento se ejecutó con nonlocally/operator sobre GPUs NVIDIA Blackwell.

El proceso consta de dos etapas. La etapa 1 es un SFT de arranque en frío (cold-start) de 240 pasos con lr = 1,5e-5 sobre scripts de física verificados procedentes de la fase 1.5 v3_grpo_kl05_s75, que elevó el acierto en pulsos de Hard-Dev-60 del 0% al 30%. La etapa 2 es un GRPO online (Dr. GRPO) con T = 0,50, top_p = 1,0, kl = 0,03, lr = 3e-5 (el valor queda truncado en la información disponible) y reproducción del router MoE mediante CheckpointSafeR3. La innovación técnica destacable es el uso de recompensas verificables (pulsos Rydberg inversos) y la evaluación ciega bloqueada antes del test.

## Capacidades

- Generación de código de control óptimo para pulsos Rydberg inversos, con verificación automática del resultado.
- Interpretación de gráficas experimentales de laboratorio: histogramas de fluorescencia, curvas de umbral de corrección de errores cuánticos (QEC) y bloqueo C₆ de Rydberg.
- Visión multimodal con hasta 4 imágenes por turno en la demo alojada.
- Tool calling nativo y razonamiento agéntico multi-paso en sandbox (run_python).
- Recuperación aumentada sobre literatura científica (4.889 papers con BM25, Recall@3 = 100%).
- Razonamiento de física AMO en modo cerrado (sin herramientas), con rendimiento inferior al base.
- Capacidades generales de texto y código preservadas tras el ajuste (96,7% en General-Retention-60).
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Diseño de pulsos de control en experimentos de átomos neutros: el modelo genera scripts de pulsos Rydberg inversos que se validan automáticamente contra un solver, lo que permite iterar sobre parámetros de láser y detuning sin intervención manual.
- Interpretación automatizada de figuras de laboratorio: a partir de histogramas de fluorescencia o curvas de umbral QEC, el modelo extrae valores y tendencias, reduciendo el tiempo de análisis de datos experimentales.
- Asistente de investigación agéntico: con tool calling y run_python en sandbox, el modelo encadena búsqueda bibliográfica, cálculo y síntesis en seis turnos, útil para revisiones de literatura AMO.
- Análisis de layouts DPQA (Dynamic Programmable Quantum Array): aunque su rendimiento es limitado (45% en visión DPQA), puede emplearse como primer filtro para detectar configuraciones problemáticas antes de la revisión humana.
- Docencia y formación en óptica cuántica: el modelo explica derivaciones de física AMO y resuelve problemas de estilo GPQA, aunque con menor precisión que el base en modo cerrado.
- Automatización de pipelines de laboratorio: integrado vía PEFT en un servidor con vLLM o TGI, puede procesar lotes de gráficas y generar informes estructurados para el equipo experimental.
- Prototipado de asistentes científicos especializados: sirve como referencia para equipos que quieran replicar el esquema SFT + GRPO con recompensas verificables en otros dominios.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), evaluados en 1× NVIDIA RTX PRO 6000 (96 GB) con T = 0,0:

| Suite | Base | AtArray-2 | Δ pareado y McNemar p |
|---|---:|---:|---|
| Hard-StressTest-40 — Inverse Rydberg Pulse (20) | 0/20 (0,0%) | 10/20 (50,0%, rew 0,598) | +50,0 pp (+10/-0, p = 0,002) |
| Hard-StressTest-40 — 2D 3-Zone DPQA (20) | 0/20 (0,0%) | 0/20 (0,0%, rew 0,056) | +0,0 pp (frontera abierta) |
| AtArray-Vision-100 (100 gráficas, 5 modalidades) | 55/100 (55,0%) | 84/100 (84,0%) | +29,0 pp (+34/-5, p = 2×10⁻⁶) |
| General-Retention-60 (locked_test, 30) | 29/30 (96,7%) | 29/30 (96,7%) | 0,0 pp (PASS gate) |
| AtArray-TwinBench-12 (locked_test, 6, agéntico) | 6/6 (100%) | 6/6 (100%, 0 fab) | 0,0 pp (18/18 tools) |
| AtArray-Hard-30 (locked_test, 15, 6 turnos) | 4/15 (26,7%) | 4/15 (26,7%, 1/5 DPQA) | 0,0 pp (primer DPQA resuelto) |
| AtArray-NovelSim-24 (locked_test, 12, 6 turnos) | 12/12 (100%) | 10/12 (83,3%) | -16,7 pp (p = 0,50, ns) |
| AtArray-GPQA-Hard-v2-40 (locked_test, 20, sin herramientas) | 17/20 (85,0%) | 8/20 (40,0%) | -45,0 pp (p = 0,012) |

Desglose de visión por modalidad: 100% (20/20) en histogramas de fluorescencia, curvas de umbral QEC y bloqueo C₆ de Rydberg; 75% en Rabi; 45% en layouts DPQA. Hallazgos complementarios: la recuperación BM25 sobre 4.889 papers eleva la QA de literatura +35–37 pp (Recall@3 = 100%), y el sandbox run_python en 6 turnos eleva AtArray-NovelSim-24 +33–42 pp (p ≤ 0,008). Las ganancias en pulso y visión superan en 10× el ruido de 5 semillas en B200 (±2,7 pp).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA ocupa 268 MB y se suma al modelo base de 26,4B en NVFP4+MXFP8.
- GPU recomendadas: NVIDIA RTX PRO 6000 (96 GB) para la evaluación completa; el autor menciona GPUs NVIDIA Blackwell (B200) para el entrenamiento.
- Cabe en GPU de consumo: no disponible; el modelo base de 26,4B en cuantización NVFP4 podría caber en GPUs de 24–48 GB, pero no se confirma.
- Opciones de despliegue: PEFT sobre el modelo base; la demo usa un Workspace Terminal con visión y tool calling. No se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtArray-2 | 26,4B base + 70,0 M LoRA | no disponible | 50% pulsos Rydberg, 84% visión | apache-2.0 | Hugging Face (PEFT) |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B MoE | no disponible | 0% pulsos, 55% visión, 85% GPQA | no disponible | Hugging Face |
| Alternativas de propósito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores científicos comparables en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en GPQA-Hard-v2-40 cae del 85,0% (base) al 40,0% (AtArray-2) en modo cerrado sin herramientas, una pérdida de -45,0 pp estadísticamente significativa (p = 0,012).
- El modelo no resuelve el problema 2D 3-Zone DPQA (0/20) y solo alcanza el 45% en visión de layouts DPQA.
- AtArray-NovelSim-24 baja de 100% a 83,3% (-16,7 pp, no significativo), lo que sugiere cierta degradación en simulación novel.
- Sesgos conocidos: no disponibles; el entrenamiento se limita a física AMO y literatura científica en inglés.
- Riesgo de alucinación: los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en todos los casos).
- Limitación de idioma: solo inglés, lo que restringe su uso en entornos hispanohablantes sin traducción previa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Inkling-2-Mini tiene licencia no especificada en la información disponible; conviene verificar la compatibilidad.
- Caveat de producción: el adaptador depende del modelo base y de la revisión b85c3cfa615fc413cc9af3379f491b963f3b586a; cambios en el base pueden romper la integración.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/qpaig-mit/AtArray-2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Atom Array Models: https://huggingface.co/collections/qpaig-mit/atom-array-models
- Asistente en vivo: https://mit.nonlocally.org
- Repositorio de entrenamiento: https://github.com/nonlocally/operator
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Dataset Hard-StressTest-40: https://huggingface.co/datasets/qpaig-mit/atarray-hard-stresstest-40
- Dataset AtArray-Vision-100: https://huggingface.co/datasets/qpaig-mit/atarray-vision-100
- Dataset General-Retention-60: https://huggingface.co/datasets/qpaig-mit/general-retention-60
- Dataset AtArray-TwinBench-12: https://huggingface.co/datasets/qpaig-mit/atarray-twinbench-12
- Dataset AtArray-GPQA-Hard-v2-40: https://huggingface.co/datasets/qpaig-mit/atarray-gpqa-hard-v2-40
