# yujiepan/ergo-mxfp8-tiny-random

## Resumen

`yujiepan/ergo-mxfp8-tiny-random` es un checkpoint de test y depuración derivado de `Amazon-FMR/Ergo-mxfp8`, un modelo de lenguaje de tipo mixture-of-experts (MoE) de gran escala. No se trata de un modelo funcional: el autor lo ha inicializado de forma aleatoria y ha reducido drásticamente las dimensiones de la arquitectura para que quepa en un único fichero safetensors de 230 MB, con el objetivo de validar la carga y el servicio del stack MXFP8 de Ergo en vLLM.

La relevancia de este repositorio es puramente ingenieril. Ergo no tiene todavía una implementación liberada en vLLM, por lo que el autor proporciona este checkpoint en miniatura para verificar que el PR de integración (modelo, loader y kernels fusionados) funciona correctamente con el diseño de tensores del modelo real. El checkpoint conserva las decisiones estructurales clave del original (atención GQA con ventana de 512, router sigmoid-topk con corrección FP32, normalización RMSNorm por experto, cuantización MXFP8 en las capas de expertos), pero con 4 capas y anchos de 128 en lugar de 64 capas y anchos de 4.096.

El modelo base declarado, `Amazon-FMR/Ergo-mxfp8`, no está documentado en la información disponible (licencia, idiomas y benchmarks no disponibles). Este repositorio no debe usarse para generación de texto: sus pesos son aleatorios y las salidas carecen de significado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención GQA y ventana deslizante (inspirada en Ergo) |
| Parametros totales | 94.278.400 (según safetensors) |
| Parametros activos | no disponible (el original usa 8 expertos enrutados de 256 por token; el tiny conserva el ratio 8/256) |
| Longitud de contexto | no disponible (ventana de atención de 512 en el tiny; el original declara atención global cada 4 capas) |
| Tipos de cuantizacion | MXFP8 (bloques de 32 elementos, escala UE8M0 en U8) en capas de expertos; BF16 y FP32 en el resto |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, 229,9 MB) |

## Arquitectura y entrenamiento

El checkpoint replica la topología de Ergo a escala reducida: 4 capas (frente a 64), un bloque denso y atención global cada 4 capas, atención GQA con 8 cabezas de consulta y 4 de clave/valor, `head_dim` de 64 y ventana de 512. El componente MoE conserva 256 expertos enrutados con 8 expertos por token, router sigmoid-topk con sesgo de corrección en FP32 y factorización `sqrt(8)`, y una normalización RMSNorm de salida por experto con escala aprendida en FP32 de forma `[256, 128]`. Los anchos de experto y MLP compartido son de 128 (frente a 4.096/8.192 en el original) y el primer bloque denso tiene 512 (frente a 32.768).

La cuantización MXFP8 se aplica en las 3 capas de expertos del tiny (frente a 63 en el original), con bloques de 32 elementos de entrada y escala UE8M0 en U8. El vocabulario es de 262.144 tokens con embeddings no atados: embedding en FP32 y cabeza de salida en BF16. No ha habido entrenamiento: los pesos se inicializan aleatoriamente, por lo que no hay datos de preentrenamiento, RLHF ni DPO que reportar. La model card indica que el repositorio se generó con DeepSeek-V4.1-Flash y se cuantizó a partir del hermano BF16.

## Capacidades

- No tiene capacidades funcionales de generación: los pesos son aleatorios y las salidas no son coherentes.
- Sirve como banco de pruebas para validar la carga del stack MXFP8 de Ergo en vLLM, incluidos los kernels fusionados y el runner Marlin en SM90.
- Verifica el layout de tensores del checkpoint real (precisión de embeddings, cabeza, router y normalización por experto).
- Permite probar configuraciones de serving (tensor parallelism, expert parallelism, backend de atención FLEX_ATTENTION, backend MoE marlin) sin necesidad de GPUs con 1,17 TB de VRAM.
- No soporta tool calling, agentes, visión, audio ni modo thinking de forma verificable.
- Multilingüismo: no disponible.

## Casos de uso

- Validación de integración en vLLM: ejecutar `vllm serve` con el PR de Ergo para comprobar que el modelo, el loader y los kernels fusionados cargan sin errores antes de desplegar el checkpoint completo.
- Pruebas de CI/CD del stack de cuantización: usar el tiny como fixture en pipelines que verifiquen la conversión MXFP8, el layout de escalas UE8M0 y la serialización safetensors.
- Desarrollo de kernels: probar el runner Marlin y los kernels de expertos con un checkpoint pequeño que reproduce las precisiones y formas del modelo real.
- Depuración de tensor parallelism y expert parallelism: el tiny requiere `--enable-expert-parallel` con TP>1 por la RMSNorm por experto, lo que permite validar esa restricción en un entorno de 2 GPUs pequeñas.
- Verificación de compatibilidad de drivers y toolchains: comprobar la necesidad de GCC >= 13, CUDA 13 y la librería de compatibilidad en `LD_LIBRARY_PATH` en nodos con driver antiguo.
- Benchmarking de latencia del serving: medir el coste de arranque, carga y throughput del stack vLLM con un modelo de 94 M de parámetros antes de escalar al modelo completo.
- Reproducibilidad de la generación del checkpoint: el script `.meta/create_model.py` y el log `.meta/model.log` permiten regenerar el repositorio y auditar el proceso de reducción de dimensiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El checkpoint es de inicialización aleatoria, por lo que cualquier métrica de calidad (MMLU, HumanEval, GSM8K) carecería de sentido.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para los pesos en BF16/MXFP8; el ejemplo verificado usa `--gpu-memory-utilization 0.2` con `--max-model-len 2048` y `--max-num-seqs 8`.
- GPUs del ejemplo verificado: 2x NVIDIA H20 (SM90) con tensor parallelism 2 y expert parallelism, CUDA 13.0 y GCC 14.3.
- Cabe en GPUs de consumo: sí, en cualquier GPU con soporte de los kernels de vLLM; el ejemplo oficial no lo verifica en consumer, pero el tamaño lo permite.
- Despliegue: exclusivamente vLLM compilado desde el commit del PR #71117; no hay soporte en llama.cpp, Ollama ni TGI.
- Backends: `FLEX_ATTENTION` para atención y `marlin` para MoE en SM90.
- Latencia y throughput: no disponibles; el modelo no genera texto significativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Proposito |
|---|---|---|---|---|---|
| yujiepan/ergo-mxfp8-tiny-random | 94,3 M | no disponible | no disponible | safetensors | Test de integración MXFP8 |
| Amazon-FMR/Ergo-mxfp8 | no disponible (1,17 TB de pesos) | no disponible | no disponible | safetensors | Modelo base de producción |
| Checkpoints tiny de otros stacks (p. ej. variantes tiny de Llama o Qwen) | ~10-100 M | variable | generalmente permisiva | safetensors | Test de integración |

No se dispone de datos de rendimiento ni de licencia de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: la generación no es coherente y no debe usarse en producción ni en evaluación de calidad.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base `Amazon-FMR/Ergo-mxfp8`.
- Dependencia de una build no liberada de vLLM (PR #71117); la API y el comportamiento pueden cambiar.
- Requiere GCC >= 13, CUDA toolkit y, en drivers anteriores a CUDA 13, una librería de compatibilidad al principio de `LD_LIBRARY_PATH` para que Marlin pueda compilar su kernel `size_n=256`.
- Con TP>1 es obligatorio `--enable-expert-parallel` por la RMSNorm por experto.
- El checkpoint no reproduce el comportamiento del modelo completo: solo valida el layout y la carga.
- Idiomas y sesgos: no disponibles; no aplica al ser un modelo de test.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yujiepan/ergo-mxfp8-tiny-random
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- PR de vLLM con la implementación de Ergo: https://github.com/vllm-project/vllm/pull/71117
- Commit de vLLM usado en el ejemplo: https://github.com/vllm-project/vllm/commit/0f15915d99e0f64e0efbfa750a71a7a14297c70c
- Script de creación: `.meta/create_model.py` (dentro del repositorio)
- Log del modelo: `.meta/model.log` (dentro del repositorio)
- Entorno: `.meta/env.json` (dentro del repositorio)
