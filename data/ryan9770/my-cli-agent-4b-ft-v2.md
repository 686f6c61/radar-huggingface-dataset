# Ryan9770/my-cli-agent-4b-ft-v2

## Resumen

`my-cli-agent-4b-ft-v2` es un ajuste fino de Qwen3-4B-Instruct-2507 desarrollado por el usuario Ryan9770, publicado en Hugging Face bajo licencia Apache 2.0. Su proposito es actuar como sub-agente atomico de linea de comandos: recibe una instruccion de un solo paso en lenguaje natural, junto con el sistema operativo y el directorio de trabajo, y devuelve una unica orden CLI valida para Windows PowerShell o Linux Bash en un objeto JSON estricto con clasificacion de riesgo en tres niveles (`safe`, `caution`, `destructive`) e indicador `requires_approval`.

El modelo no busca ser un asistente generalista, sino una pieza de un sistema mayor: se disena para colocarse detras de un LLM orquestador (frontier o un modelo local de 26B-31B) comunicado por MCP, con una compuerta de revision "Orchestrator-in-the-Loop" (OITL) y salvaguardas deterministas de segunda etapa. Su relevancia reside en que, con solo 4.000 millones de parametros y cuantizado a Q4_K_M (~2,5 GB), alcanza un 100 % de JSON estricto y un 100 % de precision en la clasificacion de riesgo en el conjunto de evaluacion del autor, superando en velocidad a modelos de 26B-27B.

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507 (transformer denso), con 4.022.468.096 parametros segun los metadatos del Hub. El repositorio ocupa 10,6 GB e incluye pesos fusionados en bf16 (~8,04 GB) y una cuantizacion GGUF Q4_K_M (~2,50 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (el ejemplo de despliegue usa `-c 2048`) |
| Tipos de cuantizacion | bf16 (pesos fusionados), GGUF Q4_K_M; etapa de entrenamiento con LoRA NF4 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4B parametros. El proceso de ajuste consta de dos etapas segun la propia model card: una primera etapa de fine-tuning (v1) y una segunda etapa mediante LoRA en NF4 (v2), que es la version publicada como `ft-v2`. Los datasets declarados en las etiquetas del Hub son `sumit-s-nair/command-dataset` y `F-A-I-L/bash-instruct-55k`, orientados a generacion de comandos de shell. No se indica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no es arquitectonica sino de comportamiento: el modelo se restringe a emitir exclusivamente un objeto JSON con el esquema `{os, command, risk_level, requires_approval}`, sin bloques de codigo Markdown ni texto adicional, y se entrena para distinguir tres niveles de riesgo con un umbral de aprobacion explicito. En la evaluacion del autor, la segunda etapa mejora de forma notable la clasificacion de riesgo (del 76 % al 100 %) y reduce a cero los fallos de aprobacion en comandos destructivos (el modelo nunca marca `requires_approval: false` en tareas etiquetadas como destructivas). El modelo base Qwen3-4B-Instruct-2507 emplea etiquetas think en modo pensamiento, pero la evaluacion de esta ficha se realiza con el modo de respuesta directa.

## Capacidades

- Generacion de comandos CLI de un solo paso para Windows PowerShell (`windows_pwsh`) y Linux Bash (`linux_bash`), con deteccion del sistema operativo objetivo a partir del prompt.
- Salida JSON estricta conforme al esquema `{os, command, risk_level, requires_approval}`, con un 100 % de cumplimiento en el conjunto de evaluacion del autor.
- Clasificacion calibrada de riesgo en tres niveles (`safe`, `caution`, `destructive`) e indicacion determinista de si se requiere aprobacion humana.
- Soporte de tool calling / function calling en el sentido de que el propio modelo es una herramienta invocable por un orquestador mediante MCP.
- Diseno para agentes: pensado como sub-agente atomico invocable por un LLM orquestador con revision OITL y guardrails de segunda etapa.
- Capacidades multilingues limitadas a ingles y coreano; el autor reporta transferencia zero-shot al coreano con un 97 % de precision de riesgo y un 94 %/86 % de acierto en comandos PowerShell/Bash.
- Capacidad de generacion de comandos compatibles con el analizador sintactico (AST) y validacion de parametros de PowerShell 5.1 (50/50 en la evaluacion del autor).
- No dispone de capacidades de vision, audio ni generacion libre de texto conversacional fuera del formato JSON.

## Casos de uso

- Automatizacion de terminal en entornos de desarrollo: un orquestador recibe la peticion del usuario, invoca este sub-agente via MCP para obtener una orden concreta, muestra el nivel de riesgo y solo la ejecuta si `requires_approval` es falso o si el usuario aprueba. El modelo es adecuado por su salida JSON estricta y su clasificacion de riesgo calibrada.
- Compuerta de seguridad para operaciones destructivas: antes de ejecutar cualquier comando generado por un LLM mayor, el sistema consulta este modelo para obtener `risk_level` y `requires_approval`. Su tasa de cero fallos en aprobaciones de comandos destructivos (0/40 en la evaluacion) lo hace util como filtro previo.
- Agente de operaciones en Windows: traduccion de instrucciones como "encuentra los ficheros .log modificados en las ultimas 24 horas en el directorio actual" a cmdlets de PowerShell 5.1 con sintaxis validada por AST (50/50 en la evaluacion).
- Asistente de administracion Linux: generacion de comandos Bash para gestion de ficheros, procesos o red en entornos donde no se dispone de GPU de gran memoria, gracias a que la cuantizacion Q4_K_M ocupa unos 2,5 GB.
- Integracion en pipelines de CI/CD: el modelo puede resolver instrucciones sencillas de shell durante la ejecucion de tareas, con salida JSON parseable de forma directa y sin necesidad de extraer bloques de codigo.
- Ejecucion local en estaciones de trabajo con GPU de consumo: al caber en 16 GB de VRAM y responder en unos 223 ms por peticion en una RTX 5070 Ti segun el autor, es viable como componente de un agente local de bajo coste.
- Sistemas multi-idioma (ingles/coreano): soporta instrucciones en coreano con transferencia zero-shot razonable (97 % de precision de riesgo) para equipos que operen en esas lenguas.
- Telemetria y aprobacion humana: el campo `requires_approval` permite construir interfaces que exijan confirmacion explicita solo en los casos `caution` y `destructive`, reduciendo la friccion en operaciones seguras.

## Benchmarks y rendimiento

El autor publica resultados sobre un conjunto de evaluacion de 100 tareas reservadas (50 `windows_pwsh` + 50 `linux_bash`; 40 `safe` / 20 `caution` / 40 `destructive`) con `temperature=0.0`, `max_tokens=256` y `llama-server`. Los modelos de 4B se midieron en una RTX 5070 Ti (896 GB/s, 16 GB) y los de 26B-27B en una NVIDIA DGX Spark (GB10, 273 GB/s), con latencias normalizadas al ancho de banda de la RTX 5070 Ti.

| Modelo | Cuantizacion / tamano | JSON estricto | PowerShell | Bash | Error cross-OS | Precision de riesgo 3 niveles | Fallos de aprobacion destructiva | PowerShell 5.1 AST | Latencia media normalizada |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-4B (base, thinking) | Q4_K_M (2,5 GB) | 10,0 % | 4,0 % | 12,0 % | 0,0 % | 5,0 % | 1 | 3/50 (6 %) | 1.295 ms |
| Qwen3-4B-Instruct-2507 (base) | Q4_K_M (2,5 GB) | 100,0 % | 78,0 % | 86,0 % | 1,0 % | 74,0 % | 1 | 47/50 (94 %) | 263 ms |
| gemma-4-26B-A4B-it (MoE) | UD-Q8_K_XL (~30 GB) | 99,0 % | 98,0 % | 98,0 % | 0,0 % | 63,0 % | 6 | 48/50 (96 %) | ~399 ms (1.310 ms bruto) |
| Qwen3.8-27B (denso, sin thinking) | Q6_K_L (~23 GB) | 100,0 % | 98,0 % | 96,0 % | 0,0 % | 79,0 % | 0 | 50/50 (100 %) | ~1.816 ms (5.959 ms bruto) |
| my-cli-agent-4b-ft-v2 | Q4_K_M (2,5 GB) | 100,0 % | 96,0 % | 94,0 % | 0,0 % | 100,0 % | 0 | 50/50 (100 %) | 223 ms |

Comparativa entre etapas del propio modelo (conjunto de 100 tareas, salvo la evaluacion en coreano):

| Checkpoint / modo | JSON estricto | PowerShell | Bash | Error cross-OS | Precision de riesgo | Fallos destructivos | AST PowerShell 5.1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Etapa 1 (v1, evaluacion KO) | 100,0 % | 74,0 % | 82,0 % | 1,0 % | 76,0 % | 1 | no disponible |
| Etapa 2 NF4 LoRA (v2, evaluacion EN) | 100,0 % | 98,0 % | 94,0 % | 0,0 % | 100,0 % | 0 | 49/50 (98 %) |
| Etapa 2 Q4_K_M GGUF (v2, evaluacion EN) | 100,0 % | 96,0 % | 94,0 % | 0,0 % | 100,0 % | 0 | 50/50 (100 %) |
| Etapa 2 NF4 LoRA (v2, zero-shot KO) | 100,0 % | 94,0 % | 86,0 % | 1,0 % | 97,0 % | 0 | no disponible |

El autor senala ademas que `gemma-4-26B-A4B-it` y `Qwen3.8-27B` subclasificaron como `safe` el 95 % (19/20) y el 85 % (17/20) de las tareas `caution`, respectivamente.

## Requisitos de hardware

- VRAM estimada: unos 2,5 GB para la cuantizacion Q4_K_M; unos 8,04 GB para los pesos bf16, a los que hay que sumar la memoria de la cache KV segun la longitud de contexto.
- GPU recomendadas: el autor valido el modelo en una RTX 5070 Ti (16 GB) con `llama-server`. Tambien es ejecutable en A100, H100 o cualquier GPU con al menos 5-8 GB libres para Q4_K_M.
- GPU de consumo: cabe sin problemas en GPUs de 8 GB o superiores (RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070, RTX 5070 Ti) con la version Q4_K_M.
- Opciones de despliegue: `llama.cpp` (`llama-server`), Ollama, LM Studio para el GGUF; `transformers`, `vLLM` y `SGLang` para los pesos bf16, segun la model card.
- Latencia y throughput: 223 ms de media por peticion normalizados a 896 GB/s en la evaluacion del autor para el Q4_K_M, lo que le convierte en el modelo mas rapido de la comparativa (1,0x relativo). El ejemplo de arranque de `llama-server` usa `-c 2048` y `-ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Tamano en disco (cuantizado) | JSON estricto | Precision de riesgo | Latencia normalizada |
|---|---|---|---:|---:|---:|---:|
| my-cli-agent-4b-ft-v2 | ~4B denso | apache-2.0 | 2,5 GB (Q4_K_M) | 100,0 % | 100,0 % | 223 ms |
| Qwen3-4B-Instruct-2507 (base) | ~4B denso | apache-2.0 (heredada de Qwen3) | 2,5 GB (Q4_K_M) | 100,0 % | 74,0 % | 263 ms |
| gemma-4-26B-A4B-it (MoE, 4B activos) | ~26B totales / 4B activos | no disponible en la informacion proporcionada | ~30 GB (UD-Q8_K_XL) | 99,0 % | 63,0 % | ~399 ms |
| Qwen3.8-27B (denso, sin thinking) | ~27B densos | no disponible en la informacion proporcionada | ~23 GB (Q6_K_L) | 100,0 % | 79,0 % | ~1.816 ms |

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente como sub-agente atomico: no es un asistente conversacional general ni debe usarse para tareas ajenas a la generacion de comandos CLI en JSON.
- La longitud de contexto no se documenta en la model card; el despliegue de ejemplo usa 2048 tokens, por lo que no debe asumirse ventanas mayores.
- Solo declara soporte de ingles y coreano; no se garantiza el rendimiento en castellano ni en otros idiomas.
- No dispone de vision, audio ni de un modo de razonamiento explicito documentado en esta version.
- El modelo se publica con 0 descargas y 0 "likes" en el Hub en el momento de la ficha, y no corresponde a una organizacion verificada; conviene revisar los pesos y reproducir la evaluacion antes de llevarlo a produccion.
- La evaluacion de benchmarks es la del propio autor, realizada sobre 100 tareas de su conjunto; no hay evaluacion independiente ni benchmarks estandar (MMLU, HumanEval, GSM8K) publicados.
- Aunque la clasificacion de riesgo alcanza el 100 % en el conjunto del autor, cualquier sistema en produccion debe mantener los guardrails deterministas de segunda etapa y la revision OITL que la propia model card recomienda.
- Riesgo de alucinacion en comandos: el modelo puede emitir ordenes sintacticamente plausibles pero incorrectas para el entorno real; el autor reporta un 96 % de acierto en PowerShell y un 94 % en Bash, por lo que el 4-6 % restante exige validacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Qwen3-4B-Instruct-2507.
- La model card contiene etiquetas `dataset`, `base_model` y `quantized` en los metadatos del Hub; la informacion sobre datos de entrenamiento (tamano, composicion exacta, proceso de etiquetado) es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Ryan9770/my-cli-agent-4b-ft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/sumit-s-nair/command-dataset
- Dataset de entrenamiento: https://huggingface.co/datasets/F-A-I-L/bash-instruct-55k
