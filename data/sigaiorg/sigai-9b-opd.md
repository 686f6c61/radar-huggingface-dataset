# sigaiorg/SigAI-9B-OPD

## Resumen

SigAI-9B-OPD es un ajuste fino de tipo continual post-training sobre Qwen/Qwen3.5-9B (8.953.803.264 parametros) desarrollado por Panchanathan Ganesh (Sig AI, sigaiorg). El objetivo declarado es construir un agente de razonamiento con uso de herramientas (tool-use) orientado a tareas de atencion al cliente multi-turno, evaluado en el benchmark tau2-bench en sus dominios Airline, Retail y Telecom. La model card describe un pipeline de entrenamiento en tres fases ejecutado en una unica GPU: Stage 1A de On-Policy Self-SFT, Stage 1B de Dr.GRPO estabilizado con referencia combinada y destilacion online de pistas (dominio Airline), y Stage 2 de continual Dr.GRPO con replay del dominio Airline mediante adaptadores congelados y KL inversa Schulman k3.

La relevancia del modelo radica en que sugiere que es posible obtener puntuaciones altas en tau2-bench con un modelo de 9B de parametros entrenado en una sola GPU, compitiendo en el leaderboard oficial de sierra-research/tau2-bench (PR #858). El repositorio de pesos ocupa 17,9 GB y la licencia es Apache 2.0.

No obstante, el modelo es de publicacion reciente (creado el 2026-12-29) y no registra descargas ni likes en el momento de la ficha, por lo que las cifras reportadas provienen unicamente de la model card del autor y no han sido replicadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo qwen3_5_text (segun tag del Hub); no se detallan mas caracteristicas |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | 40.960 tokens (configuracion recomendada en vLLM con `--max-model-len 40960`) |
| Tipos de cuantizacion | No disponible (el autor recomienda bfloat16 en vLLM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 17,9 GB) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-9B en precision BF16 con el modo de razonamiento (thinking mode) activado por defecto, lo que implica el uso de etiquetas think dentro de las respuestas. La model card identifica el tipo de modelo como `qwen3_5_text`, es decir, una variante textual de la familia Qwen 3.5. El autor no detalla el numero de capas, dimensiones ocultas, el mecanismo de atencion ni el regimen de entrenamiento previo del modelo base.

El post-entrenamiento descrito consta de: Stage 1A, On-Policy Self-SFT; Stage 1B, Dr.GRPO estabilizado con una referencia combinada (Merged-Ref) y destilacion online de pistas fundamentadas (Grounded Online Hint Self-Distillation) sobre el dominio Airline; y Stage 2, continual Dr.GRPO sobre el dominio Retail con replay del dominio Airline ejecutado con adaptadores congelados sin VRAM adicional y KL inversa de Schulman con k=3. Todo el proceso se realizo, segun el autor, en una unica GPU. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento con modo pensamiento (etiquetas think).
- Uso de herramientas (tool-use) y function calling, con parsers `qwen3_coder` para tool call y `qwen3` para razonamiento en vLLM.
- Agentes conversacionales multi-step orientados a tareas de atencion al cliente.
- Resolucion de tareas con estado, verificacion de operaciones y reglas de negocio en dominios como aerolineas, comercio minorista y telecomunicaciones (entrenado/evaluado sobre tau2-bench).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y carga via `trust_remote_code`.
- Capacidad multilingue: no disponible.

## Casos de uso

- Atuacion de agentes de atencion al cliente en reservas de vuelo: el modelo sigue procedimientos de Airline en tau2-bench, como cambios de reserva o cancelaciones, con una tasa `pass^1` declarada del 82,50% y contexto de 40.960 tokens para mantener el historial de la conversacion.
- Gestion de pedidos y devoluciones en comercio electronico: aplicable al dominio Retail de tau2-bench, con un `pass^1` declarado del 82,02% y `pass^4` del 59,65%, valido para flujos con multiples pasos y consultas a herramientas.
- Soporte de telecomunicaciones zero-shot: el autor reporta un 99,12% de `pass^1` en Telecom sin entrenamiento especifico en ese dominio, lo que lo hace candidato para asistentes de soporte tecnico con procedimientos estandarizados.
- Integracion en pipelines de tool calling via vLLM: con `--enable-auto-tool-choice --tool-call-parser qwen3_coder` se puede servir como backend de agentes que invocan APIs de CRM, ERP o sistemas de ticketing.
- Evaluacion y benchmarking de agentes: sirve como modelo de referencia para reproducir resultados de tau2-bench o como punto de partida para investigacion en continual RL con GRPO en una unica GPU.
- Prototipado de asistentes con razonamiento explicito: el modo pensamiento con parsers de razonamiento en vLLM permite depurar el trazado de decisiones de un agente antes de llevarlo a produccion.
- Investigacion en tecnicas de post-entrenamiento: el repositorio de codigo y el PR del leaderboard permiten replicar el pipeline Stage 1A/1B/2 y la KL inversa Schulman k3.

## Benchmarks y rendimiento

Resultados declarados por el autor en tau2-bench con `gpt-4.1-2025-04-14` como simulador, 4 pruebas por tarea y 278 tareas (1.112 episodios):

| Dominio | Tareas x pruebas | pass^1 | pass^2 | pass^3 | pass^4 | pass^1 en test no visto |
|---|---|---|---|---|---|---|
| Airline | 50 x 4 | 82,50% | 73,00% | 66,50% | 62,00% | 82,50% |
| Retail | 114 x 4 | 82,02% | 71,49% | 64,47% | 59,65% | 85,00% |
| Telecom (0-shot) | 114 x 4 | 99,12% | 98,25% | 97,37% | 96,49% | 98,12% |
| Media macro 3 dominios | 278 x 4 | 87,88% | 80,91% | 76,11% | 72,71% | 88,54% |

No se han publicado otros resultados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores no han sido verificadas de forma independiente en el momento de redactar esta ficha.

## Requisitos de hardware

- VRAM para inferencia: con pesos de 8,95B en BF16 (aproximadamente 17,9 GB) se necesita, como minimo, un GPU con al menos ~20 GB de memoria; con una ventana de 40.960 tokens la cache KV anade varios GB adicionales segun el batch.
- GPU recomendadas: A100 40/80 GB, H100, L40S, o configuraciones multi-GPU consumer; el autor indica que el entrenamiento se realizo en una sola GPU, pero no especifica el modelo.
- GPU consumer: es posible en RTX 4090 (24 GB) en BF16 con batches pequenos, o en GPUs de 16 GB si se cuantiza (no se proporcionan pesos GGUF/AWQ de forma oficial).
- Despliegue recomendado: vLLM con `vllm serve sigaiorg/SigAI-9B-OPD --dtype bfloat16 --max-model-len 40960 --enable-prefix-caching --enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser qwen3 --trust-remote-code`. Otras opciones compatibles por formato safetensors y transformers: TGI y llama.cpp (requiere conversion a GGUF). Ollama no es oficial pero viable tras conversion.
- Parametros de muestreo recomendados: `temperature=0.6`, `top_p=0.95`, `presence_penalty=1.5`, `max_tokens=8192`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | tau2-bench (pass^1, segun autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SigAI-9B-OPD | 8,95B | 40.960 | 87,88% macro 3 dominios | Apache 2.0 | Hugging Face (sigaiorg) |
| Qwen/Qwen3.5-9B (base) | 8,95B | No disponible en esta ficha | No disponible | Apache 2.0 (del base según el tag) | Hugging Face |
| Otros modelos de tau2-bench | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados en la informacion proporcionada para comparar con alternativas de la misma tarea en tau2-bench.

## Limitaciones y advertencias

- Modelo recien publicado (creado el 2026-12-29) con 0 descargas y 0 likes: no existe validacion externa.
- Las cifras de tau2-bench proceden exclusivamente del autor; no consta replicacion independiente.
- La evaluacion usa `gpt-4.1-2025-04-14` como usuario simulado, lo que introduce una dependencia del comportamiento de un modelo propietario externo en la medicion.
- No se documentan sesgos conocidos, idiomas soportados ni composicion del dataset; no se puede garantizar comportamiento en idiomas distintos del que pudiera heredar de Qwen3.5-9B.
- Riesgo de alucinacion en tool calls y respuestas: no se reportan metricas de tasa de llamadas erróneas ni de invocaciones alucinadas a herramientas.
- El proceso de entrenamiento en tres fases con replay de Airline y sin entrenamiento especifico en Telecom sugiere un rendimiento desigual entre dominios; la generalizacion a dominios fuera de tau2-bench no esta documentada.
- Requiere `trust_remote_code` en vLLM y depende de los parsers especificos `qwen3_coder` y `qwen3`, por lo que la portabilidad a otros servidores puede requerir ajustes.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar los terminos del modelo base Qwen/Qwen3.5-9B por si impusieran condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/sigaiorg/SigAI-9B-OPD
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de codigo y paper: https://github.com/pganesh/SigAI_Tau2_benchmark_submission
- Envio al leaderboard (PR): https://github.com/sierra-research/tau2-bench/pull/858
- Repositorio tau2-bench: https://github.com/sierra-research/tau2-bench
