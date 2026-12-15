# qwegnai/Inkling-2-Mini-shvq4g32-shvq2g64-shvq3g64

## Resumen

Inkling-2-Mini en formato `SHVQ4_G32 + SHVQ2/3_G64 + DSpark` es un paquete de pesos cuantizados del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicado por el usuario `qwegnai` para su motor de inferencia propietario Qwegn (runtime en Swift 6.2 y Metal 4 orientado a Apple Silicon). El modelo base es un transformer con arquitectura `inkling2_loop` de tipo MoE con capas recurrentes ("looped transformer"): 24 capas fisicas que recorren el bloque `[6..<18]` tres veces, lo que da 48 visitas efectivas de capa, con 128 expertos enrutados (8 activos por token) y un total de 26.390 millones de parametros.

La relevancia de este paquete es que comprime el modelo base a 10,20 GiB mediante cuantizacion vectorial con transformada de Hadamard esferica (SHVQ, `arXiv:2611.09501`), reduciendo el trafico de pesos activos por token un factor de 2,65x frente a MXFP8/NVFP4, y lo empaqueta junto a un drafter DSpark de 317,9 millones de parametros para decodificacion especulativa. El resultado cabe integramente en la memoria unificada de un Mac de 128 GB y soporta un contexto nativo de 1.048.576 tokens mediante atencion dispersa latente (LSA).

Es importante senalar que este no es un repositorio de pesos estandar: usa el contenedor propietario `QWP1` y solo carga en Qwegn v0.33.0 o superior (v0.49.0 recomendada). No es compatible con safetensors, GGUF ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop`: transformer MoE con capas recurrentes (24 capas fisicas, 48 visitas efectivas), atencion dispersa latente (LSA) y atencion Sink+RelBias |
| Parametros totales | 26.388.641.280 (26,39 B) en 1.115 tensores, mas 317,90 M del drafter DSpark |
| Parametros activos | 8 de 128 expertos enrutados por token (intermediate_size 1152); el numero exacto de parametros activos no esta disponible |
| Longitud de contexto | 1.048.576 tokens (1M) nativo; KV del drafter DSpark limitado a 16K |
| Tipos de cuantizacion | SHVQ4_G32 (tronco, coda y cabeza), SHVQ2_G64 / SHVQ3_G64 / SHVQ4_G64 (expertos MoE enrutados), BF16 / F32; KV cache en q4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario QWP1 (`model.qwp`, `dspark.qwp`, `model.qlsa`); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura `inkling2_loop` de tipo transformer con repeticion de capas: 4 capas de tronco, 12 capas que se recorren tres veces (bloque `[6..<18]`) y 4 capas de coda, sumando 48 visitas efectivas. La dimension oculta es 2304, con 24 cabezas de consulta y 8 de clave/valor (`head_dim = 128`), atencion de tipo Sink+RelBias (4 capas completas y 20 con ventana deslizante SWA-1024), `AttnRes-6` y `SConv-4`. El bloque MoE tiene 128 expertos enrutados con 8 activos por token e `intermediate_size` de 1152. Incluye una torre de vision de 23 capas y dimension 1024, y un vocabulario BPE de 201.024 entradas con `ignore_merges` (200.058 sin relleno).

La innovacion principal del paquete es la cuantizacion SHVQ (Spherical Hadamard Vector Quantization), descrita en `arXiv:2611.09501`, que combina una transformada de Hadamard esferica con cuantizacion vectorial por grupos (G32 y G64) para reducir el trafico de pesos activos a 2,089 GB/token frente a 5,544 GB/token en MXFP8/NVFP4. Se anade un drafter DSpark de tres capas (Markov/Tree MTP) para decodificacion especulativa, con truncado de coste MoE sin perdida en v0.49.0. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y multimodal imagen-texto (`pipeline: image-text-to-text`), con torre de vision de 23 capas y 1024 dimensiones.
- Razonamiento de multiples pasos y agentes: la model card reporta conformidad completa (292/292, 211/211 en v0.49.0) con la API y 8/8 en pruebas agenticas v0.6.18.
- Generacion de codigo: resultados de Code-10 (9/10), Code-100 (75/100), HumanEval (44/50) y MBPP (31/50).
- Contexto largo de hasta 1M tokens con atencion dispersa latente adaptativa (`k=2K→16K`) y recuperacion multi-salto (3/3, 12/12 recall entre 8K y 1M).
- Decodificacion especulativa con drafter DSpark (d=0, d=3, DFlash 2) y modo de pensamiento/temperatura configurable.
- Soporte de tool calling y function calling inferido de la conformidad API reportada; no se detallan detalles adicionales.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: con 1M tokens de contexto nativo y atencion dispersa latente, el modelo puede mantener conversaciones multi-turno con historial muy extenso y recuperar informacion de turnos antiguos (recall multi-salto 12/12 reportado hasta 1M).
- Analisis de documentos largos y recuperacion aumentada: procesar contratos, informes tecnicos o bases de codigo completas en una sola ventana, con prefill medido de 3.200 tok/s a 128K y decodificacion de 54,96 tok/s a 512K relleno.
- Asistente de programacion en local: integrado en el CLI `code` de Qwegn, con 84,8 tok/s en decodificacion de codigo y verificacion greedy con SHA-256 exacto, adecuado para entornos sin conexion en Apple Silicon.
- Generacion de codigo en pipelines de CI/CD: la conformidad API completa y el soporte de tool calling permiten integrarlo como componente de agentes que ejecutan pruebas y corrigen codigo, aunque solo dentro del runtime Qwegn.
- Analisis de imagenes con instrucciones de texto: la torre de vision de 23 capas permite tareas de image-text-to-text como descripcion, extraccion de datos o respuesta visual a preguntas.
- Despliegue de servidor concurrente en un solo Mac: con `QWServer` y batching wavefront (B=4, 100,56 tok/s agregados) se puede servir a varios usuarios simultaneos desde una estacion de trabajo Apple Silicon de 128 GB.
- Investigacion sobre cuantizacion y decodificacion especulativa: el paquete y el paper SHVQ permiten reproducir y comparar tecnicas de compresion vectorial y draft truncation sobre un MoE multimodal de 26B.

## Benchmarks y rendimiento

Medido en un Apple M5 Max (18 nucleos CPU, GPU Apple10 NAX de 40 nucleos, 128 GB de memoria unificada, 585 GB/s DRAM) con `--kv-mode q4 --temperature 0 --no-profile`:

| Metrica | Resultado |
|---|---|
| Prefill NAX (2K / 8K / 16K / 32K / 128K) | 3.507,4 / 3.637,9 / 3.430,3 / 3.217,9 / 3.200,0 tok/s |
| Decodificacion DFlash 2 + LC estocastica (d=7) | 187,4 tok/s predicho (154,9, 7,68 tok/paso); 171,4 tok/s en QWServer T=1,0 |
| Decodificacion serial d=0 | 72,68–73,18 tok/s |
| DSpark d=3 sin perdida (2K / code256 / pico) | 60,34 / 76,38 / 99,89 tok/s |
| MoE-Spec opt-in (`--moe-spec-budget 12`) | 86,18 tok/s (code256), 96,55 tok/s (16K) |
| Batching concurrente QWServer (B=3 / B=4) | 77,36 / 100,56 tok/s |
| LSA con contexto relleno (8K / 256K / 512K / 1M) | 3.164,8 / 55,73; 2.338,6 / 43,40; 84,32→54,96 tok/s (d=3); 2.016,5 / 33,92 tok/s (1M q4) |
| Code-10 / Code-100 | 9/10 / 75/100 (44/50 HumanEval, 31/50 MBPP) |
| EvalPlus HumanEval / MBPP | 76,8% / 73,8%+ y 84,4% / 71,4%+ |
| Recall multi-salto needle | 3/3 (12/12) entre 8K y 1M |
| Cache de prefijo (warm / frio) | 49 ms / 490 ms (10x) |
| Conformidad API | 292/292 (211/211 en v0.49.0), 8/8 agentico |

No se dispone de resultados de benchmarks academicos estandar (MMLU, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada: 11,10 GiB planificados a 8K de contexto; 21,77 GiB RSS con contexto relleno de 1M (medido en Mac de 128 GB, 100% residente, 0 allocs en regimen estable).
- GPU recomendadas: Apple Silicon con Metal 4 (M5 Max medido; el autor menciona soporte SIMD-group DSpark en Metal 3.2 para M1–M4). No hay soporte para GPU NVIDIA, AMD ni CPU x86 en este paquete.
- Cabe en GPU consumer: si, exclusivamente en Macs con memoria unificada suficiente (se recomienda 32 GB o mas; 128 GB para 1M de contexto sin presion).
- Opciones de despliegue: unicamente el motor Qwegn (v0.33.0+, v0.49.0 recomendada) con `QWServer` para servidor HTTP y CLI para uso local. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 3.200–3.638 tok/s segun longitud; decodificacion de 72–100 tok/s en configuraciones seriales y especulativas; 33,92 tok/s con 1M de contexto relleno; cache de prefijo caliente en 49 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini SHVQ (este) | 26,39 B (+317,9 M drafter) | 1M | QWP1 / Qwegn (Apple Silicon) | Apache 2.0 | 10,20 GiB, trafico activo 2,089 GB/tok |
| Inkling-2-Mini-QWP-Mixed (mismo autor) | 26,39 B | 1M | QWP1 / Qwegn | Apache 2.0 | 15,15 GiB, SHVQ4_G32 + NVFP4 sin perdida en MoE; KL medio 0,013170 y 97,92% Top-1 |
| Inkling-2-Mini-MLX-4-8bit | no disponible | no disponible | MLX | no disponible | Mismo recall 12/12 entre 256K y 1M segun la model card |
| thinkingmachines/Inkling-2-Mini (base) | 26,39 B | 1M | safetensors (presumible) | no disponible | Modelo sin cuantizar de referencia |

La comparativa con modelos de otros fabricantes de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime Qwegn: el contenedor QWP1 no carga en ninguna otra herramienta; no hay conversion a GGUF, safetensors ni MLX.
- Plataforma restringida a Apple Silicon con Metal; no hay soporte para CUDA, ROCm ni CPU generica.
- La cuantizacion SHVQ introduce perdida frente al modelo sin cuantizar: el propio autor remite a `Inkling-2-Mini-QWP-Mixed` para maxima fidelidad (KL medio 0,013170, 97,92% Top-1, 13/13 HumanEval frente a 9/10 Code-10 en este paquete).
- El drafter DSpark limita su KV a 16K, por lo que la decodificacion especulativa no aprovecha contextos superiores a esa longitud.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks de codigo (HumanEval 76,8%, MBPP 84,4%) son moderados y no garantizan fiabilidad en produccion sin validacion.
- Idiomas soportados no declarados: no se puede asumir buen rendimiento multilingue, especialmente en castellano.
- Sesgos conocidos no documentados en la model card.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` no declara licencia en la informacion disponible, lo que conviene verificar antes de un despliegue comercial.
- El paquete tiene 48 descargas y 0 likes en el momento de la consulta; es un artefacto de nicho con soporte comunitario limitado.
- Las cifras de rendimiento proceden de un unico Mac M5 Max y no se han replicado en otros equipos.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Inkling-2-Mini-shvq4g32-shvq2g64-shvq3g64
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paquete de mayor fidelidad: https://huggingface.co/qwegnai/Inkling-2-Mini-QWP-Mixed
- Motor de inferencia Qwegn: https://github.com/qwegnai/qwegn
- Paper SHVQ: https://arxiv.org/abs/2611.09501
