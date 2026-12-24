# swolf616/vectorcompiler

## Resumen

VectorCompiler es una familia de cabezales ejecutables ligeros (del 0,30 % al 0,61 % de los parámetros del backbone) desarrollada por el usuario swolf616 que se acoplan a modelos de lenguaje abiertos congelados —Qwen3-4B, Qwen3-14B, Qwen3-8B, Llama-3.1-8B-Instruct y Gemma-4-12B-it— para emitir directamente WebAssembly ejecutable sin generar ni un solo token de código fuente. Los cabezales proyectan estados latentes del modelo base a una representación intermedia de macro-IR (de 160 o 172 tokens según versión) que se compila a Wasm, se ejecuta en Wasmtime con límite de combustible y, opcionalmente, se verifica formalmente con Z3.

Resuelve un problema concreto de los pipelines de generación de código: la imposibilidad de garantizar que la salida sea sintácticamente ejecutable y verificable. Al sustituir la decodificación autoregresiva de texto por una emisión estructurada de IR y ejecución latente, se eliminan las alucinaciones sintácticas y se obtiene procedencia auditable. El repositorio ocupa 1,5 GB e incluye checkpoints de varios backbones, gates de enrutamiento, borradores especulativos y extractores de interfaz.

Es relevante ahora porque demuestra una ruta práctica de "ejecución latente" sobre pesos congelados: consume menos memoria que el modelo base completo, funciona en Apple Silicon con MLX y en GPU con PyTorch, y publica métricas de validez y trampas (traps) en lugar de solo precisión sobre tareas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabezal ejecutable sobre backbone transformer congelado; emite Macro-IR que compila a WebAssembly |
| Parámetros totales | No disponible (tamaños de fichero: 42,01 MiB a 126,04 MiB por checkpoint) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (la IR tiene 160 o 172 tokens según versión) |
| Tipos de cuantización | No disponible para el cabezal; el backbone Qwen3-14B se usa en 4-bit en MLX; compatibilidad MLX 4-bit validada en Qwen3-4B |
| Idiomas soportados | No disponible (modelos base: Qwen3-4B, Qwen3-14B, Qwen3-8B, Meta-Llama-3.1-8B-Instruct, Gemma-4-12B-it) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `vectorcompiler`, con backends `mlx` y `torch`) |

## Arquitectura y entrenamiento

VectorCompiler no entrena un LLM nuevo: añade cabezales ligeros que consumen las representaciones ocultas de un modelo congelado. Según la model card, los cabezales representan entre el 0,30 % y el 0,61 % de los parámetros del backbone y operan sobre un subconjunto de capas (por ejemplo, `18/36L` en Qwen3-4B y Qwen3-8B, `20/40L` en Qwen3-14B, `24/32L` en Llama-3.1-8B-Instruct y `40/48L` en Gemma-4-12B-it). La salida no es texto sino una secuencia de Macro-IR de 160 o 172 tokens que se traduce a instrucciones WebAssembly, se ejecuta en un sandbox Wasmtime con límite de combustible y, de forma opcional, se somete a pruebas de contrato con Z3.

El ecosistema incluye componentes auxiliares de un solo paso: gates de enrutamiento en FP32 y en ternario de 1,58 bits, un extractor de firmas y variables locales, borradores especulativos (un drafter Rust para IR de 160 tokens con 89,8 % de aceptación y 1,66× de aceleración, y un drafter DFlash de bloques paralelos con B=8 que alcanza 2,286×), un outliner de DAG por frentes de onda, un cabezal de reparación con 3.201 parámetros y un proyector de lectura de vocabulario completo. La model card menciona ajuste supervisado (SFT) en los checkpoints de Llama y Gemma, pero no detalla volumen de datos ni composición del dataset de entrenamiento, y no se menciona uso de RLHF o DPO.

## Capacidades

- Generación de programas WebAssembly verificables sin emitir tokens de código fuente (0 tokens emitidos de código fuente).
- Ejecución en sandbox Wasmtime con límite de combustible y detección de trampas.
- Verificación formal opcional de contratos mediante Z3.
- Extracción de firma, locales y memoria de la función objetivo (mem 99,8 %, locs 95,0 %, sig 98,3 %, fmt 100 % en el extractor de Qwen3-14B).
- Enrutamiento bidireccional con gates: 1.320/1.320 casos enrutados o en bypass.
- Decodificación especulativa con dos drafters distintos (Rust secuencial y DFlash paralelo por bloques).
- Reparación en bucle cerrado de salidas erróneas mediante un cabezal de 3.201 parámetros.
- Lectura exacta de resultados con proyector de vocabulario completo (30/30 exactos).
- Soporte de backend `torch` y `mlx`, con verificación SHA-256 y procedencia en tiempo de ejecución (`RuntimeProvenance`).
- No disponible: visión, audio, tool calling, agentes multi-paso o multilingüismo documentado.

## Casos de uso

- Generación de microkernels verificados: el modelo emite Wasm directamente y la comprobación con Z3 permite validar contratos de entrada/salida antes de desplegar; útil en entornos donde no se acepta código generado no probado.
- Pipelines de streaming ETL: la categoría `streaming_etl_slices` es la de mejor rendimiento en RealWorldBench_v2 (8/10), encaja en transformaciones de datos por bloques ejecutadas en Wasmtime con límites de recursos.
- Aritmética financiera de punto fijo: cubre la categoría `financial_fixed_point` con garantías de verificación formal, reduciendo el riesgo de errores de redondeo silenciosos.
- Sumideros de código y hashes: la categoría `checksum_hash_codec` (2/10) apunta a funciones puras de procesado de bytes que pueden desplegarse como módulos Wasm aislados.
- Agentes de política con restricciones duras: la categoría `policy_agent_microkernels` (3/10) sugiere reglas de decisión verificadas dentro de un sandbox con combustible limitado.
- Evaluación de modelos como emisores de IR: el banco `eval_296` y `val_1206` y la salida de 296/296 válidos permiten usar el cabezal como sonda del estado latente del backbone en tareas de compilación.
- Inferencia en Apple Silicon: el stack unificado `H_20` con MLX 4-bit alcanza 457,33 ms p50 en `pilot_120` con 96/100 de respuesta correcta, lo que lo hace viable en portátiles sin GPU dedicada.
- Aceleración de compilación en servidor: el drafter DFlash con B=8 reduce el tiempo a 80,57 ms (2,286× sobre greedy), adecuado para servicios de baja latencia.

## Benchmarks y rendimiento

| Checkpoint | Backbone | Tamaño | eval_296 (greedy) | val_1206 | RealWorldBench_v2 |
|---|---|---|---|---|---|
| qwen3_4b_exec_v5_ir172.safetensors | Qwen3-4B (18/36L) | 64,78 MiB | 208/296 (70,27 %) | 1.121/1.206 (92,95 %) | 8/40 (20,0 %) |
| qwen3_14b_exec_v5_ir172.safetensors | Qwen3-14B (20/40L) | 126,04 MiB | 204/296 (68,92 %) | 1.091/1.206 (90,46 %) | 15/40 (37,5 %) |

| Checkpoint | Backbone | Tamaño | eval_296 (G/F) | Sealed 1.000 (estricto/exacto) | RealWorldBench_v1 | CUDA p50 |
|---|---|---|---|---|---|---|
| qwen3_14b_exec_ir160.safetensors | Qwen3-14B | 125,81 MiB | 196/218 | 483/583 (0 traps) | 8/40 (20,0 %) | 238,84 ms |
| qwen3_4b_exec_ir160.safetensors | Qwen3-4B | 64,67 MiB | 200/225 | 477/550 (0 traps) | 9/40 bf16, 7/40 MLX 4-bit | 205,22 ms |
| qwen3_8b_exec_ir160.safetensors | Qwen3-8B | 85,90 MiB | 183/213 | 457/546 (0 traps) | no disponible | 252,68 ms |
| llama31_8b_v19_sft.safetensors | Llama-3.1-8B-Instruct | 42,01 MiB | 146/176 | no disponible | no disponible | no disponible |
| gemma4_12b_exec_sft.safetensors | Gemma-4-12B-it | 43,61 MiB | no disponible | no disponible | no disponible | no disponible |

Desglose de `Qwen3-4B v5 eval_296` (208/296 greedy, 296/296 válidos): plb_40 37/40, order_20 20/20, slice_16 11/16, comp_20 20/20, algo_160 94/160 (107/160 con `bo8`, p=0,000244), external_transfer_40 26/40. El desglose de `Qwen3-14B v5 RealWorldBench_v2` (15/40, 40/40 válidos) es: streaming_etl_slices 8/10, policy_agent_microkernels 3/10, checksum_hash_codec 2/10, financial_fixed_point 2/10. En el baseline OOD `confirmation_v2` de 12 tareas sin solapamiento, todos los checkpoints v5 probados puntúan entre 0 y 2 sobre 12, con 0 aceptaciones incorrectas; `14B v9.4` obtiene 0/12.

Métricas adicionales del stack `Qwen3-14B-4bit` unificado `H_20` en MLX local (`pilot_120`): 96/100 correctas, 94/100 estrictas, 100/100 enrutadas, 20/20 bypass con diferencia 0,0, 0 rescates, 0 trampas y 457,33 ms p50 (237,65 ms con serialización directa). No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaños, los cabezales van de 42 MiB a 126 MiB, más la memoria del backbone congelado (Qwen3-4B, Qwen3-8B, Qwen3-14B, Llama-3.1-8B o Gemma-4-12B) en bf16 o 4-bit.
- GPU recomendadas: no disponible; la documentación reporta medidas en CUDA p50 de 205 a 253 ms para los checkpoints `ir160` y un stack `Qwen3-14B-4bit` en Apple Silicon con MLX.
- Compatibilidad con GPU de consumo: validada indirectamente con MLX 4-bit en Apple Silicon (Qwen3-4B y Qwen3-14B 4-bit); no se especifica qué RTX soporta el stack.
- Despliegue: backend `torch` y backend `mlx` vía `vectorcompiler.AutoExecutableModel`; ejecución Wasm en Wasmtime; soporte de verificación con Z3.
- Latencia y throughput: 205,22 ms p50 en CUDA para Qwen3-4B ir160; 238,84 ms p50 para Qwen3-14B ir160; 252,68 ms p50 para Qwen3-8B ir160; drafter Rust 1,66× con 89,8 % de aceptación; drafter DFlash 2,286× con 80,57 ms y 1,98 rondas; gate ternario en 0,682 ms frente a 0,062 ms del gate FP32.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| VectorCompiler Qwen3-14B v5 | Cabezal sobre LLM congelado que emite Wasm | 126,04 MiB de cabezal | Apache 2.0 | HF `swolf616/vectorcompiler` | 204/296 eval_296, 15/40 RealWorldBench_v2 |
| VectorCompiler Qwen3-4B v5 | Cabezal sobre LLM congelado que emite Wasm | 64,78 MiB de cabezal | Apache 2.0 | HF `swolf616/vectorcompiler` | 208/296 eval_296, 8/40 RealWorldBench_v2 |
| Modelos de generación de código convencionales | LLM autoregresivo | No disponible | Según backbone | No disponible | No disponible |
| Compiladores neurales de IR a Wasm | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada alternativas directamente comparables en la misma categoría de emisión latente de WebAssembly.

## Limitaciones y advertencias

- Rendimiento bajo en tareas fuera de distribución: entre 0 y 2 aciertos sobre 12 en `confirmation_v2` OOD, y 0/12 en `Qwen3-14B v9.4`; el modelo no generaliza de forma fiable a problemas nuevos.
- `RealWorldBench_v2` solo alcanza 15/40 (37,5 %) en el mejor checkpoint, con categorías como `checksum_hash_codec` y `financial_fixed_point` en 2/10.
- El repositorio tiene 0 descargas y 0 likes, creado el 2026-12-20 y actualizado el 2026-12-23; no hay evidencia de uso en producción ni validación externa.
- Idiomas soportados no disponibles; la salida es WebAssembly, no texto conversacional.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos, pero el autor no documenta garantías de idoneidad ni soporte.
- La model card indica que `gemma4_12b_exec_sft.safetensors` es experimental y no publica métricas; no debe considerarse para producción.
- La verificación con Z3 es opcional y debe habilitarse explícitamente; sin ella, la ejecución en Wasmtime se limita al control de combustible y detección de trampas.
- Depende de revisiones fijadas y de comprobación SHA-256 del checkpoint promovido (`f3c662e9e21c157257a9d88f5ee5a39336a7295e`); cambios en los backbones pueden invalidar los cabezales.
- Existen dos modelos base con dependencias de runtime distintas (`mlx` y `torch`) y el ejemplo de `AutoExecutableModel` exige `require_neural_head=True` para asegurar la carga del cabezal, por lo que una configuración incorrecta puede degradar silenciosamente los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swolf616/vectorcompiler
- GitHub: https://github.com/Alphabetsoup16/VectorComplier
- PyPI: https://pypi.org/project/vectorcompiler/
- Dataset de benchmarks: https://huggingface.co/datasets/swolf616/executable-bench-296
- Demo con ejemplos preparados: https://huggingface.co/spaces/swolf616/vectorcompiler-demo
- Backbones referenciados: https://huggingface.co/Qwen/Qwen3-4B, https://huggingface.co/Qwen/Qwen3-14B, https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct, https://huggingface.co/google/gemma-4-12B-it
