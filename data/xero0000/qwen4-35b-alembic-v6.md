# xero0000/Qwen4-35B-Alembic-v6

## Resumen

Qwen4-35B-Alembic-v6 es un modelo de lenguaje de tipo Mixture of Experts (MoE) especializado en generación de código, derivado de Qwen/Qwen4-35B-A3B y desarrollado por el usuario xero0000. Su propuesta principal es un bucle dinámico por token («mHC-LoopMoE v2») que permite repetir el paso por las capas 28 a 32 hasta tres veces adicionales cuando el token es difícil, saliendo de forma temprana en los tokens triviales. Se distribuye como cuantización GGUF y se sirve con el motor propio Expert Streaming Engine (ESE).

El entrenamiento se realizó íntegramente en local sobre tres GPU de consumo heterogéneas (RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB y RTX 3080 10 GB, 26 GB de VRAM en total), usando el framework ese-moe-trainer y un adaptador LoRA F16 de 474 MiB para la etapa de RLVR online. Es relevante porque demuestra un flujo completo de ajuste por RL con verificación sobre kernels CUDA/Triton, descompilación clean-room y demostraciones formales en AnTT, con los recibos de evaluación publicados en el repositorio.

Las mediciones publicadas por el autor indican que el adaptador RLVR mejora la precisión global de 26,67 % a 31,67 % en un mini-benchmark de 60 tareas y KernelBench L2 de 35 % a 50 %. El adaptador de bucle co-adaptado reduce el número de tokens un 27,4 % y las repeticiones un 69,2 %, a costa de una precisión global ligeramente inferior (28,33 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle dinámico por token (mHC-LoopMoE v2) en capas 28-32 y componente SSM GatedDeltaNet |
| Parametros totales | 35B según el identificador del modelo; recuento no verificado |
| Parametros activos | A3B (3B activos según el identificador); recuento no verificado |
| Longitud de contexto | No disponible (se mencionan ventanas de 64K en modo swarm) |
| Tipos de cuantizacion | GGUF; la variante base evaluada usa UD-IQ4_XS |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; adaptadores LoRA en GGUF F16 (474 MiB) y adaptador de bucle GGUF (7,8 MiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de 35B parámetros totales y 3B activos, e incorpora dos componentes propios. El primero es un enrutador delta con estado (z = W·x + D·(h_k − h_{k−1})) junto con una cabeza de parada aprendida (HaltHead) que decide, token a token, si se continúa o se sale del bucle en las capas 28 a 32. Según el autor, el 80,3 % de los tokens se resuelven en el primer paso (histograma de bucles [97982, 21059, 2782, 129] sobre 121 952 tokens decodificados), mientras que los tokens difíciles llegan a K=4 pasos totales. El modelo conserva SSM de tipo GatedDeltaNet en esas capas, y el bucle está diseñado para no corromper los estados KV ni los estados SSM.

El entrenamiento se hizo en local con ese-moe-trainer en tres GPU de consumo. La etapa 3 aplica RLVR online con verificación durante 6 rondas consecutivas sobre kernels GPU, ingeniería inversa clean-room, reparación de múltiples ficheros, sistemas Rust/C++, SIMD/AVX2 y demostraciones formales; el autor indica 6/6 rondas con promoción sin regresiones. Posteriormente, la etapa 2.5 co-adapta el adaptador de bucle de 7,8 MiB sobre los estados ocultos del LoRA RLVR final. No se especifican datos de composición del dataset, número de tokens de preentrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de código en CUDA, Triton, Rust, C++, x86-64 ASM y LLVM IR, orientada a kernels GPU y reparación multi-fichero.
- Razonamiento de varios pasos con bucle dinámico: repite las capas 28-32 en tokens difíciles y sale temprano en tokens triviales.
- Ingeniería inversa clean-room: traducción de ensamblador x86-64 y LLVM IR a C.
- Verificación formal: generación de demostraciones en teoría de tipos cubical (AnTT), con 7/16 aciertos en el conjunto holdout.
- Cálculo de cómputo en tiempo de inferencia (test-time compute) mediante el número de pasos del bucle, con un selectivo 8,8× entre tokens fáciles y difíciles.
- Salida compatible con formato de razonamiento «deepseek» en el motor ESE (banderas --jinja --reasoning-format).
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Generación de kernels CUDA y Triton para entrenamiento e inferencia: el modelo alcanza 50 % de pass@1 en KernelBench L2 con el adaptador RLVR y puede usarse para proponer kernels vectorizados que luego se validan con tests automáticos en RTX 3080.
- Optimización de bucles SIMD/AVX2 en bibliotecas C++: el ajuste RLVR incluye tareas de sistemas Rust/C++ y SIMD, útil para reescribir rutinas críticas con compilación verificada.
- Traducción de binarios a código fuente mantenible (clean-room): conversión de fragmentos de ensamblador x86-64 o LLVM IR a C equivalente, con tasas de compilación del 7 % (2/24) que exigen revisión humana posterior.
- Asistentes de pruebas formales: generación de borradores de demostraciones en AnTT que el investigador valida y refina; el adaptador RLVR reduce el uso de tokens en AnTT un 79,1 % frente a la base.
- Reparación automática de proyectos multi-fichero: integrable en un pipeline que recibe errores de compilador, propone parches y los vuelve a compilar, aprovechando la tasa de compilación del 51,7 % con el bucle co-adaptado.
- Servicio de generación de código en local para privacidad de datos: el modelo cabe en 26 GB de VRAM distribuidos entre tres GPU de consumo y se sirve con ESE; el autor documenta 172,9 tok/s con 8 slots concurrentes y 4×64K en modo swarm.
- Generación de código con presupuesto de cómputo controlado: la cabeza de parada permite desactivar el bucle en tokens fáciles, reduciendo el coste energético y de latencia en despliegues interactivos.

## Benchmarks y rendimiento

Resultados publicados por el autor en `minibench_60` (20 tareas de KernelBench L2, 16 demostraciones AnTT, 24 tareas de ingeniería inversa clean-room), con max_tokens=4096, temperatura 0,0 y seed 42:

| Configuracion | Pass@1 global | Compilados | KernelBench L2 | AnTT holdout | Clean-room RE | Tokens medios | Truncados | Repeticiones | Bucles medios |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base v5 (UD-IQ4_XS) | 16/60 (26,67 %) | 20/60 (33,3 %) | 7/20 (35,0 %) | 8/16 | 1/24 (4,2 %) | 2 800 | 30 | 13 | 0,0 |
| v6 RLVR (epoch_0006 LoRA) | 19/60 (31,67 %) | 29/60 (48,3 %) | 10/20 (50,0 %) | 7/16 | 2/24 (8,3 %) | 2 329 | 20 | 8 | 0,0 |
| v6 Loop (co-adaptado + RLVR) | 17/60 (28,33 %) | 31/60 (51,7 %) | 8/20 (40,0 %) | 7/16 | 2/24 (8,3 %) | 2 034 (−27,4 %) | 16 (−46,7 %) | 4 (−69,2 %) | 1,222 (19,7 % en bucle) |
| v6 Loop (pre-co-adaptado + RLVR) | 15/60 (25,00 %) | 32/60 (53,3 %) | 4/20 (20,0 %) | 7/16 | 4/24 (16,7 %) | 2 233 | 17 | 8 | 1,308 (24,0 % en bucle) |

Datos de servicio con el bucle co-adaptado y el LoRA activo: 68,7 tok/s en un solo stream y 172,9 tok/s con 8 slots concurrentes. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el autor no publica el tamaño de los pesos GGUF aparte del repositorio de 287,5 GB (que incluye varias variantes y artefactos de evaluación). El modelo base se evaluó en la cuantización UD-IQ4_XS.
- GPU recomendadas: el entrenamiento se realizó en RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB y RTX 3080 10 GB, lo que indica un perfil de consumo. Para inferencia se presume un requisito similar, pero no hay cifras publicadas.
- Cabe en GPU de consumo: el autor lo sirve en GPU de consumo con Expert Streaming Engine; no se detalla el reparto de VRAM por componente.
- Opciones de despliegue: Expert Streaming Engine (ESE v2.15.0 o superior), con banderas --loop-adapter, --lora, --ssm-state-bf16, caché KV con compresión TMU bc5_tmu, salida Jinja y formato deepseek; interfaz Desktop Agent y Swarm UI. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 68,7 tok/s en un stream y 172,9 tok/s con 8 slots concurrentes, medido con el adaptador de bucle co-adaptado y el LoRA de 474 MiB activo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-Alembic-v6 | 35B totales / 3B activos (no verificado) | No disponible | 31,67 % global; 50,0 % KernelBench L2 (RLVR) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen4-35B-Alembic-v5 (base de la v6) | 35B / 3B (no verificado) | No disponible | 26,67 % global; 35,0 % KernelBench L2 | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B / 3B (no verificado) | No disponible | No evaluado en los mismos benchmarks | No disponible | Hugging Face |

No hay otros modelos comparables documentados con benchmark propio en la información disponible.

## Limitaciones y advertencias

- Los benchmarks son propios y no se contraponen a MMLU, HumanEval u otros estándares; el tamaño de la muestra (60 tareas) limita la significación estadística.
- Los recuentos de parámetros (35B totales, 3B activos) proceden del identificador del modelo y están marcados como no verificados por el autor.
- Las tasas de acierto en ingeniería inversa clean-room son bajas (2/24 con el adaptador RLVR); requiere validación humana.
- El modelo solo está entrenado y evaluado en inglés.
- La licencia Apache 2.0 aplica al repositorio, pero no se detallan los términos de los datos de entrenamiento ni del modelo base.
- Requiere un motor específico (ESE) para usar el bucle dinámico y los adaptadores LoRA; no hay soporte documentado en vLLM, llama.cpp u Ollama.
- El bucle co-adaptado reduce los tokens un 27,4 % pero empeora la precisión global (28,33 % frente a 31,67 % del RLVR solo).
- El riesgo de alucinación no está medido en la información disponible.
- Los adaptadores de bucle y LoRA añaden artefactos separados que deben descargarse y configurarse correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v6
- Modelo previo (v5): https://huggingface.co/xero0000/Qwen4-35B-Alembic-v5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia ESE: https://github.com/xero00000/expert-streaming-engine
- Entrenador: https://github.com/xero00000/ese-moe-trainer
- Discord de la comunidad: https://discord.gg/A7cHGupjKx
