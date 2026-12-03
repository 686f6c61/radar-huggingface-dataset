# ZoomieProject/Qwen3.6-35B-A3B-Zoomie-FP8

## Resumen

Qwen3.6-35B-A3B-Zoomie-FP8 es un empaquetado de pesos del modelo Qwen/Qwen3.6-35B-A3B (arquitectura `qwen3_5_moe`, 35B parametros totales con aproximadamente 3B activos por token) cuantizado a FP8 mediante la receta de Zoomie. Lo publica el proyecto ZoomieProject, autor del runtime de inferencia Zoomie (github.com/dillon-blake/Zoomie), y no se trata de un checkpoint convencional de Hugging Face: el artefacto principal es un pack propietario `model.zoomie` de 34,13 GiB que solo puede cargar un binario de servicio compilado especificamente para ese pack y para una familia de GPU concreta.

El modelo base es el Qwen3.6-35B-A3B de Alibaba Qwen, un transformer MoE multimodal (conserva la torre de vision) con licencia Apache-2.0. La cuantizacion se realizo con llmcompressor 0.15.0, compressed-tensors 0.20.1, transformers 5.20.2 y accelerate 1.16.0 sobre el commit BF16 `345d467b117d1fd5eda9b879a5988de9ae5f47a7`. La receta aplica FP8 con una escala por canal de salida en pesos y activaciones dinamicas por token en MLP, expertos MoE, experto compartido, atencion q/k/v/o y lm_head; los embeddings usan FP8 con escala por fila y la KV cache FP8 con escalas estaticas calibradas. El resto de capas lineales y la torre de vision se mantienen en BF16.

Su relevancia es acotada pero clara: demuestra una cuantizacion FP8 con perdida de fidelidad muy baja respecto al original BF16 (top-1 del 99,13 % en texto y 97,50 % en imagen sobre H100, con KL media de 0,0036 y 0,0075 nats respectivamente) y con soporte verificado de salidas estructuradas. La contrapartida es una portabilidad muy limitada: solo funciona con el runtime Zoomie, solo en familias sm120f (RTX PRO 6000 Blackwell) y sm90a (H100/H200), y no cabe en GPUs de 32 GB como la RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tag `qwen3_5_moe`), con torre de vision conservada; capas MTP no empaquetadas |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base, sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos con escala por canal de salida, activaciones FP8 dinamicas por token); embeddings FP8 por fila; KV cache FP8 con escalas estaticas calibradas; torre de vision y demas lineales en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pack propietario `model.zoomie` (34,13 GiB, SHA-256 `6beca2f6...`) generado desde checkpoint `compressed-tensors`; safetensors solo para metadatos del checkpoint fuente |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con capacidades multimodales, tal como indica el tag `qwen3_5_moe` y la presencia de una torre de vision en el pack. El checkpoint publicado no entrena nada nuevo: es una cuantizacion post-entrenamiento del Qwen3.6-35B-A3B en BF16. La receta FP8 (`tools/publish/recipes/qwen3_5/fp8`) se aplico con llmcompressor 0.15.0 y compressed-tensors 0.20.1, con calibracion para las escalas estaticas de la KV cache. Los detalles sobre datos de entrenamiento originales (numero de tokens, composicion del dataset, fases de RLHF/DPO) no estan disponibles en la informacion proporcionada y corresponden a la model card del modelo base.

La innovacion tecnica destacable no esta en el modelo sino en el pipeline de empaquetado: Zoomie compila un binario de servicio especifico para cada pack y familia de GPU, verifica el SHA-256 del pack y rechaza cualquier otro checkpoint que no coincida con el registrado en `source.json`. El proceso de build se ejecuta en un host Linux x86_64 con CUDA toolkit pero sin GPU. Las capas MTP (multi-token prediction) del modelo original no se incluyen en el pack.

## Capacidades

- Generacion de texto y razonamiento: heredadas del Qwen3.6-35B-A3B base, con decodificacion autoregresiva estandar.
- Procesamiento de imagen: la torre de vision se conserva en BF16, por lo que el modelo mantiene entrada multimodal (verificado con 5 prompts de imagen en el chequeo de calidad).
- Salidas estructuradas: soporte verificado de JSON schema, tool call obligatorio y gramaticas de guidance (4 de 4 pruebas superadas en ambas familias de GPU).
- Tool calling / function calling: confirmado a traves de las pruebas de salidas estructuradas.
- Capacidades de agente y razonamiento multi-paso: no verificadas explicitamente en la informacion disponible; dependen del modelo base.
- Multilingue: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia multimodal en produccion sobre H100/H200: el pack esta verificado en sm90a con perdida de fidelidad minima (top-1 99,13 % en texto), lo que permite sustituir el BF16 original por FP8 reduciendo huella de memoria sin reentrenar.
- Despliegue en RTX PRO 6000 Blackwell: unica GPU consumer/prosumer soportada (sm120f); requiere unos 38,1 GiB de VRAM, por lo que encaja en las variantes de 96 GB de esa familia y permite servir el modelo en estaciones de trabajo.
- Pipelines con salidas estructuradas garantizadas: la verificacion de JSON schema y tool calls obligatorios lo hace adecuado para extraccion de datos, generacion de formularios o routing de herramientas en agentes.
- Analisis de documentos con imagen: al conservar la torre de vision, puede procesar capturas, diagramas o documentos escaneados junto a texto en un mismo contexto.
- Evaluacion y benchmarking de cuantizacion: el repositorio `ZoomieProject/zoomie-check` publica informes con umbrales, p99 y KL maxima, util para investigar el impacto de FP8 en modelos MoE multimodales.
- Sustitucion de vLLM en entornos con restricciones de memoria: donde el BF16 no cabe pero FP8 si, el pack ofrece una alternativa con fidelidad medida frente a la referencia BF16.

## Benchmarks y rendimiento

Los unicos datos publicados son las pruebas de fidelidad de la cuantizacion (Zoomie v0.1.0, commit `bd1f4e7d`, 1 de diciembre de 2026), no benchmarks de capacidad (MMLU, HumanEval, GSM8K). Se comparan contra la referencia de mismos pesos servida con vLLM 0.32.1rc1 y contra el original BF16, con 9 prompts de texto y 5 de imagen puntuados teacher-forced.

| Familia | GPU | Prompts | Top-1 mismos pesos | KL media mismos pesos | Top-1 vs BF16 | KL media vs BF16 | Resultado |
|---|---|---|---|---|---|---|---|
| sm120f | RTX PRO 6000 Blackwell Server Edition (188 SMs) | texto | 99,05 % | 0,0037 | 99,13 % | 0,0047 | pass |
| sm120f | RTX PRO 6000 Blackwell Server Edition (188 SMs) | imagen | 97,66 % | 0,0074 | 98,28 % | 0,0078 | pass |
| sm90a | H100 80GB HBM3 (132 SMs) | texto | 99,13 % | 0,0036 | 99,18 % | 0,0042 | pass |
| sm90a | H100 80GB HBM3 (132 SMs) | imagen | 97,50 % | 0,0075 | 97,73 % | 0,0081 | pass |

Brecha de cuantizacion (vLLM sirviendo este checkpoint frente a vLLM sirviendo el BF16 original): texto con top-1 99,31 % y KL media 0,0038; imagen con top-1 97,73 % y KL media 0,0074. Salidas estructuradas: 4 de 4 en sm120f y 4 de 4 en sm90a. No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 38,1 GiB (34,13 GiB del pack mas aproximadamente 4 GiB para contexto CUDA, buffers de trabajo y KV cache minima).
- GPUs soportadas: familia sm120f (RTX PRO 6000 Blackwell) y sm90a (H100, H200). El binario se compila para una familia y solo ejecuta en GPUs de esa familia.
- GPU consumer: no cabe en una RTX 5090 de 32 GB. La unica opcion de la familia soportada es RTX PRO 6000 Blackwell (96 GB).
- Despliegue: exclusivamente mediante el runtime Zoomie (`zoomie build` + binario de servicio). No es compatible con vLLM, llama.cpp, Ollama ni TGI para servir este pack; vLLM solo se uso como referencia de comparacion en el chequeo.
- Build: host Linux x86_64 con CUDA toolkit, sin necesidad de GPU. El binario resultante se ejecuta en la GPU objetivo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El scheduler admite `max_seqs = 256` como valor de ejemplo en la configuracion de build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Portabilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Zoomie-FP8 | 35B totales / 3B activos | no disponible | FP8 (pack propietario) | Apache-2.0 | Solo runtime Zoomie, sm120f y sm90a |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | Ecosistema estandar (vLLM, TGI, transformers) |
| Checkpoint compressed-tensors FP8 de referencia | 35B totales / 3B activos | no disponible | FP8 | Apache-2.0 | vLLM y herramientas compatibles con compressed-tensors |

La comparativa se limita al mismo modelo base en distintas formas de empaquetado, porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria. La diferencia clave es que el pack Zoomie ofrece fidelidad medida y binario optimizado por familia de GPU, a costa de perder portabilidad total.

## Limitaciones y advertencias

- Portabilidad nula: el pack solo lo carga un binario Zoomie compilado para el y para una familia de GPU concreta. No funciona con vLLM, llama.cpp, Ollama ni TGI.
- Restriccion de hardware severa: requiere al menos 38,1 GiB de VRAM; no cabe en GPUs de 32 GB como la RTX 5090. Solo sm120f (RTX PRO 6000 Blackwell) y sm90a (H100/H200).
- Sesgos: no documentados en la informacion proporcionada; heredados del modelo base Qwen3.6-35B-A3B.
- Alucinacion: no se han publicado evaluaciones especificas de tasa de alucinacion para este pack.
- Idiomas: no disponibles en la informacion proporcionada; conviene consultar la model card del modelo base antes de desplegar en produccion multilingue.
- Capas MTP no incluidas: el pack omite las capas de multi-token prediction, lo que puede afectar a tecnicas de decodificacion especulativa.
- Embedding cuantizado: vLLM no puede ejecutar el embedding cuantizado de este checkpoint, lo que limita la comparacion directa y obliga a usar la referencia con pesos BF16 dequantizados.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia del runtime Zoomie y de sus binarios por familia de GPU anade una dependencia operativa a considerar.
- Fecha de publicacion futura (noviembre de 2026) y bajo numero de descargas (51) y likes (0): ecosistema muy incipiente, sin validacion externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ZoomieProject/Qwen3.6-35B-A3B-Zoomie-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Model card del modelo base (commit): https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/345d467b117d1fd5eda9b879a5988de9ae5f47a7/README.md
- Repositorio Zoomie: https://github.com/dillon-blake/Zoomie
- Documentacion de build: https://github.com/dillon-blake/Zoomie/blob/main/docs/build.md
- Dataset de chequeo: https://huggingface.co/datasets/ZoomieProject/zoomie-check
- Informe sm120f texto/imagen: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/reports/Qwen3.6-35B-A3B/fp8/sm120f/bd1f4e7d98e0a92ed0ead8781bc77c2cc487fba1/report.md
- Informe sm90a texto/imagen: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/reports/Qwen3.6-35B-A3B/fp8/sm90a/bd1f4e7d98e0a92ed0ead8781bc77c2cc487fba1/report.md
