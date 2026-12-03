# rdsm/inkling_hermes_tune-inkling-2-mini-rl-lora

## Resumen

Inkling Hermes Tune es un adaptador LoRA de refuerzo (RL) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer MoE con arquitectura de bucles ("Looped MoE") de 26,4B parámetros totales y 3,4B activos. Lo desarrolla el usuario `rdsm` y su propósito es muy concreto: convertir el modelo base en un usuario disciplinado de las herramientas nativas del agente Hermes, en lugar de recurrir por defecto a comandos de shell. El adaptador se entrena con RL puro (GSPO), sin SFT ni jueces LLM externos, y solo modifica las capas de atención.

La relevancia de esta ficha es doble. Por un lado, es un ejemplo de adaptación conductual de bajo coste: el adaptador tiene 17,50M parámetros entrenables (0,066% del total, 33,41 MiB en BF16) y se aplica sobre un modelo de 26,4B. Por otro, demuestra un flujo de entrenamiento autónomo con recompensas verificables en sandboxes Docker, sin demostraciones humanas.

El repositorio incluye únicamente los pesos del adaptador PEFT en safetensors (0,1 GB). El autor publica además pesos fusionados (20,19 GB) y una build MLX para Apple Silicon en repositorios separados. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles ("Looped MoE"); el adaptador LoRA solo afecta a las proyecciones de atención |
| Parametros totales | 26,4B (modelo base) |
| Parametros activos | 3,4B (modelo base, MoE con 128 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 para el adaptador; el autor publica una build MLX `oQ4e-mtp` y menciona pesos nativos NVFP4 del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); existen repositorios con pesos fusionados y MLX |
| Parametros del adaptador | 17.498.112 entrenables (0,066% del total, 0,51% de los activos), 33,41 MiB en BF16 |
| Configuracion LoRA | r=32, alpha=64, BF16, sobre 120 proyecciones de atención en 24 capas (q_proj, k_proj, v_proj, o_proj, o_proj.gate_proj) |
| Algoritmo de entrenamiento | GSPO (Group Sequence Policy Optimization) con clipping a nivel de secuencia (eps_low=0,004, eps_high=0,006) |
| Checkpoint de origen | stage4b_eff/checkpoint-10 (SHA-256 del adaptador: 8ea736f102765050c9fc7e67573ce150bd40a142c4f109267759882def63ebb5) |
| Descargas / likes | 32 / 1 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de tipo transformer con mezcla de expertos y procesamiento en bucle. El entrenamiento congela por completo los 128 expertos enrutados del MoE, el router y los pesos MTP; solo se actualizan las 120 proyecciones de atención de las 24 capas. Esta restricción actúa como regularizador estructural: cambia la planificación y la invocación de herramientas sin alterar el conocimiento de código subyacente ni la precisión NVFP4 nativa del base.

El método es RL online multi-turno en sandboxes Docker aislados, con GSPO y enmascaramiento estricto de las observaciones de herramientas (el gradiente de pérdida y KL se calcula solo sobre tokens del asistente). La KL de referencia se obtiene sin VRAM extra mediante `peft.disable_adapter()` con beta entre 0,001 y 0,0025 y filtrado dinámico por desviación estándar de recompensa (min_reward_std entre 0,025 y 0,05). El bucle usa un servidor vLLM colocalizado que despierta, carga en caliente el LoRA de 33 MiB en menos de un segundo, genera 64 rollouts multi-turno (max_turns=10, 896 tokens por turno), se duerme para liberar VRAM y deja que PyTorch aplique el paso GSPO. En ablaciones controladas, GSPO superó a DAPO a nivel de token (75% frente a 26% de disciplina nativa en comprobaciones reservadas).

Las recompensas son cinco componentes verificables, sin jueces LLM: ejecución de tests en Docker con verificación anti-manipulación SHA-256 y crédito parcial condicionado a mejora sobre la línea base; disciplina de herramientas nativas de Hermes (penaliza `cat`, `sed`, `grep`, heredocs); validez de esquema y formato JSON de los argumentos; recuperación limpia de errores; y pulido de eficiencia condicionado a ejecución correcta (etapa 4B). El autor indica que el proceso completo de diseño, entrenamiento, depuración, auditoría y evaluación se realizó de forma autónoma por un enjambre multiagente, sin demostraciones SFT ni jueces externos.

## Capacidades

- Generación de texto y conversación multi-turno orientada a tareas de agente.
- Uso nativo y preferente de las herramientas de Hermes: `read_file`, `search_files`, `patch` y `write_file`, reservando `terminal` para tests, builds, git y comandos que requieren shell.
- Llamadas a herramientas en paralelo para lecturas y búsquedas independientes, con reducción de latencia de ida y vuelta del 21-50% según el autor.
- Recuperación de errores de tests y de herramientas sin bucles ni correcciones alucinadas.
- Concisión en tareas resueltas: reducción de tokens de salida del 25-56% en suites multiarchivo y repositorios reales de GitHub.
- Razonamiento de múltiples pasos dentro del bucle de agente (hasta 10 turnos en entrenamiento).
- Capacidades de código heredadas del modelo base (Inkling-2-Mini se describe como un modelo de código sólido).
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de mantenimiento de repositorios: el adaptador prioriza `read_file` y `search_files` para inspeccionar el árbol del proyecto y `patch` para aplicar cambios, lo que reduce comandos de shell frágiles en pipelines de CI.
- Edición de código asistida en producción: el modelo emite argumentos JSON válidos para `patch` (incluido el campo `path`), lo que disminuye fallos de integración en orquestadores de agentes.
- Refactorización multiarchivo por lotes: el batching de lecturas y búsquedas independientes reduce round-trips y acorta el tiempo total de tareas que tocan varios ficheros.
- Agente de resolución de incidencias: la componente de recuperación de errores permite diagnosticar tests fallidos y reintentar con correcciones, en lugar de repetir el mismo comando fallido.
- Ejecución de tests y builds: el modelo distingue cuándo hace falta shell real (pytest, npm, git) y cuándo no, lo que encaja en flujos de verificación automatizada.
- Control de coste en producción: la reducción de tokens de salida del 25-56% en tareas resueltas abarata el coste por tarea en despliegues con facturación por token.
- Adaptación de agentes existentes: al ser un LoRA de 33 MiB, se puede cargar en caliente sobre el base en un servidor vLLM sin reiniciar el servicio.

## Benchmarks y rendimiento

El autor no publica una tabla de benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos de rendimiento disponibles son métricas internas de entrenamiento y ablaciones:

| Metrica | Resultado reportado |
|---|---|
| Disciplina nativa de herramientas (GSPO vs DAPO) | 75% vs 26% en comprobaciones reservadas |
| Reduccion de latencia por batching paralelo | 21-50% |
| Reduccion de tokens de salida en tareas resueltas | 25-56% |
| Uso de `terminal` en operaciones de fichero (base) | mas del 80% |
| Carga en caliente del LoRA en vLLM | menos de 1 segundo |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 33,41 MiB en BF16; el requisito real lo marca el modelo base de 26,4B parámetros totales.
- Pesos fusionados publicados: 20,19 GB, aptos para vLLM o cuantizaciones personalizadas.
- VRAM estimada para inferencia en BF16: no disponible con precisión; el modelo base de 26,4B totales requiere GPUs de clase A100/H100 de 80 GB para BF16 sin cuantizar.
- GPU recomendadas: A100 80 GB o H100 para BF16; el autor menciona precisión NVFP4 nativa del base, lo que sugiere soporte en hardware Blackwell para despliegues cuantizados.
- Consumer GPU: no cabe en GPUs de consumo en BF16; la build MLX `oQ4e-mtp` está pensada para Apple Silicon.
- Despliegue: vLLM (usado en el entrenamiento con hot-swap del LoRA), PEFT para carga del adaptador, MLX para Apple Silicon. Soporte en llama.cpp, Ollama o TGI: no disponible.
- Throughput y latencia absolutos: no disponibles; solo se reportan reducciones relativas (21-50% de latencia, 25-56% de tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling Hermes Tune (este) | 26,4B total / 3,4B activos + LoRA de 17,5M | no disponible | RL puro para disciplina de herramientas en Hermes Agent | Apache 2.0 | Hugging Face (adaptador, fusionado y MLX) |
| Inkling-2-Mini (base) | 26,4B total / 3,4B activos | no disponible | Modelo de código generalista | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado en el formato de herramientas de Hermes Agent; fuera de ese entorno su ventaja conductual puede no aplicarse.
- Solo se entrenaron las capas de atención: el conocimiento de código y los sesgos del modelo base se mantienen intactos.
- Riesgo de alucinación heredado del base; la componente de recuperación de errores mitiga bucles, pero no garantiza corrección factual.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingüe.
- Longitud de contexto no disponible; conviene verificar la del modelo base antes de desplegar con historiales largos.
- Las métricas de mejora (21-50% de latencia, 25-56% de tokens) son reportadas por el autor y provienen de sus propias suites, no de benchmarks independientes.
- El proceso de entrenamiento autónomo sin jueces LLM reduce el sesgo de evaluación humana, pero también limita la validación externa de las recompensas.
- Licencia Apache 2.0 permite uso comercial; verificar igualmente la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, que no se detalla en la información disponible.
- Repositorio con 32 descargas y 1 like: ecosistema de validación muy reducido.

## Enlaces

- Adaptador LoRA: https://huggingface.co/rdsm/inkling_hermes_tune-inkling-2-mini-rl-lora
- Pesos fusionados: https://huggingface.co/rdsm/inkling_hermes_tune-inkling-2-mini-rl-merged
- Build MLX para Apple Silicon: https://huggingface.co/rdsm/inkling_hermes_tune-inkling-2-mini-rl-oQ4e-mlx
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
