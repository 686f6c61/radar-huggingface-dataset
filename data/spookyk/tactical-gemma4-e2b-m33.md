# SpookyK/tactical-gemma4-e2b-m33

## Resumen

`tactical-gemma4-e2b-m33` es un modelo derivado de `google/gemma-4-E2B-it` (licencia Apache 2.0) publicado por el usuario SpookyK. Se trata de un ajuste fino con QLoRA de 4 bits (NF4) sobre el decodificador de lenguaje, destilado para actuar como un "orquestador tactico macro" de baja latencia en simulaciones jerarquicas y arquitecturas de autonomia en el edge. No predice controles de bajo nivel a alta frecuencia, sino que lee resumenes compactos de estado de campo de batalla y emite intenciones JSON estrictamente validadas por esquema (`rationale`, `squad_0`, `squad_1`) a unos 0,25 Hz, que a su vez dirigen una cabeza de modelo del mundo neuronal INTACT-JEPA congelada de unos 2,5 ms a 5 Hz en CPU.

El modelo se distribuye como GGUF cuantizado en Q4_K_M (3.416.125.024 bytes, 5,8771 BPW) y esta pensado para ejecutarse en Ollama, con un Modelfile incluido que fija el renderer y parser de Gemma 4. Su relevancia practica reside en la fiabilidad de salida estructurada: el autor reporta un 100,0 % de salidas validas por esquema (6.926 de 6.926 llamadas en 300 partidas de evaluacion no vistas, sin fallbacks ni tokens de razonamiento filtrados). El modelo base tiene 3.960.178.208 parametros totales, y el adaptador LoRA entrenable supone 24.158.208 parametros (0,6100 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4) con decodificador de lenguaje ajustado por QLoRA; torres de vision, audio y PLE congeladas |
| Parametros totales | 3.960.178.208 (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_seq_len de entrenamiento: 1024) |
| Tipos de cuantizacion | Q4_K_M GGUF (4-bit NF4 en entrenamiento; 5,8771 BPW en el artefacto) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`tactical-gemma4-e2b-m33-q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un backbone multimodal de origen estadounidense con 3.960.178.208 parametros. El ajuste se realizo con QLoRA en 4 bits NF4 sobre pesos base en `bfloat16`, manteniendo en `bfloat16` el vocabulario congelado de 2,35B y los pesos Per-Layer Embedding para evitar un upcast a FP32 que provocase OOM y un desbordamiento de audio en FP16. Las torres de vision, audio y PLE permanecieron completamente congeladas. El adaptador LoRA se aplico solo a las proyecciones lineales del decodificador de lenguaje, con `r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05` y 24.158.208 parametros entrenables (0,6100 %), con un pico de VRAM de 7,10 GB en una RTX 3080 Ti de 12 GB.

El entrenamiento uso `lr = 2e-4`, schedule coseno con 5 % de warmup, batch efectivo de 16, `max_seq_len = 1024`, 3 epocas, semilla 42 y mascara de perdida de entropia cruzada solo sobre la completacion. El mejor checkpoint de validacion fue la epoca 2 (`val_loss = 0.1611`, 100,0 % de validez de esquema en modo greedy, 85,7 % de acuerdo de zona). El corpus, libre de fugas, consta de 2.556 turnos de entrenamiento y 300 de validacion destilados de 72 partidas docentes disjuntas (semillas 12000..12071), estrictamente aisladas de las semillas de evaluacion (9000..9099 y 9200..9299). La innovacion clave es el papel de orquestador: el modelo no controla el micro-head INTACT-JEPA, solo emite intenciones JSON que lo dirigen, sin reentrenar dicho micro-head.

## Capacidades

- Generacion de texto y razonamiento orientado a la toma de decisiones tacticas macro.
- Salida estructurada estricta: JSON validado por esquema con los campos `rationale`, `squad_0` y `squad_1`.
- Modo no-thinking: se puede desactivar el razonamiento interno mediante `reasoning_effort: "none"` en el endpoint `/v1/chat/completions` de Ollama.
- Control de un modelo del mundo neuronal externo (INTACT-JEPA) a traves de intenciones de escuadron, no de controles de bajo nivel.
- Capacidades multimodales heredadas del backbone Gemma 4 (torres de vision y audio presentes pero congeladas; no se documenta su uso en este ajuste).
- Multilingue: solo ingles (`en`).
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline `text-generation`.

## Casos de uso

- Orquestacion de simulaciones jerarquicas: el modelo lee resumenes compactos de estado de campo de batalla conformes con niebla de guerra y emite intenciones JSON de escuadron a ~0,25 Hz, que dirigen un micro-head INTACT-JEPA congelado a 5 Hz en CPU, permitiendo simulaciones multiagente sin reentrenar el micro-head.
- Autonomia en el edge: al ejecutarse como GGUF Q4_K_M en Ollama con 3.215 MiB de VRAM en GPU, cabe en equipos de consumo y puede desplegarse en nodos de borde con presupuesto de memoria reducido.
- Pipelines con salida estructurada garantizada: su 100,0 % de validez de esquema (6.926 de 6.926 llamadas) lo hace adecuado para sistemas donde un JSON mal formado romperia el consumidor aguas abajo, como planificadores de agentes o controladores de simulacion.
- Evaluacion comparativa de modelos pequenos: el autor lo compara cabeza a cabeza con `tactical-qwen3b:m32` bajo el mismo micro-head congelado, sirviendo como banco de pruebas de paridad entre SLM para tareas de orquestacion.
- Integracion en arquitecturas de agentes multi-paso: aunque no se documenta tool calling nativo, la salida JSON tipada permite encadenar el modelo como planificador macro dentro de un bucle de agente controlado externamente.
- Despliegue de baja latencia en produccion: con 440,0 ms de latencia media en modo no-thinking en una RTX 3080 Ti (12 GB) y 1.185,4 ms con `OLLAMA_NUM_PARALLEL=4`, es viable para bucles de decision a baja frecuencia (sub-Hz) con varios workers.
- Investigacion en destilacion de profesores: el corpus destilado de 72 partidas docentes y el esquema de aislamiento de semillas sirven de referencia metodologica para entrenar orquestadores tacticos reproducibles.

## Benchmarks y rendimiento

Evaluacion con `n = 300` partidas simetricas no vistas (semillas 9200..9299, 150 Equipo 0 / 150 Equipo 1) frente a un comandante de reglas determinista sin modificar (`RuleMacro + ScriptedMicro`), dirigiendo el mismo micro-head INTACT-JEPA congelado (`intact_guarded_head_sym.onnx`):

| Mision (`n`) | Stack | V-D-E (T0/T1) | Tasa de victoria (IC Wilson 95 %) | `p` exacta | Fisher H2H `p` | Dif. neta de bajas | SLM media / p95 (ms) | Esquema % (FB) |
|---|---|---|---|---|---|---|---|---|
| `shifting_zone` (100) | `tactical-qwen3b:m32` | 64-36-0 (34/30) | 64,0 % [54,2 %, 72,7 %] | 0,0066 | 0,1956 | +0,70 ± 0,37 | 1.454,1 / 2.972,2 | 100,0 % (0) |
| `shifting_zone` (100) | `tactical-gemma4-e2b:m33` | 54-43-3 (26/28) | 54,0 % [44,3 %, 63,4 %] | 0,3099 | 0,1956 | +0,33 ± 0,33 | 1.306,6 / 2.446,6 | 100,0 % (0) |
| `force_preservation` (100) | `tactical-qwen3b:m32` | 44-53-3 (26/18) | 44,0 % [34,7 %, 53,8 %] | 0,4168 | 0,7765 | -0,11 ± 0,35 | 1.476,7 / 3.243,6 | 100,0 % (0) |
| `force_preservation` (100) | `tactical-gemma4-e2b:m33` | 47-51-2 (28/19) | 4... (dato truncado en la informacion disponible) | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: la tabla original de la model card aparece truncada en la ultima fila; no se dispone de los valores completos de `force_preservation` para este modelo. Tampoco se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 3.215 MiB en GPU para el artefacto Q4_K_M completo (`3.416.125.024` bytes, `3.257,87 MiB` / `3,18 GiB`).
- GPU recomendadas: RTX 3080 Ti (12 GB) es la GPU de referencia del autor, tanto para entrenamiento (pico de 7,10 GB) como para inferencia; cualquier GPU consumer con 4 GB o mas de VRAM libre deberia poder cargar el GGUF.
- Cabe en GPU consumer: si, en tarjetas con al menos ~3,2 GiB de VRAM dedicada.
- Opciones de despliegue: Ollama (recomendado, con `Modelfile` incluido o `ollama run hf.co/SpookyK/tactical-gemma4-e2b-m33`), llama.cpp (formato GGUF), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: 440,0 ms de latencia media por respuesta en modo no-thinking con un solo flujo en RTX 3080 Ti (12 GB); 1.185,4 ms con `OLLAMA_NUM_PARALLEL=4` (4 workers). En evaluacion, SLM media de 1.306,6 ms y p95 de 2.446,6 ms en `shifting_zone`.
- Nota critica de inferencia: en el endpoint `/v1/chat/completions` de Ollama, `"think": false` se ignora en modelos Gemma 4; hay que usar `"reasoning_effort": "none"` para evitar tokens de razonamiento internos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tactical-gemma4-e2b:m33` | 3.960.178.208 (base) | no disponible | 54,0 % de victoria en `shifting_zone`; 100,0 % de validez de esquema; 1.306,6 ms de media | apache-2.0 | GGUF en Hugging Face, Ollama |
| `tactical-qwen3b:m32` | no disponible (basado en Qwen 2.5 3B) | no disponible | 64,0 % de victoria en `shifting_zone`; 100,0 % de validez de esquema; 1.454,1 ms de media | no disponible | Hugging Face (`SpookyK/tactical-qwen3b-m32`) |
| `google/gemma-4-E2B-it` | 3.960.178.208 | no disponible | no disponible (modelo base generalista, sin destilacion tactica) | apache-2.0 | Hugging Face |

El modelo de paridad `tactical-qwen3b:m32` obtiene una tasa de victoria superior en `shifting_zone` (64,0 % frente a 54,0 %), pero `tactical-gemma4-e2b:m33` presenta menor latencia media (1.306,6 ms frente a 1.454,1 ms) y menor p95 (2.446,6 ms frente a 2.972,2 ms). La diferencia cabeza a cabeza no es estadisticamente significativa segun el test de Fisher reportado (`p = 0,1956`).

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en orquestacion tactica macro; no es un modelo generalista y su rendimiento fuera de ese dominio no esta documentado.
- Solo soporta ingles (`en`).
- La longitud de contexto no esta documentada; el entrenamiento se hizo con `max_seq_len = 1024`, por lo que contextos mayores pueden degradar la calidad.
- Riesgo de alucinacion en la `rationale` generada: aunque el JSON es valido por esquema, el contenido del razonamiento no esta verificado semanticamente.
- En Ollama, el endpoint `/v1/chat/completions` ignora `"think": false` en Gemma 4 y emite tokens de razonamiento internos salvo que se fije `"reasoning_effort": "none"`; esto puede romper consumidores que esperen JSON puro.
- La extraccion directa con `hf.co/` depende de que Ollama detecte `RENDERER gemma4` y `PARSER gemma4` desde los metadatos del GGUF; si no lo hace, hay que usar el `Modelfile` local.
- Las torres de vision y audio estan congeladas y no se documenta su uso; no asumir capacidades multimodales operativas en este ajuste.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de destilacion deben verificarse por separado si se redistribuye.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parametros figura como no verificado en los metadatos de Hugging Face.
- Los resultados de benchmarks provienen de un unico entorno de evaluacion (300 partidas, un micro-head congelado concreto) y no se han replicado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SpookyK/tactical-gemma4-e2b-m33
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Informe de campo Milestone 3.3: https://kylerbergman.com/blog/intact-jepa-milestone-3-3
- Milestone 3.1 (Qwen 2.5 3B): https://kylerbergman.com/blog/intact-jepa-milestone-3-1
- Modelo de paridad: https://huggingface.co/SpookyK/tactical-qwen3b-m32
- Repositorio de showcase: https://github.com/Kyler-dev/intact-jepa-showcase
