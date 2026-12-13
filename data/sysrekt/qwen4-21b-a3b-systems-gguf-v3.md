# sysrekt/Qwen4-21B-A3B-Systems-GGUF-v3

## Resumen

Qwen4-21B-A3B-Systems-GGUF-v3 es una compilacion (build) derivada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario sysrekt en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una version podada y especializada orientada a tareas de programacion de sistemas y uso agentico, distribuida en formato GGUF cuantizado para inferencia hibrida entre GPU y CPU. El autor la presenta como una build verificada contra llama.cpp b13034, pensada para ejecutarse en un equipo con 8 GB de VRAM y 64 GB de DDR5.

La build aplica tecnicas de poda de expertos enrutados (REAP), cuantizacion mixta y un proceso de ajuste que el autor denomina "thought surgery" junto con SimPO y RL verificable anti-bucle. El resultado es un modelo de aproximadamente 23.020 millones de parametros totales (segun los safetensors del repo), con 128 expertos enrutados y top-8 mas un experto compartido, y un vocabulario de 137.728 tokens orientado a ingles y dominios de sistemas.

Es relevante para desarrolladores que necesitan desplegar un modelo de codigo y razonamiento agentico en hardware de consumo, ya que el artefacto Q4_K ocupa unos 14,1 GB decimales y el autor reporta un uso de VRAM de aproximadamente 3,71 GiB para el tronco denso con cache KV q8_0 a 65.536 tokens. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con MoE y Gated DeltaNet (SSM) segun la model card; tronco denso mas 41 bloques MoE |
| Parametros totales | 23.020.046.208 (dato real de safetensors); el nombre del modelo indica 21B y el base 35B-A3B |
| Parametros activos | A3B segun nomenclatura del base (aproximadamente 3B activos); no confirmado de forma independiente |
| Longitud de contexto | 65.536 tokens (configuracion de referencia del autor) |
| Tipos de cuantizacion | Q4_K (expertos enrutados), Q8_0 (tronco denso y cache KV), IQ4_NL (PLE de capa 2), BF16 (compuertas ssm_beta_alpha) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto principal); el repo tambien incluye safetensors |

## Arquitectura y entrenamiento

La model card describe una arquitectura hibrida que combina un tronco denso cuantizado en Q8_0 con 41 bloques MoE cuyos expertos enrutados se cuantizan en Q4_K homogeneo. Incorpora compuertas Gated DeltaNet de escritura y decaimiento (ssm_beta_alpha) en BF16, lo que sugiere un componente de espacio de estados (SSM) junto a la atencion. El modelo emplea 128 expertos enrutados con top-8 mas un experto compartido, y un vocabulario de 137.728 tokens orientado a ingles y sistemas.

El proceso de construccion incluye poda estratificada de expertos (REAP), una fase de "thought surgery" causal on-policy usando qwen/qwen4-max, y un ajuste con SimPO ponderado por etiquetas think con RefKL en dos iteraciones de RL verificable multi-turno anti-bucle, seguido de una sincronizacion MTP de 350 pasos. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Programacion de sistemas: la build esta especializada en tareas de codigo de bajo nivel y sistemas (systems-coding).
- Razonamiento agentico multi-paso, con soporte para reproduccion de reasoning_content en turnos activos segun la configuracion de referencia.
- Presupuesto de razonamiento configurable (reasoning_budget_tokens) y decodificacion DRY segun la documentacion citada.
- Uso en entornos de agente con prompt tipo "box-agent" en la configuracion de ejemplo.
- Capacidades multilingues: limitadas al ingles.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Asistente de programacion de sistemas en local: el modelo puede generar y revisar codigo de bajo nivel (C, Rust, scripts de sistema) ejecutandose en un equipo con 8 GB de VRAM y 64 GB de RAM, gracias a la descarga de expertos a CPU mediante override-tensor.
- Agente de automatizacion en terminal: con prompt "box-agent" y contexto de 65.536 tokens, puede gestionar sesiones multi-turno de tareas de administracion de sistemas y ejecucion de comandos.
- Integracion en pipelines de CI/CD como revisor de codigo: su especializacion en systems-coding y su formato GGUF permiten desplegarlo con llama.cpp en runners sin GPU dedicada de gama alta.
- Razonamiento con presupuesto controlado: el parametro reasoning_budget_tokens permite acotar el coste de tokens de pensamiento en tareas de diagnostico de fallos.
- Despliegue en estaciones de trabajo de desarrollo: la configuracion de referencia (gpuLayers 999 con expertos en CPU) permite servir el modelo en una sola maquina de consumo.
- Prototipado de agentes anti-bucle: el ajuste RL anti-bucle multi-turno lo hace adecuado para bucles de agente que requieren terminacion fiable.

## Benchmarks y rendimiento

La model card unicamente reporta perplejidad sobre 32 chunks para el artefacto Q4_K. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Perplejidad (32-chunk), Q4_K | 1,7274 |
| Tamano del artefacto Q4_K | 13,112 GiB (14,079 GB) |
| VRAM del tronco denso (q8_0 KV a 65.536) | aproximadamente 3,71 GiB |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,71 GiB para el tronco denso con cache KV q8_0 a 65.536 tokens; los expertos enrutados se descargan a CPU.
- Configuracion de referencia del autor: 8 GB de VRAM mas 64 GB de DDR5.
- GPU recomendadas: no especificadas; la configuracion apunta a GPUs de consumo con 8 GB de VRAM.
- Cabe en GPU de consumo: si, con descarga parcial de expertos a RAM.
- Opciones de despliegue: llama.cpp b13034 (verificado por el autor); no se confirma soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-21B-A3B-Systems-GGUF-v3 | 23,02B totales (A3B) | 65.536 | Apache 2.0 | GGUF, safetensors | Build podada y especializada en sistemas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales (A3B) | no disponible | Apache 2.0 | safetensors | Modelo base sin poda |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- Modelo derivado de un tercero (sysrekt) sobre Qwen/Qwen4-35B-A3B; no es una publicacion oficial de Qwen.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de fiabilidad.
- La build esta especializada en systems-coding, lo que puede degradar el rendimiento en tareas generales respecto al base.
- El proceso de cuantizacion mixta y poda de expertos puede introducir perdida de calidad no medida mas alla de la perplejidad reportada.
- Requiere una version concreta de llama.cpp (b13034) y opciones de override-tensor especificas; la portabilidad a otros motores no esta garantizada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sysrekt/Qwen4-21B-A3B-Systems-GGUF-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (referencia b13034): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
