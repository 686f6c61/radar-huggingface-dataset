# nextsideai/JjamTong-10B-v1-1225

## Resumen

JjamTong-10B-v1-1225 (nombre interno `Tri-Strata-10.1B-A4.4B`) es un modelo experimental de 10.100 millones de parametros totales con 4.400 millones activos por token, publicado por nextsideai el 26 de diciembre de 2026 bajo licencia derivada de Gemma. No es un modelo entrenado desde cero: es un injerto horizontal entre familias (`cross-family grafting`) que conserva intacta la espina de 42 capas de `google/gemma-4-E4B-it` y le anade, en las 21 capas pares, dos bancos de expertos MoE dispersos cosechados de `Qwen/Qwen4-35B-A3B` (672 expertos) y de `thinkingmachines/Inkling-2-Mini-Base` (336 expertos), con enrutado Top-2.

El objetivo declarado es construir un modelo capaz de correr en una unica GPU de consumo de 8 GB (una AMD Radeon RX 7600, con 5,07 GB de VRAM reservada en pico) mediante cuantizacion 4-bit Walsh-Hadamard `H_128 MXINT4`, poda de vocabulario de 262.144 a 65.536 tokens y decodificacion compartida de KV en las 18 capas superiores. La propuesta conceptual se inspira en SOLAR-10.7B, pero sustituye el escalado vertical de profundidad por escalado horizontal de anchura dispersa.

Es relevante ahora porque demuestra un metodo de reutilizacion de pesos abiertos entre familias distintas sin reentrenamiento masivo y con presupuesto de hardware minimo. Sin embargo, el propio autor advierte que se trata de una version experimental bajo restricciones de hardware, con una alineacion de solo unas 100 iteraciones y sin haber recuperado aun la fidelidad de los modelos fuente sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion deslizante/completa 5:1, injerto MoE horizontal sobre espina densa, KV sharing en 18 capas y Cross-MLA sobre hub latente |
| Parametros totales | 10,1B (`Tri-Strata-10.1B-A4.4B`) |
| Parametros activos | 4,4B (MoE Top-2 por capa; 2 bancos de expertos en 21 capas pares) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXINT4 4-bit Walsh-Hadamard `H_128` con grupo `G=128` para FFN de host y expertos donantes; PLE en 4-bit; atencion, normas, routers y puentes en BF16 |
| Idiomas soportados | ingles (`en`), coreano (`ko`) |
| Licencia | `other` (nombre `gemma`, terminos en https://ai.google.dev/gemma/terms) |
| Formato de pesos | PyTorch (`pytorch`), repo de 7,6 GB; adaptadores en `tri_strata_adapters_v2` `.pt` (1.052,7 MiB) |

## Arquitectura y entrenamiento

La espina huésped es `google/gemma-4-E4B-it` sin modificar en ningun tensor congelado: `d_host = 2560`, `h_host = 10240` con GeGLU `tanh`, 8 cabezas de consulta y 2 de clave/valor, patron `5:1` deslizante/completa repetido 7 veces (capas completas en L05, L11, L17, L23, L29, L35 y L41), ventana deslizante `W = 512` con `head_dim = 256` y `θ = 1e4`, atencion completa con `head_dim = 512` y RoPE proporcional `0.25` (128 rotacionales y 384 no posicionales) con `θ = 1e6`, `q_norm`, `k_norm`, `v_norm` sin parametros, `scale = 1.0` y `final_logit_softcapping = 30.0`.

Sobre las 21 capas pares (L00..L40) se injertan dos bancos de expertos: 32 expertos por capa (672 en total) de `Qwen/Qwen4-35B-A3B`, con `d_qwen = 2048`, `h_qwen = 512`, SwiGLU y enrutado softmax top-k; y 16 expertos por capa (336 en total) de `thinkingmachines/Inkling-2-Mini-Base`, decodificados desde NVFP4/MXFP8, con `d_ink = 2304`, `h_ink = 1152`, sigmoide sesgada normalizada top-k y SwiGLU con saturacion (`4 tanh(0.25 h_1)` y `25 tanh(0.04 h_3)`). En ambos casos se cosecha solo una parte de los expertos disponibles por capa (`32/256` por capa de Qwen4 y `16/128` por capa de Inkling-2).

La conexion entre familias se resuelve con puentes de subespacio (`init_bridges_svd.py`, unos 552M de parametros entrenables en 344 tensores): alineacion por subespacio singular principal Top-256 completada con QR ortogonal de rango completo sobre las `min(d_host, d_donor)` dimensiones, mas `in_norm` de RMS unitario y compuertas inicializadas a cero (`γ_Q = 0`, `γ_I = 0`, `strata_gate = 0`) para anular el impacto en el paso 0. Las capas superiores L24..41 reutilizan directamente las cache KV de L22 (deslizante) y L23 (completa) con 0 bytes extra de cache, y consultan un hub latente en L23 que comprime los estados ocultos a `(Z_C = 512, Z_R = 64)` mediante `StrataCrossMLA` de 8 cabezas (`Q/K = 128`, `V = 64`).

Incluye embeddings por capa (`PLE`, `d_ple = 256`) y vocabulario BPE podado de 262.144 a 65.536 tokens (8.316 de 1-2 caracteres ASCII, 4.678 tokens coreanos, 53.342 de codigo y matematicas, 140.924 merges BPE retenidos). Los tags de la model card indican uso de RLVR, GRPO, SDPO y model soup sobre el dataset `aimar00/OpenFrontier-10K`, pero el autor no publica el detalle del proceso de entrenamiento ni el numero de tokens; lo descrito es una alineacion de unas 100 iteraciones.

## Capacidades

- Generacion de texto y razonamiento encadenado en ingles y coreano.
- Ingenieria de software y resolucion de tareas SWE: los tags incluyen `swe`, `rlvr` y `grpo`, y mas de 53.000 tokens del vocabulario estan dedicados a codigo y matematicas.
- Capacidad de matematicas y codigo reforzada por el vocabulario de codigo/matematicas retenido tras la poda.
- Routing MoE disperso con Top-2 expertos activos por capa donante, lo que reduce el coste por token a 4,4B parametros activos.
- Atencion de contexto largo mediante patron hibrido deslizante/completa y KV sharing en las 18 capas superiores, que ahorra memoria de cache.
- Soporte multilingue limitado a ingles y coreano.
- Despliegue en hardware NVIDIA CUDA y AMD ROCm sin dependencia obligatoria de ROCm.
- Modo de razonamiento: no disponible (no se documenta un modo thinking explicito; si la implementacion usa etiquetas think, no se detallan en la card).
- Tool calling y function calling: no disponible (no se documenta soporte explicito).
- Vision y audio: no disponible (el pipeline declarado es `text-generation`).

## Casos de uso

- Despliegue en estaciones de trabajo de consumo: un modelo de 10,1B con 4,4B activos que cabe en 5,07 GB de VRAM pico permite ejecutar inferencia local en GPUs de 8 GB como la RX 7600, util para prototipado sin acceso a cluster.
- Evaluacion de tecnicas de model merging e injerto entre familias: el checkpoint sirve como caso de estudio reproducible de alineacion de subespacios, ortogonalizacion QR y compuertas de inicializacion a cero.
- Investigacion sobre cuantizacion MXINT4 con transformada de Walsh-Hadamard: la combinacion `H_128` con grupo 128 y BF16 en atencion/normas ofrece una referencia practica para medir perdida de fidelidad frente a BF16.
- Asistente de codigo en local para tareas acotadas: gracias al vocabulario de codigo y matemáticas retenido, puede usarse para autocompletado y generacion de fragmentos en entornos sin salida a internet, siempre que se validen las salidas.
- Procesamiento de texto en ingles y coreano en entornos embebidos: con 18 capas con KV compartida, el coste de cache se reduce, lo que favorece aplicaciones de resumen o clasificacion de documentos en dispositivos con poca memoria.
- Banco de pruebas para pipelines vLLM, llama.cpp u Ollama orientados a modelos MoE cuantizados, comparando throughput y consumo de VRAM frente a modelos densos de tamano equivalente.
- Demostracion de despliegue con memoria PLE por flujos desde RAM fijada, util en escenarios donde la tabla de embeddings no cabe completa en VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card incluye una comparativa cualitativa frente a SOLAR-10.7B en la que destaca `10,1B Total / 4,4B Active` frente a `10,7B Total / 10,7B Active` y un shock de union en el paso 0 del `0,0%` frente al alto de SOLAR, pero sin metricas de calidad. El documento menciona asimismo que la comparacion de la tabla A se hace contra la misma espina huésped cuantizada/prunada `MXINT4` `65K` con `γ = 0`, no contra `Gemma 4 E4B IT` en BF16 a 262K.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JjamTong-10B-v1-1225 | 10,1B | 4,4B | no disponible | `other` (gemma) | Hugging Face |
| SOLAR-10.7B | 10,7B | 10,7B | no disponible | no disponible | no disponible |
| Gemma 4 E4B IT | no disponible | no disponible | no disponible | gemma | Hugging Face |
| Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Requisitos de hardware

- VRAM estimada: 5,07 GB de VRAM reservada en pico en una AMD Radeon RX 7600 de 8 GB, segun la model card; el repo pesa 7,6 GB.
- GPU recomendadas: AMD Radeon RX 7600 (referencia declarada) y GPU NVIDIA CUDA (T4, L4, A100 citadas como ejecucion CUDA nativa); ROCm no es obligatorio.
- GPU de consumo: disenaado para una GPU de consumo de 8 GB; el propio autor cita la RX 7600.
- Opciones de despliegue: libreria PyTorch (`library_name: pytorch`); los tags mencionan `rocm` y `cuda`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Memoria por componentes: atencion y normas en BF16; FFN y expertos donantes en MXINT4 `H_128` (`G=128`); PLE en 4-bit con streaming desde RAM fijada; adaptadores en BF16 (1.052,7 MiB).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JjamTong-10B-v1-1225 | 10,1B / 4,4B | no disponible | sin benchmarks publicados | `other` (gemma) | Hugging Face |
| SOLAR-10.7B | 10,7B / 10,7B (denso) | no disponible | no disponible (referencia conceptual) | no disponible | no disponible |
| Gemma 4 E4B IT (fuente huésped) | no disponible | no disponible | no disponible | gemma | Hugging Face |
| Qwen4-35B-A3B (fuente donante) | no disponible / A3B | no disponible | no disponible | no disponible | Hugging Face |
| Inkling-2-Mini-Base (fuente donante) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Release experimental bajo restricciones de hardware: el propio autor indica que no ha recuperado aun las perdidas de fidelidad y alineacion frente a los modelos fuente sin modificar (`Gemma 4 E4B IT`, `Qwen4-35B-A3B`, `Inkling-2-Mini-Base`).
- Presupuesto de alineacion minimo: aproximadamente 100 iteraciones de alineacion, lo que limita la cobertura de comportamiento y el ajuste de instrucciones.
- Cuantizacion agresiva: todas las FFN de host y los expertos donantes estan en MXINT4 con grupo 128, lo que introduce perdida numerica adicional frente a BF16.
- Poda de vocabulario: de 262.144 a 65.536 tokens; los tokens fuera de ingles, coreano y codigo/matematicas quedan fuera.
- Cosecha parcial de expertos: 32 de 256 por capa de Qwen4 y 16 de 128 por capa de Inkling-2, por lo que no se aprovecha la capacidad completa de los donantes.
- Idiomas: solo ingles y coreano declarados; no hay soporte documentado de castellano ni de otros idiomas.
- Soporte de tool calling, agentes, vision y audio: no documentado; no debe asumirse en produccion.
- Riesgo de alucinacion: no cuantificado; al ser un modelo en alineacion incipiente, conviene validar las aqui salidas en cualquier uso crítico.
- Licencia: `other` con nombre `gemma`, sujeta a los terminos de https://ai.google.dev/gemma/terms; deben revisarse las restricciones de uso comercial y de redistribucion derivadas de la licencia de la espina huésped.
- Sesgos: no documentados en la informacion disponible, pero heredados parcialmente de las tres familias fuente y del dataset `aimar00/OpenFrontier-10K`.
- Contexto maximo: no se especifica la longitud de contexto efectiva, por lo que no debe planificarse despliegue con ventanas largas sin medirla.
- Madurez de la release: 0 descargas y 1 like en el momento de la publicacion, sin senales de adopcion ni soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/nextsideai/JjamTong-10B-v1-1225
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Modelo base huésped: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base donante A: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base donante B: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
