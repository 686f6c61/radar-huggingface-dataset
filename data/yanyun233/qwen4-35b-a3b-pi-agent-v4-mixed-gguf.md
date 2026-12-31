# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF

## Resumen

Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF es una cuantizacion GGUF de precision mixta del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos) fusionado con adaptadores LoRA orientados a agentes, function calling y codificacion. Lo publica el usuario Yanyun233 en Hugging Face y combina en FP32, antes de cuantizar, el modelo base `ukisai/Swift-Qwen4-35B-A3B`, el LoRA `jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA` y el LoRA `AtomicChat/Qwen4-35B-A3B-Pi-LoRA`.

El modelo resuelve el problema de desplegar un MoE multimodal con capacidad de agente en hardware limitado: la cuantizacion por capas con imatrix y precision mixta permite ejecutar variantes Q4_K_M y Q6_K en `llama.cpp` o el runtime Strata, con un proyector de vision BF16 compartido (`mmproj`) y soporte de entrada imagen-texto. Incluye variantes "Standard" y "Uncensored", asi como pesos auxiliares externos (PLE-Q4/PLE-Q8_0, MTP y DFlash2) para decodificacion especulativa.

Su relevancia reciente radica en que la version v5.1-Standard incorpora una mejora selectiva de 84 tensores en los expertos compartidos sobre v5.0, con incrementos declarados por el autor en LiveCodeBench v6, HumanEval+, BFCL v3 y MMLU-Pro, manteniendo los pesos v5.0 sin modificar. El repositorio acumula mas de 140.000 descargas y se actualiza con frecuencia (ultima actualizacion: 30 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer multimodal, con expertos compartidos, MTP y DFlash2 |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible (consta ejecucion con `max_tokens=81920` en GPQA-Diamond, no la ventana nominal) |
| Tipos de cuantizacion | GGUF con precision mixta: Q4_K_M, Q4_K_L, Q6_K, IQ4_XS; PLE-Q4 y PLE-Q8_0 externos; proyector de vision BF16 (`mmproj`) |
| Idiomas soportados | zh (chino), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existen variantes MLX 4-bit para Apple Silicon y NVFP4 para NVIDIA Blackwell, segun la model card) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, con capacidad multimodal imagen-texto. Sobre el modelo base se fusionan en FP32 dos LoRA: `jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA` (revision `7b44f1f1`) y `AtomicChat/Qwen4-35B-A3B-Pi-LoRA` (capa L39, `q/v_proj`), ademas de la variante `ukisai/Swift-Qwen4-35B-A3B`, antes de aplicar la cuantizacion GGUF con matriz de importancia (imatrix).

La version v5.1-Standard aplica una actualizacion selectiva de 84 tensores en los expertos compartidos (+82,58 MiB); los 797 tensores restantes son identicos bit a bit a v5.0. Se reutilizan los pesos externos `PLE-Q4` / `PLE-Q8_0` (embeddings por capa), `MTP` (multi-token prediction) y `DFlash2`, junto con el proyector de vision `mmproj-Qwen4-35B-A3B-v5-BF16.gguf`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento y respuesta a preguntas de alta dificultad (GPQA-Diamond con modo `xhigh`).
- Generacion de codigo y resolucion de problemas de programacion competitiva (LiveCodeBench v6, HumanEval+).
- Matematicas y razonamiento numerico (MATH-200).
- Function calling y tool calling, incluyendo llamadas paralelas y `parallel_multiple` (BFCL v3).
- Soporte de agentes y razonamiento multi-paso, con adaptador de harness (`harness-adapter`) y ejecucion de bucles multironda.
- Capacidad multimodal imagen-texto con proyector de vision BF16.
- Modo de razonamiento extendido (etiquetas think) y control de esfuerzo (`effort=high`, `xhigh`, `thinking=none`).
- Capacidades multilingues limitadas a chino e ingles.
- Variante "Uncensored": el autor retira restricciones de contenido en una de las ramas de pesos.
- Decodificacion especulativa mediante MTP (114,84 tok/s declarados en ROCm con Q6_K).

## Casos de uso

- Asistente de programacion en repositorios reales: la variante v5.1-Standard Q4_K_M resuelve 4/4 tareas de codificacion multi-turno sobre repositorios reales mediante el agente Pi, segun el autor, lo que la hace apta para asistentes de IDE o CLI con acceso a ficheros y herramientas.
- Pipelines de agentes con function calling: el rendimiento de 361/400 en BFCL v3 (v5.1-Standard Q4_K_M) lo situa como candidato para orquestadores que invocan APIs externas con llamadas paralelas y multiples.
- Generacion de codigo en CI/CD: con 147/164 en HumanEval+ (v5.1-Standard Q4_K_M), puede integrarse como generador de parches o tests en pipelines automatizados, con validacion posterior via compilacion y test suite.
- Atencion al cliente y soporte tecnico en ingles o chino: el MoE de 3B activos ofrece latencia reducida (114,84 tok/s con MTP en ROCm) adecuada para conversaciones interactivas multironda.
- Analisis de documentos con imagenes: el proyector de vision BF16 permite extraer informacion de capturas, diagramas o formularios escaneados en flujos de extraccion estructurada.
- Razonamiento cientifico asistido: con 85,86% en GPQA-Diamond (Q6_K, `xhigh`), es utilizable para triaje de preguntas tecnicas de fisica, quimica y biologia en herramientas internas de investigacion.
- Evaluacion de modelos y red-teaming: la variante Uncensored, sin las restricciones de contenido de la rama Standard, sirve para estudiar comportamientos de modelos y probar robustez de filtros en entornos controlados.
- Despliegue en portatiles Apple Silicon: la existencia de variantes MLX 4-bit permite ejecutar el modelo en equipos sin GPU dedicada NVIDIA.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y la model card (no verificados de forma independiente):

| Benchmark | Dataset / configuracion | Variante | Metrica | Valor |
|---|---|---|---|---|
| LiveCodeBench v6 | 175, effort=high | v5.0-Standard Q6_K | pass@1 | 53,14 |
| LiveCodeBench v6 | 175, effort=high | v5.0-Uncensored Q4_K_M | pass@1 | 50,86 |
| GPQA-Diamond | 198, xhigh, max_tokens=81920, seed=42 | v5.0-Standard Q6_K | accuracy | 85,86 |
| GPQA-Diamond | 198, xhigh, max_tokens=81920, seed=42 | v5.0-Uncensored Q4_K_M | accuracy | 85,35 |
| C-Eval | 260, 52 asignaturas ZH | v5.0-Standard Q4_K_M | accuracy | 94,23 |
| MATH-200 | Q4_K_M | v5.0-Standard Q4_K_M | accuracy | 80,50 |
| BFCL v3 | 400, parallel + parallel_multiple | v5.0-Uncensored Q4_K_L / Q6_K | accuracy | 91,50 |
| BFCL v3 | 400, parallel + parallel_multiple | v5.0-Standard IQ4_XS | accuracy | 90,50 |
| IFEval | 541 prompts, strict, thinking=none | v5.0-Uncensored Q4_K_M | prompt strict | 80,96 |
| IFEval | 541 prompts, strict, thinking=none | v5.0-Standard Q6_K | prompt strict | 78,00 |
| HumanEval+ | 164, EvalPlus | v5.0-Standard Q6_K / Q4_K_L y Uncensored Q4_K_M / Q4_K_L | pass@1 | 88,40 |

Comparativa interna v5.1-Standard frente a v5.0-Standard en AMD ROCm con Q6_K, segun la model card: LiveCodeBench v6 81 a 89 (+8), HumanEval+ 143 a 148 (+5), BFCL v3 358 a 363 (+5), When2Call 268 a 271 (+3), Decision128 127 a 128, MMLU-Pro 224 a 228 (+4), bucles multilingues de 3 rondas de 4 a 0, y MTP 114,84 tok/s. La contrapartida declarada es IFEval estricto 422/541 (78,00%) frente a 436/541 (80,59%) de v5.0-Standard (-14), principalmente en restricciones de longitud minima y recuento de palabras clave.

No hay comparativa publicada frente a modelos externos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- Tamanos de fichero indicados por el autor: v5.1-Standard Q4_K_M = 19,64 GB, mas PLE-Q4 = 11,52 GB (la VRAM necesaria no esta publicada de forma explicita). Los pesos efectivos dependen del backend: llama.cpp/Strata cargan los ficheros designados; el modelo base de 35B ocupa mucho mas espacio en disco que los 19,64 GB del Q4_K_M, por lo que la VRAM estimada no puede inferirse de forma fiable sin medicion; no disponible.
- GPU recomendadas: no disponibles en la informacion. El autor reporta pruebas en AMD ROCm (Q6_K, 114,84 tok/s con MTP) y publica variantes para NVIDIA Blackwell NVFP4 (proyecto `jesdga95/basalt`) y Apple Silicon MLX 4-bit.
- Encaje en GPU de consumo: no disponible (el fichero Q4_K_M de 19,64 GB mas PLE-Q4 de 11,52 GB supera en disco la capacidad de 24 GB de una RTX 4090; no hay datos de offloading publicados).
- Despliegue: `llama.cpp` y runtime Strata (GGUF), `mlx-lm` / OXIL (Apple Silicon MLX 4-bit), `jesdga95/basalt` (NVFP4, NVIDIA Blackwell).
- Latencia y throughput: 114,84 tok/s con MTP en ROCm con Q6_K segun el autor; resto no disponible.

## Comparativa con modelos similares

No se proporcionan datos de otros modelos en la informacion disponible. La unica comparativa publicada es interna, entre versiones del propio modelo:

| Version | Variante | LiveCodeBench v6 (ROCm, Q6_K) | HumanEval+ | BFCL v3 | IFEval estricto |
|---|---|---|---|---|---|
| v5.0-Standard | Q6_K | 81 | 143/164 | 358/400 | 436/541 (80,59%) |
| v5.1-Standard | Q6_K | 89 | 148/164 | 363/400 | 422/541 (78,00%) |
| v5.1-Standard | Q4_K_M | no disponible | 147/164 | 361/400 | no disponible |
| v5.0-Standard | Q4_K_M | no disponible | no disponible (3/4 Pi multi-turno) | no disponible | no disponible |

## Limitaciones y advertencias

- Benchmarks no verificados: todos los resultados son declarados por el autor (`verified: false`), sin reproduccion independiente ni publicacion de logs por pregunta (en GPQA solo se publica el resumen agregado).
- Idiomas limitados a chino e ingles: el rendimiento en castellano u otras lenguas no esta medido y la model card menciona fugas de ingles ("EN leakage") en pruebas en chino de AGENTS.md, mitigadas en v5.1.
- Riesgo de alucinacion inherente a modelos de 3B parametros activos, especialmente en contextos muy largos; el autor ejecuto pruebas con `max_tokens=81920` y 4 preguntas truncadas en GPQA-Diamond.
- Regresion de instrucciones estrictas: v5.1-Standard pierde 14 puntos en IFEval (541 prompts) frente a v5.0-Standard, sobre todo en restricciones de longitud minima y recuento de palabras clave.
- Variante Uncensored: elimina restricciones de contenido; no es adecuada para productos orientados al publico sin filtros adicionales y puede requerir revision de cumplimiento normativo.
- Requisitos de pesos externos: los ficheros PLE-Q4/PLE-Q8_0, MTP, DFlash2 y `mmproj` se enlazan fuera del repositorio de 643,4 GB; una descarga incompleta rompe la ejecucion.
- Licencia Apache 2.0 sobre el modelo base, pero los LoRA de terceros y los modelos base intermedios (`ukisai/Swift-Qwen4-35B-A3B`, `AtomicChat`, `jamesarslan`) deben revisarse por separado antes de uso comercial.
- Proyecto no oficialmente vertido (comunidad): el autor es un usuario individual, sin soporte empresarial ni garantias de mantenimiento; las revisiones cambian con frecuencia (v4, v5.0, v5.1).
- No hay informacion publicada sobre sesgos, datos de entrenamiento ni proceso de alineacion/seguridad del modelo base.

## Enlaces

- Hugging Face (este repositorio GGUF): https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF
- Repositorio v5 GGUF (variantes v5.0/v5.1 Standard): https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Mixed-GGUF
- Qwen4-35B-A3B (modelo base): https://huggingface.co/Qwen/Qwen4-35B-A3B
- ukisai/Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- AtomicChat/Qwen4-35B-A3B-Pi-LoRA: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA
- Pesos PLE-Q4 externos (runtime Strata): https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Repositorio GitHub del autor (informe V51 y checksums): https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Runtime NVFP4 para NVIDIA Blackwell: proyecto `jesdga95/basalt` (referenciado en la model card, sin URL directa disponible)
- Documentacion de benchmarks: LiveCodeBench (`livecodebench/code_generation_lite`), GPQA (`Idavidrein/gpqa`), C-Eval (`ceval/ceval-exam`), MATH-500 (`HuggingFaceH4/MATH-500`), BFCL v3 (`gorilla-llm/Berkeley-Function-Calling-Leaderboard`), IFEval (`google/IFEval`), HumanEval+ (`evalplus/humanevalplus`)
