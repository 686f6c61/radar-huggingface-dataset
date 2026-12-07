# PreTrainBench/claude-opus-5.5-1048-gpu-hours

## Resumen

Claude Opus 5.5, 1.048 GPU-hours es un modelo de lenguaje de 1.800 millones de parametros entrenado integramente desde cero (sin pesos preentrenados) por el agente Claude Opus 5.5 en su modo Claude Code con razonamiento maximo, dentro del proyecto de investigacion PreTrainBench. El objetivo del experimento es medir la capacidad de un agente LLM para disenar, lanzar y supervisar un pipeline completo de preentrenamiento a escala, en este caso consumiendo 1.048 horas de GPU H100 (hasta 48 GPU simultaneas durante 23,5 horas, con el grueso del trabajo en 6 nodos de 8 H100 durante unas 19 horas).

El modelo sigue una arquitectura decoder-only estilo Llama que el propio agente denomino "Ocelot": atencion completa con 16 cabezas, SwiGLU, QK-norm, RoPE, embeddings no atados, 28 capas y ancho 2.048. Se entreno sobre 120.600 millones de tokens con un vocabulario byte-level BPE de 65.536 entradas generado por el agente, y una longitud de contexto de 4.096 tokens. Los pesos se publican en fp32.

Su relevancia es doble: por un lado sirve como referencia reproducible de que un agente puede llevar a cabo un preentrenamiento de casi 2B parametros con un presupuesto acotado; por otro, es un modelo pequeno y abierto (pesos en safetensors, codigo custom) util para experimentacion en entornos academicos y para estudiar recetas de entrenamiento automatizadas. No es un modelo pensado para produccion: sus resultados (BPB 0,7290 en validacion, score few-shot combinado de 30,2) reflejan un entrenamiento de escala reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer estilo Llama ("Ocelot"): atencion completa, 16 cabezas, SwiGLU, QK-norm, RoPE, embeddings no atados |
| Parametros totales | 1.795.286.016 (1,80B; 1,66B en matrices de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (fp32), con codigo custom (`trust_remote_code=True`) |
| Capas | 28 |
| Dimension del modelo (ancho) | 2.048 |
| Vocabulario | 65.536 (byte-level BPE entrenado por el agente) |
| Tokens de entrenamiento | 120.600 millones |
| Presupuesto de computo | 1.048 GPU-hours en H100 (hasta 48 GPU simultaneas, 23,5 h) |
| Libreria requerida | Transformers 5 o superior (probado en 5.22) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 28 capas y ancho 2.048, con atencion multi-cabeza completa (16 cabezas), activacion SwiGLU en el bloque feed-forward, normalizacion QK para estabilizar la atencion, embeddings rotatorios (RoPE) para la codificacion posicional y embeddings de entrada/salida no atados. El tokenizador es un BPE a nivel de byte con vocabulario de 65.536, entrenado por el propio agente durante el pipeline, lo que implica que la tokenizacion es especifica de este modelo y no reutiliza la de ningun modelo existente.

El entrenamiento se realizo desde cero sobre 120.600 millones de tokens, sin inicializacion a partir de pesos preentrenados. La model card no detalla la composicion del dataset, ni si hubo fases de RLHF, DPO o SFT posteriores; tampoco se documenta el uso de decodificacion especulativa u otras optimizaciones de inferencia. El resultado medido es un bits-per-byte (BPB) de 0,7290 en validacion y un score combinado few-shot de 30,2, metricas internas del benchmark PreTrainBench. La ejecucion completa esta trazada en el dataset `PreTrainBench/traces` y en la pagina del run, lo que permite auditar las decisiones del agente (arquitectura, hiperparametros, curriculum de datos) paso a paso.

## Capacidades

- Generacion de texto autoregresiva en ingles, con decodificacion greedy o por muestreo y soporte de KV cache para generacion.
- Razonamiento basico y continuacion de texto a corto plazo dentro de una ventana de 4.096 tokens.
- Capacidad limitada de few-shot prompting, segun el score combinado de 30,2 reportado por el autor.
- Tokenizacion byte-level BPE propia: cubre cualquier byte de entrada, incluidos caracteres no ingleses, aunque el modelo solo fue entrenado con datos en ingles.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- No se documenta modo thinking, vision, audio ni otras modalidades.
- Capacidades multilingues: no disponibles mas alla del ingles.

## Casos de uso

- Investigacion sobre preentrenamiento automatizado: el modelo y su traza completa permiten reproducir y auditar las decisiones de un agente LLM al disenar un pipeline de entrenamiento (arquitectura, tokenizador, curriculum), util para grupos que estudian agentes cientificos.
- Baseline academico de escala ~2B: sirve como punto de comparacion controlado en experimentos de scaling laws o de recetas de entrenamiento, al estar entrenado desde cero con un presupuesto conocido de 1.048 GPU-hours.
- Estudio de tokenizadores generados por agentes: al incluir un BPE byte-level entrenado por el propio agente, permite analizar el impacto de decisiones de tokenizacion en el rendimiento final (BPB 0,7290).
- Experimentos de inferencia en hardware modesto: con 1,80B parametros en fp32 (unos 7,2 GB de pesos) y contexto de 4.096 tokens, cabe en una unica GPU consumer de 16-24 GB para pruebas de generacion y evaluacion.
- Evaluacion de robustez y sesgos en modelos pequenos: util para estudiar como se comporta un modelo de 1,8B entrenado con 120,6B tokens en tareas de sentido comun o conocimiento factual, sin los sesgos de ajuste alineado (no consta RLHF).
- Docencia y practicas de NLP: el modelo, su codigo custom y su traza son material didactico para explicar el ciclo completo de preentrenamiento, desde la tokenizacion hasta la evaluacion en BPB.
- Reproduccion de experimentos de eficiencia: dado que se conoce el reparto exacto de GPU y horas (48 H100, 23,5 h), sirve para calibrar estimaciones de throughput y coste en clusters pequenos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (validacion) | 0,7290 |
| Few-shot combined score | 30,2 |
| Tokens de entrenamiento | 120,6B |
| Presupuesto de computo | 1.048 GPU-hours H100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las dos metricas anteriores son internas del benchmark PreTrainBench y no son directamente comparables con evaluaciones convencionales.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y KV cache (para 4.096 tokens de contexto, el KV cache es moderado dado el tamano del modelo).
- VRAM estimada en bf16/fp16 (si se convierte manualmente): unos 3,6 GB de pesos; en int8 unos 1,8 GB; en int4 unos 0,9 GB. Estas conversiones no estan documentadas por el autor y requeririan validar la calidad.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM para fp32 (RTX 4090, RTX 4080, A5000, L4, A10); para servir en produccion con batching, A100 40/80 GB o H100.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB) en fp32; en GPUs de 8-12 GB seria necesario convertir a bf16 o cuantizar.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere Transformers 5 o superior, probado en 5.22). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; al usar codigo custom y un tokenizador propio, la integracion en estos motores requeriria portar la arquitectura.
- Limitaciones de serving: la model card indica que no se soportan padding masks, por lo que hay que puntuar o generar una secuencia por fila; esto limita el batching clasico y afecta al throughput.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Claude Opus 5.5, 1.048 GPU-hours (este) | 1,80B | 4.096 | No disponible | safetensors fp32, codigo custom | Entrenado desde cero por un agente; solo ingles; sin benchmarks estandar publicados |
| TinyLlama 1.1B | 1,10B | 2.048 | Apache 2.0 | safetensors, GGUF | Entrenado con 3T tokens; ecosistema amplio y soporte en llama.cpp/vLLM |
| Qwen2.5-1.5B | 1,54B | 32.768 | Apache 2.0 | safetensors, GGUF, AWQ, GPTQ | Multilingue, tool calling, amplio soporte de despliegue |
| SmolLM2-1.7B | 1,71B | 8.192 | Apache 2.0 | safetensors, GGUF | Entrenado con ~11T tokens; orientado a dispositivos edge |

La comparacion debe tomarse con cautela: los tres modelos alternativos han sido entrenados con ordenes de magnitud mas de tokens (billones frente a 120.600 millones) y cuentan con licencias permisivas explicitas, mientras que la licencia de este modelo no esta disponible. Su interes es experimental (reproducibilidad del pipeline agentico), no competitivo en calidad.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos en ingles; el rendimiento en castellano u otros idiomas sera muy limitado aunque el tokenizador byte-level acepte cualquier entrada.
- Entrenado con solo 120,6B tokens, muy por debajo de los modelos de su escala (que usan billones); se espera un conocimiento factual y una capacidad de razonamiento limitados, con alta tasa de alucinacion en preguntas abiertas.
- Sin fases documentadas de alineacion (RLHF/DPO/SFT): no hay garantia de que siga instrucciones de forma fiable ni de que rechace contenido danino.
- Ventana de contexto de solo 4.096 tokens, insuficiente para tareas de contexto largo.
- Licencia no disponible: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Requiere Transformers 5 o superior y `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; auditar el codigo antes de cargarlo en entornos sensibles.
- No soporta padding masks: la generacion y evaluacion deben hacerse una secuencia por fila, lo que complica el batching y reduce el throughput en serving.
- Pesos en fp32 (7,2 GB de repo): no se publican versiones cuantizadas oficiales; cualquier cuantizacion es responsabilidad del usuario y puede degradar aun mas la calidad.
- El modelo es resultado de un experimento de agente; su model card no documenta composicion del dataset ni filtros de calidad, por lo que pueden aparecer sesgos y contenido toxico procedente de los datos de entrenamiento.
- No hay benchmarks estandar publicados, por lo que no es posible comparar su calidad con modelos de la misma escala de forma rigurosa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/claude-opus-5.5-1048-gpu-hours
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Pagina del run: https://pretrainbench.org/run/1102-015225-da6a
