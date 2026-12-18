# SyzygyResearch/Majorana-1-GGUF

## Resumen

Majorana 1 es un modelo de lenguaje de arquitectura mixture-of-experts (MoE) desarrollado por SyzygyResearch, derivado de Inkling-2-Mini de Thinking Machines. El modelo se distribuye en formato GGUF altamente cuantizado (1,716 bits por peso por defecto, con una variante 1S de 1,5 bits), comprimiendo los 26,07B parametros de texto del modelo original en ficheros de entre 5,01 y 5,71 GB. Su propuesta central es la "densidad de inteligencia": mantener cerca del 99% del rendimiento del modelo base mientras se reduce el espacio de almacenamiento en mas de un 12%.

La relevancia de Majorana 1 radica en que demuestra que es posible ejecutar un modelo de 26B parametros en hardware de consumo con una degradacion minima de calidad, lo que lo convierte en una opcion atractiva para despliegues locales. Sin embargo, requiere un fork especifico de llama.cpp (SyzygyResearch/llama.cpp-mach) porque el llama.cpp estandar no implementa las operaciones necesarias para decodificar estos pesos.

El modelo esta licenciado bajo Apache 2.0 y se distribuye con 23.404 descargas y 40 likes en el Hub de Hugging Face, lo que indica una adopcion moderada pero creciente en la comunidad de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), basada en Inkling-2-Mini |
| Parametros totales | 26,07B (parametros de texto); 2.810.117.459 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (segun el comando de ejemplo con `-c 32768`); el benchmark DeepSWE uso 512K |
| Tipos de cuantizacion | GGUF a 1,716 bits por peso (por defecto) y 1,5 bits por peso (variante 1S) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere llama.cpp-mach); pesos empaquetados en safetensors en el repo base |

## Arquitectura y entrenamiento

Majorana 1 es una cuantizacion del modelo Inkling-2-Mini de Thinking Machines, que emplea una arquitectura mixture-of-experts con 26,07B parametros de texto. La cuantizacion extrema a 1,716 y 1,5 bits por peso se logra mediante tecnicas de empaquetado de pesos que requieren operaciones de decodificacion especificas, implementadas en el fork SyzygyResearch/llama.cpp-mach. El modelo base Inkling-2-Mini fue entrenado por Thinking Machines; los detalles sobre el numero de tokens de entrenamiento, la composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

La innovacion tecnica principal de Majorana 1 es su enfoque de "densidad de inteligencia", que mide el rendimiento por GB de pesos. La variante 1S (1,5 bits) ocupa 4,89 GB de pesos empaquetados, un 12,5% menos que la version por defecto (5,59 GB), y logra 17,27 puntos por GB en cuatro benchmarks compartidos y 17,74 puntos por GB en 11 benchmarks de EvalScope. Los benchmarks se ejecutaron con `vllm/vllm-openai:inkling-2-mini` a temperatura 1,0 y sin decodificacion especulativa, evaluando los pesos de texto decodificados, no el runtime GGUF.

## Capacidades

- Generacion de texto y razonamiento en dominios generales, con rendimiento cercano al modelo base en MMLU-Redux (89,44 frente a 90,93) e IFEval (91,13 frente a 92,98).
- Generacion de codigo: HumanEval+ (94,51), MBPP+ (96,56) y tareas de ingenieria de software agéntica como DeepSWE v1.1 (46,73 con Claude Code, un 116,3% de retencion respecto al base).
- Matematicas: AIME 2025 (95,83), AIME 2026 (95,00), GSM8K (95,68) y MATH-500 (98,20).
- Soporte de tool calling y function calling: BFCL v3 con 67,01 puntos (100% de retencion).
- Capacidades agénticas y multi-step reasoning: Terminal-Bench 2.1 (62,96) y AutomationBench 1.0.6 (55,67), con hasta 50 pasos por tarea.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales: no se mencionan modos de pensamiento, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con una ventana de contexto de 32.768 tokens, suficiente para historiales extensos y documentacion de producto, con un rendimiento en IFEval del 91,13% que garantiza el seguimiento de instrucciones.
- Generacion de codigo en produccion: con HumanEval+ de 94,51 y soporte de tool calling (BFCL v3 de 67,01), puede integrarse en pipelines de CI/CD para autocompletado, revision de codigo y generacion de tests.
- Agentes autonomos de ingenieria de software: su rendimiento en DeepSWE v1.1 (46,73 con Claude Code, superior al modelo base) y Terminal-Bench 2.1 (62,96) lo hace adecuado para tareas agénticas de varios pasos con hasta 50 pasos por tarea.
- Automatizacion de flujos de trabajo empresariales: AutomationBench 1.0.6 con 55,67 puntos en 600 tareas de seis dominios demuestra capacidad para ejecutar procesos automatizados con multiples pasos.
- Tutoria y resolucion de problemas matematicos: con AIME 2025 de 95,83 y MATH-500 de 98,20, puede usarse en plataformas educativas para resolver y explicar problemas de nivel avanzado.
- Despliegue local en hardware de consumo: al ocupar entre 5,01 y 5,71 GB en GGUF, cabe en GPUs consumer de gama alta (RTX 4090, RTX 3090) y permite inferencia privada sin conexion a la nube.
- Razonamiento de sentido comun y preguntas de multiples pasos: MuSR con 64,95 puntos (95,5% de retencion) lo hace util para tareas que requieren encadenar inferencias sobre narrativas.

## Benchmarks y rendimiento

| Benchmark | Tareas | Inkling-2-Mini | Majorana 1 | Majorana 1S |
|---|---:|---:|---:|---:|
| DeepSWE v1.1 (Claude Code) | 107 | 40,19 | 46,73 (116,3%) | — |
| DeepSWE v1.1 (mini-swe-agent) | 109 | 39,45 | — | 35,78 (90,7%) |
| Terminal-Bench 2.1 | 72 × 3 | 68,06 | 62,96 (92,5%) | 60,19 (88,4%) |
| AutomationBench 1.0.6 | 600 | 58,92 | 55,67 (94,5%) | 55,31 (93,9%) |
| AIME 2025 | 30 × 8 | 94,58 | 95,83 (101,3%) | 93,75 (99,1%) |
| HumanEval+ | 164 | 93,90 | 94,51 (100,6%) | 94,51 (100,6%) |
| GSM8K | 1.319 | 95,22 | 95,68 (100,5%) | 94,39 (99,1%) |
| MATH-500 | 500 | 98,20 | 98,20 (100,0%) | 98,40 (100,2%) |
| MBPP+ | 378 | 96,56 | 96,56 (100,0%) | 97,09 (100,5%) |
| BFCL v3 | 4.441 | 67,01 | 67,01 (100,0%) | 65,73 (98,1%) |
| AIME 2026 | 30 × 8 | 96,25 | 95,00 (98,7%) | 93,75 (97,4%) |
| MMLU-Redux | 5.700 | 90,93 | 89,44 (98,4%) | 88,60 (97,4%) |
| IFEval | 541 | 92,98 | 91,13 (98,0%) | 89,65 (96,4%) |
| IFBench | 300 | 73,67 | 71,67 (97,3%) | 72,67 (98,6%) |
| MuSR | 756 | 67,99 | 64,95 (95,5%) | 65,34 (96,1%) |
| EvalScope mean (11) | — | — | 99,1% | 98,5% |
| Agent mean (3) | — | — | 101,1% | 91,0% |
| Overall mean (14) | — | — | 99,5% | 96,9% |

Los porcentajes entre parentesis indican la retencion respecto al modelo base Inkling-2-Mini. Los benchmarks se ejecutaron con `vllm/vllm-openai:inkling-2-mini` a temperatura 1,0 y sin decodificacion especulativa. No se evaluo el runtime GGUF por separado. La densidad de inteligencia de Majorana 1S es de 17,27 puntos por GB en cuatro benchmarks compartidos y 17,74 puntos por GB en los 11 benchmarks de EvalScope.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para los pesos en GGUF (5,01 GB para 1S, 5,71 GB para la version por defecto), mas el espacio para la cache KV, que con contexto de 32.768 tokens y atencion flash (`-fa on`) anade varios GB adicionales.
- GPU recomendadas: el modelo cabe en GPUs consumer de gama alta como RTX 4090 (24 GB) y RTX 3090 (24 GB). Para contextos largos (512K tokens, como en DeepSWE) se necesitan GPUs de datacenter como B200 (los benchmarks se ejecutaron en B200).
- Cabe en consumer GPU: si, en RTX 4090, RTX 3090 y GPUs con al menos 8-12 GB de VRAM dependiendo de la longitud de contexto.
- Opciones de despliegue: llama.cpp-mach (SyzygyResearch/llama.cpp-mach), obligatorio porque el llama.cpp estandar no soporta las operaciones de decodificacion. El comando de ejemplo usa `llama-cli -m Majorana-1-1.5bpw.gguf -ngl 99 -fa on -c 32768 --temp 1.0`. No se mencionan vLLM, Ollama ni TGI para el formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Los benchmarks de Terminal-Bench 2.1 se ejecutaron con hasta 20-27 trials concurrentes por B200, con un limite de cuatro horas por trial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Majorana 1 (1,716 bits) | 26,07B (MoE) | 32.768 tokens (hasta 512K en benchmarks) | 99,5% retencion global respecto a Inkling-2-Mini | Apache 2.0 | GGUF en Hugging Face |
| Majorana 1S (1,5 bits) | 26,07B (MoE) | 32.768 tokens | 96,9% retencion global; 17,74 pts/GB | Apache 2.0 | GGUF en Hugging Face |
| Inkling-2-Mini (modelo base) | 26,07B (MoE) | no disponible | Referencia (100%) | no disponible | Hugging Face |
| Ternary-Bonsai-2.5-27B (PrismML) | 27B | no disponible | Comparado en cuatro benchmarks compartidos; puntuaciones y tamanos del informe de Bonsai | no disponible | GGUF en Hugging Face |

La comparativa con Ternary-Bonsai-2.5-27B se basa en el informe de PrismML citado en la model card; los datos concretos de Bonsai y Qwen provienen de ese informe y no se detallan en la informacion disponible. La comparacion excluye IFBench porque las reglas de puntuacion difieren.

## Limitaciones y advertencias

- Requiere un fork especifico de llama.cpp (SyzygyResearch/llama.cpp-mach): el llama.cpp estandar no implementa las operaciones necesarias para decodificar estos pesos, lo que limita la portabilidad y el soporte de la comunidad.
- La cuantizacion extrema a 1,5-1,716 bits introduce degradacion medible: la retencion global es del 99,5% en Majorana 1 y del 96,9% en Majorana 1S, con caidas mas pronunciadas en tareas agénticas (Agent mean de 91,0% en 1S frente a 101,1% en la version por defecto).
- Riesgo de alucinacion: no se han publicado datos especificos sobre tasas de alucinacion en la informacion disponible; como todo modelo de lenguaje, existe riesgo inherente, especialmente en contextos largos.
- Idiomas soportados: no disponibles en la informacion proporcionada, lo que impide confirmar el rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Inkling-2-Mini tiene una licencia no especificada en la informacion disponible, lo que podria introducir restricciones adicionales.
- Los benchmarks se ejecutaron sobre los pesos de texto decodificados con vLLM, no sobre el runtime GGUF, por lo que el rendimiento real en llama.cpp-mach puede diferir.
- El contexto de 32.768 tokens en el comando de ejemplo es menor que el contexto de 512K usado en DeepSWE, lo que sugiere que el contexto efectivo depende de la configuracion de despliegue y la memoria disponible.
- No se mencionan capacidades de vision, audio ni modos de pensamiento, lo que limita su aplicacion a tareas puramente textuales.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/SyzygyResearch/Majorana-1-GGUF
- Hugging Face (modelo base): https://huggingface.co/SyzygyResearch/Majorana-1
- Hugging Face (Inkling-2-Mini): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio llama.cpp-mach: https://github.com/SyzygyResearch/llama.cpp-mach
- Descarga Majorana 1S (1,5bpw): https://huggingface.co/SyzygyResearch/Majorana-1-GGUF/resolve/1.5bpw/Majorana-1-1.5bpw.gguf?download=true
- Descarga Majorana 1 (por defecto): https://huggingface.co/SyzygyResearch/Majorana-1-GGUF/resolve/main/Majorana-1.gguf?download=true
- Pesos empaquetados 1,5bpw: https://huggingface.co/SyzygyResearch/Majorana-1/tree/1.5bpw
- Pesos empaquetados main: https://huggingface.co/SyzygyResearch/Majorana-1/tree/main
- Informe de Bonsai 2.5 (PrismML): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF#benchmarks
- Grafica de densidad de inteligencia: https://huggingface.co/SyzygyResearch/Majorana-1-GGUF/resolve/main/assets/majorana1_intelligence_density.png
- Grafica de tamano vs rendimiento: https://huggingface.co/SyzygyResearch/Majorana-1-GGUF/resolve/main/assets/size_vs_performance.png
