# swolf616/vectorcompiler

## Resumen

VectorCompiler es un conjunto de cabezas ejecutables ligeras (entre el 0,30 % y el 0,61 % de los parámetros de su backbone) que se acoplan a modelos de lenguaje open weight congelados para emitir WebAssembly verificable y ejecutable directamente, sin generar tokens de código fuente. Lo desarrolla el usuario swolf616 y se publica en Hugging Face con licencia Apache 2.0, acompañado de una librería Python homónima (`vectorcompiler`), un repositorio en GitHub y un conjunto de benchmarks propio (`executable-bench-296`).

El proyecto cubre varios backbones: Qwen3-4B, Qwen3-8B, Qwen3-14B, Meta-Llama-3.1-8B-Instruct y una variante experimental sobre google/gemma-4-12B-it. Los checkpoints publicados ocupan entre 42 MiB y 126 MiB, muy por debajo del tamaño del modelo base, y se distribuyen en formato safetensors. La propuesta técnica combina ejecución latente, ejecución acotada por fuel en Wasmtime y, opcionalmente, verificación formal de contratos con Z3, lo que sitúa al proyecto en la intersección entre generación de código, compiladores y verificación formal.

Su relevancia ahora es experimental: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, las métricas publicadas son internas al autor y el propio model card reconoce un rendimiento muy bajo (0 a 2 aciertos sobre 12) en una línea base OOD sin solapamiento. Debe evaluarse como una prueba de concepto de investigación, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas ejecutables ligeras acopladas a un backbone transformer congelado; emiten Macro-IR (v4 de 160 tokens, v5 de 172 tokens) traducido a WebAssembly |
| Parametros totales | No disponible como cifra única; las cabezas pesan entre 42,01 MiB (`llama31_8b_v19_sft.safetensors`) y 126,04 MiB (`qwen3_14b_exec_v5_ir172.safetensors`), equivalentes al 0,30 %-0,61 % del backbone |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma general; se menciona una puerta ternaria de 1,58 bits (`qwen3_14b_h20_ternary_gate.safetensors`) y ejecución con backbone `Qwen3-14B-4bit` en MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada checkpoint es una cabeza ejecutable que se injerta sobre un backbone congelado de Qwen3, Llama 3.1 o Gemma 4. La cabeza no produce texto libre: genera una representación intermedia denominada Macro-IR (versión v4 con 160 tokens y versión v5 con 172 tokens) que se traduce a módulos WebAssembly ejecutables en Wasmtime con un presupuesto de fuel, y que opcionalmente se somete a demostración de contratos mediante Z3. El model card indica que se emiten 0 tokens de código fuente. En los checkpoints Qwen3 se seleccionan subconjuntos de capas del backbone (18/36L en Qwen3-4B y Qwen3-8B, 20/40L en Qwen3-14B, 24/32L en Llama 3.1 8B y 40/48L en Gemma 4 12B).

El repositorio incluye componentes auxiliares de una sola pasada: puertas de enrutamiento FP32 y ternarias, un extractor neuronal de firmas y variables locales, borradores especulativos (un drafter Rust de 160 tokens con 89,8 % de aceptación y 1,66x de aceleración, y un drafter DFlash de bloques paralelos con 2,286x), un esquematizador DAG de frentes de onda, una cabeza de reparación en bucle cerrado denominada `z_obs` y proyectores de vocabulario completo. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de módulos WebAssembly ejecutables y verificables a partir de especificaciones en lenguaje natural, sin emitir tokens de código fuente.
- Ejecución latente con ejecución acotada por fuel en Wasmtime, con 0 traps reportados en los conjuntos sellados de la versión v4.
- Verificación formal opcional de contratos mediante Z3.
- Enrutamiento y omisión (bypass) mediante puertas neuronales: 1.320/1.320 casos enrutados con la puerta FP32 (0,062 ms) y con la ternaria (0,682 ms).
- Extracción neuronal de firmas y variables locales con precisión del 99,8 % en memoria, 95,0 % en locals, 98,3 % en firmas y 100 % en formato.
- Decodificación especulativa con dos borradores distintos (Rust secuencial y DFlash paralelo de bloques).
- Lectura exacta sobre vocabulario completo mediante proyectores dedicados (30/30 en Qwen3-14B, 20/20 en Qwen3-4B).
- Reparación en bucle cerrado con una cabeza de 12,9 KiB y 3.201 parámetros (11 rescates con 94,51 % de precisión condicional sobre `pilot_120`).
- No se documentan capacidades de visión, audio, tool calling ni multilingüismo.

## Casos de uso

- Compilación a WebAssembly en entornos de confianza cero: la cabeza emite WASM que se ejecuta en Wasmtime con presupuesto de fuel, de modo que un operador puede acotar el coste de ejecución del código generado antes de desplegarlo en producción.
- Verificación de contratos en pipelines de CI: la integración con Z3 permite demostrar precondiciones y postcondiciones de funciones generadas, por ejemplo en microkernels de validación de datos, antes de aceptar un parche automáticamente.
- Generación de microkernels para agentes de políticas: el conjunto `RealWorldBench_v2` incluye `policy_agent_microkernels`, y el checkpoint de 14B obtiene 3/10 aciertos en esa categoría, lo que permite prototipar reglas de negocio ejecutables y auditables.
- ETL en streaming por slices: el checkpoint `qwen3_14b_exec_v5_ir172` obtiene 8/10 en `streaming_etl_slices`; un pipeline puede generar transformaciones de ventana o de corte de flujo que luego se ejecutan en el runtime acotado.
- Cálculo financiero en coma fija: la categoría `financial_fixed_point` (2/10 aciertos en v5) permite experimentar con rutinas de aritmética exacta que evitan el uso de coma flotante, verificando la ausencia de desbordamientos mediante contratos Z3.
- Validación de checksums y codecs: la categoría `checksum_hash_codec` (2/10) sirve para generar e iterar rutinas de hash o codificación en WASM, con la ventaja de que el resultado se ejecuta y se comprueba en Wasmtime sin revisar código fuente.
- Sustitución de generación de texto por emisión de IR en rutas de latencia crítica: la cadena de borradores especulativos (1,66x en el drafter Rust y 2,286x en el DFlash con 80,57 ms frente a greedy) reduce el coste de inferencia cuando la salida esperada es un artefacto ejecutable y no texto.

## Benchmarks y rendimiento

Resultados publicados por el autor (todos los números provienen del model card; `eval_296` en modo greedy):

| Checkpoint | Backbone | Tamano | eval_296 | val_1206 | RealWorldBench |
|---|---|---|---|---|---|
| `qwen3_4b_exec_v5_ir172` | Qwen3-4B (18/36L) | 64,78 MiB | 208/296 (70,27 %) | 1.121/1.206 (92,95 %) | v2: 8/40 (20,0 %) |
| `qwen3_14b_exec_v5_ir172` (v9.4) | Qwen3-14B (20/40L) | 126,04 MiB | 204/296 (68,92 %) | 1.091/1.206 (90,46 %) | v2: 15/40 (37,5 %) |
| `qwen3_14b_exec_ir160` | Qwen3-14B (20/40L) | 125,81 MiB | 196/218 | sellado 483/583 (0 traps) | v1: 8/40 (20,0 %) |
| `qwen3_4b_exec_ir160` | Qwen3-4B (18/36L) | 64,67 MiB | 200/225 | sellado 477/550 (0 traps) | v1: 9/40 bf16 / 7/40 MLX 4-bit |
| `qwen3_8b_exec_ir160` | Qwen3-8B (18/36L) | 85,90 MiB | 183/213 | sellado 457/546 (0 traps) | no disponible |
| `llama31_8b_v19_sft` | Llama 3.1 8B Instruct (24/32L) | 42,01 MiB | 146/176 | no disponible | no disponible |
| `gemma4_12b_exec_sft` (experimental) | Gemma 4 12B it (40/48L) | 43,61 MiB | no disponible | no disponible | no disponible |

Desglose de `Qwen3-4B` v5 en `eval_296` (208/296 greedy, 296/296 válidos): `plb_40=37/40`, `order_20=20/20`, `slice_16=11/16`, `comp_20=20/20`, `algo_160=94/160` (107/160 con `bo8`, p=0,000244), `external_transfer_40=26/40`. Desglose de `RealWorldBench_v2` para el 14B v9.4 (15/40, 40/40 válidos): `streaming_etl_slices=8/10`, `policy_agent_microkernels=3/10`, `checksum_hash_codec=2/10`, `financial_fixed_point=2/10`.

Latencia medida por el autor: p50 en CUDA de 205,22 ms (Qwen3-4B ir160), 238,84 ms (Qwen3-14B ir160) y 252,68 ms (Qwen3-8B ir160). En Apple Silicon con MLX y `Qwen3-14B-4bit` (pila unificada `H_20`), `pilot_120` reporta 96/100 en respuesta y 94/100 estrictos, 100/100 enrutados, 20/20 bypass con diferencia 0,0, 0 rescates, 0 traps y 457,33 ms de p50 (237,65 ms en serialización directa).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Requiere cargar el backbone completo (Qwen3-4B, 8B o 14B; Llama 3.1 8B; Gemma 4 12B) más la cabeza (42-126 MiB) y los componentes auxiliares (puertas de 5-10 MiB, borradores de 37-42 MiB, extractor de 1,91 MiB, reparador de 12,9 KiB, proyectores de 2,5-5 MiB).
- En el model card se documenta ejecución con `Qwen3-14B-4bit` en Apple Silicon con MLX, lo que implica que el 14B cuantizado a 4 bits cabe en memoria unificada de un equipo Mac de gama alta.
- GPU recomendadas: no disponible. El model card proporciona latencias p50 en CUDA para los checkpoints ir160 (205-253 ms), pero no nombra modelos concretos de GPU ni VRAM mínima.
- Ejecución en GPU de consumo: no disponible como recomendación; no se indica compatibilidad con RTX 4090 ni similares.
- Opciones de despliegue: librería Python `vectorcompiler` con `AutoExecutableModel.from_pretrained`, backends `mlx` y `torch`, y un runtime Rust/Wasmtime para ejecutar los artefactos WASM generados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 CUDA inferior a 260 ms en los checkpoints ir160; 457,33 ms de p50 en MLX para la pila `H_20` sobre `Qwen3-14B-4bit`; aceleraciones especulativas de 1,66x (drafter Rust) y 2,286x (DFlash).

## Comparativa con modelos similares

No se identifican en la información disponible modelos comparables de la misma categoría (cabezas ejecutables que emiten WebAssembly verificable sobre backbones congelados). Como referencia indirecta, el propio model card compara variantes del mismo proyecto entre sí:

| Modelo | Backbone | Tamano | eval_296 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen3_14b_exec_v5_ir172` | Qwen3-14B | 126,04 MiB | 204/296 | Apache 2.0 | HF, 0 descargas |
| `qwen3_14b_exec_ir160` | Qwen3-14B | 125,81 MiB | 196/218 | Apache 2.0 | HF |
| `qwen3_4b_exec_ir160` | Qwen3-4B | 64,67 MiB | 200/225 | Apache 2.0 | HF |
| `llama31_8b_v19_sft` | Llama 3.1 8B Instruct | 42,01 MiB | 146/176 | Apache 2.0 | HF |

## Limitaciones y advertencias

- Adopción nula: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no se indica pipeline de Hugging Face ni resultados reproducidos por terceros.
- Generalización OOD muy débil: en la línea base `confirmation_v2` sin solapamiento (12 tareas), todos los checkpoints v5 probados obtienen 0 a 2 aciertos sobre 12, y el 14B v9.4 obtiene 0/12.
- RealWorldBench_v2 es bajo en términos absolutos: el mejor resultado es 15/40 (37,5 %) con el 14B v9.4, y el 4B se queda en 8/40 (20 %).
- La cobertura de idiomas no está documentada; el model card está íntegramente en inglés y no hay declaración de idiomas soportados.
- No se documenta longitud de contexto, datos de entrenamiento, composición del dataset ni proceso de alineación.
- Riesgo de alucinación no cuantificado fuera de los conjuntos internos; la verificación Z3 es opcional y no se indica tasa de contratos demostrados frente a no demostrados.
- La ejecución está confinada a Wasmtime y al presupuesto de fuel, pero no se detallan límites de memoria ni sandboxing más allá de esa acotación.
- La licencia Apache 2.0 permite uso comercial, aunque el estado de investigación del proyecto y la ausencia de validación externa desaconsejan su uso en producción sin auditoría propia.
- Los componentes están fuertemente ligados a backbones concretos y a versiones fijadas del paquete (por ejemplo `v6.8.0+` y la revisión `f3c662e9e21c157257a9d88f5ee5a39336a7295e`), lo que introduce fricción de reproducibilidad si cambian las revisiones.
- No se especifican requisitos de hardware ni recomendaciones de GPU; las mediciones de latencia son del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swolf616/vectorcompiler
- Repositorio en GitHub: https://github.com/Alphabetsoup16/VectorComplier
- Paquete en PyPI: https://pypi.org/project/vectorcompiler/
- Dataset de benchmarks: https://huggingface.co/datasets/swolf616/executable-bench-296
- Espacio de demo (ejemplos preparados, sin inferencia en vivo): https://huggingface.co/spaces/swolf616/vectorcompiler-demo
