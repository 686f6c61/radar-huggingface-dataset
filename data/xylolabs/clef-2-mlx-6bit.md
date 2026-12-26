# Xylolabs/clef-2-MLX-6bit

## Resumen

clef-2-MLX-6bit es una cuantizacion en formato affine de MLX de 6 bits (mixta 6/8 bits) del modelo Cloudflare/clef-2, publicado por Xylolabs. El modelo base es un MoE enrutado (`qwen4_moe`) con un cabezal de decision ("decision model") y una torre de vision, pensado para tareas de decision estructurada y de imagen-texto. Esta version reduce los pesos BF16 de 113,87 GB a 49,09 GB manteniendo en BF16 exacto el cabezal de decision, la torre de vision, los routers y las normas.

La relevancia de esta publicacion es que permite ejecutar el modelo en hardware con mucha menos memoria que el BF16 original, con un coste muy bajo en fidelidad: frente al modelo BF16 de referencia, la cuantizacion MLX 6-bit obtiene una KL media del backbone de 0,0426, un Top-1 del backbone del 92,68 % y un Top-1 del cabezal conjunto del 100 % (114/114 preguntas). Include ademas un drafter MTP en 8 bits para decodificacion especulativa.

El pipeline declarado es image-text-to-text, la libreria es mlx-vlm y la licencia Apache 2.0, coincidente con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE enrutado (`qwen4_moe`) con torre de vision y cabezal de decision (`joint_head`) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; el repo pesa 49,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 6 bits (group_size=64) para expertos enrutados, PLE n-gram shards y 8 bits para `down_proj` en 18 de 40 capas externas; 8 bits para `lm_head`, embeddings, atencion y expertos compartidos; BF16 exacto para cabezal de decision, torre de vision, routers y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx-vlm); incluye drafter MTP `model-mtp.safetensors` de 913 MB |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 emplea una arquitectura de mezcla de expertos enrutada (`qwen4_moe`) con un cabezal de decision adicional (`joint_head.safetensors` y `joint_schema_model.py`) y una torre de vision (`vision_tower`). La version MLX-6bit no reentrena pesos: aplica cuantizacion affine de MLX con group_size=64 a los expertos enrutados en 6 bits, a los shards de n-gramas PLE en 6 bits y a `down_proj` en 8 bits en 18 de las 40 capas externas; `lm_head`, embeddings, capas de atencion y expertos compartidos pasan a 8 bits. Los elementos sensibles a la precision (cabezal de decision, torre de vision, routers y normas) se conservan en BF16 exacto del upstream.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni metodos de entrenamiento especiales en la informacion disponible. El repo incluye un drafter MTP (multi-token prediction) en 8 bits, que habilita decodificacion especulativa; el README indica que la generacion se ha probado en la build CUDA 0.33.0 de MLX sobre una NVIDIA H200.

## Capacidades

- Generacion de texto y modelado de lenguaje con backbone MoE enrutado.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision conservada en BF16.
- Decision estructurada mediante el cabezal conjunto (`joint_head`), con un esquema y una salida de decision evaluada en 114 preguntas con Top-1 del 100 % frente al BF16.
- Decodificacion especulativa mediante el drafter MTP en 8 bits incluido en el repositorio.
- Soporte multi-turno en conversacion (no se documenta longitud de contexto).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Ejecucion mediante `mlx-vlm` con `--trust-remote-code` (ejecuta `processing_qwen4.py` y `tokenization_qwen4.py` de Cloudflare incluidos en el repo).

## Casos de uso

- Ejecucion local en Apple Silicon o GPU con VRAM limitada: el modelo pesa 49,09 GB en lugar de 113,87 GB en BF16, lo que permite desplegarlo en estaciones de trabajo y GPUs de un solo nodo con suficiente memoria unificada o VRAM.
- Tareas de decision estructurada sobre entradas de texto: el cabezal conjunto y su esquema permiten emitir decisiones con la misma fidelidad que el BF16 (Top-1 100 % en la evaluacion del autor), util para clasificacion de casos, enrutado de solicitudes o validacion de formularios.
- Analisis de documentos con imagen y texto: la torre de vision en BF16 y el pipeline image-text-to-text permiten extraer informacion de capturas, formularios o imagenes acompanadas de contexto textual.
- Servicios de inferencia con requisitos estrictos de memoria: la cuantizacion mixta 6/8 bits reduce el footprint manteniendo la KL media del backbone en 0,0426, adecuado cuando hay que servir varias instancias por nodo.
- Aceleracion de generacion con especulacion: el drafter MTP de 913 MB puede usarse como verifier/drafter para reducir la latencia de decodificacion en entornos con paralelismo o presupuesto de latencia ajustado.
- Prototipado de agentes con `mlx-vlm`: la integracion en la libreria permite levantar una demo o un pipeline interno con el comando documentado en la model card en pocos minutos.

## Benchmarks y rendimiento

Evaluado en una NVIDIA H200 SXM frente al modelo BF16 upstream (Cloudflare/clef-2 @ `0fe0dd34811c`):

| Precision | Tamano (GB) | Backbone Mean KL | Backbone Top-1 | Joint-Head Top-1 (114 Qs) | Decision Mean KL | Mean Prob Gap | Multimodal Top-1 (5 Qs) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (mixta 6/8 bits) | 49,09 | 0,0426 | 92,68 % | 114/114 (100,00 %) | 0,000397 | 0,00200 | 5/5 (100,00 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; los datos anteriores son asi de fidelidad de la cuantizacion frente al BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 49,1 GB en disco; cargar los pesos requiere aproximadamente 49 GB de memoria en GPU o memoria unificada, mas overhead para KV cache y activaciones (no documentado).
- GPU recomendadas: NVIDIA H200 (entorno usado por el autor para la evaluacion y las pruebas), A100 80 GB o H100 80 GB; en Apple Silicon, Mac con memoria unificada igual o superior a ~64 GB.
- Cabe en GPU consumer: no en GPUs consumer actuales con 16-24 GB de VRAM; el modelo completo ocupa ~49 GB. Para viabilidad en RTX 4090 o similares habria que recurrir a cuantizaciones adicionales no publicadas en esta tarjeta.
- Opciones de despliegue: `mlx-vlm` (libreria declarada) con `python -m mlx_vlm.generate --trust-remote-code --model Xylolabs/clef-2-MLX-6bit`; el README indica que la build CUDA 0.33.0 de MLX funciona en H200. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas.
- Latencia y throughput: no disponible (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|---|
| Xylolabs/clef-2-MLX-6bit | no disponible | no disponible | Fidelidad frente a BF16: KL backbone 0,0426; Top-1 backbone 92,68 %; joint-head Top-1 100 % | Apache 2.0 | Hugging Face (49,09 GB) | safetensors MLX |
| Cloudflare/clef-2 (BF16 upstream) | no disponible | no disponible | Referencia | Apache 2.0 | Hugging Face (113,87 GB) | safetensors |
| Otras cuantizaciones del autor (p. ej. 3-bit) | no disponible | no disponible | Comparativas en `BENCHMARKS.md` | Apache 2.0 | Hugging Face | safetensors MLX |

No se dispone en la informacion de otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion.
- Riesgo de alucinacion: no se documenta; como modelo de decision y texto, la cuantizacion introduce una KL media de 0,0426 en el backbone frente al BF16, por lo que puede haber discrepancias puntuales de salida.
- Contexto e idiomas: los datos de longitud de contexto e idiomas soportados no estan publicados.
- Licencia: Apache 2.0 con atribucion en `NOTICE`; se permite uso comercial, pero hay que revisar el cumplimiento de atribucion de Cloudflare/clef-2.
- El comando documentado ejecuta codigo remoto (`--trust-remote-code` con `processing_qwen4.py` y `tokenization_qwen4.py`): conviene auditar esos ficheros antes de desplegar en entornos de produccion.
- El comando de generacion por defecto solo usa el modelo de lenguaje, no el cabezal de decision (`joint_head.safetensors`, `joint_schema_model.py`); para usar la decision hay que integrar el cabezal explicitamente.
- La evaluacion publicada se limita a un conjunto de 114 preguntas del cabezal conjunto y 5 preguntas multimodales, lo que no constituye una cobertura amplia de capacidades.
- El recuento de parametros del repo no esta verificado; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-6bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-mlx-6bit/
- Repositorio mlx-vlm de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de tensix-bfp-gptq (activos de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- Datos de benchmarks: BENCHMARKS.md y accuracy-by-size.csv en el repositorio del modelo (`https://huggingface.co/Xylolabs/clef-2-MLX-6bit/blob/main/BENCHMARKS.md`, `https://huggingface.co/Xylolabs/clef-2-MLX-6bit/blob/main/accuracy-by-size.csv`)
- Graficas de evaluacion: `https://huggingface.co/Xylolabs/clef-2-MLX-6bit/resolve/main/accuracy-mean-kl-dark.png` y `https://huggingface.co/Xylolabs/clef-2-MLX-6bit/resolve/main/accuracy-top1-dark.png`
