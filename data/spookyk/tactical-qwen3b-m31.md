# SpookyK/tactical-qwen3b-m31

## Resumen

`tactical-qwen3b-m31` es un ajuste fino de `Qwen/Qwen2.5-3B-Instruct` desarrollado por SpookyK, distribuido en formato GGUF cuantizado a 4 bits (`Q4_K_M`, 1,93 GB) y empaquetado para su uso con Ollama. El modelo se ha entrenado como un orquestador táctico de alto nivel ("Macro Tactical Orchestrator") para arquitecturas de simulación jerárquica y autonomía en el borde: recibe informes de situación compactos con niebla de guerra y emite intenciones de escuadra en JSON estrictamente validado contra un esquema (`rationale`, `squad_0`, `squad_1`) a unos 0,25 Hz.

La propuesta técnica consiste en separar el razonamiento estratégico disperso (ejecutado por este SLM) de la ejecución continua de transiciones de estado, delegada en cabezas micro-reflejo JEPA congeladas que corren a 5 Hz en CPU con unos 2,5 ms de latencia. De este modo, el conjunto elimina dependencias de Python en tiempo de ejecución y gestiona de forma determinista picos de latencia o entornos DDIL (degradados, intermitentes o de ancho de banda limitado).

Su relevancia actual radica en que demuestra que un modelo de 3B parámetros cuantizado a 4 bits puede sustituir a un comandante basado en reglas o a un modelo fronterizo en la nube en una tarea de control estructurado, con menor latencia (930,4 ms de media frente a 3.321,8 ms del modelo fronterizo) y una fiabilidad de esquema JSON del 100 % en 1.825 llamadas de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct), ajustada con QLoRA 4-bit NF4 |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct); 0,96 % de pesos entrenables durante el ajuste |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4,99 BPW, 1.929.911.040 bytes); el ajuste se fusionó en FP16 antes de cuantizar |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `qwen-research` (heredada de Qwen2.5-3B-Instruct) |
| Formato de pesos | GGUF (librería `gguf`, compatible con Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only de 3.000 millones de parámetros, y se ajusta mediante QLoRA de 4 bits en formato NF4 con rango `r=16`, `lora_alpha=32` y un 0,96 % de pesos entrenables. La pérdida es de entropía cruzada solo sobre la parte de finalización (completion-only), durante 3 épocas, con una `val_loss` final de 0,1914. Tras el ajuste, los adaptadores se fusionan en FP16 en CPU y se cuantizan con `llama.cpp` en `Q4_K_M`.

El corpus de entrenamiento procede de un profesor (teacher) que generó 72 partidas disjuntas (`seeds 12000..12071`), estrictamente excluidas de los conjuntos de evaluación `9000..9099` y `9200..9219`. De 1.619 turnos brutos se filtraron 1.428 turnos válidos: 65 partidas de entrenamiento con 1.278 turnos y 7 partidas de validación retenidas con 150 turnos. La innovación destacable no está en la arquitectura del LLM, sino en el diseño del sistema: el modelo actúa como orquestador macro que emite intenciones JSON de baja frecuencia, mientras que cabezas JEPA congeladas (ONNX, 2,5 ms a 5 Hz en CPU) ejecutan el control micro a 60 Hz sobre NavMesh y física. Existe un mecanismo de respaldo asíncrono que mantiene la última intención válida ante fallos o picos de latencia.

## Capacidades

- Generación de texto orientada a la emisión de JSON estrictamente validado contra un esquema (`rationale`, `squad_0`, `squad_1`), con un 100 % de salidas válidas en 1.825 llamadas de evaluación (0 respaldos).
- Razonamiento táctico de alto nivel sobre informes de situación compactos con niebla de guerra.
- Salida estructurada determinista cuando se usa `temperature: 0.0` y `response_format` con JSON Schema mediante la API compatible con OpenAI `/v1/chat/completions`.
- Integración con Ollama mediante `Modelfile` incluido y extracción directa desde Hugging Face (`ollama run hf.co/SpookyK/tactical-qwen3b-m31`).
- Orquestación jerárquica: el modelo emite intenciones que dirigen cabezas micro-reflejo congeladas, sin dependencias de Python en tiempo de ejecución.
- Capacidad conversacional heredada del modelo base, aunque el ajuste está especializado en el dominio táctico.
- Soporte de tool calling, agentes multi-paso, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Simulación de escuadras en tiempo real: el modelo lee informes de situación con niebla de guerra y emite intenciones JSON de escuadra a 0,25 Hz, que alimentan cabezas JEPA congeladas a 5 Hz y actuadores de física a 60 Hz. Es adecuado porque su latencia media local (930,4 ms) es casi la mitad que la de un modelo fronterizo en la nube (3.321,8 ms) y mantiene el 100 % de validez de esquema.
- Autonomía en el borde con conectividad degradada: en entornos DDIL, el modelo corre localmente en GGUF de 1,93 GB y el mecanismo de respaldo asíncrono conserva la última intención válida ante cortes o picos de latencia, evitando dependencias de red.
- Evaluación comparativa de políticas tácticas: sirve como comandante macro en pruebas A/B frente a comandantes basados en reglas (`RuleMacro + ScriptedMicro`) o modelos fronterizos, con métricas de tasa de victoria, adherencia al objetivo activo y preservación de fuerzas.
- Generación de comandos estructurados para pipelines de agentes: al emitir JSON validado por esquema con `temperature: 0.0` y `response_format`, puede integrarse en cadenas de decisión donde el consumidor exige campos concretos (`objective_zone`, `posture`, `target_slot`) sin post-procesado.
- Prototipado de arquitecturas jerárquicas LLM + modelo del mundo: el patrón de orquestador macro con cabezas JEPA congeladas es replicable en robótica de bajo coste, drones o agentes de juego, donde el razonamiento estratégico es esporádico y el control debe ser continuo.
- Despliegue en hardware de consumo para investigación: al ocupar 1,93 GB en Q4_K_M y ejecutarse con Ollama, cabe en equipos sin GPU dedicada o con GPU de gama media, lo que facilita la reproducción de los experimentos del autor.

## Benchmarks y rendimiento

Evaluación sobre 60 partidas simétricas multi-misión no vistas (`seeds 9200..9219`) más una comprobación de regresión estándar de 20 partidas (`seeds 9000..9019`). Las tres pilas comparadas dirigieron la misma cabeza micro ONNX congelada de 2,5 ms.

| Mision | Metrica | Base `qwen2.5:3b` (local) | `tactical-qwen3b:m31` (local, 1,9 GB) | Fronterizo `gemini-4-hydrogen` (nube) |
|---|---|---|---|---|
| `shifting_zone` (n=20) | Tasa de victoria / IC Wilson 95 % | 45,0 % [25,8 %, 65,8 %] | 40,0 % [21,9 %, 61,3 %] | 65,0 % [43,3 %, 81,9 %] |
| `shifting_zone` (n=20) | Adherencia al objetivo activo | 59,2 % | 85,0 % (+25,8 pp) | 96,6 % |
| `force_preservation` (n=20) | Tasa de victoria / diferencia de bajas | 30,0 % / -1,10 ± 0,69 | 50,0 % / -0,10 ± 0,66 | 40,0 % / +0,05 ± 0,75 |
| `mid_match_pivot` (n=20) | Tasa de victoria / p exacto | 60,0 % / p=0,5034 | 80,0 % / p=0,0118 | 75,0 % / p=0,0414 |
| `mid_match_pivot` (n=20) | Adherencia al pivote tras 40 s | 85,0 % | 97,0 % (+12,0 pp) | 100,0 % |
| Conjunto no visto agregado (n=60) | Tasa de victoria / IC Wilson 95 % | 45,0 % [33,1 %, 57,5 %] | 56,7 % [44,1 %, 68,4 %] | 60,0 % [47,4 %, 71,4 %] |
| Conjunto no visto agregado (n=60) | Latencia media SLM / validez de esquema | 1.647,0 ms / 100,0 % | 930,4 ms / 100,0 % | 3.321,8 ms / 100,0 % |
| `standard` (n=20, regresión) | Tasa de victoria / diferencia de bajas | no disponible | 65,0 % / +1,20 ± 0,72 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 2 GB para los pesos Q4_K_M (1,93 GB) más la caché KV y el overhead del runtime; el tamaño exacto de la caché KV no está disponible.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el modelo es ejecutable en GPU de consumo de gama media y en CPU.
- Cabe en GPU de consumo: sí, al ocupar menos de 2 GB en Q4_K_M; el autor no especifica modelos concretos de GPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/SpookyK/tactical-qwen3b-m31` o `ollama create` con el `Modelfile` incluido), servidor compatible con OpenAI `/v1/chat/completions`, `llama.cpp` (formato GGUF). vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: latencia media local de 930,4 ms por turno de orquestación (0,25 Hz) frente a 1.647,0 ms del base local y 3.321,8 ms del modelo fronterizo. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tactical-qwen3b:m31` | 3B (Q4_K_M, 1,93 GB) | no disponible | 56,7 % victoria agregada (n=60); 930,4 ms; 100 % esquema | `qwen-research` | GGUF en Hugging Face, Ollama |
| `Qwen/Qwen2.5-3B-Instruct` (base) | 3B | no disponible | 45,0 % victoria agregada (n=60); 1.647,0 ms; 100 % esquema | `qwen-research` | Hugging Face, Ollama (`qwen2.5:3b`) |
| `gemini-4-hydrogen` (fronterizo, nube) | no disponible | no disponible | 60,0 % victoria agregada (n=60); 3.321,8 ms; 100 % esquema | no disponible | API en la nube |
| `SpookyK/tactical-qwen3b-m32` | 3B | no disponible | no disponible | no disponible | GGUF en Hugging Face (versión posterior, simetría lateral de 180 grados) |
| `SpookyK/tactical-gemma4-e2b-m33` | no disponible (Gemma 4 E2B) | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face (versión posterior) |

## Limitaciones y advertencias

- Especialización de dominio: está ajustado para esquemas JSON tácticos compactos en una arena de escuadras simulada; no es un asistente general de código ni de conversación.
- Varianza por tamaño de muestra: las pruebas por misión usan n=20 partidas (IC Wilson de aproximadamente ±20 pp). Solo `mid_match_pivot` (p=0,0118) es estadísticamente significativo de forma individual; `shifting_zone` mostró varianza de lado T0=7 / T1=1 pese al 85,0 % de adherencia al objetivo.
- Interrupción en la recogida del conjunto estándar: durante la recolección del profesor, el subconjunto `standard` de 12 partidas sufrió una interrupción por cuota de API tras 103 turnos válidos; la evaluación de regresión de n=20 alcanzó igualmente un 65,0 % de victorias.
- Licencia `qwen-research`: uso restringido a investigación y evaluación no comercial según la licencia del modelo base; el uso comercial requiere revisar los términos de Qwen2.5-3B-Instruct.
- Idioma: solo inglés (`en`); no se declara soporte multilingüe.
- Longitud de contexto no disponible: no se puede asumir una ventana concreta para informes de situación extensos.
- Riesgo de alucinación: no cuantificado en la información proporcionada; la validez de esquema del 100 % no garantiza la corrección semántica de la intención emitida.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Dependencia del sistema completo: el rendimiento reportado corresponde a la pila orquestador + cabezas JEPA congeladas; usar el modelo aislado sin esas cabezas no reproduce los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpookyK/tactical-qwen3b-m31
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Informe de campo Milestone 3.1: https://kylerbergman.com/blog/intact-jepa-milestone-3-1
- Repositorio de demostración: https://github.com/Kyler-dev/intact-jepa-showcase
- Versión posterior m32: https://huggingface.co/SpookyK/tactical-qwen3b-m32
- Versión posterior m33 (Gemma 4 E2B): https://huggingface.co/SpookyK/tactical-gemma4-e2b-m33
