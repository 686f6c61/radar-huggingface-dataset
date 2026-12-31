# swolf616/vectorcompiler

## Resumen

VectorCompiler es un conjunto de cabezales ejecutables ligeros ("execution model checkpoints") que se acoplan a LLM de pesos abiertos congelados (Qwen3-4B, Qwen3-14B, Qwen3-8B, Meta-Llama-3.1-8B-Instruct y, de forma experimental, Gemma 4 12B-it) para emitir módulos WebAssembly verificables y ejecutables sin generar tokens de código fuente. Lo desarrolla el usuario swolf616 y se publica bajo licencia Apache 2.0 con su propia librería `vectorcompiler` (también disponible en PyPI) y un repositorio en GitHub.

El problema que aborda es la generación de código directamente en un espacio latente de instrucciones (Macro-IR) en lugar de texto, de modo que la salida sea ejecutable en Wasmtime con límites de fuel computacional y, opcionalmente, demostrable con el solver de SMT Z3. Los cabezales representan entre el 0,30 % y el 0,61 % de los parámetros del backbone, por lo que el coste adicional sobre el modelo base es mínimo.

Es relevante ahora porque propone una vía distinta a la generación de código tradicional: elimina la necesidad de parsear y compilar texto generado, reduce el riesgo de código mal formado y añade verificación formal como parte del pipeline, algo poco común en modelos de código de tamaño pequeño y medio. El repositorio ocupa 1,8 GB e incluye cabezales, componentes auxiliares (gates, drafters, reparadores), un paper en preprint v7.1 y un dataset de benchmark propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal neural ligero sobre LLM transformer congelado; emite Macro-IR (v4 de 160 tokens, v5 de 172 tokens) que se traduce a WebAssembly |
| Parametros totales | No disponible como cifra unica; los cabezales ocupan entre el 0,30 % y el 0,61 % de los parametros del backbone |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Backbones en bf16 y MLX 4-bit; un gate ternario de 1,58 bits (`qwen3_14b_h20_ternary_gate.safetensors`); se menciona ejecucion en FP32 para gates |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cabezales de 12,9 KiB a 126,04 MiB); ejecucion via libreria `vectorcompiler`; salida en WebAssembly |

## Arquitectura y entrenamiento

VectorCompiler no es un modelo independiente, sino una familia de cabezales ejecutables que se conectan a capas intermedias de backbones congelados: Qwen3-4B (18 de 36 capas), Qwen3-14B (20 de 40 capas), Qwen3-8B (18 de 36 capas), Meta-Llama-3.1-8B-Instruct (24 de 32 capas) y Gemma 4 12B-it (40 de 48 capas, experimental). Los cabezales proyectan representaciones ocultas a un espacio de instrucciones intermedio denominado Macro-IR, con vocabularios de 160 (v4) y 172 (v5) tokens, que posteriormente se materializa como módulo WebAssembly sin que el modelo emita tokens de texto fuente (0 tokens de código fuente generados). La ejecución se realiza en Wasmtime con límites de fuel, y la verificación de contratos es opcional mediante Z3.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Sí se documentan componentes auxiliares entrenados con objetivos específicos: gates de enrutamiento FP32 y ternario (1.320/1.320 rutas correctas), un extractor de firmas y variables locales (99,8 % memoria, 95,0 % locals, 98,3 % firma, 100 % formato), un drafter especulativo en Rust (89,8 % de aceptación, 1,66× de aceleración), un drafter paralelo DFlash de 4 capas con bloque B=8 (2,286× frente a greedy, 1,98 rondas), un outliner de DAG aprendido (95,83 % de precisión binaria), un cabezal de reparación `z_obs` de 3.201 parámetros (11 rescates en `pilot_120`) y proyectores de vocabulario completo para lectura de resultados (30/30 exactos en el caso de 14B). También se menciona una decodificación especulativa y un modo de parada temprana por "bo8" que eleva `algo_160` de 94/160 a 107/160 con p=0,000244.

## Capacidades

- Generación de módulos WebAssembly ejecutables directamente, sin pasar por texto de código fuente.
- Ejecución en Wasmtime con presupuesto de fuel, lo que acota el coste computacional de cada salida.
- Verificación formal de contratos mediante Z3 como paso opcional del pipeline.
- Enrutamiento con gate auxiliar: 1.320/1.320 decisiones de ruta o bypass verificadas, con latencia de 0,062 ms (FP32) o 0,682 ms (ternario).
- Extracción automática de firma, variables locales y formato de interfaz de la función objetivo.
- Decodificación especulativa con dos drafters entrenados (Rust y DFlash de bloque paralelo) que aceleran la generación entre 1,66× y 2,286×.
- Reparación en bucle cerrado mediante un cabezal `z_obs` de 3.201 parámetros que recupera ejecuciones fallidas.
- Lectura exacta de resultados mediante proyectores de vocabulario completo (30/30 en Qwen3-14B, 20/20 en Qwen3-4B).
- Planificación de grafos DAG mediante un outliner aprendido (95,83 % de precisión binaria en validación).
- Operaciones cubiertas por los benchmarks: slices y streaming ETL, ordenación, comparaciones, algoritmos, transferencias externas, microkernels de agentes de política, codecs y hashes de checksum, aritmética de punto fijo financiera.

## Casos de uso

- Generación segura de filtros y transformaciones de datos en pipelines WebAssembly sandbox: el modelo emite un módulo Wasm ejecutable en Wasmtime con fuel acotado, de modo que un filtro malicioso o defectuoso no puede consumir recursos ilimitados ni acceder a la red.
- Orquestación de agentes con microkernels de política: los checkpoints de Qwen3-14B v9.4 obtienen 3/10 en `policy_agent_microkernels`, lo que permite generar kernels pequeños de decisión ejecutables y auditables dentro de un bucle de agente.
- Streaming ETL y procesamiento de slices: el Qwen3-14B v9.4 logra 8/10 en `streaming_etl_slices`, útil para generar operaciones de troceado y agregado sobre flujos de datos en entornos de borde.
- Verificación formal de contratos en entornos críticos: la integración con Z3 permite demostrar precondiciones y postcondiciones de funciones generadas, aplicable a código de infraestructura donde se exige corrección antes de desplegar.
- Codecs y funciones de checksum/hash: 2/10 en `checksum_hash_codec`; encaja en tareas de integridad donde el módulo generado debe ejecutarse en un runtime aislado y sin dependencias del sistema.
- Aritmética de punto fijo para dominios financieros: 2/10 en `financial_fixed_point`; la salida determinista en Wasm evita diferencias de redondeo entre plataformas.
- Aceleración de inferencia en Apple Silicon: el stack local MLX con `Qwen3-14B-4bit` reporta 96/100 de respuestas y 94/100 estrictas en `pilot_120`, con p50 de 457,33 ms (237,65 ms en serialización directa), adecuado para prototipado en portátiles.
- Despliegue de bajo coste sobre backbones existentes: los cabezales ocupan entre 12,9 KiB y 126,04 MiB, por lo que se pueden distribuir y cargar sobre un modelo ya alojado sin duplicar parámetros del backbone.

## Benchmarks y rendimiento

| Checkpoint | Backbone | Tamano | eval_296 (greedy) | val_1206 | RealWorldBench_v2 |
|---|---|---:|---:|---:|---:|
| `qwen3_4b_exec_v5_ir172.safetensors` | Qwen3-4B (18/36 capas) | 64,78 MiB | 208/296 (70,27 %) | 1.121/1.206 (92,95 %) | 8/40 (20,0 %) |
| `qwen3_14b_exec_v5_ir172.safetensors` | Qwen3-14B (20/40 capas) | 126,04 MiB | 204/296 (68,92 %) | 1.091/1.206 (90,46 %) | 15/40 (37,5 %) |

| Checkpoint | Backbone | Tamano | eval_296 (G/F) | Sellado 1.000 (estricto/exacto) | RealWorldBench_v1 | CUDA p50 |
|---|---|---:|---:|---:|---:|---:|
| `qwen3_14b_exec_ir160.safetensors` | Qwen3-14B (20/40 capas) | 125,81 MiB | 196/218 | 483/583 (0 traps) | 8/40 (20,0 %) | 238,84 ms |
| `qwen3_4b_exec_ir160.safetensors` | Qwen3-4B (18/36 capas) | 64,67 MiB | 200/225 | 477/550 (0 traps) | 9/40 bf16 / 7/40 MLX 4-bit | 205,22 ms |
| `qwen3_8b_exec_ir160.safetensors` | Qwen3-8B (18/36 capas) | 85,90 MiB | 183/213 | 457/546 (0 traps) | no disponible | 252,68 ms |
| `llama31_8b_v19_sft.safetensors` | Meta-Llama-3.1-8B-Instruct (24/32 capas) | 42,01 MiB | 146/176 | no disponible | no disponible | no disponible |
| `gemma4_12b_exec_sft.safetensors` (experimental) | Gemma 4 12B-it (40/48 capas) | 43,61 MiB | no disponible | no disponible | no disponible | no disponible |

Desglose de Qwen3-4B v5 en `eval_296` (208/296 greedy, 296/296 válidos): `plb_40=37/40`, `order_20=20/20`, `slice_16=11/16`, `comp_20=20/20`, `algo_160=94/160` (107/160 con `bo8`, p=0,000244), `external_transfer_40=26/40`.

Desglose de Qwen3-14B v5 (v9.4) en `RealWorldBench_v2` (15/40, 40/40 válidos, +6/−1 frente a v9.2): `streaming_etl_slices=8/10`, `policy_agent_microkernels=3/10`, `checksum_hash_codec=2/10`, `financial_fixed_point=2/10`. En `eval_296` greedy: `plb_40=36/40`, `order_20=20/20`, `slice_16=14/16`, `comp_20=20/20`, `algo_160=88/160`, `external_transfer_40=26/40`.

Baseline OOD sin solapamiento `confirmation_v2` (12 tareas): todos los checkpoints v5 probados obtuvieron 0–2/12 con 0 aceptaciones erróneas; el 14B v9.4 obtuvo 0/12.

Componentes auxiliares verificados: gate FP32 de 10,06 MiB con 1.320/1.320 rutas en 0,062 ms; gate ternario de 0,66 MiB con 1.320/1.320 rutas en 0,682 ms; drafter Rust de 37,51 MiB con 40/40 paridad, 89,8 % de aceptación y 1,66× de aceleración; drafter DFlash 4L de 41,58 MiB con 40/40 paridad, 80,57 ms y 2,286× frente a greedy; reparador `z_obs` de 12,9 KiB con 11 rescates y 94,51 % de precisión condicional en `pilot_120`; proyector de resultados de 5,04 MiB con 30/30 exactos. Stack MLX unificado sobre `Qwen3-14B-4bit` en `pilot_120`: 96/100 respuesta, 94/100 estricto, 100/100 enrutado, p50 de 457,33 ms (237,65 ms en serialización directa), 0 traps.

## Requisitos de hardware

- VRAM estimada: no se publican cifras de VRAM. El repositorio completo ocupa 1,8 GB, pero los cabezales individuales pesan entre 12,9 KiB y 126,04 MiB; el grueso del consumo proviene del backbone (Qwen3-4B, Qwen3-8B, Qwen3-14B o Gemma 4 12B), que debe cargarse adicionalmente.
- GPU recomendadas: no se indican modelos concretos. El documento reporta latencias CUDA p50 de 205,22 ms (Qwen3-4B ir160), 238,84 ms (Qwen3-14B ir160) y 252,68 ms (Qwen3-8B ir160), lo que implica ejecución en GPU CUDA, pero no se especifica la tarjeta utilizada.
- Cabe en GPU de consumo: sí, dado que el backbone más grande es Qwen3-14B; con cuantización 4-bit es viable en tarjetas con 12–16 GB, aunque el dato no está confirmado en la documentación.
- Apple Silicon: hay soporte explícito vía MLX; el stack con `Qwen3-14B-4bit` se verificó en hardware Apple con p50 de 457,33 ms.
- Opciones de despliegue: librería `vectorcompiler` (Paquete PyPI, versiones v6.8.0 o superiores para checkpoints fijados), backends `mlx` y `torch`, y ejecución de los módulos generados en Wasmtime. No se menciona soporte explícito para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: CUDA p50 de 205–253 ms en los cabezales ir160; 80,57 ms con DFlash y 2,286× de aceleración; 1,66× con el drafter Rust; 0,062 ms para el gate FP32.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento de codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VectorCompiler (este) | Cabezal ejecutable sobre LLM | 0,30–0,61 % del backbone | no disponible | 204–208/296 en `eval_296`, 15/40 en `RealWorldBench_v2` | Apache 2.0 | Hugging Face, PyPI, GitHub |
| Qwen3-14B genérico | LLM de propósito general | 14B | no disponible en esta ficha | genera texto/codigo, sin ejecucion Wasm verificada | no disponible en esta ficha | Hugging Face |
| Meta-Llama-3.1-8B-Instruct | LLM de propósito general | 8B | no disponible en esta ficha | genera texto/codigo convencional | no disponible en esta ficha | Hugging Face |
| Gemma 4 12B-it | LLM de propósito general | 12B | no disponible en esta ficha | genera texto/codigo convencional | no disponible en esta ficha | Hugging Face |

No hay datos de benchmarks comparativos directos con otros sistemas de generacion de codigo en Wasm o con modelos de codigo de tamano equivalente; la comparacion se limita a los backbones sobre los que se montan los cabezales.

## Limitaciones y advertencias

- Rendimiento bajo en escenarios fuera de distribucion: en el baseline `confirmation_v2` (12 tareas sin solapamiento con entrenamiento) todos los checkpoints v5 obtuvieron entre 0 y 2 aciertos de 12, y el 14B v9.4 obtuvo 0/12. La generalizacion a tareas nuevas es, por tanto, muy limitada.
- El rendimiento en `RealWorldBench_v2` se sitúa entre 20 % y 37,5 %, lo que indica fallos frecuentes en tareas realistas de codec, hashes y punto fijo financiero.
- El checkpoint de Gemma 4 12B-it está marcado como experimental y no tiene métricas publicadas.
- La documentacion no especifica sesgos conocidos, idiomas soportados ni comportamiento multilingüe; la etiqueta de idiomas figura como "no disponibles".
- Riesgo de alucinación: aunque la generación de código es latente y no textual, los benchmarks muestran casos de salida inválida y de fallos de corrección; la verificación con Z3 es opcional y no cubre todas las salidas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los backbones (Qwen3, Llama 3.1, Gemma 4) que se alinean con los cabezales, ya que pueden tener licencias y términos propios distintos.
- Modelo con un creador individual y 0 descargas en el momento de la consulta: el mantenimiento y la comunidad son limitados.
- La ejecución depende de la librería `vectorcompiler` y de Wasmtime; no se documenta compatibilidad con servidores de inferencia estándar como vLLM, TGI o llama.cpp.
- Se recomienda fijar la revisión del checkpoint y verificar el SHA-256 al cargar, tal como indica la propia documentación.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/swolf616/vectorcompiler
- GitHub: https://github.com/Alphabetsoup16/VectorComplier
- PyPI: https://pypi.org/project/vectorcompiler/
- Dataset de benchmark: https://huggingface.co/datasets/swolf616/executable-bench-296
- Paper (preprint v7.1): https://huggingface.co/swolf616/vectorcompiler/resolve/main/paper/vectorcompiler_paper_v7.1.pdf
- Fuente LaTeX del paper: https://huggingface.co/swolf616/vectorcompiler/resolve/main/paper/VectorCompiler_v7.1_LaTeX.zip
- Demo con ejemplos preparados: https://huggingface.co/spaces/swolf616/vectorcompiler-demo
