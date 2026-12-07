# yasakani-dev/Qwen4-35B-A3B-YASAKANI

## Resumen
Qwen4-35B-A3B-YASAKANI es una cuantizacion optimizada del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo MoE (mixture of experts) con vision desarrollado por Alibaba Qwen. Esta version la publica el usuario yasakani-dev para su propio motor de inferencia YASAKANI, con el objetivo de reducir los requisitos de VRAM manteniendo la mayor parte de la precision del checkpoint original. El resultado son cuatro perfiles de cuantizacion (de 12 GB a 32 GB de VRAM) que permiten ejecutar un modelo de 35B parametros totales en GPUs de consumo.

La innovacion principal es el esquema LNORD asimetrico con trellis de 12 bits, que protege las matrices de down-projection (W2) de las capas MoE a mayor precision que las de gate/up (W13), y mantiene el trunk no-MoE (Hyper-Connections, GDN, QSA, shared experts y LM head) en Q8_32. Ademas, el indexer QSA y las proyecciones PLE de la primera capa se conservan en BF16 sin cuantizar.

El modelo soporta contexto de hasta 1.048.576 tokens (1M) en el perfil de mayor calidad, capacidades de vision (image-text-to-text), un drafter especulativo opcional (DFlash2) y tablas PLE en RAM de host. Requiere el motor YASAKANI v0.6.5 o superior. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE asimetrico (Qwen4) con vision, Hyper-Connections, GDN (30 capas), QSA (10 capas) y shared experts (40 capas) |
| Parametros totales | 35B (heredado del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (heredado del modelo base, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en perfil Max-Quality; 512K-1M en High-Quality; 32K-64K en Quality; 16K-32K en Speed-Light |
| Tipos de cuantizacion | MoE trellis K8/K8 (4.00 bpw), asimetrico K6/K8 (3.73 bpw), K6/K6-K8 (3.20 bpw), K4/K4-K6 (2.20 bpw); trunk Q8_32; indexer y PLE en BF16; embeddings K6 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.yskn` (formato propietario del motor YASAKANI); sidecars `.ple4` / `.ple8` para tablas PLE |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que combina tres mecanismos de atencion/estado: Hyper-Connections, GDN (Gated Delta Network) en 30 capas y QSA (Query-Sparse Attention) en 10 capas, ademas de shared experts en las 40 capas. Esta version YASAKANI no reentrena el modelo: es una recuantizacion del checkpoint original con calibracion guiada. La innovacion tecnica esta en el esquema de cuantizacion: los tensores MoE se comprimen con trellis asimetrico donde las matrices W2 (down-projection) reciben mas bits que W13 (gate/up) en las capas tardias (L16-L39), mientras que router, gdn.ab, inyecciones HC, conv1d, sh.gate y todas las RMSNorm se mantienen en BF16/FP32 sin cuantizar.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card indica que el indexer QSA y las proyecciones PLE de la primera capa se toman directamente del checkpoint BF16 original con error de cuantizacion cero (cos_sim >= 0.999967 frente a Q8 en v1). El drafter DFlash2 es un modelo de look-ahead opcional para decodificacion especulativa.

## Capacidades
- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M tokens en el perfil Max-Quality.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el encoder de vision opcional `qwen4_vision_q8.yskn`.
- Razonamiento de multiples pasos y agentes (capacidad heredada del modelo base, no verificada en esta ficha).
- Soporte de tool calling / function calling (heredado del modelo base, no verificado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa mediante el drafter DFlash2 opcional (`q4_dflash2_q8.yskn`).
- Tablas PLE en RAM de host (`.ple4` / `.ple8`) para reducir presion de VRAM.

## Casos de uso
- Analisis de documentos largos: con 1M tokens de contexto en el perfil Max-Quality, el modelo puede procesar libros completos, expedientes legales o bases de codigo extensas en una sola pasada sin trocear el texto.
- Asistente con vision en local: usando el encoder `qwen4_vision_q8.yskn`, se puede desplegar un asistente que describa imagenes, extraiga texto de capturas o responda preguntas sobre diagramas en una estacion de trabajo con RTX 5090.
- Generacion de codigo en estacion de trabajo: el perfil Quality (16 GB) cabe en una RTX 4080 o 5080 y permite autocompletado y refactorizacion con tool calling integrado en el IDE.
- Atencion al cliente automatizada: el contexto de 512K-1M del perfil High-Quality permite mantener historiales de conversacion muy largos y consultar bases de conocimiento extensas en una sola sesion.
- Investigacion academica con presupuesto limitado: el perfil Speed-Light (12 GB) permite ejecutar un MoE de 35B en una RTX 3060 o 4070, facilitando experimentos de evaluacion sin acceso a clusters.
- Procesamiento por lotes en servidor: los cuatro perfiles permiten escalar de una unica GPU de consumo a una RTX 5090 segun el throughput requerido, manteniendo el mismo motor YASAKANI.
- Despliegue con decodificacion especulativa: activando DFlash2 se reduce la latencia en generacion autoregresiva cuando hay VRAM libre suficiente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

| Perfil | Tamano de pesos | VRAM objetivo | GPU recomendadas | Contexto recomendado |
|---|---:|---|---|---|
| Max-Quality | 17.92 GiB | 32 GB | RTX 5090 | 1M (+DFlash2) |
| High-Quality | 16.59 GiB | 24 GB | RTX 3090, RTX 4090 | 512K-1M |
| Quality | 14.59 GiB | 16 GB | RTX 4080, 5080, 5060 Ti 16G | 32K-64K |
| Speed-Light | 10.84 GiB | 12 GB | RTX 3060, 4070, 5070 | 16K-32K |

- VRAM adicional: el drafter DFlash2 ocupa +0.43 GiB y se desactiva automaticamente con `--draft auto` si falta VRAM libre.
- RAM de host: las tablas PLE requieren 9.84 GiB (`.ple4`, recomendado para 16-32 GB de RAM) o 19.07 GiB (`.ple8`, para 32-64 GB o mas).
- Motor de inferencia: exclusivamente YASAKANI v0.6.5 o superior; las versiones v0.6.4 y anteriores no pueden cargar las capas asimetricas `K_w13 != K_w2`.
- No compatible con vLLM, llama.cpp, Ollama ni TGI: el formato `.yskn` es propietario del motor YASAKANI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-YASAKANI (este) | 35B totales / 3B activos | hasta 1M | Apache 2.0 | `.yskn` / YASAKANI v0.6.5+ | Hugging Face (297 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | hasta 1M | Apache 2.0 | safetensors / transformers | Hugging Face |
| Versiones v1 legacy del mismo repo | 35B totales / 3B activos | hasta 1M | Apache 2.0 | `.yskn` / YASAKANI v0.6.2-v0.6.4 | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Dependencia total del motor YASAKANI: los pesos `.yskn` no se pueden cargar en vLLM, llama.cpp, Ollama, TGI ni transformers; la portabilidad es nula fuera de ese ecosistema.
- Las versiones v2 requieren YASAKANI v0.6.5 o superior; con v0.6.4 o anteriores fallan con error de desajuste de capas.
- En GPUs de 12 GB y 16 GB, los pesos v2 ocupan mas VRAM que los v1 legacy (10.84 vs 8.72 GiB y 14.59 vs 12.64 GiB), por lo que hay que cerrar aplicaciones que usen GPU antes de lanzar el modelo.
- El contexto de 1M solo es alcanzable en el perfil Max-Quality con 32 GB de VRAM; en perfiles inferiores se reduce a 512K-1M, 32K-64K o 16K-32K.
- Las tablas PLE consumen entre 9.84 y 19.07 GiB de RAM de host, lo que limita el despliegue en equipos con poca memoria.
- No hay informacion sobre sesgos, riesgo de alucinacion o comportamiento multilingue especifico de esta cuantizacion; se heredan los del modelo base, no documentados aqui.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B por si imponen restricciones adicionales.
- El numero de descargas (297) y likes (2) es bajo, lo que sugiere poca validacion comunitaria de esta cuantizacion concreta.
- No se han publicado benchmarks que verifiquen la degradacion de calidad respecto al checkpoint BF16 original.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yasakani-dev/Qwen4-35B-A3B-YASAKANI
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor YASAKANI (release v0.6.5): https://github.com/yasakani-dev/yasakani/releases/tag/v0.6.5
