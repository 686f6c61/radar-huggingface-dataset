# savvadesogle/Muse-Glimmer-1.5-30B-KVQSA-13Global

## Resumen

Muse-Glimmer-1.5-30B-KVQSA-13Global es un adaptador de atención dispersa que se acopla al modelo base Muse-Glimmer-1.5-30B (52 capas transformer: 39 de ventana deslizante con ventana de 2048 y 13 globales de atención completa NoPE con `rope_theta = 0.0`). Lo publica el usuario savvadesogle, con autoría del adaptador atribuida a Mark Abass (nxtlvltech), y está diseñado para el motor de inferencia Aila, un fork de Blackwood416/Aila orientado a SYCL e Intel Arc.

El problema que resuelve es el coste de ancho de banda de memoria en decodificación con contextos largos (128K-1M): las 13 capas globales dominan el tráfico de KV, especialmente cuando el KV global reside en RAM del host. El adaptador incorpora un selector de atención dispersa KVQSA destilado de 4 cabezas × 128 dimensiones con bloques de 4 tokens, con 55,38 M de parámetros totales repartidos entre las 13 capas globales, sin modificar las 39 capas de ventana deslizante ni los pesos base.

Es relevante porque permite comprimir el KV de las capas globales hasta 8× (`K = 512`) manteniendo fidelidad en contextos largos y ofrece un interruptor de desactivación: sin la variable de entorno correspondiente, el motor ejecuta atención densa convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de atención dispersa KVQSA sobre transformer de 52 capas (39 sliding-window de 2048 + 13 globales NoPE) |
| Parametros totales | 55,38 M (solo el adaptador; modelo base de 30B no incluido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1M tokens (1.048.576); presets documentados de 64K, 120K, 240K y 1M |
| Tipos de cuantizacion | Adaptador: F32 en disco (211,28 MiB) y BF16 empaquetado en runtime (~106 MiB); KV global: INT8 simétrico; modelo base: INT4 simétrico y LM head INT4 simétrico |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (solo los pesos del adaptador; el modelo base mantiene su licencia upstream) |
| Formato de pesos | safetensors (`muse_kvqsa_13global.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

El adaptador actúa exclusivamente sobre las 13 capas globales del modelo base, identificadas en los índices L ∈ {3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51}. Cada capa recibe un selector KVQSA de 4 cabezas y 128 dimensiones que opera en bloques de 4 tokens, con un índice QSA (`QsaIndexerOps`) y un flujo de KV (`QsaKvStreamOps`) implementados en el motor Aila. El total de parámetros del adaptador es de 55,38 M, con 211,28 MiB en disco en F32 y ~106 MiB en BF16 empaquetado en runtime; Aila presupuesta 105,7 MiB de VRAM para él.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card describe el adaptador como "clean-room" y "zero-shot" en la evaluación de Phase 1 en PyTorch, con resultados de 12/12 (100%) en NIAH en streaming (6/6 a 8K y 6/6 a 16K frente a 1/12 de la línea base aleatoria), 100,0% de recall de bloque de aguja en las 13/13 capas globales y ΔNLL = -0,00048 a 16K con `K = 512` (8× de compresión de KV).

## Capacidades

- Generación de texto con contexto largo (hasta 1M tokens) mediante atención dispersa en las capas globales.
- Atención dispersa KVQSA con compresión de KV de 8× (`K = 512`) en las 13 capas globales.
- Prefill disperso opcional (`AILA_MUSE_KVQSA_PREFILL=1`) con complejidad O(T) en lugar de O(T²).
- KV global en RAM del host (`AILA_MUSE_GLOBAL_KV_HOST=1`) para liberar VRAM en contextos de 256K-1M.
- KV global en INT8 simétrico (`AILA_MUSE_GLOBAL_KV_INT8=1`).
- Interruptor de desactivación: sin `AILA_MUSE_KVQSA_MODEL`, el motor usa atención densa.
- Modo de razonamiento configurable vía `reasoning_effort` (niveles `low`, `off`/`none`, `minimal`/`max`, con override mediante `AILA_DEFAULT_REASONING_EFFORT`).
- Soporte de decodificación especulativa mediante DFlash-2 drafter (variable `AILA_DFLASH2_MODEL`).
- Paralelismo de pipeline (`--pp-devices`, `--pp-split`) y chunking de prefill configurable.
- Capacidades multilingües: solo inglés.
- No se documentan capacidades de visión, audio ni tool calling/function calling en la información proporcionada.

## Casos de uso

- Evaluación de contexto largo en NIAH: el adaptador permite ejecutar pruebas de aguja en pajar a 8K, 16K, 64K, 240K y 1M tokens con atención dispersa, manteniendo 100% de recall en las 13 capas globales según la evaluación Phase 1.
- Inferencia en hardware Intel Arc: integración en el motor Aila con SYCL permite desplegar el modelo base de 30B en 2× Intel Arc A770 con paralelismo de pipeline (`--pp-split 26,26`) y KV global en RAM del host para contextos de hasta 1M.
- Procesamiento de documentos extensos con presupuesto de VRAM limitado: con `AILA_MUSE_GLOBAL_KV_HOST=1`, las 13 capas globales consumen 0,00 MiB de VRAM y 6,7 GiB de RAM del host para 1M tokens, lo que hace viable el análisis de documentos largos en GPUs de consumo.
- Reducción de TTFT en prefill largo: con `AILA_MUSE_KVQSA_PREFILL=1`, el TTFT a 240K baja de 282,2 s a 145,9 s (1,93×) manteniendo NIAH = True, útil en pipelines de resumen o búsqueda sobre corpus grandes.
- Decodificación de alto rendimiento en entornos con ancho de banda de memoria restringido: el adaptador alivia el cuello de botella de las capas globales, alcanzando 40,19 t/s a 240K y 47,30 t/s con KV en host.
- Investigación sobre atención dispersa: el adaptador es un componente independiente y de licencia Apache-2.0 que se puede inspeccionar, comparar contra atención densa y reutilizar en experimentos de compresión de KV sin redistribuir los pesos base.
- Despliegue con razonamiento configurable: el servidor Aila expone `reasoning_effort` (por defecto `low`, con `xhigh` disponible), útil para ajustar el equilibrio entre latencia y profundidad de razonamiento en cargas interactivas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son métricas del adaptador y del motor Aila:

| Metrica | Valor | Contexto |
|---|---|---|
| Streaming NIAH | 12/12 (100%) | 6/6 a 8K + 6/6 a 16K; línea base aleatoria 1/12 |
| Recall de bloque de aguja | 100,0% | 13/13 capas globales |
| ΔNLL | -0,00048 | 16K, `K = 512` (8× compresión de KV) |
| Verify step | 73,39 ms (64K) / 75,06 ms (120K) / 79,95 ms (240K) | 2× Intel Arc A770, PP=2 |
| Decode (240K) | 40,19 t/s | Verify step 79,95 ms |
| TTFT 120K (sparse prefill) | 85,3 s → 66,3 s | `AILA_MUSE_KVQSA_PREFILL=1` |
| TTFT 240K (sparse prefill) | 282,2 s → 145,9 s (1,93×) | `AILA_MUSE_KVQSA_PREFILL=1` |
| Decode 240K con KV en host | 47,30 t/s (TTFT 153,9 s) | `AILA_MUSE_GLOBAL_KV_HOST=1` |

## Requisitos de hardware

- VRAM estimada para el adaptador: 105,7 MiB presupuestados por Aila en runtime (BF16) y ~106 MiB empaquetado; 211,28 MiB en disco en F32. No es el requisito dominante: el modelo base de 30B y el KV determinan el consumo total.
- VRAM del KV global: 0,00 MiB con `AILA_MUSE_GLOBAL_KV_HOST=1`, a cambio de 6,7 GiB de RAM del host para 1M tokens. En modo INT8 simétrico (`AILA_MUSE_GLOBAL_KV_INT8=1`, activado por defecto) las 13 capas globales se almacenan a 8 bits.
- GPU recomendadas: 2× Intel Arc A770 documentadas con `PP=2` para presets de 64K-240K; el modelo base está en INT4 simétrico, lo que reduce su huella. No se documentan requisitos para A100, H100 o RTX 4090.
- GPU de consumo: el ejemplo documentado utiliza precisamente 2× Intel Arc A770, tarjetas de gama de consumo; no se proporcionan datos para GPUs consumer NVIDIA.
- Opciones de despliegue: motor Aila (SYCL, rama `feat/muse-glimmer-15-pp3200`), invocado como `AilaServer.exe` con `AilaWorker.exe`; el adaptador se carga como directorio vía `AILA_MUSE_KVQSA_MODEL`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: verify step de 73,39-79,95 ms y 40,19-47,30 t/s en decodificación a 240K sobre 2× Intel Arc A770; TTFT de 66,3-153,9 s según configuración de prefill y ubicación del KV (datos de la tabla anterior).

## Comparativa con modelos similares

No se dispone de datos de otros adaptadores de atención dispersa comparables en la información proporcionada. La referencia interna disponible es la ejecución con atención densa (sin `AILA_MUSE_KVQSA_MODEL`), que sirve como línea base:

| Configuracion | Contexto 240K | K efectivo | NIAH |
|---|---|---|---|
| Atención densa (sin adaptador) | TTFT 282,2 s | 1 (sin compresión) | Línea base (1/12 en streaming frente a 12/12) |
| Adaptador KVQSA 13Global, prefill denso | TTFT 282,2 s | 512 (8× compresión) | 12/12 en streaming a 8K/16K |
| Adaptador KVQSA 13Global, prefill disperso | TTFT 145,9 s (1,93×) | 512 (8× compresión) | NIAH = True |
| Adaptador + KV global en host | TTFT 153,9 s, 47,30 t/s | 512 (8× compresión) | No disponible en la informacion |

## Limitaciones y advertencias

- El adaptador no incluye los pesos del modelo base `meta-models/Muse-Glimmer-1.5-30B`; hay que obtenerlos por separado y quedan sujetos a la licencia upstream, distinta de Apache-2.0.
- Solo funciona con el motor Aila en la rama `feat/muse-glimmer-15-pp3200`; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI.
- En la rama del motor hay que pasar `--reuse-sessions 0`: la caché de prefijo por defecto cuelga peticiones repetidas (0 tokens hasta timeout).
- La plantilla de chat ATEM de Muse no tiene puerta `enable_thinking` y por defecto usa `xhigh` (fuerza 512); el servidor la reasigna a `low` (8), de modo que el ajuste del razonamiento no es transparente.
- El comportamiento del KV global en host está medido solo hasta 240K en los datos proporcionados; el preset de 1M (6,7 GiB de RAM del host) no tiene mediciones de latencia publicadas.
- Los resultados de NIAH y ΔNLL corresponden a la evaluación Phase 1 en PyTorch, independiente del motor, y no a una batería completa de benchmarks de razonamiento, código o matemáticas.
- Solo inglés: no hay soporte multilingüe declarado.
- Licencia Apache-2.0 en los pesos del adaptador, con declaración de procedencia clean-room; la reutilización comercial del modelo completo depende también de la licencia del modelo base.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones al respecto en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/savvadesogle/Muse-Glimmer-1.5-30B-KVQSA-13Global
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (referenciado, sin URL directa en la información)
- Motor Aila (fork, rama): https://github.com/savvadesogle/Aila/tree/feat/muse-glimmer-15-pp3200
- Repositorio Aila original: https://github.com/Blackwood416/Aila
- Implementación KVQSA 13Global: https://github.com/savvadesogle/Aila/blob/feat/muse-glimmer-15-pp3200/src/ops/MuseKvqsa13Global.cpp
- Índice QSA: https://github.com/savvadesogle/Aila/blob/feat/muse-glimmer-15-pp3200/src/ops/QsaIndexerOps.cpp
- Flujo KV QSA: https://github.com/savvadesogle/Aila/blob/feat/muse-glimmer-15-pp3200/src/ops/QsaKvStreamOps.cpp
- Guía de compilación y ejecución: https://github.com/savvadesogle/Aila/blob/feat/muse-glimmer-15-pp3200/docs/muse_glimmer/README_BUILD_AND_RUN.en.md
