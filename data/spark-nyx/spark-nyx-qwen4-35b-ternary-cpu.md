# Spark-NYX/Spark-NYX-Qwen4-35B-Ternary-CPU

## Resumen
SparkQ1-Beta es un modelo de lenguaje de la familia Qwen4-35B-A3B, distribuido por el autor Spark-NYX en Hugging Face, orientado a generación de código y flujos agénticos con tool calling. Se trata de un MoE de 256 expertos (sin poda) cuantizado a Q2_64 (2,50 bits por peso, bloque asimétrico de 64, derivado de pesos Q8_0) y empaquetado en el formato propietario `.q4core` de 11,19 GB, pensado para ejecutarse en GPU de consumo de 8 GB.

Su relevancia práctica radica en el motor propietario que lo acompaña: `q4engine-cuda` V6.1, incluido en el repositorio bajo `engine/`, con kernels CUDA diseñados específicamente para este modelo (Pair-MoE con deduplicación de expertos, DeltaNet de paso único en 64 KB de SMEM, Split-K Flash-Decoding, caché KV híbrida K8V4) y decodificación especulativa mediante la cabeza MTP integrada `blk.40`, con tasas de aceptación declaradas del 85-91%.

El autor reporta una ventana de contexto de hasta 65.536 tokens sobre 8 GB de VRAM, con alrededor del 51% de los expertos residentes en GPU, y velocidades de 98,29 tok/s en decodificación (prompt corto) y 642,8 tok/s en prefill (prompt de 1.546 tokens) en una RTX 4060 Laptop de 8 GB GDDR6 (`sm_89`). El repositorio es de reciente creación (diciembre de 2026), cuenta con una única descarga y un único «like» en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida DeltaNet + QSA, 256 expertos (sin poda), base `Qwen4-35B-A3B` |
| Parametros totales | 35B (denominación de la base `Qwen4-35B-A3B`; recuento exacto no disponible) |
| Parametros activos | 3B (denominación «A3B» de la base; recuento exacto no disponible) |
| Longitud de contexto | Hasta 65.536 tokens (`--ctx 65536 --kv-type k8v4`) |
| Tipos de cuantizacion | Q2_64 (2,50 bpw asimétrico en bloque de 64, origen Q8_0); caché KV en `k8v4`, `q8` o `q4` |
| Idiomas soportados | Inglés e indonesio (`en`, `id`, según metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.q4core` (propietario, incompatible con llama.cpp, Ollama y vLLM) |

## Arquitectura y entrenamiento
La base declarada es `Qwen4-35B-A3B`, un transformer de mezcla de expertos con 256 expertos y arquitectura híbrida DeltaNet (atención lineal de estado) más QSA. La cuantización Q2_64 opera con 64 valores por bloque y escala asimétrica de 2,50 bits por peso, partiendo de pesos Q8_0; se conservan los 256 expertos completos, sin podado. La cuantización de la caché KV se implementa en bloques contiguos de 32 tokens alineados a 16 bytes, con claves en INT8 de alta precisión y valores en 4 bits asimétricos (configuración `K8V4`, 9,28 KiB/token; 594 MiB a 64K de contexto, frente a 748 MiB en `q8` y 440 MiB en `q4`).

Incluye una cabeza de predicción multificha (MTP) integrada, identificada como `blk.40`, que actúa como decodificación especulativa con reversión de la caché KV en caso de rechazo. La model card no documenta datos de entrenamiento (número de tokens, composición del corpus) ni fases de RLHF o DPO; tampoco se describe el proceso de cuantización más allá del origen Q8_0 y el esquema de bloques. La ingeniería diferencial está en el motor `q4engine-cuda` V6.1: deduplicación de expertos Pair-MoE sin sincronización, DeltaNet en un único paso con 64 KB de SMEM, Split-K Flash-Decoding en 64 bloques, prefill por chunks de 512 tokens con GEMM FP16 en Tensor Cores vía cuBLAS, muestreo Top-256 en GPU con penalización de repetición de 256 tokens, pretokenizador BPE oficial de Qwen4 (247.587 fusiones) y un rompelazos de n-gramas a nivel de token que cierra las etiquetas think automáticamente ante bucles verbatim de 16 tokens.

## Capacidades
- Generación de texto y razonamiento en modo «thinking», con parámetros de muestreo declarados (temp=0,60, top_p=0,95, top_k=20, min_p=0,05).
- Generación de código en Python y C++; la evaluación interna reporta 8/12 (66,7%) en Pass@1 y 5/5 (100%) en depuración y parcheo.
- Tool calling y function calling con API compatible con OpenAI (`tools` / `tool_calls`) y coerción estricta de tipos JSON; la evaluación reporta 6/8 (75%) con 8/8 de JSON válido.
- Flujos agénticos de varios pasos, con caché de estado de prefijo (`StateSnapshot`) y rompelazos de bucles por n-gramas.
- Recuperación en contexto largo: 3/3 (100%) en un test needle de ~13,5K tokens.
- Decodificación especulativa integrada mediante la cabeza MTP `blk.40` (aceptación declarada del 85-91%).
- Multilingüe limitado a inglés e indonesio según los metadatos; el pretokenizador cubre tokens nativos de código, CSS y rutas.
- No se declaran capacidades de visión ni de audio.

## Casos de uso
- **Generación de código en local sobre portátil con GPU de 8 GB:** el modelo cabe en VRAM con un 51% de los expertos residentes y 64K de contexto, lo que permite un asistente de código sin conexión a la nube en una RTX 4060 Laptop u equivalente (`sm_89`).
- **Depuración y parcheo automatizado de fragmentos Python/C++:** la evaluación interna reporta 5/5 en corrección de errores al primer intento; encaja en pipelines que reciben un fallo de test unitario o de compilación con `g++ -O2` y devuelven un parche.
- **Agentes con tool calling compatible con OpenAI:** la API nativa `tools`/`tool_calls` permite sustituir un endpoint remoto por este servidor local (`q4_server_cuda`) en orquestadores que ya hablan el esquema de OpenAI, con coerción estricta de enteros en parámetros como `start_line`/`end_line`.
- **Análisis de repositorios medianos con ventana larga:** 65.536 tokens de contexto y 594 MiB de caché KV en configuración `k8v4` permiten cargar varios ficheros de código de una vez; la prueba needle de ~13,5K tokens reporta 100% de recuperación verbatim.
- **Prefill rápido en pipelines por lotes cortos:** los 642,8 tok/s de prefill con 1.546 tokens y los 98,29 tok/s de decodificación con prompt corto lo hacen apto para clasificación, resumen o extracción de estructuras repetitivas con autocompletado especulativo MTP.
- **Agentes de navegación y edición de ficheros en sistemas de desarrollo integrado:** el pretokenizador oficial Qwen4 evita la fragmentación en tokens de CSS, HTML, JS y rutas (por ejemplo `-family`, `-sizing`, `.css`, `/path`), lo que mejora la fidelidad en tareas que manipulan ficheros concretos.
- **Prototipado de investigación en cuantización extrema:** el repositorio incluye el código del motor (`engine/`), por lo que sirve para estudiar Q2_64 con bloque asimétrico de 64, décodificación especulativa MTP y caché KV híbrida en GPUs de consumo.

## Benchmarks y rendimiento
Los datos disponibles provienen de mediciones del propio autor, no de evaluaciones externas.

**Evaluación de calidad (`eval_v4_results.json`, `--vram-mb 5000 --ctx 16384`, temperatura 0,0):**

| Categoria | Resultado | Notas |
|---|---|---|
| Pass@1 en código (Python y C++) | 8/12 (66,7%) | 5/8 Python, 3/4 C++ compilado con `g++ -O2` |
| Depuración y parcheo | 5/5 (100,0%) | Corrección al primer intento |
| Tool calling agéntico (`tools`) | 6/8 (75,0%) | 8/8 JSON válido; coerción estricta de enteros corregida |
| Recuperación en contexto largo (~13,5K tok) | 3/3 (100,0%) | Needles al inicio, medio y final |
| Global | 22/28 (78,6%) | Incluye la corrección de coerción estricta; antes: 21/28 (75,0%) |

**Velocidad en RTX 4060 Laptop 8 GB GDDR6 (`sm_89`, 15 GiB de RAM), prompt de 1.546 tokens:**

| Configuracion | Prefill | Decode | Precision MTP | Cache hit |
|---|---|---|---|---|
| Baseline (1.476 tok) | 48.366 ms (30,5 tok/s) | 24,69 tok/s | — | — |
| V4 MTP `blk.40`, `--vram-mb 5000` | 2.608,6 ms (592,7 tok/s, 19,4x) | 55,37 tok/s | 29/34 (85,3%) | 80,3% |
| V4 No-MTP, máximo automático | 2.491,4 ms (620,5 tok/s) | 57,30 tok/s | — | 83,5% |
| V4 MTP `blk.40`, máximo automático (7.505,9 MiB, 56,8% expertos en GPU) | 2.405,2 ms (642,8 tok/s, 21,1x) | 74,91 tok/s | 29/34 (85,3%) | 91,5% |
| V6 con `K8V4` a 64K, decodificación en 13.916 tok | no disponible | 44,17 tok/s | no disponible | 100% de recuperación needle verbatim |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- **VRAM para los pesos:** 11,19 GB de fichero `.q4core`; el motor admite reparto parcial, con valores de referencia de 5.000 MiB (34,4% de expertos en GPU) y 7.505,9 MiB (56,8% de expertos en GPU).
- **Caché KV:** 594 MiB a 64K de contexto en `k8v4`, 748 MiB en `q8` y 440 MiB en `q4`.
- **GPU probada:** RTX 4060 Laptop, 8 GB GDDR6, `sm_89`, 24 SM; el motor satura los 24 SM en Split-K Flash-Decoding.
- **GPU recomendadas por arquitectura:** no disponible (el autor no publica lista de GPUs validadas aparte del caso `sm_89`); se requiere soporte de CUDA con `__dp4a`.
- **Cabe en GPU de consumo:** sí, en un equipo de 8 GB de VRAM con al menos 15 GiB de RAM de sistema, a cambio de mantener parte de los expertos en memoria anfitriona.
- **Opciones de despliegue:** exclusivamente `q4engine-cuda` V6.1 (código en `engine/`), con servidor `q4_server_cuda` y caché de prefijo; incompatible por diseño con llama.cpp, Ollama y vLLM.
- **Throughput y latencia declarados:** 98,29 tok/s en decodificación con prompt corto (MTP `blk.40`), 74,91 tok/s con prompt de 1.546 tokens y VRAM máxima, 44,17 tok/s a 13.916 tokens de contexto, 642,8 tok/s de prefill con 1.546 tokens y 603,4 tok/s en configuración sin MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SparkQ1-Beta (Qwen4-35B-A3B, Q2_64) | 35B MoE, 256 expertos, ~3B activos | 65.536 tokens | 78,6% global en suite propia del autor; 66,7% Pass@1 en código | Apache 2.0 | Hugging Face: `Spark-NYX/Spark-NYX-Qwen4-35B-Ternary-CPU` |
| Base `Qwen4-35B-A3B` en Q8_0 | 35B MoE, 256 expertos | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Otras cuantizaciones del mismo modelo (GGUF, AWQ, GPTQ) | 35B MoE | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

La comparación con alternativas equivalentes en formato `.q4core`, en tamaño o en tarea no está disponible en la información proporcionada; los datos de rendimiento publicados no son comparables con suites estándar (MMLU, HumanEval, GSM8K) por no haberse publicado.

## Limitaciones y advertencias
- **Formato y motor propietarios:** los pesos `.q4core` sólo funcionan con `q4engine-cuda`; no hay soporte para llama.cpp, Ollama, vLLM ni otros backends habituales, lo que bloquea integraciones estándar y obliga a compilar el motor incluido en `engine/`.
- **Cuantización agresiva:** Q2_64 (2,50 bpw) suele degradar la precisión respecto a cuantizaciones de 4 u 8 bits; no hay evaluación comparativa externa frente a Q8_0 ni frente a otros modelos.
- **Evaluaciones autoinformadas y de muestra pequeña:** la suite es del propio autor, con 28 ítems a temperatura 0,0 y una corrección posterior de la coerción de enteros, lo que introduce sesgo de evaluación y una mejora no verificada de forma independiente.
- **Idiomas limitados:** inglés e indonesio; no se declara soporte de castellano ni de otros idiomas, por lo que no es fiable para producción en español.
- **Riesgo de alucinación:** no hay datos externos sobre tasas de alucinación; el rompelazos de n-gramas puede cerrar etiquetas think de forma artificial, lo que conviene validar en cada caso.
- **Licencia:** Apache 2.0 permite uso comercial, pero el marco de dependencias (motor CUDA propio, kernel `__dp4a`, `sm_89`) implica requisitos de compilación y compatibilidad de GPU no documentados más allá del caso probado.
- **Repositorio recién creado:** 0 descargas y 1 «like» en el momento de la consulta; sin verificación comunitaria, sin datos de entrenamiento documentados y sin ficha de errores de referencia.
- **Memoria dividida entre VRAM y RAM:** parte de los expertos reside en memoria anfitriona, por lo que el rendimiento depende del ancho de banda de PCIe y de la RAM disponible (15 GiB probados).
- **No documentado:** metodología de cuantización, datos de entrenamiento, fases de RLHF/DPO, sesgos conocidos y resultados en benchmarks estándar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Spark-NYX/Spark-NYX-Qwen4-35B-Ternary-CPU
- Motor incluido en el repositorio: directorio `engine/` del mismo repositorio (ruta `engine/`)
- Fichero de evaluación: `eval_v4_results.json` dentro del repositorio
- Tokenizador: `merges.txt` y `vocab.tsv` dentro del repositorio
- Pesos principales: `qwen4_35b_256e_q2_64_q8_0src.q4core` dentro del repositorio
- Otros enlaces (paper, blog, demo, repositorio de Qwen4): no disponibles en la información proporcionada
