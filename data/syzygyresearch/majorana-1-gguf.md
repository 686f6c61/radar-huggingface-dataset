# SyzygyResearch/Majorana-1-GGUF

## Resumen

Majorana-1-GGUF es la distribucion cuantizada en formato GGUF del modelo Majorana-1, desarrollado por SyzygyResearch. Se trata de una compresion extrema de un modelo de arquitectura mixture-of-experts (MoE) que parte de Inkling-2-Mini como base de referencia. El artefacto empaqueta 5,59 GB de pesos de texto frente a los 18,89 GB del modelo original, lo que supone una tasa media de 1,716 bits por peso, manteniendo segun el autor una retencion media del 99,9% en 14 benchmarks.

La relevancia de esta publicacion radica en la agresividad de la compresion: reducir un MoE a menos de 2 bits por peso sin perder practicamente capacidad en tareas de razonamiento, codigo y agentes. Para ello el autor introduce payloads de tensores comprimidos y operaciones de decodificacion propias que no existen en llama.cpp mainline, por lo que el modelo solo carga con el fork llama.cpp-mach.

El modelo declara 2.810.117.459 parametros totales en safetensors, licencia Apache 2.0 y esta etiquetado como conversacional y compatible con endpoints. No se especifican en la informacion disponible la longitud de contexto nativa, los idiomas soportados ni la composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), base Inkling-2-Mini |
| Parametros totales | 2.810.117.459 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de uso fijan `-c 32768`) |
| Tipos de cuantizacion | GGUF a 1,716 bits por peso (unica variante publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5,71 GB en disco, 5,32 GiB) |

## Arquitectura y entrenamiento

El modelo base Majorana-1 emplea una arquitectura mixture-of-experts derivada de Inkling-2-Mini. La version GGUF no reentrena pesos: aplica un esquema de compresion personalizado que empaqueta los tensores de texto en payloads comprimidos y requiere operaciones de decodificacion especificas implementadas en el fork llama.cpp-mach. El resultado son 5,59 GB de pesos de texto empaquetados frente a 18,89 GB del modelo original, es decir, una tasa media de 1,716 bits por peso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones de atencion o decodificacion especulativa mas alla de la compresion de pesos. Los benchmarks publicados se ejecutaron con `vllm/vllm-openai:inkling-2-mini` sin decodificacion especulativa y a temperatura 1,0.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat incluida en el propio GGUF.
- Razonamiento matematico de competicion: AIME 2025 con 95,83 y MATH-500 con 98,20.
- Generacion de codigo: HumanEval+ 94,51, MBPP+ 96,56 y tareas de ingenieria de software en DeepSWE v1.1 con 46,73.
- Uso de herramientas y function calling: BFCL v3 con 67,01 sobre 4.441 tareas.
- Comportamiento agentico multi-paso: Terminal-Bench 2.1 con 76,11 y AutomationBench 1.0.6 con 55,67.
- Seguimiento de instrucciones: IFEval 91,13 e IFBench 71,67.
- Razonamiento multietapa: MuSR con 64,95.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de terminal automatizados: el modelo obtiene 76,11 en Terminal-Bench 2.1, por lo que es adecuado para orquestar tareas de shell, edicion de ficheros y resolucion de incidencias en entornos de CI/CD con pasos encadenados.
- Automatizacion de flujos empresariales: con 55,67 en AutomationBench sobre 600 tareas y 6 dominios, puede gestionar procesos de hasta 50 pasos con llamadas a APIs externas mediante function calling (BFCL v3).
- Asistente de programacion en local: sus 5,71 GB de pesos caben en GPUs de consumo, lo que permite desplegar un asistente de codigo con HumanEval+ de 94,51 sin depender de la nube.
- Resolucion de problemas matematicos: los resultados en AIME 2025 (95,83) y MATH-500 (98,20) lo hacen util para tutoria automatica, verificacion de demostraciones y generacion de ejercicios con solucion.
- Evaluacion de ingenieria de software: DeepSWE v1.1 con 46,73 y contexto de 512K BF16 KV en las pruebas sugieren su uso como agente de reparacion de bugs en repositorios, integrado con Claude Code u orquestadores similares.
- Servicio conversacional con API compatible OpenAI: el fork permite lanzar `llama-server` con `--jinja` y exponer un endpoint compatible, adecuado para prototipos de atencion al cliente en infraestructura propia.
- Despliegue en hardware limitado: la compresion a 1,716 bits por peso permite ejecutar un MoE de 2.810 millones de parametros en equipos con poca VRAM, algo inviable con el modelo original de 18,89 GB.

## Benchmarks y rendimiento

Resultados publicados por el autor. La columna "Original" corresponde a Inkling-2-Mini tal como se publico, ejecutado con el mismo harness y ajustes.

| Benchmark | Tareas | Majorana 1 | Original | Retencion |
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
| Media agentica (3 suites) | | | | 102,6% |
| Media global (14 benchmarks) | | | | 99,9% |

Condiciones declaradas: Terminal-Bench 2.1 con Terminus 2, 3 intentos por tarea y 4 horas por tarea; AutomationBench 1.0.6 con hasta 50 pasos por tarea y puntuacion segun la regla de Artificial Analysis; DeepSWE v1.1 con Claude Code como agente a 512K de contexto KV en BF16 y hasta 90 minutos por tarea; EvalScope con temperatura 1,0, AIME promediado sobre 8 repeticiones, IFEval en modo prompt-strict e IFBench en prompt-loose. El autor advierte que las dos columnas deben compararse entre si y no con puntuaciones publicadas bajo otros agentes o limites de contexto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,7 GB solo para pesos; con contexto de 32.768 tokens y atencion flash activada conviene reservar 8-12 GB en funcion del tamaño de la cache KV.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090, L40S o A100/H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070 en adelante).
- Opciones de despliegue: exclusivamente el fork `SyzygyResearch/llama.cpp-mach` (compilado con `-DGGML_CUDA=ON`). llama.cpp mainline no carga el modelo. Se puede usar `llama-cli` o `llama-server` con API compatible OpenAI (`--jinja`).
- Parametros de ejecucion recomendados: `-ngl 99 -fa on -c 32768 --temp 1.0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Majorana-1-GGUF | 2.810 M (MoE) | no disponible | Apache 2.0 | GGUF 1,716 bits | Requiere fork llama.cpp-mach |
| Inkling-2-Mini (original) | no disponible | no disponible | no disponible | safetensors (18,89 GB) | Base de referencia; retencion media 99,9% frente a Majorana 1 |
| Majorana-1 (base) | 2.810 M | no disponible | Apache 2.0 | safetensors | Version sin comprimir del mismo modelo |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia critica de un fork no oficial: sin `SyzygyResearch/llama.cpp-mach` el modelo no carga en llama.cpp mainline, lo que complica el mantenimiento y la portabilidad a otros runtimes (vLLM, TGI, Ollama).
- Compresion a 1,716 bits por peso: aunque la retencion media es del 99,9%, hay degradacion en MuSR (95,5%), AutomationBench (94,5%) y Terminal-Bench 2.1 (97,2%); conviene validar en el dominio propio antes de produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad ni de calibracion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no declarados; no se garantiza un rendimiento uniforme fuera del ingles.
- Longitud de contexto nativa: no declarada; los 32.768 tokens de los ejemplos son un ajuste de ejecucion, no una especificacion del modelo.
- Benchmarks ejecutados con el modelo original en vLLM, no con el GGUF en llama.cpp-mach; el rendimiento real del artefacto cuantizado puede diferir.
- Licencia Apache 2.0 permite uso comercial, pero el fork de llama.cpp debe revisarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/SyzygyResearch/Majorana-1-GGUF
- Modelo base Majorana-1: https://huggingface.co/SyzygyResearch/Majorana-1
- Fork llama.cpp-mach: https://github.com/SyzygyResearch/llama.cpp-mach
- Grafico de densidad de inteligencia: https://huggingface.co/SyzygyResearch/Majorana-1-GGUF/resolve/main/assets/majorana1_intelligence_density.png
- Grafico de puntuacion media frente a memoria de GPU: https://huggingface.co/SyzygyResearch/Majorana-1-GGUF/resolve/main/assets/size_vs_performance.png
- Grafico de retencion por benchmark: https://huggingface.co/SyzygyResearch/Majorana-1-GGUF/resolve/main/assets/benchmark_retention.png
