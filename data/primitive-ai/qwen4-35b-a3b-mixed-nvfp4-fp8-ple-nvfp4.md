# primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8-PLE-NVFP4

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba). Cuenta con 35.000 millones de parametros totales y 3.000 millones activos por token, a los que se suman una tabla de embeddings n-gram de 20.000 millones de parametros y una capa MTP (multi-token prediction) de 2.000 millones. Su arquitectura combina 30 capas de atencion lineal Gated DeltaNet con 10 capas de atencion dispersa, 256 expertos enrutados por capa (top-8) mas un experto compartido, hyper-conexiones de 4 flujos y un codificador de vision de 27 bloques.

Este repositorio concreto es una cuantizacion mixta publicada por primitive-ai que reduce el peso de 113,65 GB (BF16) a 45,02 GB mediante una combinacion de FP8 y NVFP4 en los expertos enrutados, manteniendo el resto de modulos en BF16. El objetivo es desplegar el modelo en una sola GPU de 96 GB (RTX PRO 6000 Blackwell) con una ventana de contexto de 32.768 tokens, preservando una calidad muy cercana a la version original: la deriva medida es de solo +12,67 x 10^-3 nats por token y la concordancia top-1 con BF16 es del 95,1%.

La relevancia de esta build radica en que permite servir un modelo multimodal de 35B con contexto largo y soporte de tool calling en hardware de una sola tarjeta, con un rendimiento de 962 tok/s a concurrencia 32, frente a los 700 tok/s de la version BF16 en el mismo hardware. Es una opcion practica para equipos que necesitan evaluar o desplegar Qwen4 sin disponer de un cluster multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet (atencion lineal) + 10 capas de atencion dispersa; 256 expertos enrutados (top-8) + 1 experto compartido por capa; hyper-conexiones de 4 flujos; capa MTP; codificador de vision de 27 bloques |
| Parametros totales | 38.529.968.787 (incluye tabla n-gram de 20B y capa MTP de 2B) |
| Parametros activos | 3B (aproximado, segun model card) |
| Longitud de contexto | 32.768 tokens (configuracion de despliegue medida) |
| Tipos de cuantizacion | FP8 W8A8 (expertos enrutados, capas 10-29), NVFP4 W4A16 (expertos enrutados, capas 0-9 y 30-39), NVFP4 (tabla n-gram), BF16 (atencion, expertos compartidos, routers, hyper-conexiones, capa MTP, embeddings, LM head, codificador de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida con 40 capas: 30 capas de atencion lineal Gated DeltaNet y 10 capas de atencion dispersa. Cada capa contiene 256 expertos enrutados con activacion top-8 y un experto compartido. Incorpora hyper-conexiones de 4 flujos, una capa de multi-token prediction (MTP) de 2.000 millones de parametros y una tabla de embeddings n-gram de 20.000 millones de parametros. El codificador de vision consta de 27 bloques, lo que habilita la entrada image-text-to-text.

Esta build de primitive-ai no reentrena el modelo: cuantiza los pesos del release oficial. Los expertos enrutados de las capas 10-29 se almacenan en FP8 con escalas por canal y activaciones FP8 dinamicas por token; los de las capas 0-9 y 30-39 se almacenan en NVFP4 (E2M1, con una escala E4M3 por cada 16 valores y una escala global FP32) con activaciones BF16. La tabla n-gram de 20B se cuantiza a NVFP4 a partir de la tabla BF16 original. El resto de modulos (atencion, expertos compartidos, routers, hyper-conexiones, capa MTP, embeddings, LM head y codificador de vision) permanecen en BF16 y son identicos byte a byte al release. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think) y modo sin thinking, con parametros de muestreo recomendados distintos para cada uno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de vision de 27 bloques.
- Tool calling y function calling, con parser dedicado (`qwen4`) y soporte de auto tool choice en vLLM.
- Razonamiento multi-paso y uso como agente, con parser de razonamiento separado (`qwen4`).
- Decodificacion especulativa mediante MTP con 3 tokens borrador, soportada en el despliegue de referencia.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Contexto largo de hasta 32.768 tokens en la configuracion medida, con una reserva de KV cache de 3.957.167 tokens en una GPU de 96 GB.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 32.768 tokens y a una KV cache que admite casi 4 millones de tokens en una sola tarjeta, lo que permite atender muchas sesiones concurrentes sin degradacion.
- Generacion de codigo en produccion: el soporte de tool calling con parser nativo y auto tool choice permite integrarlo en pipelines de CI/CD para revision de codigo, generacion de tests o resolucion de incidencias con acceso a herramientas externas.
- Agentes autonomos multi-paso: la combinacion de razonamiento con etiquetas think, tool calling y decodificacion especulativa MTP lo hace adecuado para flujos de agente que requieren varias llamadas a herramientas manteniendo latencia baja (157,8 tok/s en un solo stream).
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o formularios junto con texto para extraccion de informacion y respuesta a preguntas sobre el contenido.
- Asistente de investigacion con contexto largo: la ventana de 32.768 tokens y la tabla n-gram de 20B permiten resumir y razonar sobre articulos o informes extensos en una sola pasada.
- Despliegue en infraestructura de una sola GPU: equipos con una RTX PRO 6000 Blackwell (96 GB) pueden servir el modelo con vLLM usando la imagen `vllm/vllm-openai:qwen4`, sin necesidad de cluster multi-GPU, lo que reduce costes de evaluacion y prototipado.
- Clasificacion y abstención controlada: la metrica de abstain (66,7) indica que el modelo mantiene la capacidad de no responder cuando no dispone de informacion, util en entornos donde la alucinacion es costosa.

## Benchmarks y rendimiento

Datos medidos en una RTX PRO 6000 Blackwell (96 GB), con temperatura 0,6, top_p 0,95, top_k 20, thinking activado, presupuesto de 16.384 tokens y concurrencia 32. La deriva se mide sobre 400 trazas de razonamiento generadas por la version BF16 (142.894 tokens de completion).

| Build | Formato | Tamano | Deriva (x10^-3 nats/token) | Concordancia top-1 | Knowledge | Tool calls | Abstain | Tok/s @1 | Tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (release oficial) | BF16 | 113,65 GB | 0 (referencia) | 100% | 92,1 | 83,1 | 66,7 | 139,0 | 700 |
| NVFP4, tabla NVFP4 | NVFP4 W4A4 + tabla NVFP4 | 37,92 GB | +34,01 | 93,5% | 92,6 | 82,1 | 68,3 | 148,2 | 1.073 |
| NVFP4A16, tabla NVFP4 | NVFP4 W4A16 + tabla NVFP4 | 37,91 GB | +21,00 | 94,5% | 92,1 | 81,7 | 67,5 | 157,9 | 1.002 |
| Este repositorio | FP8 W8A8 (capas 10-29) + NVFP4 W4A16 (resto) + tabla NVFP4 | 45,02 GB | +12,67 | 95,1% | 92,4 | 82,3 | 66,7 | 157,8 | 962 |

El error estandar de la deriva sobre trazas es de 1,32 para esta build. La evaluacion de tool calling se realizo con tres ejecuciones por build, con variaciones de hasta 4,0 puntos en la puntuacion agrupada; la de knowledge con una sola ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: 45,02 GB de pesos mas KV cache. En una GPU de 96 GB con ventana de 32.768 tokens, la KV cache admite 3.957.167 tokens (frente a 1.331.415 de la version BF16).
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para una sola tarjeta; tambien cabe en A100 80 GB o H100 80 GB si se reduce la ventana de contexto o la concurrencia.
- GPU de consumo: no disponible en la informacion proporcionada; el tamano de 45 GB excede la VRAM de las GPU consumer actuales de 24 GB, por lo que no cabe en una RTX 4090 sin offloading.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (recomendado, con soporte de parser de razonamiento, tool calls y especulacion MTP). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 157,8 tok/s en un solo stream y 962 tok/s a concurrencia 32, medidos con 8K de entrada y 512 de salida, sin prefix cache.
- La imagen de vLLM mantiene la tabla n-gram en memoria de host por defecto (unos 11,5 GB), lo que hay que tener en cuenta en el dimensionado del servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deriva vs BF16 | Knowledge | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repositorio (Qwen4-35B-A3B mixed NVFP4/FP8) | 38,5B totales, 3B activos | 32.768 | +12,67 x10^-3 | 92,4 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B BF16 (release oficial) | 35B totales, 3B activos | no disponible | 0 (referencia) | 92,1 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B NVFP4 (primitive-ai) | 35B totales, 3B activos | no disponible | +34,01 x10^-3 | 92,6 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B NVFP4A16 (primitive-ai) | 35B totales, 3B activos | no disponible | +21,00 x10^-3 | 92,1 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una deriva de +12,67 x 10^-3 nats por token respecto a BF16 y una concordancia top-1 del 95,1%; no es una copia exacta del modelo original.
- La evaluacion de tool calling presenta variabilidad de hasta 4,0 puntos entre ejecuciones del mismo build, por lo que las diferencias pequenas en esa metrica no deben considerarse significativas.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos en la informacion proporcionada; la metrica de abstain (66,7) sugiere que el modelo no siempre se abstiene cuando deberia.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B y de los pesos cuantizados.
- El despliegue requiere la imagen especifica `vllm/vllm-openai:qwen4`; otras versiones de vLLM pueden no soportar la arquitectura qwen4_moe ni los formatos compressed-tensors empleados.
- La tabla n-gram en memoria de host (unos 11,5 GB) debe contemplarse en el aprovisionamiento; si se mueve a VRAM, reduce el espacio disponible para KV cache.
- El contexto maximo medido es de 32.768 tokens; no se dispone de datos sobre comportamiento mas alla de esa ventana.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8-PLE-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build NVFP4 con tabla NVFP4: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4-PLE-NVFP4
- Build NVFP4A16 con tabla NVFP4: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4
- Build mixed NVFP4/FP8 con tabla FP8: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8
- Sitio web del autor: https://primitive.com
