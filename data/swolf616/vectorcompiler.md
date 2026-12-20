# swolf616/vectorcompiler

## Resumen

VectorCompiler es una coleccion de checkpoints de cabezas ejecutables ("executable heads") en formato WebAssembly nativo, desarrollada por el usuario swolf616. El proyecto convierte modelos de lenguaje abiertos congelados (Qwen3-4B, Qwen3-14B, Llama-3.1-8B-Instruct y Gemma-4-12B-it) en motores de computo verificables y aislados que emiten directamente WebAssembly valido, sin generar tokens de codigo fuente intermedios. Las cabezas representan entre el 0,30 % y el 0,38 % de los parametros del backbone, con tamanos de entre 30,7 MB y 51,51 MB.

La propuesta tecnica es la "compilacion en espacio latente": en lugar de que el modelo escriba codigo fuente que despues hay que compilar, la cabeza ejecutable transforma la representacion interna del modelo en un modulo Wasm directamente ejecutable en un sandbox. El proyecto incluye modulos auxiliares (routers de computo/chat, proyectores de lectura de vocabulario completo y drafters especulativos) y un benchmark propio, ExecutableBench-296, con resultados publicados por el autor.

El modelo es relevante para investigadores interesados en ejecucion segura de codigo generado por LLM, en tecnicas de adaptacion ligera (LoRA, RLOO, REINFORCE) sobre backbones congelados y en la idea de sustituir la generacion de codigo por la emision directa de artefactos ejecutables verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas ejecutables (adaptadores LoRA/checkpoints) sobre backbones transformer congelados: Qwen3-4B, Qwen3-14B, Llama-3.1-8B-Instruct, Gemma-4-12B-it |
| Parametros totales | No disponible para las cabezas (0,30 %-0,38 % del backbone segun el autor); el backbone subyacente va de 4B a 14B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 y 4-bit MLX (segun checkpoint) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El proyecto no entrena un modelo desde cero, sino cabezas ejecutables acopladas a backbones congelados. Cada checkpoint es un adaptador de pequeno tamano (30,7 MB para Qwen3-4B, 50,05 MB para Llama-3.1-8B, 51,51 MB para Qwen3-14B, 45,7 MB para Gemma-4-12B) que se inserta en el modelo base y produce modulos WebAssembly validos al 100 % segun las pruebas del autor. El pipeline de entrenamiento combina SFT, RLOO (Reward Leave-One-Out), REINFORCE y tecnicas etiquetadas como FLEx y rest-em, segun las etiquetas del repositorio.

Los modulos auxiliares incluyen un router de un solo paso para decidir entre computo y chat (60/60 de precision, 0,092 ms), proyectores de lectura de vocabulario completo (2,52 MiB para Qwen3-4B con layer_split=28; 5,04 MB para Qwen3-14B con layer_split=32) y drafters especulativos de Macro-IR destilados por KL (39,3 MB, 56,59 % de aceptacion y 40/40 de paridad exacta en la version v36). Para Gemma-4-12B se documenta soporte de `shared_kv_states` y `v_proj=None`, con verificacion bit-exacta del bucle forward (`max_diff=0.0000`), aunque el entrenamiento SFT de 4 epocas solo alcanzo `val_tok=0.6587` y 1/256 en evaluacion greedy parcial.

## Capacidades

- Compilacion en espacio latente a WebAssembly valido sin emitir tokens de codigo fuente.
- Generacion de modulos Wasm ejecutables en sandbox con verificacion de validez.
- Ejecucion de kernels aritmeticos (ejemplo de la model card: `i32 a * b + c` con E/S especificada).
- Soporte de tool calling mediante salida directa de artefactos ejecutables (`save_wasm`, `wasmtime_command`).
- Razonamiento multi-turno: el benchmark reporta metricas especificas de "Turn-2".
- Decodificacion especulativa mediante drafters Macro-IR con paridad exacta 40/40.
- Enrutado computo/chat de un solo paso con 60/60 de precision y 0,092 ms de latencia.
- Lectura de vocabulario completo mediante proyectores intercalados.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Ejecucion segura de codigo generado por LLM: el modelo emite Wasm directamente, que se ejecuta en un sandbox con aislamiento de memoria; elimina la necesidad de un compilador intermedio y reduce la superficie de ataque frente a la generacion de codigo fuente.
- Kernels aritmeticos en pipelines de datos: el ejemplo de la model card (`i32 a * b + c`) muestra su uso para generar funciones puras verificables que se pueden invocar desde un runtime Wasm (wasmtime) sin revision manual.
- Agentes con computo verificado: el router de un solo paso (60/60, 0,092 ms) permite decidir en produccion si una peticion requiere computo ejecutable o respuesta conversacional, integrandose en bucles de agentes multi-paso.
- Aceleracion de inferencia con decodificacion especulativa: el drafter KL v36 (56,59 % de aceptacion, 40/40 de paridad exacta) sirve para reducir latencia en la generacion de Macro-IR sobre Qwen3-14B.
- Investigacion en compilacion latente: el benchmark ExecutableBench-296 y los checkpoints comparativos (SFT frente a RLOO, bf16 frente a 4-bit MLX) permiten reproducir experimentos sobre adaptacion ligera de backbones congelados.
- Despliegue en entornos con recursos limitados: las cabezas ocupan entre 30,7 MB y 51,51 MB, por lo que se pueden servir junto a un backbone cuantizado en 4-bit MLX en hardware de consumo.
- Evaluacion de seguridad de codigo generado: al producir Wasm valido al 100 % segun el autor, el modelo es adecuado para estudiar la verificabilidad de artefactos generados por LLM frente a la generacion de codigo fuente.

## Benchmarks y rendimiento

Resultados publicados por el autor en ExecutableBench-296 (0 tokens de codigo):

| Checkpoint | Backbone | Precision | Greedy (256) | FLEx-Bo8 (256) | Turn-2 (256) | Sealed Ext_40 (G/F/T2) | Total (296) |
|---|---|---|---:|---:|---:|---:|---:|
| qwen3_4b_exec_rloo | Qwen3-4B | bf16 | 136/256 | 155/256 | 157/256 | 19/23/23 | 180/296 |
| qwen3_4b_exec_sft | Qwen3-4B | bf16 | 135/256 | 157/256 | 157/256 | 18/22/22 | 179/296 |
| llama31_8b_v19_sft | Llama-3.1-8B-Instruct | bf16 | 127/256 | 154/256 | 154/256 | 19/22/22 | 176/296 |
| qwen3_14b_v17_sft | Qwen3-14B | bf16 | 130/256 | 160/256 | 161/256 | 19/23/23 | 184/296 |
| qwen3_14b_v17_sft | Qwen3-14B | 4-bit MLX | 140/256 | 157/256 | 162/256 | 18/23/24 | 186/296 |
| qwen3_14b_v18_sft | Qwen3-14B | 4-bit MLX | 126/256 | 162/256 | 163/256 | 20/25/25 | 188/296 |
| qwen3_14b_v26_reinforce_k | Qwen3-14B | 4-bit MLX | 138/256 | 159/256 | 160/256 | 16/22/22 | 182/296 |
| qwen3_14b_v31_unified_rloo | Qwen3-14B | 4-bit MLX | 127/256 | 161/256 | 163/256 | 19/25/25 | 188/296 |

Modulos auxiliares verificados por el autor: proyector de vocabulario Qwen3-4B con G1=20/20 (base 0/20), G2=9/10, G3=6/6 con diferencia 0,0; proyector Qwen3-14B con G1=20/20 (base 3/20), G2=10/10, G3=6/6 con diferencia 0,0; router 60/60 (20/20 adversarial); drafter v36 con 56,59 % de aceptacion y 40/40 de paridad exacta. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; las cabezas ocupan 30,7 MB (Qwen3-4B) a 51,51 MB (Qwen3-14B) en bf16, a lo que hay que sumar el backbone base.
- GPU recomendadas: no disponibles; por el tamano del backbone, caben en GPU de consumo para Qwen3-4B y requieren al menos una GPU de 16-24 GB para Qwen3-14B en 4-bit.
- Cabe en GPU de consumo: si, para Qwen3-4B en bf16 o 4-bit; Qwen3-14B en 4-bit MLX es viable en GPU con 16 GB o mas.
- Opciones de despliegue: paquete Python `vectorcompiler` (`AutoExecutableModel.from_pretrained`), ejecucion de los modulos Wasm con wasmtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: router con 0,092 ms; drafter con 50,54 ms; no se publican cifras de throughput de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VectorCompiler (Qwen3-14B, v31) | 51,51 MB de cabeza sobre 14B | No disponible | 188/296 en ExecutableBench-296 | Apache-2.0 | Hugging Face, PyPI |
| VectorCompiler (Qwen3-4B, rloo) | 30,7 MB de cabeza sobre 4B | No disponible | 180/296 en ExecutableBench-296 | Apache-2.0 | Hugging Face, PyPI |
| VectorCompiler (Llama-3.1-8B, v19) | 50,05 MB de cabeza sobre 8B | No disponible | 176/296 en ExecutableBench-296 | Apache-2.0 | Hugging Face, PyPI |
| VectorCompiler (Gemma-4-12B, sft) | 45,7 MB de cabeza sobre 12B | No disponible | 1/256 greedy en evaluacion parcial | Apache-2.0 | Hugging Face |

No se dispone de modelos comparables directos (compilacion en espacio latente a Wasm) en la informacion proporcionada.

## Limitaciones y advertencias

- El proyecto esta en fase de investigacion: 0 descargas y 0 likes en Hugging Face en el momento de la consulta.
- Los benchmarks son propios (ExecutableBench-296) y estan publicados por el autor; no hay evaluaciones independientes.
- No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), lo que impide comparar con modelos de proposito general.
- El checkpoint de Gemma-4-12B solo alcanza 1/256 en evaluacion greedy parcial; los autores lo marcan como investigacion en curso.
- El checkpoint de Llama-3.1-8B obtiene el peor resultado total del conjunto (176/296), por debajo de las variantes Qwen3.
- Riesgo de alucinacion en la generacion de modulos Wasm: aunque el autor reporta 100 % de validez sintactica, no se documenta correccion semantica frente a especificaciones ambiguas.
- No se documentan sesgos conocidos ni cobertura multilingue.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto no ofrece garantias de produccion ni soporte.
- La fecha de creacion del repositorio (2026-12-20) y el uso de modelos base como Gemma-4-12B deben verificarse en el repositorio oficial antes de adoptar el proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/swolf616/vectorcompiler
- GitHub: https://github.com/Alphabetsoup16/VectorComplier
- PyPI: https://pypi.org/project/vectorcompiler/
- Benchmark: https://huggingface.co/datasets/swolf616/executable-bench-296
- Demo: https://huggingface.co/spaces/swolf616/vectorcompiler-demo
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Modelo base Llama-3.1-8B-Instruct: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Modelo base Gemma-4-12B-it: https://huggingface.co/google/gemma-4-12B-it
