# qpaig-mit/AtArray-4

## Resumen

AtArray-4 es un adaptador LoRA multimodal de tipo attention-only desarrollado por QPAIG (MIT) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un MoE multimodal de 26,4B de parámetros. El adaptador pesa 268 MB, tiene rango 128 y 70,0M de parámetros entrenables, y está especializado en computación cuántica de átomos neutros, física AMO, control óptimo de Rydberg y arrays de cúbits dinámicamente programables por zonas (DPQA).

El modelo resuelve la brecha de conocimiento especializado en un dominio muy técnico: síntesis de pulsos CZ inversos verificables, interpretación de gráficas experimentales de átomos neutros y derivaciones de física AMO sin consulta de fórmulas. Su relevancia radica en que demuestra mejoras medibles sobre el modelo base en tareas de dominio sin degradar capacidades generales, con licencia Apache-2.0 y pesos abiertos.

Se entrenó con SFT multi-turno on-policy y GRPO multimodal anclado con KL en dos etapas, con soporte nativo de tool calling (`run_python`, `search_arxiv_bm25`, `inspect_figure_crop`). Está desplegado en producción en mit.nonlocally.org con contexto de hasta 262K tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA attention-only (r = 128) sobre MoE multimodal `thinkingmachines/Inkling-2-Mini` |
| Parámetros totales | 70,0M entrenables en el adaptador; 26,4B en el modelo base |
| Parámetros activos | No disponible (MoE del base, routing no especificado) |
| Longitud de contexto | Hasta 262K tokens (según model card) |
| Tipos de cuantización | No disponible explícitamente; compatible con cuantización del base (safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Tamaño del adaptador | 268 MB (repo 0,6 GB) |
| Librería | PEFT |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

AtArray-4 es un adaptador LoRA de atención (r = 128) acoplado al modelo base `thinkingmachines/Inkling-2-Mini`, un transformer MoE multimodal de 26,4B. No se reentrena el modelo base: se añaden 70,0M de parámetros entrenables en las capas de atención, lo que permite especialización de dominio con un coste de almacenamiento de 268 MB.

El entrenamiento combina SFT multi-turno on-policy con GRPO multimodal en dos etapas anclado por KL (`kl = 0.08`) y modelado anti-bucles. Incorpora tool calling nativo del ecosistema Inkling (`run_python`, `search_arxiv_bm25`, `inspect_figure_crop`) durante el razonamiento. El corpus de referencia asociado es un conjunto de 4.889 papers de arXiv sobre átomos neutros indexado con BM25. No se especifican el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de código verificable para síntesis de pulsos Rydberg CZ inversos (control óptimo).
- Interpretación visual de gráficas experimentales de átomos neutros (pipeline image-text-to-text).
- Razonamiento y derivación de física AMO en modo closed-book y sin consulta de fórmulas.
- Tool calling nativo con `run_python`, `search_arxiv_bm25` e `inspect_figure_crop`.
- Compilación de arrays DPQA (zoned dynamically programmable qubit arrays).
- Síntesis de literatura científica fundamentada con Python.
- Razonamiento multi-paso con integridad de wire format canónica (100% JSON válido en tool calls, 0 etiquetas filtradas).
- Capacidades generales de física, código y matemáticas preservadas tras el ajuste (100% en General-Retention-60).
- Multilingüe limitado a inglés.

## Casos de uso

- Diseño de pulsos de control óptimo para puertas CZ en ordenadores cuánticos de átomos neutros: el modelo genera scripts de síntesis de pulsos Rydberg verificables que se pueden validar automáticamente en pipelines de simulación, con una tasa de aprobación del 65% en el conjunto Hard-StressTest-40.
- Análisis automatizado de gráficas de laboratorio: interpreta figuras de experimentos de átomos neutros (76% de precisión en Vision-100) para extraer parámetros experimentales y detectar anomalías sin revisión manual.
- Asistente de investigación en física AMO: responde preguntas de derivación sin consulta de fórmulas (86,7% en GPQA-Hard-v4) para apoyo a investigadores en exploración de hipótesis.
- Compilación de circuitos en arquitecturas DPQA: genera planes de compilación para arrays de cúbits zonales, siendo el primer modelo de la serie con un pase ciego en este dominio.
- Integración en pipelines de CI/CD para validación de código científico: el tool calling `run_python` permite ejecutar y verificar scripts generados antes de fusionarlos.
- Búsqueda y síntesis de literatura científica: combinando `search_arxiv_bm25` sobre el corpus de 4.889 papers con `run_python`, el modelo produce resúmenes fundamentados (100% en TwinBench-12).
- Tutoría técnica especializada en computación cuántica de átomos neutros: conversaciones multi-turno con contexto de hasta 262K tokens para discusiones largas con referencias cruzadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente, `verified: false`):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Verifiable Inverse Rydberg Optimal Control | Hard-StressTest-40 | Pass Rate (Pulse) | 65,0% |
| Neutral-Atom Experimental Plot Interpretation | AtArray-Vision-100 | Accuracy | 76,0% |
| Closed-Book Formula-Free AMO Derivation (v4) | AtArray-GPQA-Hard-v4 | Accuracy | 86,7% |
| Closed-Book Formula-Free AMO Derivation (v2) | AtArray-GPQA-Hard-v2-40 | Accuracy | 80,0% |
| Fresh Zero-Overlap AMO Derivation Canary | AtArray-GPQA-Hard-v3-20 | Accuracy | 100,0% |
| General Capability Retention | General-Retention-60 | Accuracy | 100,0% |
| Grounded Literature + Python Research Synthesis | AtArray-TwinBench-12 | Accuracy | 100,0% |

Según la model card, el modelo alcanza 57,77% de precisión macro en 10 suites single-shot ciegas (N = 247) frente a 51,83% del base (+5,93 pp), y 53,82% pooled en 16 suites (N = 340, +6,17 pp, McNemar p = 0,0019).

## Requisitos de hardware

- El adaptador LoRA pesa 268 MB; el modelo base Inkling-2-Mini (26,4B MoE) requiere VRAM adicional que depende de la cuantización y del número de expertos activos, no especificados en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; para un MoE de 26,4B se requiere típicamente una GPU con al menos 48-80 GB en precisión completa, o menos con cuantización.
- Compatibilidad con GPU de consumo: no confirmada; el adaptador por sí solo cabe en cualquier GPU, pero el base condiciona el requisito real.
- Opciones de despliegue: no se especifican (vLLM, llama.cpp, Ollama, TGI no mencionados en la model card).
- Latencia y throughput: no disponibles.
- Contexto de hasta 262K tokens en el despliegue de mit.nonlocally.org, lo que implica requisitos de memoria KV significativos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AtArray-4 | 70,0M LoRA sobre 26,4B MoE | 262K | Apache-2.0 | Especialista en átomos neutros y AMO |
| AtArray-3 | No disponible | No disponible | No disponible | Versión anterior de la serie; 0/20 en DPQA ciego frente a 1/20 de AtArray-4 |
| Inkling-2-Mini (base) | 26,4B MoE | No disponible | No disponible | Modelo base; 51,83% macro en single-shot ciegas |

No se dispone de comparativas con modelos especializados de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Todos los benchmarks están marcados como `verified: false`: son resultados declarados por el autor, no verificados de forma independiente.
- El modelo solo soporta inglés; no hay capacidades multilingües.
- Especialización muy estrecha: el rendimiento fuera del dominio (átomos neutros, AMO, Rydberg) depende del modelo base y no está caracterizado en detalle.
- El adaptador LoRA necesita el modelo base `thinkingmachines/Inkling-2-Mini` en la revisión `b85c3cfa615fc413cc9af3379f491b963f3b586a`; no es un modelo autocontenido.
- Riesgo de alucinación en derivaciones físicas y referencias bibliográficas: aunque el modelo tiene tool calling para búsqueda, no se garantiza que las citas generadas existan.
- El contexto de 262K está reportado para el despliegue en mit.nonlocally.org; no se confirma que el adaptador por sí solo lo garantice en otros entornos.
- Sin métricas de latencia ni throughput publicadas, lo que dificulta estimar costes de producción.
- El modelo base MoE tiene parámetros activos no especificados, lo que impide calcular con precisión el coste de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qpaig-mit/AtArray-4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Atom Array Models: https://huggingface.co/collections/qpaig-mit/atom-array-models
- Demo en vivo: https://mit.nonlocally.org
- Corpus arXiv BM25 (4.889 papers): https://huggingface.co/datasets/qpaig-mit/atarray-neutral-atom-arxiv-bm25
- Versión anterior AtArray-3: https://huggingface.co/qpaig-mit/AtArray-3
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Informe de probe de wire format: eval_reports/wire_format_probe_10.json (referenciado en la model card)
