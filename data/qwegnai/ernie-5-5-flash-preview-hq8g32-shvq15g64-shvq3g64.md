# qwegnai/ERNIE-5.5-Flash-Preview-hq8g32-shvq15g64-shvq3g64

## Resumen

ERNIE-5.5-Flash-Preview-hq8g32-shvq15g64-shvq3g64 es un pack de pesos cuantizados de alta precision del modelo MoE Baidu ERNIE-5.5-Flash-Preview (280B parametros totales, 14B activos), publicado por el usuario qwegnai. No es un modelo entrenado desde cero ni un checkpoint en formato estandar: es un contenedor propietario `QWP1` disenado exclusivamente para el motor de inferencia Qwegn (Swift 6.2 + Metal 4) sobre Apple Silicon, con cuantizacion mixta que combina `HQ8_G32` en el tronco denso y atencion, y cuantizacion vectorial esferica Hadamard (`SHVQ15_G64` / `SHVQ3_G64`) en los expertos enrutados del MoE.

El pack comprime los 280B parametros hasta 81,57 GiB (2,52 bits por parametro) e incluye un drafter especulativo `DSpark`, un indice disperso `FlashIndexer` y un indice `QLSA`. Su relevancia radica en que permite ejecutar un modelo de 280B parametros con 1.048.576 tokens de contexto de forma 100% residente en un Mac de 128 GB de memoria unificada, algo inviable con safetensors en BF16 o con GGUF convencional.

Conviene senalar que la ficha describe un artefacto de terceros sobre el modelo base de Baidu: los datos de arquitectura y benchmarks provienen de la model card del cuantizador y de las mediciones del motor Qwegn, no de documentacion oficial de Baidu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`ernie5_5_moe`): 43 capas, 37 HCA (Heavily Compressed Attention 128:1) con SWA de 128 tokens + 6 MLA-DSA con RoPE desacoplado y `FlashIndexer` Walsh-Hadamard de 64 cabezas; 1 capa densa L0 + 42 capas MoE L1-L42 con 512 expertos enrutados, top-10 sigmoide dual-split + 1 experto compartido (intermedio 2048); mHC Sinkhorn-20 de 4 flujos; `MultiMax` lm_head |
| Parametros totales | 280B |
| Parametros activos | 14B por token |
| Longitud de contexto | 1.048.576 tokens (contexto nativo) |
| Tipos de cuantizacion | Mixta: `HQ8_G32` (8,5 bpw) en tronco denso, atencion, expertos compartidos y lm_head; `SHVQ15_G64` (1,75 bpw) en `gate_proj`/`up_proj` de expertos enrutados; `SHVQ3_G64` (3,25 bpw) en `down_proj`; `BF16`/`F32` en embeddings, routers, normas y mHC. Media: 2,52 bits/parametro |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `QWP1` (contenedor propietario de Qwegn; no es safetensors, GGUF ni MLX) |
| Tamano del repo | 92,3 GB |
| Tamano del pack | `model.qwp` 81,57 GiB (87.585.753.270 bytes, arena GPU 80,02 GiB, 65.605 tensores) + `dspark.qwp` 4,39 GiB + `flashindexer.qwp` 3,00 MiB |
| Vocabulario | 201.216 tokens |
| Dimension oculta | 4096 |
| Libreria / runtime | `qwegn` (Qwegn v0.52.0+ recomendado, v0.41.0+ minimo) |
| Modelo base | `baidu/ERNIE-5.5-Flash-Preview` (revision `de3ffd3e8d55ec0f68ca51cbcec52d2a6490cf3b`) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE de 43 capas con dos mecanismos de atencion diferenciados: 37 capas usan Heavily Compressed Attention (HCA) con compresion 128:1 y ventana deslizante de 128 tokens, mientras que 6 capas emplean MLA-DSA con RoPE desacoplado y un `FlashIndexer` basado en transformada de Walsh-Hadamard de 64 cabezas para seleccion dispersa. El enrutamiento MoE usa 512 expertos por capa con top-10 sigmoide de doble particion mas un experto compartido de dimension intermedia 2048 y `moe_latent_size=2048`. La capa 0 es densa. Se anade un mecanismo mHC (multi-stream, Sinkhorn-20, 4 flujos) y una cabeza de salida `MultiMax`. El tokenizador cubre 201.216 entradas y la plantilla nativa es `chatv2p3`, con soporte de etiquetas `<ernie:tool_call>` en paralelo.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento no aparecen en la informacion proporcionada. Lo que si documenta el pack es la estrategia de cuantizacion: `HQ8_G32` en 398 tensores del tronco (8,5 bpw), `SHVQ15_G64` en 43.008 tensores de `gate_proj`/`up_proj` (1,75 bpw con tabla esferica) y `SHVQ3_G64` en 21.504 tensores de `down_proj` (3,25 bpw), con 265 tensores en BF16 y 430 en F32 para embeddings, puertas de router (84 tensores), normas y mHC. El drafter especulativo `DSpark` (4,39 GiB, 86 tensores) combina `SHVQ4_G32`, `SHVQ15_G64` y un cabezal Markov `HQ8_G32`.

## Capacidades

- Generacion de texto conversacional en ingles y chino con contexto nativo de 1.048.576 tokens.
- Razonamiento con modo `--reasoning low` documentado en las evaluaciones del motor.
- Generacion de codigo: 47/50 en HumanEval y 36/50 en MBPP en la evaluacion `Code-100` (83/100 con modo off).
- Llamada a herramientas nativa: plantilla `chatv2p3` con etiquetas `<ernie:tool_call>` en paralelo.
- Uso agentico y razonamiento multi-paso: 58/88 en la evaluacion agentica del motor.
- Recuperacion de agujas en contexto largo: 3/3 a 16K, 65K y 126K tokens, con admision verificada a 1M.
- Decodificacion especulativa integrada mediante el drafter `DSpark` (hasta 7,38 tokens por paso).
- Cache de prefijo con reutilizacion de 997,4x (de 6.982 ms a 7 ms en caliente).
- Indice disperso `FlashIndexer` y `QLSA` v1 para atencion eficiente en contextos largos.
- No se documentan capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto nativo y el indice `FlashIndexer`, el modelo puede ingerir un codebase entero y responder preguntas de arquitectura o localizar definiciones sin trocear el contexto; la cache de prefijo de 997,4x amortiza consultas repetidas sobre el mismo repositorio.
- Asistentes de codigo en local sobre Apple Silicon: el pack corre 100% residente en un Mac de 128 GB con 84,97 tok/s en decodificacion JSON sin perdida y 47/50 en HumanEval, lo que permite integrarlo en editores sin enviar codigo a la nube.
- Atencion al cliente multilingue (en/zh): conversaciones multi-turno con historial largo gracias al contexto de 1M y a la plantilla `chatv2p3`; el modo `--reasoning low` reduce latencia manteniendo el 100% (36/36) en la evaluacion de capacidades del motor.
- Pipelines agenticos con tool calling: el soporte nativo de `<ernie:tool_call>` en paralelo y la puntuacion agentica de 58/88 permiten orquestar llamadas a APIs externas en flujos de varios pasos, con el drafter `DSpark` acelerando la generacion de JSON estructurado (80,60 tok/s con presupuesto 36).
- Procesamiento de documentos legales o normativos extensos: la recuperacion de 3/3 agujas hasta 126K tokens y los 9/9 PASS en Law 28 QA respaldan tareas de QA sobre contratos o normativa de cientos de miles de tokens.
- Razonamiento y matematicas de nivel basico-medio: 8/10 en `Core-10` del motor, adecuado para asistencia en calculo y explicaciones paso a paso en entornos de escritorio.
- Prototipado de investigacion en cuantizacion: el pack expone la distribucion exacta de formatos por clase de tensor (HQ8_G32, SHVQ15_G64, SHVQ3_G64), util para estudiar el impacto de la cuantizacion mixta en calidad (fidelidad 36/36 con 0,9988 de probabilidad top-1 media).

## Benchmarks y rendimiento

Mediciones del motor Qwegn v0.52.0+ en un Apple M5 Max (`Mac17,6`, 128 GB de memoria unificada, GPU Apple10 NAX de 40 nucleos, macOS 26.2+) con `--kv-mode q4 --temperature 0 --no-profile`:

| Metrica | Resultado |
|---|---|
| Prefill CLI (4,4K / 17,2K) | 1.367,5 tok/s GPU (1.359,1 wall) / 1.202,6 tok/s |
| Decodificacion serial CLI (`mtp=0`) | 35,82 tok/s (100% repetibilidad SHA-256) |
| Decodificacion `DSpark d=7` (128 tok) | 84,97 tok/s JSON sin perdida (5,77 tok/ronda); 80,60 con presupuesto 36; 45,11 en codigo; 44,74 en prosa |
| Decodificacion predictiva `DSpark` | 94,9-104,8 tok/s (7,38 tok/paso) |
| Escalado de prefill `llmprobe` (514 a 65,6K) | 1.008 / 1.214 / 1.181 / 1.183 / 1.161 / 1.135 tok/s; 1.268,1 tok/s no visto, 179 ms TTFT |
| Escalado de decodificacion `llmprobe` (514 a 65,6K) | 56,0 / 50,9 / 50,7 / 50,6 / 54,6 / 50,8 tok/s |
| Cache de prefijo en caliente | 997,4x (6.982 ms a 7 ms) |
| Conformidad API | 291/291 (100%) |
| Capacidad (`--reasoning low`) | 100% (36/36, strong) |
| Fidelidad | 36/36 (100%), probabilidad top-1 media 0,9988 |
| Evaluacion agentica | 58/88 |
| `Code-100` | 83/100 (off: 47/50 HumanEval, 36/50 MBPP; low: 82/100) |
| `Core-10` | 8/10 |
| Recuperacion 3 agujas | 3/3 (100%) a 16K (991,5), 65K (957,0), 126K (881,8 tok/s) |
| Admision a 1M | Aceptada (plan 81,95 GiB / RAM 85,12 GiB) |
| Law 28 QA | 9/9 PASS (0 errores) |
| Asignaciones en regimen estable | 0 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros motores o modelos en tareas estandar (MMLU, GSM8K, etc.); las cifras anteriores son mediciones internas del runtime Qwegn.

## Requisitos de hardware

- Memoria unificada: el pack requiere un Mac con 128 GB de memoria unificada para mantener los 81,57 GiB de pesos 100% residentes a traves de 1M de contexto (85,12-86,49 GiB de RAM, 81,95 GiB planificados a 1M). En Macs de 64 GB o menos no cabe el pack completo.
- GPU: disenado para Apple Silicon con Metal 4; las mediciones se hicieron en un Apple M5 Max con GPU Apple10 NAX de 40 nucleos. No hay soporte documentado para NVIDIA (A100, H100, RTX 4090) ni AMD.
- VRAM en GPU discreta: no disponible, porque el formato `QWP1` solo carga en Qwegn y Qwegn solo corre sobre Apple Silicon.
- Despliegue: exclusivamente mediante el motor Qwegn (v0.52.0+ recomendado, v0.41.0+ minimo), con los ficheros `model.qwp`, `dspark.qwp`, `flashindexer.qwp` y `assets/model.qlsa`. No es compatible con vLLM, llama.cpp, Ollama, TGI, MLX ni transformers.
- Latencia y throughput: prefill de 1.367,5 tok/s a 4,4K y 1.135 tok/s a 65,6K; TTFT de 179 ms en el caso no visto; decodificacion de 84,97-104,8 tok/s con `DSpark` activo y 35,82 tok/s sin especulacion; cache de prefijo en caliente con 7 ms de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-hq8g32-shvq15g64-shvq3g64 (este pack) | 280B totales / 14B activos | 1.048.576 | `QWP1` / Qwegn (Apple Silicon) | Apache-2.0 | 60 descargas, 0 likes |
| `qwegnai/ERNIE-5.5-Flash-Preview-QWP-Mixed-Fast` | 280B totales / 14B activos | 1.048.576 | `QWP1` / Qwegn (Apple Silicon) | Apache-2.0 | Variante Track B: 77,91 GiB, prefill 1.417,5 tok/s, decode 119,4 tok/s con `DSpark`, tronco `HQ4_G32_M5` |
| `baidu/ERNIE-5.5-Flash-Preview` (modelo base) | 280B totales / 14B activos | 1.048.576 | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Modelo original de Baidu |
| Alternativas de otros fabricantes (Llama, Qwen, DeepSeek) | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa disponible es con el modelo base de Baidu y con la variante `QWP-Mixed-Fast` del mismo autor: este pack (Track A, `HQ8_G32`) prioriza calidad de codigo y herramientas (83/100 en `Code-100`) a costa de 3,66 GiB adicionales y menor throughput que la variante `HQ4_G32_M5` (82/100 en `Code-100`, 119,4 tok/s de decodificacion). No se dispone de datos comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Portabilidad nula: el formato `QWP1` solo se carga en Qwegn, un runtime propietario para Apple Silicon. No sirve para servidores NVIDIA, clusters Linux ni despliegues en contenedores.
- Requisito de hardware severo: 128 GB de memoria unificada en un Mac; no cabe en equipos de 64 GB ni en GPUs de consumo.
- Licencia: el pack declara Apache-2.0, pero la licencia del modelo base `baidu/ERNIE-5.5-Flash-Preview` no aparece en la informacion proporcionada; conviene verificarla antes de uso comercial, ya que el pack es una obra derivada (cuantizacion) del modelo de Baidu.
- Idiomas limitados a ingles y chino: no hay soporte documentado de espanol ni de otros idiomas, lo que puede degradar la calidad en prompts en castellano.
- Riesgo de alucinacion: no se han publicado evaluaciones de calibracion ni de tasa de alucinacion fuera de la fidelidad top-1 (0,9988) medida por el propio runtime; los benchmarks son internos del motor y no han sido replicados por terceros.
- Los benchmarks presentados (HumanEval, MBPP, `Core-10`, `Code-100`) son mediciones del autor del pack en su propio runtime, con `temperature 0` y configuraciones concretas; no equivalen a evaluaciones independientes.
- Dependencia de version: requiere Qwegn v0.41.0+ como minimo y v0.52.0+ recomendado; versiones anteriores pueden no cargar el pack o el drafter `DSpark`.
- El drafter `DSpark` y el indice `FlashIndexer` anaden 4,39 GiB y 3 MiB respectivamente; desactivarlos reduce el throughput de decodificacion de ~85-105 tok/s a 35,82 tok/s.
- Reputacion del repositorio: 60 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio del pack: https://huggingface.co/qwegnai/ERNIE-5.5-Flash-Preview-hq8g32-shvq15g64-shvq3g64
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Variante Track B (Mixed-Fast): https://huggingface.co/qwegnai/ERNIE-5.5-Flash-Preview-QWP-Mixed-Fast
- Motor de inferencia Qwegn: https://github.com/qwegnai/qwegn
- Imagen de portada de la model card: `media/qwegn_model_ernie55_flash_preview.png` (ruta relativa dentro del repositorio)
