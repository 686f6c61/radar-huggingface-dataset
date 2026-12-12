# swarmagents/Qwen4-35B-A3B-Lite-GGUF

## Resumen

Qwen4-35B-A3B-Lite-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario swarmagents bajo el identificador `qwen4-lite`. Se trata de una arquitectura MoE (mezcla de expertos) en la que se preservan los 256 expertos enrutados sin poda alguna, aplicando una estrategia de precision mixta denominada Slim-OptiQ que combina calibracion imatrix con distintos tipos de cuantizacion segun la sensibilidad de cada capa. El objetivo es ofrecer una version ejecutable en hardware de consumo manteniendo una calidad cercana al modelo de referencia.

El paquete se distribuye como un unico fichero GGUF sin fragmentar, con la tabla de embeddings por capa (`per_layer_token_embd`) embebida en `Q8_0`. Esto permite que tanto Ollama como llama-server mapeen en memoria dicha tabla desde el SSD, de modo que solo los pesos activos de la red troncal permanecen en VRAM o memoria unificada. La cuantizacion resultante ocupa 36,46 GB en disco y requiere unos 16,18 GiB de pesos activos en memoria.

La relevancia de esta publicacion radica en que reduce el coste de inferencia de un MoE de gran tamano sin recurrir a la poda de expertos, un enfoque habitual en otras variantes como Slim-REAP. Segun las mediciones del autor, la variante `qwen4-lite` alcanza 39/40 en la evaluacion interna, con una tasa de coincidencia top-1 del 92,96 % frente al modelo de referencia y una penalizacion de perplejidad negativa (-0,0092), lo que sugiere una fidelidad muy alta respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 256 expertos enrutados y capa MTP (multi-token prediction) |
| Parametros totales | 56.376.690.560 (~56,4 mil millones) |
| Parametros activos | ~35B (segun el nombre del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | 65.536 tokens (valor recomendado en `num_ctx` / `-c` de la model card) |
| Tipos de cuantizacion | Mezcla: F32/BF16 (hiperconexiones y routers), Q8_0 (spine denso y embeddings por capa), Q5_K/Q4_K (capas 0-3 y 36-39), IQ3_XXS (capas 4-16 y 23-35), IQ3_XXS/IQ2_S (capas 17-22), IQ3_S (expertos MTP de blk.40) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico, sin sharding, solo texto) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de transformer con mezcla de expertos (MoE) que enruta cada token a un subconjunto de los 256 expertos disponibles. La variante publicada por swarmagents no modifica la arquitectura ni reentrena el modelo: se limita a aplicar una cuantizacion post-entrenamiento de precision mixta sobre los pesos originales. La estrategia Slim-OptiQ asigna tipos de cuantizacion mas agresivos (IQ2_S, IQ3_XXS) a las capas internas y tipos mas conservadores (Q5_K, Q4_K, Q8_0, BF16) a las capas de frontera (0-3 y 36-39), a los routers y a las hiperconexiones, que son mas sensibles a la perdida de precision.

La calibracion se realiza mediante imatrix con un conjunto de calibracion equilibrado de 512 muestras, cuyo hash SHA-256 se incluye en el bundle de reproducibilidad (`calib_qwen4_balanced_512.sha256`). El autor indica que no se ha practicado poda de expertos (los 256 se conservan), a diferencia de otras variantes como `qwen4-bonsai` (Slim-REAP192), que reduce el numero de expertos. La model card no detalla el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original Qwen4-35B-A3B y no se reproducen en esta ficha por no estar disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno, con soporte para contextos de hasta 65.536 tokens.
- Generacion de codigo y tareas de programacion, evaluado en la categoria "Coding" de la tabla de benchmarks interna (9/10 en la variante lite).
- Uso de herramientas y function calling (categoria "Tools": 10/10).
- Razonamiento matematico (categoria "Math": 10/10).
- Razonamiento sobre contexto largo y conocimiento (categoria "LongCtx/Know": 10/10).
- Capacidad de decodificacion especulativa mediante la capa MTP (multi-token prediction) integrada en el modelo, que puede activarse con `--spec-type draft-mtp`.
- Integracion con agentes de codigo como Claude Code y OpenCode a traves de Ollama (`ollama launch claude`, `ollama launch opencode`).
- Modelo solo texto: no se declaran capacidades de vision ni audio.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en flujos de Claude Code u OpenCode mediante `ollama launch`, aprovechando la capa MTP para decodificacion especulativa y reduciendo la latencia en tareas de autocompletado y refactorizacion.
- Atencion al cliente automatizada: con 65.536 tokens de contexto, puede mantener conversaciones multi-turno largas con historial extenso y documentacion de soporte inyectada, manteniendo coherencia a lo largo de la sesion.
- Razonamiento sobre documentos largos: analisis de contratos, informes o bases de codigo que requieran superar decenas de miles de tokens, gracias a la ventana de contexto extendida y a la preservacion de la calidad en la categoria LongCtx/Know (10/10).
- Agentes autonomos con tool calling: el modelo obtiene 10/10 en la categoria de herramientas, por lo que es adecuado para pipelines de agentes que encadenan llamadas a APIs, ejecucion de comandos y razonamiento multi-paso.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests o explicacion de errores, siempre que se valide la salida antes de aplicarla.
- Despliegue en estaciones de trabajo con GPU de consumo: al requerir unos 16,18 GiB de pesos activos en memoria, es viable en equipos con 24 GB de VRAM (RTX 4090, RTX 3090) o en Mac con memoria unificada suficiente, usando llama.cpp u Ollama.
- Prototipado e investigacion: la licencia Apache 2.0 y el formato GGUF unico facilitan la experimentacion y la comparacion con otras variantes de cuantizacion del mismo modelo base.

## Benchmarks y rendimiento

Los datos proceden del `EVAL_REPORT.md` citado en la model card. Las metricas Mean KLD, Top-1 Match y PPL Delta se miden sobre 25 fragmentos reservados frente a `qwen4-pro` (referencia de 20,50 GiB).

| Variante | Pesos activos | GGUF total (SSD) | RAM/RSS medida | Decode / Prefill (tok/s) | Mean KLD | Top-1 Match | PPL Delta | Coding | Tools | Math | LongCtx/Know | Total |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `qwen4-pro` (ref) | 20,50 GiB | 40,78 GiB | 20,36 GiB | 57,9 / 771,0 | 0,00000 | 100,00 % | +0,0000 | 10/10 | 10/10 | 10/10 | 10/10 | 40/40 (100,0 %) |
| `qwen4-bonsai` | 16,16 GiB | 36,44 GiB | 16,86 GiB | 58,0 / 791,6 | 0,14080 | 92,66 % | +0,1525 | 9/10 | 10/10 | 10/10 | 9/10 | 38/40 (95,0 %) |
| `qwen4-lite` | 16,18 GiB | 36,46 GiB | 16,89 GiB | 60,0 / 819,5 | 0,08460 | 92,96 % | -0,0092 | 9/10 | 10/10 | 10/10 | 10/10 | 39/40 (97,5 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,18 GiB de pesos activos en memoria, segun la medicion del autor (RAM/RSS de 16,89 GiB).
- Espacio en disco: 36,46 GB para el fichero GGUF completo; se recomienda almacenarlo en SSD para que el mapeo en memoria de la tabla de embeddings por capa funcione con latencia aceptable.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB de VRAM) para mantener los pesos activos en GPU; A100 o H100 para mayor margen y throughput. En Mac con memoria unificada, el autor menciona el uso de Metal.
- Cabe en GPU de consumo: si, en tarjetas con al menos 24 GB de VRAM, siempre que la tabla de embeddings se mapee desde SSD.
- Opciones de despliegue: Ollama (version >= 0.40.21), llama.cpp (`llama-server`) y cualquier runtime compatible con GGUF. El autor proporciona `Modelfile` y `Modelfile.nomtp` para importacion local.
- Configuracion recomendada: `OLLAMA_KV_CACHE_TYPE=q8_0`, `OLLAMA_FLASH_ATTENTION=1`, `num_batch 512`, `num_ctx 65536`; en llama-server, `--lazy-mode auto -fa on --jinja -c 65536 --spec-type draft-mtp --spec-draft-n-max 2 --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0`.
- Latencia y throughput medidos: 60,0 tok/s en decodificacion y 819,5 tok/s en prefill (segun la tabla del autor, sin especificar el hardware de la prueba).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `qwen4-lite` (esta ficha) | ~56,4B totales / ~35B activos | 65.536 | Apache 2.0 | GGUF unico | 39/40 en evaluacion interna, 16,18 GiB activos |
| `qwen4-pro` (Slim-ZeroLoss) | ~56,4B totales / ~35B activos | 65.536 (recomendado) | Apache 2.0 | GGUF | Referencia de maxima calidad, 20,50 GiB activos, 40/40 |
| `qwen4-bonsai` (Slim-REAP192) | ~56,4B totales (192 expertos tras poda) | 65.536 (recomendado) | Apache 2.0 | GGUF | Poda de expertos, 38/40, 16,16 GiB activos |
| Modelo base `Qwen/Qwen4-35B-A3B` | ~56,4B totales / ~35B activos | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar |

Las tres variantes cuantizadas comparten el mismo modelo base y la misma licencia; la diferencia principal es el equilibrio entre calidad, tamano en memoria y velocidad. `qwen4-lite` ofrece el mejor compromiso segun los datos del autor: menor KLD que `qwen4-bonsai`, mejor puntuacion total (39/40 frente a 38/40) y mayor throughput de decodificacion (60,0 frente a 58,0 tok/s).

## Limitaciones y advertencias

- Modelo solo texto: no se declaran capacidades multimodales (vision, audio).
- Los benchmarks presentados son internos del autor (evaluacion de 40 items en cuatro categorias) y no equivalen a benchmarks estandar como MMLU o HumanEval; deben interpretarse con cautela.
- No se especifica el hardware utilizado para las mediciones de latencia y throughput, por lo que los valores de tok/s pueden no ser reproducibles en otros equipos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la model card.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se confirma el soporte multilingue mas alla de lo que herede del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado para confirmar que mantiene la misma licencia y condiciones.
- El rendimiento depende de que la tabla de embeddings se mapee desde SSD; en sistemas sin SSD rapido o con poca memoria unificada, la latencia puede degradarse.
- La decodificacion especulativa MTP anade sobrecarga de memoria; el autor recomienda `Modelfile.nomtp` para ejecuciones con RAM ajustada o contextos muy largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/swarmagents/Qwen4-35B-A3B-Lite-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ollama (runtime recomendado): https://ollama.com
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Claude Code: https://docs.anthropic.com/en/docs/claude-code
- OpenCode: https://opencode.ai
