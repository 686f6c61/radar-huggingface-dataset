# SyzygyResearch/Majorana-1

## Resumen

Majorana 1 es una cuantización extrema del modelo multimodal Inkling-2-Mini de Thinking Machines, publicada por SyzygyResearch. Comprime los 26,07 mil millones de parámetros de texto del modelo base desde 18,89 GB en BF16 hasta 4,89 GB (variante 1S, 1,5 bits por peso) o 5,59 GB (variante por defecto, 1,716 bits por peso), lo que supone una reducción de en torno al 70-74 % del espacio ocupado por los pesos de texto.

El modelo mantiene la arquitectura Mixture-of-Experts del original, así como la torre de visión y el drafter MTP (multi-token prediction) sin modificar, y se distribuye en dos formatos: pesos empaquetados para decodificar en vLLM y ficheros GGUF para ejecutar con llama.cpp-mach. La propuesta central es la "densidad de inteligencia": Majorana 1S alcanza 17,27 puntos por GB en cuatro benchmarks compartidos y 17,74 puntos por GB en los 11 benchmarks de EvalScope, con una retención media del 99,5 % (Majorana 1) y del 96,9 % (Majorana 1S) respecto al modelo base.

Su relevancia radica en que permite desplegar un modelo de 26B parámetros con capacidades de agente, razonamiento y visión en hardware muy limitado, con pérdidas de rendimiento mínimas en la mayoría de tareas. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (hereda la de Inkling-2-Mini) con torre de visión y drafter MTP |
| Parametros totales | 26,07 mil millones (parámetros de texto del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en DeepSWE v1.1 se usó una ventana de 512K tokens) |
| Tipos de cuantizacion | 1,5 bits/peso (Majorana 1S) y 1,716 bits/peso (Majorana 1, por defecto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos empaquetados para vLLM y GGUF para llama.cpp-mach |

## Arquitectura y entrenamiento

Majorana 1 no es un modelo entrenado desde cero, sino una cuantización post-entrenamiento de Inkling-2-Mini. Conserva la arquitectura Mixture-of-Experts del base y aplica una compresión agresiva de los pesos de texto hasta 1,5-1,716 bits por peso, reduciendo el tamaño de 18,89 GB a 4,89 GB o 5,59 GB. La torre de visión y el drafter MTP se copian sin cambios desde el modelo original, de modo que las capacidades multimodales y de decodificación especulativa se preservan íntegras.

El proceso de cuantización se realizó con ModelOpt (etiqueta `modelopt` en el repositorio). No se dispone de información sobre el dataset de calibración, el número de tokens empleados ni si hubo ajuste posterior. La evaluación publicada se ejecutó con la imagen `vllm/vllm-openai:inkling-2-mini`, temperatura 1,0 y decodificación especulativa desactivada, lo que sugiere que el pipeline de inferencia está optimizado para vLLM.

## Capacidades

- Generación de texto y razonamiento de nivel alto: mantiene el 98,4-101,3 % del rendimiento del base en MMLU-Redux, AIME 2025 y AIME 2026.
- Programación: HumanEval+ (94,51), MBPP+ (96,56-97,09) y MATH-500 (98,20-98,40) prácticamente idénticos al modelo original.
- Matemáticas: GSM8K en torno al 94-96 % y AIME con retención superior al 97 %.
- Capacidades multimodales: pipeline `image-text-to-text`, con torre de visión heredada sin cambios.
- Soporte de tool calling y function calling: BFCL v3 con retención del 98,1-100 %.
- Uso como agente: Terminal-Bench 2.1, AutomationBench 1.0.6 y DeepSWE v1.1, con retenciones del 88-116 % según la variante y el agente.
- Seguimiento de instrucciones: IFEval (96,4-98,0 % de retención) e IFBench (97,3-98,6 %).
- Razonamiento multi-paso: MuSR con retención del 95,5-96,1 %.
- Decodificación especulativa mediante el drafter MTP heredado del base.

## Casos de uso

- Despliegue en GPU de consumo: con 4,89-5,59 GB de pesos, el modelo cabe en tarjetas de 8-12 GB de VRAM, permitiendo ejecutar un 26B MoE con visión y capacidades de agente en equipos domésticos o estaciones de trabajo modestas.
- Agentes de automatización de terminal: Terminal-Bench 2.1 y AutomationBench 1.0.6 muestran retenciones del 88-94 %, por lo que puede emplearse en agentes que ejecutan comandos, editan ficheros y completan flujos de varias decenas de pasos.
- Asistentes de programación integrados en CI/CD: HumanEval+ y MBPP+ se mantienen por encima del 94 %, y el soporte de tool calling (BFCL v3) permite integrarlo en pipelines que generan parches, revisan código o ejecutan pruebas.
- Atención al cliente multimodal: el pipeline image-text-to-text permite procesar capturas, documentos escaneados o imágenes junto con texto en conversaciones multi-turno.
- Razonamiento matemático en entornos con recursos limitados: AIME 2025 y MATH-500 mantienen retenciones del 99-101 %, adecuado para tutores o verificadores de ejercicios desplegados en servidores pequeños.
- Evaluación e investigación sobre cuantización extrema: sirve como referencia reproducible para estudiar el impacto de 1,5 bits por peso en modelos MoE, con 11 benchmarks de EvalScope y métricas de retención publicadas.
- Prototipado rápido con llama.cpp: la disponibilidad de GGUF (5,01-5,71 GB) permite probar el modelo en portátiles o CPU antes de pasar a un despliegue con vLLM.

## Benchmarks y rendimiento

Cada columna de Majorana muestra la puntuación y, entre paréntesis, la retención respecto a Inkling-2-Mini.

| Benchmark | Tareas | Inkling-2-Mini | Majorana 1 | Majorana 1S |
|---|---:|---:|---:|---:|
| DeepSWE v1.1 (Claude Code) | 107 | 40,19 | 46,73 (116,3 %) | — |
| DeepSWE v1.1 (mini-swe-agent) | 109 | 39,45 | — | 35,78 (90,7 %) |
| Terminal-Bench 2.1 | 72 × 3 | 68,06 | 62,96 (92,5 %) | 60,19 (88,4 %) |
| AutomationBench 1.0.6 | 600 | 58,92 | 55,67 (94,5 %) | 55,31 (93,9 %) |
| AIME 2025 | 30 × 8 | 94,58 | 95,83 (101,3 %) | 93,75 (99,1 %) |
| HumanEval+ | 164 | 93,90 | 94,51 (100,6 %) | 94,51 (100,6 %) |
| GSM8K | 1.319 | 95,22 | 95,68 (100,5 %) | 94,39 (99,1 %) |
| MATH-500 | 500 | 98,20 | 98,20 (100,0 %) | 98,40 (100,2 %) |
| MBPP+ | 378 | 96,56 | 96,56 (100,0 %) | 97,09 (100,5 %) |
| BFCL v3 | 4.441 | 67,01 | 67,01 (100,0 %) | 65,73 (98,1 %) |
| AIME 2026 | 30 × 8 | 96,25 | 95,00 (98,7 %) | 93,75 (97,4 %) |
| MMLU-Redux | 5.700 | 90,93 | 89,44 (98,4 %) | 88,60 (97,4 %) |
| IFEval | 541 | 92,98 | 91,13 (98,0 %) | 89,65 (96,4 %) |
| IFBench | 300 | 73,67 | 71,67 (97,3 %) | 72,67 (98,6 %) |
| MuSR | 756 | 67,99 | 64,95 (95,5 %) | 65,34 (96,1 %) |
| Media EvalScope (11) | — | — | 99,1 % | 98,5 % |
| Media agente (3) | — | — | 101,1 % | 91,0 % |
| Media global (14) | — | — | 99,5 % | 96,9 % |

Condiciones de evaluación: DeepSWE v1.1 con ventana de 512K tokens; Majorana 1 con Claude Code, caché KV en BF16 y límite de 90 minutos; Majorana 1S con mini-swe-agent 2.4.6 y límites variables. Terminal-Bench 2.1 con Terminus 2, tres ensayos por tarea y cuatro horas por ensayo. EvalScope con ocho muestras por problema de AIME. Temperatura 1,0 y decodificación especulativa desactivada.

## Requisitos de hardware

- VRAM para pesos: 4,89 GB (Majorana 1S) o 5,59 GB (Majorana 1) en pesos empaquetados; GGUF de 5,01 GB y 5,71 GB.
- VRAM total estimada: hay que sumar la caché KV y los buffers de activación. Con ventanas de contexto largas (512K tokens en las pruebas de agente) el consumo crece de forma significativa; para contextos moderados, 8-12 GB deberían bastar.
- GPU recomendadas: en las evaluaciones se mencionan B200 para ejecutar ensayos de agente; el tamaño reducido permite también RTX 4090, RTX 3090, L40S, A100 y H100.
- GPU de consumo: sí, cabe en tarjetas de 8 GB o más con cuantización 1,5-1,716 bits, siempre que el contexto no sea muy largo.
- Despliegue: vLLM (imagen `vllm/vllm-openai:inkling-2-mini`) para pesos empaquetados; llama.cpp-mach para GGUF.
- Latencia y throughput: no disponible. Las pruebas de agente indican hasta 20 ensayos concurrentes por B200 en Majorana 1 y hasta 27 en Majorana 1S, lo que da una idea del paralelismo soportado, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tamaño de pesos | Notas |
|---|---|---|---|---|---|
| Majorana 1 (1,716 bpw) | 26,07B (texto) | no disponible | Apache 2.0 | 5,59 GB | Cuantización de Inkling-2-Mini; retención media 99,5 % |
| Majorana 1S (1,5 bpw) | 26,07B (texto) | no disponible | Apache 2.0 | 4,89 GB | Variante más comprimida; retención media 96,9 % |
| Inkling-2-Mini (BF16) | 26,07B (texto) | no disponible | no disponible | 18,89 GB | Modelo base; referencia de rendimiento |
| Ternary-Bonsai-2.5-27B | 27B | no disponible | no disponible | no disponible | Citado en el informe de PrismML como comparación de densidad de inteligencia |

La comparación directa con Bonsai 2.5 se limita a cuatro benchmarks compartidos y a la métrica de puntos por GB; no se dispone de una tabla completa de rendimiento de Bonsai en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 1,5-1,716 bits por peso introduce degradación medible: la retención global cae al 96,9 % en Majorana 1S y al 99,5 % en Majorana 1, con pérdidas más acusadas en tareas de agente (91,0 % de media en Majorana 1S frente a 101,1 % en Majorana 1).
- El rendimiento en DeepSWE depende fuertemente del agente empleado: Majorana 1 con Claude Code obtiene 46,73, mientras que Majorana 1S con mini-swe-agent obtiene 35,78; no son comparables directamente.
- No se especifican los idiomas soportados; el modelo hereda los del base, pero no hay confirmación explícita.
- No se dispone de información sobre sesgos, riesgo de alucinación ni evaluación de seguridad del modelo cuantizado.
- La torre de visión y el drafter MTP se copian sin cambios del base; cualquier limitación multimodal del original se mantiene.
- El uso de pesos empaquetados requiere decodificarlos para vLLM y mantener el decodificador junto a los pesos de la revisión correspondiente; mezclar revisiones puede romper la inferencia.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Inkling-2-Mini, no disponible en la información proporcionada.
- El repositorio ocupa 10,5 GB porque incluye ambas variantes y artefactos auxiliares; la descarga selectiva por revisión es necesaria para evitar bajar todo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SyzygyResearch/Majorana-1
- Variante 1S (revisión 1.5bpw): https://huggingface.co/SyzygyResearch/Majorana-1/tree/1.5bpw
- GGUF de Majorana 1: https://huggingface.co/SyzygyResearch/Majorana-1-GGUF/resolve/main/Majorana-1.gguf?download=true
- GGUF de Majorana 1S: https://huggingface.co/SyzygyResearch/Majorana-1-GGUF/resolve/1.5bpw/Majorana-1-1.5bpw.gguf?download=true
- Repositorio llama.cpp-mach: https://github.com/SyzygyResearch/llama.cpp-mach
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Informe de Bonsai 2.5 (comparación): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF#benchmarks
- Gráfica de densidad de inteligencia: https://huggingface.co/SyzygyResearch/Majorana-1/resolve/main/assets/majorana1_intelligence_density.png
- Gráfica de tamaño frente a rendimiento: https://huggingface.co/SyzygyResearch/Majorana-1/resolve/main/assets/size_vs_performance.png
