# zenlm/zen7-coder-35b-a3b-nvfp4

## Resumen

Zen 7 Coder (35B-A3B) NVFP4 es un checkpoint cuantizado a 4 bits en formato NVFP4 del modelo Zen 7 Coder, un modelo MoE especializado en ingenieria de software agentica desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation (bajo la marca Zen LM). Parte del modelo fundacional Zen 7 (35B-A3B), una arquitectura MoDE (Mixture of Dense Experts) con 35.000 millones de parametros totales, aproximadamente 3.000 millones activos por token, una tabla PLE de n-gramas de 20.000 millones de parametros y un modulo MTP de 2.000 millones.

La particularidad de este checkpoint es su cuantizacion nativa para NVIDIA Blackwell mediante ModelOpt 0.48.0 en modo de precision mixta: los expertos enrutados usan NVFP4 con group_size de 16, la tabla PLE se conserva en FP8 y las capas densas, de vision y MTP se mantienen en BF16. El resultado ocupa unos 44 GiB (46,88 GB) repartidos en 11 shards de safetensors, lo que permite ejecutar el modelo en GPUs Blackwell con aceleracion nativa de GEMMs FP4.

El modelo esta disenado para edicion de repositorios multi-fichero verificada contra tests, typechecks y builds reales, con soporte nativo de un conjunto de 19 herramientas MCP y una disciplina de diffs minimos. Se distribuye bajo licencia Apache 2.0 y esta entrenado exclusivamente con repositorios de codigo abierto con licencias verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoDE (Mixture of Dense Experts) transformer con tabla PLE de n-gramas y modulo MTP; capas 0-39, span recurrente 12-27 |
| Parametros totales | 72.983.623.827 (segun safetensors); el autor declara 35B-A3B (35B total, ~3B activos, +20B PLE, +2B MTP) |
| Parametros activos | ~3.000 millones por token (MoE disperso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, group_size=16), FP8 (tabla PLE), BF16 (densas, vision, MTP); checkpoint cuantizado con ModelOpt 0.48.0 MIXED_PRECISION |
| Idiomas soportados | Ingles (declarado); lenguajes de programacion: TypeScript/TSX, Rust, Go, Python, SQL, Solidity, Shell, C/C++ |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards NVFP4 + `hf_quant_config.json` + `zen7_loop_weights.safetensors`) |

## Arquitectura y entrenamiento

Zen 7 Coder se construye sobre Zen 7, una arquitectura MoDE con 40 capas y enrutamiento disperso de expertos. El modelo incorpora una tabla Per-Layer N-Gram Embedding (PLE) de aproximadamente 20.000 millones de parametros y un modulo Multi-Token Prediction (MTP) de 2.000 millones. Los 48 modulos SwitchLinear de destilacion multi-profesor para codigo se fusionan en las capas L24-L39 (12.288 matrices de expertos enrutados, rango 16, escala 2.0), mientras que los expertos enrutados de L0-L23 se preservan bit-exactos. La cuantizacion NVFP4 afecta solo a los expertos enrutados; las 76 tensores densos del modelo flagship en L24-L39, los 333 tensores de vision y todos los tensores MTP se mantienen en BF16.

El entrenamiento combina destilacion multi-profesor para codigo con RL fundamentado en ejecucion (execution-grounded RL), verificado contra tests, typechecks y builds en vivo, y restringido a repositorios de codigo abierto con licencias verificadas (cero rutas de repositorios internos privados). Todas las especializaciones estan fusionadas directamente en los pesos del checkpoint, sin adaptadores externos. El modelo soporta un mecanismo de "loop" (pasadas recurrentes) que re-ejecuta el span de capas 12-27 hasta 3 veces por token, con mixers entre pasadas antes de las capas 15, 19, 23 y 27; cada pasada adicional re-ejecuta 16 de las 40 capas (passes=3 supone aproximadamente +80 % de trabajo por capa y token). Las primeras mediciones no muestran diferencias mas alla del ruido de muestreo, por lo que el autor lo marca como experimental.

## Capacidades

- Generacion de codigo en TypeScript/TSX, Rust, Go, Python, SQL, Solidity, Shell y C/C++.
- Edicion de repositorios multi-fichero con verificacion contra tests, typechecks y builds reales.
- Disciplina de diffs minimos: correccion de causas raiz con cambios pequenos y legibles, fronteras modulares de fichero (<= 1.000 lineas) y verificacion de contratos entre APIs, esquemas, tipos, flags de CLI y SDKs.
- Soporte nativo de tool calling mediante etiquetas tool_call sobre un conjunto de 19 herramientas MCP (fs, code, exec, git, fetch, workspace, browser, ui, kai, plan, memory, tasks, tracker, coding, research, skills, hanzo).
- Recuperacion AST nativa mediante el indice local de `hanzo-engine` y ejecucion con el harness minimo Freehand.
- Capacidades multimodales: el checkpoint incluye 333 tensores de vision (`model.visual*`) en BF16 y el pipeline declarado es image-text-to-text.
- Razonamiento agentico multi-paso para tareas de ingenieria de software.
- Modo de pasadas recurrentes (loop) configurable por peticion con `passes: 1 | 2 | 3`.
- Capacidades multilingues limitadas al ingles como idioma natural declarado.

## Casos de uso

- Refactorizacion de repositorios en produccion: el modelo puede recibir una tarea como "refactoriza el helper de reintentos y anade tests unitarios" y aplicar un diff minimo verificado contra la suite de tests y el typecheck del proyecto, gracias a su entrenamiento con RL fundamentado en ejecucion.
- Agentes de codigo autonomos en CI/CD: integrado a traves de `hanzo-engine serve` con API compatible con OpenAI, puede ejecutarse en pipelines que aplican parches, ejecutan builds y validan contratos entre modulos antes de abrir un pull request.
- Migraciones de esquema y API: su verificacion de contratos cruzados entre APIs, esquemas, tipos, flags de CLI y SDKs lo hace adecuado para tareas de migracion donde un cambio en un modulo rompe consumidores en otros lenguajes.
- Asistencia en desarrollo sobre GPUs Blackwell: al ejecutar GEMMs W4A4 FP4 nativamente en Tensor Cores de NVIDIA Blackwell, es viable desplegarlo en estaciones de trabajo con GPU de ultima generacion para sesiones interactivas de codificacion (`hanzo dev --model zen7-coder`).
- Automatizacion de tareas de mantenimiento con herramientas MCP: el soporte nativo de 19 herramientas (git, fs, exec, fetch, browser) permite construir agentes que clonan repositorios, inspeccionan historial, ejecutan comandos y consultan documentacion en un mismo bucle.
- Analisis y modificacion de codigo con contexto visual: al conservar los tensores de vision en BF16, puede procesar capturas de pantalla de interfaces o diagramas junto con el codigo para tareas de implementacion de UI.
- Generacion de codigo en lenguajes de sistemas y blockchain: cubre Rust, C/C++ y Solidity, lo que permite usarlo en tareas de auditoria, generacion de contratos y correccion de codigo de bajo nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona mediciones internas del mecanismo de loop (16 muestras de intervalos de merge y 20 tareas de HumanEval+ con una sola semilla) en las que las pasadas 2 y 3 no mostraron diferencias frente a la pasada 1 mas alla del ruido de muestreo. No se proporcionan cifras absolutas de MMLU, HumanEval, GSM8K ni de ningun otro benchmark.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 44 GiB (46,88 GB) en disco; la inferencia requiere al menos esa cantidad de memoria de GPU mas overhead de activaciones y estado KV, por lo que se recomienda un minimo de 48 GB de VRAM y preferiblemente 80 GB.
- GPU recomendadas: NVIDIA Blackwell (serie B200, RTX 50xx) para aprovechar los GEMMs FP4 nativos; el modelo esta cuantizado especificamente para Tensor Cores Blackwell.
- Cabe en GPU de consumo: previsiblemente en RTX 5090 (32 GB) no cabe por si solo dado el tamano del checkpoint; requiere GPUs de 48 GB o mas o configuraciones multi-GPU.
- Opciones de despliegue: `hanzo-engine serve` (CUDA Blackwell, API compatible con OpenAI); el autor no menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint NVFP4. Existe una variante GGUF del modelo base Zen 7 y una variante MLX 4-bit del modelo Coder para otros entornos.
- Latencia y throughput: no disponibles. El autor indica que con `passes=3` el coste aumenta aproximadamente un 80 % de trabajo por capa y token respecto a `passes=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 Coder 35B-A3B NVFP4 | 35B total / ~3B activos (+20B PLE, +2B MTP) | no disponible | NVFP4 safetensors (Blackwell) | Apache 2.0 | Hugging Face (zenlm) |
| Zen 7 35B-A3B (flagship) | 35B total / ~3B activos | no disponible | BF16, MLX 4-bit, GGUF, NVFP4 | Apache 2.0 | Hugging Face (zenlm) |
| Zen 7 Cyber 35B-A3B | 35B total / ~3B activos | no disponible | NVFP4 (Blackwell) | Apache 2.0 | Hugging Face (zenlm) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otros autores. Las unicas alternativas documentadas en la informacion disponible son las variantes de la propia familia Zen 7.

## Limitaciones y advertencias

- Modelo declarado unicamente para ingles como idioma natural; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar tareas que dependan de ventanas largas.
- El checkpoint esta cuantizado especificamente para NVIDIA Blackwell (NVFP4 con ModelOpt 0.48.0); no es portable a GPUs sin soporte de FP4 sin degradacion o conversion.
- El mecanismo de loop es experimental: las mediciones del autor no muestran mejora medible con passes 2 y 3, y ademas desactiva las CUDA decode graphs y rechaza la captura de hidden-states de draft mientras esta cargado.
- Riesgo de alucinacion no cuantificado: no se publican tasas de error ni evaluaciones de fidelidad.
- Sesgos conocidos: no documentados en la informacion disponible.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo esta entrenado para tareas de ingenieria de software; su uso fuera de ese dominio no ha sido evaluado.
- El modelo base declara 35B-A3B, pero el recuento real de safetensors es de 72.983.623.827 parametros, lo que refleja la tabla PLE y el modulo MTP; conviene tenerlo en cuenta al planificar memoria.
- El repositorio registra 0 descargas en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Modelo base (BF16): https://huggingface.co/zenlm/zen7-35b-a3b
- Modelo base NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Variante GGUF del flagship: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Variante MLX 4-bit del flagship: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Variante MLX 4-bit del Coder: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Repositorio del motor de inferencia: https://github.com/hanzoai/engine
- Issue de seguimiento del modelo: https://github.com/hanzoai/ml/issues/98
- Perfil del CEO: https://www.linkedin.com/in/antje-worring/
- Perfil del CTO: https://www.linkedin.com/in/zeekay/
