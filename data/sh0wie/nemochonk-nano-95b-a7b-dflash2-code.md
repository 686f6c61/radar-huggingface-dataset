# sh0wie/NemoChonk-Nano-95B-A7B-DFlash2-Code

## Resumen

NemoChonk-Nano-95B-A7B-DFlash2-Code es un drafter de decodificacion especulativa basado en difusion por bloques (DFlash2), desarrollado por el usuario sh0wie y afinado a partir de TensorFold/NemoChonk-Nano-95B-A7B-DFlash2. Con 921,7 millones de parametros (1,84 GB en safetensors BF16), no es un modelo generativo autonomo, sino un componente auxiliar que acelera la inferencia del modelo objetivo Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview) en Apple Silicon mediante el motor chonkmetal.

El problema que resuelve es concreto: el drafter DFlash2 generico pierde tasa de aceptacion en flujos de agentes de codigo (bloques de razonamiento, diffs, implementaciones multi-lenguaje y ciclos multi-turno con resultados de herramientas) frente al modelo objetivo cuantizado en Q4-MXFP4, hasta el punto de no superar a MTP-3 nativo. Este fine-tune alinea el drafter con el objetivo Q4 y con el esquema de decodificacion en arbol de chonkmetal, logrando una decodificacion especulativa sin perdida (0 discrepancias en paridad greedy) y mejoras de hasta el 19,5 % en tasa de aceptacion sobre repositorios no vistos.

Su relevancia actual radica en que demuestra que un drafter pequeno y especializado puede exprimir hardware de consumo (Apple M4 Max) sin sacrificar exactitud, con un sobrecoste de RAM de apenas 0,65 GB y sustitucion directa del DFlash2 original (mismo esquema de 81 tensores).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de difusion por bloques DFlash2 (block-diffusion speculative drafter) con `block_readout` en capas [0, 10, 19, 29, 39], `block_size=16` y `CandidateSelector` de rango 256 / top-32 |
| Parametros totales | 921.720.064 (921,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo; ejemplo de despliegue con `--context 32768`) |
| Tipos de cuantizacion | BF16 en safetensors; en chonkmetal se aplica cuantizacion por capas Q4_G64 manteniendo `fc` y `CandidateSelector` en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 1,84 GB; repositorio de 3,7 GB) |

## Arquitectura y entrenamiento

Se trata de un drafter de decodificacion especulativa DFlash2, una arquitectura de difusion por bloques que propone multiples tokens por ronda y los valida contra el modelo objetivo. Conserva el esquema exacto del DFlash2 original: 81 tensores, taps de lectura en las capas [0, 10, 19, 29, 39], tamano de bloque 16 y un `CandidateSelector` de rango 256 con top-32. Incluye modulos `GroupedDynamicCausalConv` con matrices `kernel_projection` de RMS muy bajo (~0,003) y codebooks del selector (~0,0085).

El fine-tune se realizo con 945 trayectorias 100 % on-policy generadas por el modelo objetivo Nano, cubriendo Python, Rust, TypeScript, Go, Metal/C++, SQL, edicion de ficheros completos, depuracion y prefijos reales de repositorios multi-turno, con `reasoning_effort` en `low` y `off`. La alineacion con el objetivo Q4-MXFP4 es exacta: los logits profesor top-32 se extrajeron del checkpoint Q4-MXFP4-MTP-MLX (92,4 % de coincidencia top-1 en rollout Q4; los tokens de frontera restantes se supervisan solo con KL top-32 Q4). Como innovaciones tecnicas destacan un optimizador de 5 grupos con escalado RMS y un ancla L2-SP normalizada por escala que limita la deriva relativa maxima de pesos al 2,55 % en los 81 tensores, y un entrenamiento conjunto del denoiser y del `CandidateSelector` con Soft-KL para alinear probabilidades marginales y de recorrido en arbol (`TREE_6` y `TREE_8`).

## Capacidades

- Decodificacion especulativa sin perdida: 0 discrepancias de paridad greedy frente a la generacion autorregresiva del objetivo Nano-95B.
- Aceleracion de generacion de codigo en modo agente: razonamiento (etiquetas think), diffs, ediciones de fichero completo e implementaciones en multiples lenguajes.
- Soporte de flujos multi-turno con resultados y llamadas a herramientas (`[TOOL_RESULTS]` / `[TOOL_CALLS]`).
- Decodificacion en arbol configurable mediante `CHONKMETAL_DF2_MAX_NODES` (TREE_6 por defecto, TREE_8, TREE_12, TREE_16).
- Compatibilidad directa con el motor chonkmetal en Apple Silicon (Metal) y con checkpoints MLX del objetivo.
- No es un modelo autonomo: no genera texto por si mismo, requiere un modelo objetivo NemoChonk-Nano-95B-A7B.

## Casos de uso

- Servicio de agente de codigo en local sobre Apple Silicon: desplegar chonkmetal con `--slots 4 --context 32768 --reasoning-effort low` y este drafter como `--drafter` para servir tareas de codigo con paridad exacta y 96,8 tok/s de mediana en solitario (2,62x sobre autorregresivo).
- Edicion de ficheros completos en pipelines de refactorizacion: en la prueba de edicion de 859 tokens alcanza 164,5 tok/s (8,34x AL), adecuado para reescrituras masivas de codigo en repositorios.
- Asistentes multi-turno sobre repositorios: con prefijos reales de repositorio no vistos mejora la tasa de aceptacion un 16,5-19,0 % frente al DFlash2 stock, lo que reduce la latencia percibida en sesiones largas con herramientas.
- Sustitucion directa del drafter generico: al compartir el esquema de 81 tensores, se puede cambiar el DFlash2 stock por este modelo sin modificar el motor ni el checkpoint objetivo.
- Evaluacion de tecnicas de decodificacion especulativa: sirve como referencia reproducible de fine-tuning on-policy alineado a cuantizacion Q4 con metricas de aceptacion y KL.
- Despliegue en estaciones de trabajo con memoria unificada: el sobrecoste de ~0,65 GB en Q4_G64 permite anadir aceleracion especulativa a un servidor MLX ya existente sin cambiar de hardware.
- Ajuste de rendimiento por ancho de banda: en chips de mayor ancho de banda (M3/M4 Ultra, M5 Max) se puede subir a TREE_8 para mayor aceptacion por ronda.

## Benchmarks y rendimiento

Los datos publicados se miden en Apple M4 Max (128 GB, 546 GB/s) con objetivo Q4-MXFP4 y 0 discrepancias de paridad.

Sweep de arbol en chonkmetal (objetivo Q4-MXFP4):

| Modo | DFlash2 stock | DFlash2-Code | Delta |
|---|---:|---:|---:|
| LINEAR_8 | 2,65x AL (107,8 tok/s) | 2,89x AL (117,7 tok/s) | +0,24x AL (+9,1 %) |
| TREE_6 (max_nodes=5, por defecto) | 2,76x AL (127,4 tok/s) | 2,95x AL (136,6 tok/s) | +0,19x AL (+9,2 tok/s) |
| TREE_8 (max_nodes=7) | 3,10x AL (124,5 tok/s) | 3,26x AL (135,2 tok/s) | +0,16x AL (+10,7 tok/s) |
| TREE_12 (max_nodes=11) | 3,26x AL | 3,43x AL | +0,17x AL |
| TREE_16 (max_nodes=15) | 3,43x AL | 3,53x AL | +0,10x AL |

Servicio de 4 slots en la misma sesion (temperature=0, reasoning_effort=low):

| Benchmark | MTP-3 nativo | DFlash2 stock (TREE_6) | DFlash2-Code (TREE_6) |
|---|---:|---:|---:|
| Prueba de codigo graduada (5 casos) | 4/5 | 4/5 | 4/5 |
| Mediana en solitario (pruebas superadas) | 89,4 tok/s (2,56x AL) | 94,2 tok/s (2,57x AL) | 96,8 tok/s (2,62x AL, +8,3 % vs MTP-3) |
| Pico en solitario | 102,1 tok/s | 99,0 tok/s | 115,2 tok/s (+12,8 % vs MTP-3) |
| Edicion de fichero completo (859 tok) | 169,2 tok/s (8,42x AL) | 162,2 tok/s (8,10x AL) | 164,5 tok/s (8,34x AL) |
| Prompts multi-turno de repositorio no vistos (6) | 2,374x AL | 2,261x AL | 2,404x AL (+6,3 % vs stock) |

Evaluacion retenida sin solapamiento con entrenamiento (448 anclas por split):

| Split | Metrica | DFlash2 stock | DFlash2-Code | Ganancia |
|---|---|---:|---:|---:|
| Codigo aislado y ediciones de fichero (32 tareas) | TREE_8 AL / KL | 3,174x / 1,680 | 3,255x / 1,517 | +0,081x / -0,163 KL |
| Repos multi-turno no vistos (13 repos) | LINEAR_8 AL | 2,569x | 3,071x | +0,502x (+19,5 %) |
| Repos multi-turno no vistos (13 repos) | TREE_6 AL | 2,674x | 3,116x | +0,442x (+16,5 %) |
| Repos multi-turno no vistos (13 repos) | TREE_8 AL / KL | 2,866x / 1,916 | 3,402x / 1,390 | +0,536x (+18,7 %) / -0,526 KL |
| Repos multi-turno no vistos (13 repos) | TREE_12 AL | 3,067x | 3,650x | +0,583x (+19,0 %) |

## Requisitos de hardware

- VRAM/RAM del drafter: 1,84 GB en BF16 safetensors; en chonkmetal con cuantizacion Q4_G64 el sobrecoste adicional es de ~0,65 GB (fc y CandidateSelector en BF16 exacto).
- Hardware de referencia: Apple M4 Max con 128 GB de memoria unificada y 546 GB/s; el modelo esta orientado a Apple Silicon (Metal, chonkmetal) y checkpoints MLX.
- GPU recomendadas: no disponible para CUDA; el autor solo documenta Apple Silicon. Para mayor aceptacion por ronda recomienda chips de mayor ancho de banda (M3/M4 Ultra, M5 Max) con `CHONKMETAL_DF2_MAX_NODES=7`.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para el objetivo Nano-95B mas el drafter; no se documentan GPUs NVIDIA/AMD.
- Opciones de despliegue: chonkmetal (`chonkmetal serve --model ... --drafter ... --slots 4 --context 32768 --reasoning-effort low`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 136,6 tok/s en TREE_6 (2,95x AL) y 164,5 tok/s en edicion de fichero completo en M4 Max; 96,8 tok/s de mediana en solitario con 4 slots.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Funcion | Rendimiento documentado | Licencia |
|---|---|---:|---|---|---|
| NemoChonk-Nano-95B-A7B-DFlash2-Code | Drafter DFlash2 fine-tuneado | 921,7 M | Aceptacion en codigo/agentes sobre Nano-95B | TREE_6 2,95x AL (136,6 tok/s) en M4 Max | Apache 2.0 |
| TensorFold/NemoChonk-Nano-95B-A7B-DFlash2 | Drafter DFlash2 generico | no disponible | Decodificacion especulativa general | TREE_6 2,76x AL (127,4 tok/s) | no disponible |
| MTP-3 nativo de chonkmetal | Prediccion multi-token nativa | no disponible | Aceleracion integrada del objetivo | 89,4 tok/s mediana; 169,2 tok/s en edicion de fichero | no disponible |

La comparativa con drafters de otros ecosistemas (EAGLE, Medusa) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo NemoChonk-Nano-95B-A7B y chonkmetal no produce texto; el pipeline de Hugging Face figura como no disponible.
- Acoplamiento fuerte al objetivo: el fine-tune esta alineado a Mistral 5 Nano en Q4-MXFP4 y al formato de arbol de chonkmetal; su ventaja puede no transferirse a otros objetivos o cuantizaciones.
- Plataforma: solo se documenta Apple Silicon con Metal y MLX; no hay soporte declarado para CUDA ni para motores como vLLM o llama.cpp.
- Idiomas: no se declaran idiomas soportados; el entrenamiento se centra en codigo y flujos de herramientas en varios lenguajes de programacion.
- Contexto: la longitud de contexto no esta especificada para el drafter; depende del objetivo y de la configuracion del servidor (ejemplo con 32768).
- Repositorio con muy poca traccion (5 descargas, 0 likes) y creado en diciembre de 2026; conviene validar la paridad y el rendimiento en el propio entorno antes de produccion.
- Aunque la licencia es Apache 2.0, el modelo base y el objetivo tienen licencias no detalladas en la informacion disponible; revisar su compatibilidad antes de uso comercial.
- Riesgo de alucinacion: al ser un drafter sin perdida, no introduce tokens distintos de los del objetivo en modo greedy; el riesgo residual depende del modelo objetivo, no del drafter.

## Enlaces

- Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-DFlash2-Code
- Modelo base: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Checkpoint objetivo Q4-MXFP4-MTP-MLX: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
- Motor de inferencia chonkmetal: https://github.com/eyaltoledano/chonkmetal
