# SyzygyResearch/Majorana-1

## Resumen

Majorana-1 es una cuantización extrema del modelo multimodal Inkling-2-Mini, desarrollada por SyzygyResearch. Se trata de una versión comprimida a 1,716 bits por peso que reduce los pesos de texto del modelo original de 18,89 GB a 5,59 GB, manteniendo intactos la torre de visión (0,64 GB en BF16) y el drafter MTP opcional (0,64 GB). El modelo base es un mixture-of-experts (MoE) de Thinking Machines con 26.070 millones de parámetros de texto.

La propuesta de valor es la "densidad de inteligencia": conservar prácticamente todo el rendimiento del modelo original con una fracción de la memoria. Según la model card, la retención media sobre 14 benchmarks es del 99,9%, con una mejora notable del 116,3% en DeepSWE v1.1. Esto lo convierte en una opción atractiva para despliegues con VRAM limitada.

La relevancia actual radica en que permite ejecutar un MoE de más de 26B parámetros con capacidades de agente, código y visión en hardware mucho más modesto que el modelo original, usando vLLM como motor de inferencia. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, multimodal (texto + imagen) |
| Parámetros totales | 26,07B (parámetros de texto); torre de visión y drafter MTP aparte |
| Parámetros activos | no disponible |
| Longitud de contexto | 524.288 tokens (configurado en el ejemplo de despliegue con `--max-model-len`) |
| Tipos de cuantización | 1,716 bits por peso (pesos de texto empaquetados); BF16 para torre de visión y MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos empaquetados propietarios (5,59 GB) que se materializan a checkpoint estándar de vLLM mediante `decode.py`; visión y MTP en BF16 safetensors |

## Arquitectura y entrenamiento

Majorana-1 no es un modelo entrenado desde cero, sino una cuantización del modelo base `thinkingmachines/Inkling-2-Mini` (commit `ed40e7da`). La arquitectura subyacente es un mixture-of-experts multimodal que procesa texto e imágenes, con una torre de visión de 422 tensores en BF16 y una capa MTP (multi-token prediction) opcional que actúa como drafter para decodificación especulativa.

El proceso de cuantización comprime los pesos de texto a 1,716 bits por peso, logrando un factor de compresión de aproximadamente 3,4x respecto a los 18,89 GB originales. No se detalla en la información disponible la composición del dataset de entrenamiento original, el número de tokens ni si hubo fases de RLHF o DPO. La model card indica que las cifras exactas de bytes se registran en `MANIFEST.json` y que la materialización copia la torre de visión y el MTP sin conversión numérica.

## Capacidades

- Generación de texto y razonamiento de propósito general, con rendimiento casi idéntico al modelo original en MMLU-Redux (89,44), MuSR (64,95) e IFEval (91,13).
- Razonamiento matemático de alto nivel: AIME 2025 (95,83), AIME 2026 (95,00), MATH-500 (98,20) y GSM8K (95,68).
- Generación de código: HumanEval+ (94,51) y MBPP+ (96,56).
- Capacidades de agente y uso de terminal: Terminal-Bench 2.1 (76,11) y AutomationBench 1.0.6 (55,67).
- Ingeniería de software agéntica: DeepSWE v1.1 (46,73), superior al modelo original.
- Tool calling / function calling: BFCL v3 (67,01), con soporte de `--enable-auto-tool-choice` y parser de tool calls en vLLM.
- Entrada de imágenes (pipeline image-text-to-text) mediante la torre de visión BF16.
- Modo de razonamiento configurable mediante `--reasoning-parser inkling`.
- Decodificación especulativa opcional mediante el drafter MTP.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de código agénticos en local: con 5,59 GB de pesos de texto y soporte de tool calling, puede desplegarse en una sola GPU para tareas de edición de código multi-paso, aprovechando su rendimiento en DeepSWE v1.1 y HumanEval+.
- Automatización de terminal y operaciones: su resultado en Terminal-Bench 2.1 (76,11) lo hace adecuado para agentes que ejecutan comandos, depuran entornos y gestionan sistemas con hasta 50 pasos por tarea.
- Análisis de documentos con imagen: al conservar la torre de visión, puede procesar capturas, diagramas y documentos escaneados junto con texto en un mismo contexto largo.
- Razonamiento matemático y tutoría: los resultados en AIME y MATH-500 permiten usarlo para resolución guiada de problemas y verificación de soluciones paso a paso.
- Atención al cliente con contexto largo: la ventana de 524.288 tokens permite mantener conversaciones multi-turno con historiales extensos y documentación de referencia.
- Evaluación y prototipado de investigación: al retener el 99,9% del rendimiento del original con una fracción de memoria, sirve para experimentar con modelos MoE grandes en estaciones de trabajo con VRAM limitada.
- Procesamiento por lotes en pipelines de CI/CD: la integración con vLLM y el prefix caching permiten servir tareas repetitivas de generación y revisión de código con throughput razonable en hardware de gama alta de consumo.

## Benchmarks y rendimiento

Resultados de la model card, comparando Majorana-1 con Inkling-2-Mini original bajo el mismo harness:

| Benchmark | Tareas | Majorana-1 | Original | Retención |
|---|---:|---:|---:|---:|
| DeepSWE v1.1 | 107 | 46,73 | 40,19 | 116,3% |
| Terminal-Bench 2.1 | 60 x 3 | 76,11 | 78,33 | 97,2% |
| AutomationBench 1.0.6 | 600 | 55,67 | 58,92 | 94,5% |
| AIME 2025 | 30 x 8 | 95,83 | 94,58 | 101,3% |
| HumanEval+ | 164 | 94,51 | 93,90 | 100,6% |
| GSM8K | 1.319 | 95,68 | 95,22 | 100,5% |
| MATH-500 | 500 | 98,20 | 98,20 | 100,0% |
| MBPP+ | 378 | 96,56 | 96,56 | 100,0% |
| BFCL v3 | 4.441 | 67,01 | 67,01 | 100,0% |
| AIME 2026 | 30 x 8 | 95,00 | 96,25 | 98,7% |
| MMLU-Redux | 5.700 | 89,44 | 90,93 | 98,4% |
| IFEval | 541 | 91,13 | 92,98 | 98,0% |
| IFBench | 300 | 71,67 | 73,67 | 97,3% |
| MuSR | 756 | 64,95 | 67,99 | 95,5% |
| Media core (11 EvalScope) | | | | 99,1% |
| Media agéntica (3 suites) | | | | 102,6% |
| Media global (14 benchmarks) | | | | 99,9% |

Todas las pruebas se ejecutaron con `vllm/vllm-openai:inkling-2-mini` sin decodificación especulativa y a `temperature = 1.0`. La model card advierte que las columnas deben compararse entre sí y no con puntuaciones publicadas bajo otros agentes o límites de contexto.

## Requisitos de hardware

- VRAM estimada para pesos de texto: 5,59 GB en el formato empaquetado de 1,716 bits; tras materializar a checkpoint estándar de vLLM, el consumo efectivo dependerá del backend de cuantización.
- Torre de visión: 0,64 GB adicionales en BF16.
- Drafter MTP opcional: 0,64 GB adicionales.
- Cabe en GPU de consumo: con los pesos de texto empaquetados y la visión, el total ronda los 7 GB, por lo que es viable en tarjetas de 8-12 GB como RTX 3060/4060 Ti o superiores, siempre que la materialización y el KV cache lo permitan.
- Para contexto completo de 524.288 tokens se requiere VRAM adicional significativa para el KV cache; el ejemplo de la model card usa `--gpu-memory-utilization 0.95` y `--tensor-parallel-size 1`.
- GPU recomendadas: RTX 4090, A100, H100 para contextos largos y mayor throughput; GPUs de 8-12 GB para contextos moderados.
- Despliegue: vLLM como motor principal (`vllm serve`), con `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--reasoning-parser inkling` y `--tool-call-parser inkling`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Majorana-1 | 26,07B (MoE) | 524.288 | Apache 2.0 | Hugging Face, requiere materialización con `decode.py` |
| Inkling-2-Mini (original) | 26,07B (MoE) | no disponible | no disponible | Hugging Face (`thinkingmachines/Inkling-2-Mini`) |
| Otras cuantizaciones del mismo modelo | 26,07B (MoE) | según base | no disponible | no disponible |

La comparación más directa es con el modelo base Inkling-2-Mini: Majorana-1 ocupa 5,59 GB frente a 18,89 GB en pesos de texto, con una retención media del 99,9%. No se dispone de información sobre otras alternativas comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 1,716 bits puede degradar tareas no cubiertas por los benchmarks reportados; la retención del 99,9% es una media y algunos benchmarks individuales bajan (MuSR 95,5%, AutomationBench 94,5%).
- Requiere un paso de materialización (`decode.py materialize`) antes de servir con vLLM; no es un checkpoint listo para cargar directamente.
- La torre de visión y el MTP no están incluidos en el repositorio y deben copiarse desde el modelo base; sin ellos el modelo es solo texto.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan medidas específicas de mitigación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- El contexto de 524.288 tokens exige VRAM considerable para el KV cache, lo que puede limitar su uso real en GPUs de consumo.
- Las cifras de benchmarks provienen del propio autor y deben interpretarse con cautela; la model card recomienda comparar columnas entre sí y no con resultados externos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de sus componentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SyzygyResearch/Majorana-1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Imagen de densidad de inteligencia: https://huggingface.co/SyzygyResearch/Majorana-1/resolve/main/assets/majorana1_intelligence_density.png
- Gráfica tamaño vs rendimiento: https://huggingface.co/SyzygyResearch/Majorana-1/resolve/main/assets/size_vs_performance.png
- Gráfica de retención por benchmark: https://huggingface.co/SyzygyResearch/Majorana-1/resolve/main/assets/benchmark_retention.png
