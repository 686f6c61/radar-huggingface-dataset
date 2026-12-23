# qwegnai/Qwen3.8-Flash-Next-hq8g32-hq4g64

## Resumen

Qwen3.8-Flash-Next-hq8g32-hq4g64 es un pack de pesos cuantizados de Qwen/Qwen3.8-Flash-Next, publicado por el usuario qwegnai, pensado exclusivamente para el motor de inferencia Qwegn (un runtime en Swift + Metal 4 para Apple Silicon). No es un checkpoint en safetensors, GGUF ni MLX: utiliza los contenedores propios QWP1 y QNGRAM v3, por lo que solo carga en Qwegn v0.14.0 o superior (se recomienda v0.52.1+).

El modelo base es un MoE híbrido de 48 capas (12 capas de Query-Aware Sparse Attention y 36 capas Gated-DeltaNet), con 512 expertos (10 enrutados + 1 compartido activos), Hyper-Connections de 4 ramas, embeddings por capa (PLE) de 4-gramas y cabeza MTP-3. El pack combina cuantización Hadamard mixta HQ8_G32 en el tronco denso y HQ4_G64 en los expertos MoE enrutados (71,29 GiB, 4,75 bits por parámetro) con tablas PLE VQ2_G32 de 2 bits (27,13 GiB), para un total de 98,42 GiB en disco, un 23,73 GiB menos que la versión anterior.

Su relevancia práctica es que permite ejecutar un modelo de 128,80 B parámetros del tronco con contexto nativo de 262.144 tokens (verificado hasta 1.048.576) íntegramente en memoria unificada de un Mac de 128 GB, con decodificación especulativa y caché de prefijo, algo inviable con pesos en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 12 capas QSA (Query-Aware Sparse Attention) + 36 capas GDN (Gated-DeltaNet), 48 capas en total, Hyper-Connections de 4 ramas, MTP-3, torre de visión |
| Parametros totales | 128,80 B en el tronco `.qwp` + 320.001.536 × 160 filas de PLE N-gram |
| Parametros activos | 10 expertos enrutados + 1 compartido de 512 (cifra exacta de parámetros activos no disponible) |
| Longitud de contexto | 262.144 tokens nativos; verificado hasta 1.048.576 (1M) con QSA/LSA nativas (`model.qlsa` incluido) |
| Tipos de cuantizacion | HQ8_G32 (3,36% de pesos), HQ4_G64 (95,74%), BF16 (0,90%), media de 4,75 bits/param; PLE en QNGRAM v3 VQ2_G32 (2 bits, 90 bytes/fila) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 + QNGRAM v3 (contenedores propios de Qwegn); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un MoE híbrido de 48 capas que alterna 12 capas de Query-Aware Sparse Attention (QSA) con 36 capas de Gated-DeltaNet (GDN), un mecanismo de recurrencia lineal que reduce el coste de atención en secuencias largas. Cada capa MoE dispone de 512 expertos, de los que se activan 10 enrutados más 1 compartido. Se añaden Hyper-Connections de 4 ramas para el flujo residual, Per-Layer Embeddings (PLE) basados en 4-gramas (320.001.536 filas de 160 dimensiones), una cabeza de predicción multi-token MTP-3 y una torre de visión.

El pack aplica cuantización Hadamard mixta: HQ8_G32 en el tronco denso y HQ4_G64 en los expertos enrutados, con un 0,90% de pesos mantenidos en BF16. El autor reporta una KLD 2,62 veces menor frente a BF16 que la cuantización uniforme HQ4_G32. Las tablas PLE se comprimen con QNGRAM v3 VQ2_G32, un codebook esférico `e-means` de 2 bits y 90 bytes por fila, que reduce el tamaño de 50,86 GiB a 27,13 GiB (-46,7%). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo de razonamiento (etiquetas think) desactivable mediante `--no-thinking`.
- Generación de código: el autor reporta 10/10 en Code-10 y 93,9% en EvalPlus HumanEval.
- Matemáticas y razonamiento científico: 19/25 en AIME25, 22/25 en SuperGPQA, 17/24+1/1 en GPQA y 93,3% en GSM8K 5-shot según las evaluaciones del autor.
- Capacidades de visión mediante torre de visión (desactivable con `--no-load-vision` para ahorrar 28,48 GiB de RAM).
- Contexto largo: 262.144 tokens nativos y escalado verificado hasta 1M con atención dispersa nativa.
- Decodificación especulativa con DFlash 2 y MTP-3, y caché de prefijo de dos niveles (`.qwcache`).
- Capacidades de agente y flujo multi-paso: 76/88 (86,4%) en la evaluación agentic de `llmprobe`.
- Soporte multilingüe: no disponible (no se declaran idiomas en la model card).
- Soporte de tool calling / function calling: no se documenta explícitamente en la información disponible.

## Casos de uso

- Asistente de código local en Mac: con 121,4 tok/s en decodificación greedy de código y 93,9% en EvalPlus HumanEval, el pack permite autocompletado y generación de funciones en un portátil Apple Silicon sin conexión a la nube.
- Análisis de repositorios completos: el contexto nativo de 262.144 tokens y el escalado verificado a 1M permiten cargar varios ficheros fuente o un árbol de proyecto entero en una sola petición para tareas de revisión y refactorización.
- Atención al cliente o chat multi-turno con documentos extensos: la caché de prefijo reduce el TTFT de 113–155 ms en frío a 7–11 ms, lo que hace viable mantener conversaciones largas con un contexto documental fijo precargado.
- Procesamiento de documentos con visión: la torre de visión permite extraer información de capturas, diagramas o páginas escaneadas; en Macs de menos RAM se puede desactivar la visión y ahorrar 28,48 GiB.
- Razonamiento científico y matemático asistido: los resultados del autor en AIME25, SuperGPQA y GPQA lo sitúan como herramienta de apoyo en problemas de nivel competición, ejecutable en local.
- Pipelines de agentes con múltiples pasos: la puntuación del 86,4% en la evaluación agentic y la decodificación especulativa con DFlash 2 permiten orquestar tareas encadenadas con latencia baja.
- Servidor de inferencia local para equipos pequeños: con 4 streams concurrentes a 134,5 tok/s agregados y modo servidor (`forced-192`), puede atender a varios usuarios desde un único Mac de 128 GB.

## Benchmarks y rendimiento

Los datos proceden de las evaluaciones del propio autor en un Apple M5 Max (128 GB de memoria unificada, GPU de 40 núcleos, 585 GB/s) con Qwegn v0.20.5–v0.52.1. No hay comparativas independientes publicadas.

| Metrica | Resultado |
|---|---|
| Prefill 4K / 8K (pico) | 2.947,3 / 3.034,8 tok/s |
| Prefill 32K / 65K / 256K / 1M | 2.724,7 / 2.385,1 / 1.839,7 / 1.887,6 tok/s |
| TTFT en frío / con caché de prefijo | 113–155 ms / 7–11 ms |
| Decodificación estándar (serial) | 53,4–81,5 tok/s |
| Decodificación especulativa DFlash 2 (greedy, código) | 121,4 tok/s |
| Decodificación especulativa DFlash 2 (T=1.0, código / matemáticas) | 116,9 (pico 125,8) / 125,9 (pico 147,9) tok/s |
| Decodificación especulativa MTP-3 (novel) | 95,1–113,7 tok/s |
| Decodificación predecible (GPU PLE / copy ring) | 177,2 / 145,4 tok/s |
| Agregado con 4 streams concurrentes | 134,5 tok/s |
| EvalPlus HumanEval | 93,9% base / 92,1%+ (154/164) |
| EvalPlus MBPP | 91,5% base / 77,8%+ (346/378) |
| GSM8K 5-shot (n=30) | 93,3% |
| IFEval (n=30) | 87,8% |
| Core-92 (`--no-thinking`) | 75/92 (82%) |
| Hard-50 (`--no-thinking`) | 44/50 (88%) |
| Agentic (`llmprobe`) | 76/88 (86,4%) |

## Requisitos de hardware

- Almacenamiento: 98,42 GiB en disco (71,29 GiB de `model.qwp` + 27,13 GiB de `assets/ngram.bin`).
- VRAM/RAM: el pack completo cabe en memoria unificada de un Mac de 128 GB, con la tabla PLE 100% residente en la GPU Metal. En equipos con menos RAM se puede hacer streaming desde NVMe con `--stream-ngrams --no-load-vision`, lo que ahorra 28,48 GiB.
- GPU recomendadas: Apple Silicon M1–M5 (requiere macOS 26.2+). El autor reporta mejoras específicas en GPUs M3/M4/M5 Pro (`.gpr96Pro`) con Qwegn v0.52.1+.
- No es compatible con GPUs NVIDIA ni AMD: el runtime Qwegn es Swift + Metal 4 y los pesos usan contenedores propios.
- Opciones de despliegue: exclusivamente el motor Qwegn (`brew install --cask qwegnai/tap/qwegn`), con CLI, modo servidor y API. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 7–11 ms con caché de prefijo; decodificación entre 53,4 y 177,2 tok/s según modo (serial, especulativa o predecible); 134,5 tok/s agregados con 4 streams.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base en BF16 ni de otros packs cuantizados del mismo modelo, por lo que la comparativa se limita a los datos declarados por el autor.

| Aspecto | Este pack (HQ8+HQ4, VQ2 PLE) | PLE q8g32 (versión anterior, según el autor) | Modelo base Qwen3.8-Flash-Next en BF16 |
|---|---|---|---|
| Tamano en disco | 98,42 GiB | 122,15 GiB | no disponible |
| Bits por parametro | 4,75 (tronco) + 2 (PLE) | 8 (PLE) | 16 |
| Contexto | 262.144 nativo, 1M verificado | 262.144 nativo | 262.144 nativo (según el pack) |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Runtime | Qwegn (Apple Silicon) | Qwegn | no disponible |

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos usan contenedores QWP1 y QNGRAM v3 que solo carga Qwegn v0.14.0+ en Apple Silicon con macOS 26.2+. No funcionan en vLLM, llama.cpp, Ollama, TGI ni MLX.
- Todos los benchmarks son autoinformados por el autor del pack, con muestras pequeñas en varios casos (n=30 en IFEval y GSM8K) y sin validación independiente.
- La cuantización a 4,75 bits en el tronco y 2 bits en las tablas PLE introduce pérdida frente a BF16; el autor reporta una KLD 2,62 veces menor que HQ4_G32 uniforme, pero no se publican métricas absolutas de degradación.
- Idiomas soportados no declarados: no hay garantía documentada de rendimiento multilingüe.
- Riesgo de alucinación inherente a modelos de lenguaje de este tamaño; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponible.
- El soporte de tool calling no está documentado explícitamente, aunque la evaluación agentic sugiere cierta capacidad.
- El requisito de 128 GB de memoria unificada para tener el pack completo residente limita su uso a configuraciones de gama alta; el modo streaming desde NVMe reduce la RAM pero aumenta la latencia.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-Flash-Next-hq8g32-hq4g64
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del motor Qwegn: https://github.com/qwegnai/qwegn
- Sitio web de Qwegn: https://qwegn.app
