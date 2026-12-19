# precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-3.52bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-3.52bpw es una cuantizacion mixta de precision en formato MLX del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario precisit. El modelo base es un Mixture-of-Experts (MoE) de 95,2B parametros totales con 6,7B activos por token, ventana de contexto de 1M tokens, encoder de vision Pixtral de 30 capas y capacidad de razonamiento y tool calling. La cuantizacion reduce el checkpoint nativo de 58,94 GiB a 39,00 GiB (3,52 bits por parametro efectivos), lo que permite ejecutar el modelo completo en un Mac Apple Silicon de 48 GB de memoria unificada.

La relevancia de esta ficha radica en que demuestra que una asignacion de bits guiada por sensibilidad (algoritmo SegKGB, con asignacion por capa y por modulo) permite comprimir un MoE multimodal de casi 100B parametros sin degradar de forma apreciable las capacidades medidas: el autor reporta 98,0% en GSM8K, 92,2% en HumanEval, acierto 4/4 en pruebas de vision y recuperacion correcta de aguja en contexto de 64K, con un throughput de decodificacion de 84,85 tok/s en un Apple M5 Max.

Esta ficha se centra en el artefacto cuantizado MLX, no en el modelo base original. Todos los datos proceden de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con capas de estado constante GDP y capas MQA DSA), encoder de vision Pixtral de 30 capas |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B (modelo base, MoE) |
| Longitud de contexto | 1M tokens (modelo base); presupuesto de KV evaluado hasta 512K |
| Tipos de cuantizacion | Mixta: mxfp4@32, affine 2/3/4/5/6/8 bits con grupos de 32, 64 y 128; 3,52 bits/parametro efectivos |
| Idiomas soportados | en, fr, de, es, sv, zh, ja (segun tags) |
| Licencia | other (mistral-5-ecosystem) |
| Formato de pesos | safetensors (MLX), 10 shards, 2.289 tensores |
| Tamano del repo | 41,9 GB (payload de 41.875.931.582 bytes, 39,00 GiB) |
| Libreria / runtime | mlx (requiere mlx >= 0.32.5 y mlx-vlm) |
| Hardware objetivo | Apple Silicon, 48 GB de memoria unificada |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (revision 734979ee6f2e51b194a223139ce58b00f7a6dde2) |

## Arquitectura y entrenamiento

El modelo base combina un MoE de 95,2B parametros totales con 6,7B activos, 56 tensores de expertos enrutados por capa y una columna vertebral siempre activa de 248 modulos. Incluye 32 capas de estado constante GDP (Gated Delta Product) y 8 capas MQA DSA (atención dispersa), ademas de un encoder de vision Pixtral de 30 capas con 213 lineales. La model card indica que el checkpoint nativo esta en MXFP4+MXFP8+BF16 y que parte de los tensores se mantienen sin cuantizar en BF16/FP32: todas las normalizaciones, Conv1d, routers MoE y sus sesgos, proyecciones de residual ancho, indexadores dispersos DSA, parametros de decaimiento/beta de GDP y convoluciones/normalizaciones del patch de vision.

La cuantizacion de precisit aplica un esquema de asignacion de bits en tres ejes (en, code, math) mediante SegKGB, descrito como un minimax O(1-layer) con 6 sondas Rao-Blackwellizadas KL-Fisher VJP y ponderacion por margen de decision (beta = 1,0). El reparto resultante mantiene los 9 tensores de expertos mas sensibles en mxfp4@32 nativo sin tocar, coloca 41 expertos en 3 bits affine, 6 expertos en 2 bits y protege la columna vertebral siempre activa a 5-8 bits (lm_head a 6@64, embed_tokens a 3@128). El autor justifica este reparto por una dispersion de sensibilidad de 55,6x entre los 56 tensores de expertos enrutados del modelo base.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en 7 idiomas (en, fr, de, es, sv, zh, ja).
- Razonamiento con modo de esfuerzo configurable (la evaluacion usa `reasoning_effort="low"`; la model card menciona etiquetas think).
- Generacion de codigo y resolucion de problemas matematicos.
- Comprension de imagenes: pipeline image-text-to-text con encoder Pixtral de 30 capas.
- Tool calling / function calling (segun tags).
- Razonamiento multi-paso y uso en agentes (segun tags).
- Contexto largo: ventana de 1M tokens en el modelo base; recuperacion de aguja verificada a 64K con KV en Q8.
- Inferencia en Apple Silicon mediante MLX y mlx-vlm.

## Casos de uso

- Asistente de codigo en local para Mac: el modelo mantiene 92,2% en HumanEval tras la cuantizacion y soporta tool calling, por lo que puede integrarse en un flujo de edicion asistida o generacion de tests sin salir del portatil.
- Analisis de documentos extensos con imagenes: la ventana de 1M tokens y el encoder Pixtral permiten procesar informes con tablas y figuras en una sola pasada, con presupuesto de KV de ~43 GiB en contexto de 512K con KV Q8.
- Atencion al cliente multilingue: los 7 idiomas soportados y la conversacion multi-turno permiten desplegar un asistente en espanol, frances, aleman, sueco, chino, japones o ingles sobre un unico checkpoint.
- Razonamiento matematico en entornos educativos o de analisis: el 98,0% en GSM8K con decodificacion greedy indica fiabilidad en problemas aritmeticos de varios pasos para uso offline.
- Agentes autonomas con acceso a herramientas: el soporte de tool calling y razonamiento multi-paso permite construir agentes que consulten APIs o ejecuten comandos en local.
- Prototipado de investigacion en Apple Silicon: al caber en un Mac de 48 GB sin ajustes de `sysctl`, sirve como banco de pruebas para experimentos de vision-lenguaje y contexto largo sin GPU dedicada.
- Revision de imagenes tecnicas (capturas, diagramas, graficos): las pruebas de vision 4/4 sugieren utilidad para extraer informacion de imagenes en pipelines internos.

## Benchmarks y rendimiento

Fidelidad frente al profesor nativo de 58,94 GiB (32.768 tokens por dominio, top-64 exacto):

| Dominio | PPL nativo | PPL 3,52bpw (delta) | KL (nats) | Top-1 match |
|---|---:|---:|---:|---:|
| en | 8,471 | 9,470 (+0,999) | 0,10307 | 83,99% |
| sv | 4,869 | 5,298 (+0,429) | 0,09814 | 87,13% |
| code | 3,146 | 3,396 (+0,250) | 0,07832 | 90,69% |
| recent2026 | 4,877 | 5,307 (+0,430) | 0,10205 | 87,38% |
| Overall | — | — | 0,09539 (p95 = 0,3628) | 87,30% |

Capacidades y velocidad en Apple M5 Max 128 GB (mlx 0.33.0, greedy):

| Metrica | Nativo 58,94 GiB | Mixto 4,42bpw 49,00 GiB | Mixto 3,52bpw 39,00 GiB |
|---|---:|---:|---:|
| RAM de carga activa | 57,05 GiB | 49,00 GiB | 39,00 GiB |
| Prefill / decode 1K BF16-KV | 1.848,0 / 46,98 tok/s | 1.937,7 / 83,87 tok/s | 1.941,1 / 84,85 tok/s |
| Prefill / decode 16K Q8-KV | 1.474,8 / 43,11 tok/s | 1.483,0 / 70,74 tok/s | 1.482,7 / 71,17 tok/s |
| Prefill / decode 64K Q8-KV | 1.297,9 / 38,71 tok/s | 1.299,7 / 59,47 tok/s | 1.299,8 / 59,83 tok/s |
| Recuperacion de aguja 64K Q8-KV | PASS | PASS | PASS |
| Sondas de vision Pixtral 30L | 4/4 | 4/4 (8@64) | 4/4 (4@64) |
| GSM8K (100, greedy) | 97,0% | 98,0% | 98,0% |
| HumanEval (64, pass@1) | 90,6% | 92,2% | 92,2% |

Presupuesto de memoria de contexto (32 capas GDP de estado constante + 8 capas MQA DSA):

| Contexto | KV BF16 | KV Q8 | Total con modelo 39,0 GiB (KV Q8) |
|---:|---:|---:|---:|
| 64K | 0,63 GiB | 0,31 GiB | ~40,8 GiB |
| 256K | 2,50 GiB | 1,25 GiB | ~41,8 GiB |
| 512K | 5,00 GiB | 2,50 GiB | ~43,0 GiB |

## Requisitos de hardware

- RAM unificada minima: 39,00 GiB residentes para los pesos; el objetivo declarado es un Mac Apple Silicon de 48 GB con el limite de cableado de fabrica.
- Con KV Q8, el total asciende a ~40,8 GiB a 64K, ~41,8 GiB a 256K y ~43,0 GiB a 512K.
- GPU recomendadas: Apple M5 Max (128 GB, usado en las mediciones); no se han publicado datos para A100, H100 ni RTX 4090. El formato MLX esta orientado a Apple Silicon, por lo que no es directamente ejecutable en GPUs NVIDIA sin conversion.
- Cabe en GPU de consumo: si, en Mac de 48 GB o superiores; no se ha verificado en GPUs de consumo NVIDIA.
- Despliegue: mlx >= 0.32.5 con mlx-vlm. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Throughput medido: 84,85 tok/s de decodificacion a 1K con KV BF16 y 59,83 tok/s a 64K con KV Q8 en M5 Max; prefill de 1.941 tok/s a 1K y 1.300 tok/s a 64K.
- Pico de memoria medido: 45,0 GiB a 1K, 48,0 GiB a 16K y 48,9 GiB a 64K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (nativo) | 95,2B / 6,7B activos | 1M | GSM8K 97,0%, HumanEval 90,6%, 47,0 tok/s | mistral-5-ecosystem | HF, 58,94 GiB |
| Mixto 4,42bpw (49,00 GiB) | 95,2B / 6,7B activos | 1M | GSM8K 98,0%, HumanEval 92,2%, 83,87 tok/s | mistral-5-ecosystem | HF, 49,00 GiB |
| Este modelo (3,52bpw) | 95,2B / 6,7B activos | 1M | GSM8K 98,0%, HumanEval 92,2%, 84,85 tok/s | mistral-5-ecosystem | HF, 39,00 GiB |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible de fidelidad: KL medio de 0,09539 nats y caida de top-1 match al 87,30% frente al profesor nativo; en el dominio `en` la perplejidad sube de 8,471 a 9,470.
- Los benchmarks de capacidades se han medido con muestras pequenas (100 problemas en GSM8K, 64 en HumanEval) y decodificacion greedy, por lo que la varianza estadistica es alta.
- Las mediciones de velocidad y memoria corresponden exclusivamente a un Apple M5 Max de 128 GB; no hay datos para otros chips Apple ni para GPUs dedicadas.
- El artefacto esta en formato MLX y depende de mlx >= 0.32.5 y mlx-vlm; no es portable a otros runtimes sin conversion.
- La licencia es `other` (mistral-5-ecosystem), con enlace a LICENSE.md; las condiciones de uso comercial deben consultarse en ese fichero antes de desplegar en produccion.
- El modelo base es una version "Preview", lo que implica posible inestabilidad de comportamiento y cambios en versiones posteriores.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El recuento de parametros no esta verificado por la plataforma, segun los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-3.52bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Visualizacion de asignacion de bits: https://tensorlens.dev/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-3.52bpw
- Licencia (LICENSE.md): https://huggingface.co/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-3.52bpw/blob/main/LICENSE.md
