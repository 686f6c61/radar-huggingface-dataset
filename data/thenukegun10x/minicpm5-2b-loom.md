# thenukegun10x/MiniCPM5-2B-Loom

## Resumen

MiniCPM5-2B-Loom es una conversión cuantizada y empaquetada del modelo openbmb/MiniCPM5-2B y de su modelo borrador openbmb/MiniCPM5-2B-DSpark, distribuida en el formato propietario `.loom` para el motor de inferencia Loom (v0.0.1-alpha). El autor del repositorio es thenukegun10x, que no tiene afiliación con OpenBMB. El objetivo es ofrecer un contenedor listo para ejecutar en GPUs AMD RDNA 4 (`gfx1201`) bajo Windows x64, con pesos en INT8 y decodificación especulativa mediante DSpark.

El modelo base es un decodificador denso de estilo Llama con 42 capas, RMSNorm, RoPE, GQA y SwiGLU, cuantizado a INT8 simétrico por canal con rotación RWHT-128 en atención, MLP denso y `lm_head`, manteniendo embeddings y normas en BF16. El modelo borrador DSpark es un `Qwen3DSparkModel` de 5 capas que comparte embeddings y `lm_head` con el modelo objetivo, lo que permite acelerar la decodificación especulativa.

Es relevante porque documenta un caso concreto de despliegue de un modelo pequeño (2B) en hardware AMD RDNA 4 con métricas medidas de prefill y decodificación, incluyendo la ganancia de la decodificación especulativa (de ~200 tok/s en autoregresivo a ~530 tok/s con DSpark en una RX 9070 XT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador denso estilo Llama (42 capas, RMSNorm, RoPE, GQA, SwiGLU); modelo borrador DSpark de 5 capas (`Qwen3DSparkModel`, `block=7`, `taps=[1,10,20,30,39]`, `markov_rank=256`) |
| Parametros totales | 2B (según nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (los ejemplos usan `--max-seq 4096`) |
| Tipos de cuantizacion | INT8 simétrico por canal (`int8_sym_pc_fp16`) con rotación RWHT-128 en atención, MLP denso y `lm_head`; embeddings y normas en BF16; borrador DSpark en INT8 simétrico por canal sin rotación |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.loom` (contenedor propietario de Loom); base 2,60 GiB (676 tensores), borrador 341,15 MiB (108 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de estilo Llama con 42 capas, normalización RMSNorm, embeddings rotatorios (RoPE), atención con query grouping (GQA) y activación SwiGLU. La conversión `.loom` aplica cuantización INT8 simétrica por canal con rotación RWHT-128 sobre las proyecciones de atención, el MLP denso y la cabeza de salida `lm_head`, mientras que los embeddings y las normas permanecen en BF16. El tokenizador y la plantilla de chat van embebidos en el contenedor (`TTOK`).

El modelo borrador DSpark (`minicpm5-2b-dspark-i8.loom`) es un `Qwen3DSparkModel` de 5 capas con `block=7`, taps en las capas `[1,10,20,30,39]` y `markov_rank=256`, cuantizado en INT8 simétrico por canal sin rotación. Comparte los embeddings y el `lm_head` del modelo objetivo y está vinculado por UUID al contenedor base, de modo que no puede emparejarse con otra compilación `.loom`. La decodificación especulativa con DSpark es la innovación técnica destacada de este paquete.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y chino.
- Decodificación especulativa mediante el modelo borrador DSpark, con tasas de aceptación medidas del 61,3 % al 72,2 % en las cargas de prueba.
- Generación de código: el ejemplo de la model card muestra la generación de una función Python para comprobar si un número es primo.
- Servicio HTTP compatible con `/v1/responses` de la API OpenAI mediante `loom_serve.exe`.
- Ejecución en GPU AMD RDNA 4 (`gfx1201`) bajo Windows x64.
- Modo autoregresivo simple (sin borrador) o con decodificación especulativa (con `--draft`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de código en local sobre GPU AMD RDNA 4: el paquete permite ejecutar un modelo de 2B en INT8 con `loom_run.exe` para tareas de generación de funciones y scripts, como el ejemplo de primalidad incluido en la model card.
- Servicio HTTP de inferencia para aplicaciones internas: `loom_serve.exe` expone un endpoint compatible con `/v1/responses`, adecuado para integrar el modelo en prototipos o herramientas que ya hablan el formato OpenAI.
- Aceleración de la decodificación en producción con decodificación especulativa: el borrador DSpark eleva el throughput de ~200 tok/s a ~515-532 tok/s en una RX 9070 XT, lo que resulta útil cuando la latencia por token es crítica.
- Evaluación de motores de inferencia alternativos: el contenedor `.loom` sirve para comparar el rendimiento del motor Loom frente a otras rutas (llama.cpp, vLLM) en el mismo modelo base.
- Despliegue en estaciones de trabajo con GPUs Radeon AI PRO R9700 (32 GB, `gfx1201`): el paquete es binariamente compatible, aunque el autor indica que no está probado en ese hardware.
- Procesamiento de texto bilingüe inglés-chino en entornos con requisitos de licencia permisiva: al ser Apache-2.0, puede integrarse en productos comerciales sin restricciones de licencia del modelo base.
- Pruebas de concepto de cuantización INT8 con rotación RWHT-128: el contenedor permite validar el impacto de esta técnica de cuantización en un modelo de 2B.

## Benchmarks y rendimiento

Los datos medidos por el autor en una RX 9070 XT (`gfx1201`) con KV en BF16 son los siguientes:

| Carga de trabajo | Resultado |
|---|---|
| Prefill `M=1024` (chunk) | 31,4 ms (~32.660 tok/s) |
| Decodificación AR, `2+2` (31 tok, en frío) | 190,7 tok/s (5,24 ms/tok) |
| Decodificación AR, `prime_py` (199 tok) | 202,4 tok/s (4,94 ms/tok) |
| DSpark, `2+2` (31 tok, 72,2 % de aceptación; borrador 1,39 ms / verificación 6,31 ms) | 532,2 tok/s (1,88 ms/tok, 3,71 tok/ronda) |
| DSpark, `prime_py` (199 tok, 61,3 % de aceptación; borrador 1,36 ms / verificación 6,14 ms) | 514,9 tok/s (1,94 ms/tok, 3,17 tok/ronda) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor base ocupa 2,60 GiB y el borrador 341,15 MiB en disco; el consumo en VRAM no se detalla, pero con pesos INT8 y KV en BF16 a `--max-seq 4096` debería situarse en el entorno de los 3-4 GB, aunque este dato no está confirmado en la información disponible.
- GPU probada: AMD RX 9070 XT (`gfx1201`, RDNA 4) bajo Windows x64.
- GPU compatible pero no probada: AMD Radeon AI PRO R9700 (`gfx1201`, 32 GB).
- No se documenta soporte para GPUs NVIDIA ni para otras arquitecturas AMD distintas de `gfx1201`.
- Opciones de despliegue: motor Loom `v0.0.1-alpha` para Windows x64 (`loom_run.exe` para CLI y `loom_serve.exe` para servidor HTTP compatible con `/v1/responses`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.loom`.
- Latencia y throughput medidos: prefill de 31,4 ms para `M=1024`; decodificación AR de ~190-202 tok/s; decodificación con DSpark de ~515-532 tok/s en la RX 9070 XT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-Loom (este) | 2B | no disponible | Apache-2.0 | `.loom` (INT8) | Conversión no oficial para Loom en AMD RDNA 4; incluye borrador DSpark |
| openbmb/MiniCPM5-2B | 2B | no disponible | Apache-2.0 | no disponible | Modelo base original de OpenBMB; sin cuantización ni empaquetado Loom |
| openbmb/MiniCPM5-2B-DSpark | no disponible | no disponible | Apache-2.0 | no disponible | Modelo borrador original para decodificación especulativa |
| Otros modelos de 2B (p. ej. familia Qwen2.5-1.5B/3B, Llama 3.2 1B/3B) | 1-3B | variable | variable | safetensors, GGUF | No se dispone de datos comparativos en la información proporcionada |

No se dispone de comparativas de rendimiento con modelos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial: el autor no está afiliado a OpenBMB, aunque los pesos mantienen la licencia Apache-2.0.
- Versión alpha (`0.0.1-alpha`): el propio autor advierte de que el software y el formato están en fase temprana.
- Solo probado en Windows x64 con AMD RX 9070 XT (`gfx1201`); el soporte en otras GPUs o sistemas operativos no está verificado.
- El borrador DSpark está vinculado por UUID al contenedor base y no puede emparejarse con otra compilación `.loom`.
- El contenedor base se empaquetó con `--no-checksums` (sin CRC32C interno); la integridad debe verificarse con `SHA256SUMS.txt`.
- Existe un fallo cosmético conocido en `loom_inspect`: muestra `model.quant_codec = "int4_sym_g32_fp16"` en `META` para el contenedor base debido a un error de etiqueta en `loom_pack 0.2`, aunque las 295 entradas `QMET` y los tipos `quant_attn_dtype`/`quant_dense_dtype` son `int8_sym_pc_fp16` y el runtime usa `QMET`.
- Idiomas soportados limitados a inglés y chino; no se documenta cobertura de otros idiomas.
- No se documentan mitigaciones de sesgo ni tasas de alucinación en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero deben conservarse los avisos de atribución y modificación (`LICENSE` y `NOTICE`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thenukegun10x/MiniCPM5-2B-Loom
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Modelo borrador: https://huggingface.co/openbmb/MiniCPM5-2B-DSpark
- Motor Loom (repositorio): https://github.com/Thenukegun10x/Loom
- Limitaciones conocidas de Loom: https://github.com/Thenukegun10x/Loom#known-limitations
- Release de Loom `v0.0.1-alpha`: https://github.com/Thenukegun10x/Loom/releases/tag/v0.0.1-alpha
