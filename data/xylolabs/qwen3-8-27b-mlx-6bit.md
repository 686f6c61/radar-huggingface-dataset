# Xylolabs/Qwen3.8-27B-MLX-6bit

## Resumen

Xylolabs/Qwen3.8-27B-MLX-6bit es una cuantizacion en 6 bits del modelo Qwen3.8-27B (Qwen) en formato MLX, preparada por Xylolabs para su uso con la libreria `mlx-lm` y el runtime `oMLX` en hardware Apple Silicon. El modelo base es un transformer causal denso de 27.000 millones de parametros con arquitectura hibrida Gated DeltaNet (atencion lineal) y Gated Attention, disenado para tareas de codigo, trabajo profesional, investigacion y agentes de largo horizonte.

La relevancia de esta variante radica en que reduce el peso del modelo de BF16 a 22,357 GB manteniendo un 97,304% de acuerdo top-1 con BF16 en WikiText-2 (KL de 0,001938), lo que permite ejecutar un modelo de 27B en equipos Apple con memoria unificada de forma practica. Incluye ademas un drafter MTP de 8 bits (`model-mtp.safetensors`, 500 MB) para decodificacion especulativa en `oMLX >= 0.8.6rc1`.

El repositorio se publico el 5 de diciembre de 2026 y se actualizo el 28 de diciembre de 2026; acumula 1.145 descargas y 0 likes. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)); 64 capas; hidden dimension 5120 |
| Parametros totales | 27B (modelo base); el repo ocupa 22,4 GB en 6 bits |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card de esta variante (el servicio Qwen Cloud anuncia 1M por defecto, no confirmado para los pesos locales) |
| Tipos de cuantizacion | 6 bits (esta variante); la familia Xylolabs publica tambien 3, 4 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (requiere `mlx-lm`); drafter MTP en safetensors de 8 bits |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea un diseno hibrido poco habitual: de las 64 capas, cada bloque de 4 contiene 3 capas con Gated DeltaNet (atencion lineal con 48 cabezas lineales para V y 16 para QK, dimension de cabeza 128) seguidas de 1 capa con Gated Attention clasica, cada una seguida de su FFN. El vocabulario tiene 248.320 tokens (con padding) y la dimension oculta es 5120. Esta combinacion busca reducir el coste de atencion en contextos largos manteniendo la calidad de recuperacion de la atencion completa.

Segun la model card del modelo base, Qwen3.8 se construye sobre la base arquitectonica de Qwen3.5 y se entrena en dos fases (pre-entrenamiento y post-entrenamiento), con mejoras en codigo, trabajo profesional, investigacion y tareas agenticas de largo horizonte. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso concreto de RLHF o DPO. El modelo base es nativamente vision-language (admite imagenes y videos), pero esta variante MLX se distribuye como pesos solo de texto.

La cuantizacion de Xylolabs se realizo con MLX aplicando OBS (Optimal Brain Surgery) y reconstruccion por bloques, segun la seccion de licencia de la model card. Las mediciones de precision se hicieron en una NVIDIA H200 con `mlx-lm` comparando contra BF16.

## Capacidades

- Generacion de texto conversacional y continuacion de prompts (`pipeline: text-generation`).
- Razonamiento con modo thinking activado por defecto; se puede desactivar por peticion mediante `enable_thinking: false` en la configuracion del chat template.
- Control de profundidad de razonamiento mediante `reasoning_effort` y retencion de razonamiento historico con `preserve_thinking` (segun el modelo base).
- Codigo, matematicas, trabajo profesional e investigacion, segun los puntos destacados de Qwen3.8.
- Tareas agenticas de largo horizonte, con planificacion autonoma y manejo de retroalimentacion del entorno.
- Decodificacion especulativa con drafter MTP de 8 bits en `oMLX >= 0.8.6rc1` (`mtp_enabled = true`).
- Uso con las etiquetas think propias del modelo base via plantilla de chat; en `mlx_lm.generate` se controla con `--chat-template-config`.
- Capacidades de vision (imagenes y video) presentes en el modelo base Qwen3.8-27B, aunque esta variante MLX se publica como solo texto.

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo de 27B en un Mac con memoria unificada de 32-64 GB mediante `mlx-lm` o `oMLX`, gracias a los 22,357 GB que ocupa la cuantizacion de 6 bits y a la disponibilidad de variantes de 4 y 3 bits para equipos con menos memoria.
- Asistente de programacion en el portatil: usar `mlx_lm.chat` para generar y revisar codigo sin depender de API externa, con el modo thinking activado o desactivado segun la tarea.
- Agentes de largo horizonte: aprovechar mejoras en planificacion autonoma y manejo de retroalimentacion del entorno para tareas multi-paso con ejecucion de herramientas.
- Atencion al cliente o asistente conversacional: la plantilla de chat y el control de profundidad de razonamiento permiten ajustar latencia frente a calidad segun la consulta.
- Redaccion tecnica y trabajo profesional: resumenes, reescritura y analisis de documentos largos con razonamiento activado por defecto.
- Experimentacion en investigacion: comparar el comportamiento de las cuantizaciones de 3, 4, 6 y 8 bits usando las metricas publicadas (KL y acuerdo top-1) como referencia de fidelidad frente a BF16.
- Despliegue con decodificacion especulativa: activar el drafter MTP de 8 bits en `oMLX >= 0.8.6rc1` para reducir latencia en generacion de texto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo proporciona metricas de fidelidad de cuantizacion frente a BF16, medidas en una NVIDIA H200 con `mlx-lm`:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,080 GB | 0,000384 | 99,186% | 0,001776 | 99,294% | 0,000244 | 99,078% |
| **Xylolabs MLX 6-bit** | **22,357 GB** | **0,001938** | **97,304%** | **0,005256** | **97,806%** | **0,003460** | **97,755%** |
| Xylolabs MLX 4-bit | 15,633 GB | 0,024419 | 92,245% | 0,033833 | 93,768% | 0,044713 | 92,137% |
| Xylolabs MLX 3-bit | 13,901 GB | 0,071032 | 88,755% | 0,134871 | 88,892% | 0,124342 | 88,147% |

## Requisitos de hardware

- VRAM/memoria para los pesos: 22,357 GB en 6 bits, mas el drafter MTP de 500 MB si se activa decodificacion especulativa, mas el overhead de KV cache de `mlx-lm`.
- Destino principal: Apple Silicon con memoria unificada (los formatos MLX no se ejecutan en GPU NVIDIA con `mlx-lm`; las metricas de la model card se obtuvieron en una H200, pero el uso indicado es con `mlx-lm` y `oMLX`).
- Cabe en equipos consumer Apple con 32 GB de memoria unificada o superior; para equipos con 16 GB existen las variantes de 4 bits (15,633 GB) y 3 bits (13,901 GB) de Xylolabs.
- Opciones de despliegue: `mlx-lm >= 0.32.2` (comandos `mlx_lm.generate` y `mlx_lm.chat`) y `oMLX >= 0.8.6rc1` con `omlx serve --model-dir`.
- Latencia y throughput: no disponibles. No se publican medidas de la variante 6 bits. La activacion de MTP en `oMLX` deberia reducir la latencia de decodificacion, pero no se cuantifica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Fidelidad vs BF16 | Licencia |
|---|---|---:|---:|---|---|
| Xylolabs/Qwen3.8-27B-MLX-6bit | 27B | MLX safetensors | 22,357 GB | KL WikiText-2 0,001938; top-1 97,304% | Apache 2.0 |
| Xylolabs/Qwen3.8-27B-MLX-4bit | 27B | MLX safetensors | 15,633 GB | KL WikiText-2 0,024419; top-1 92,245% | Apache 2.0 |
| Xylolabs/Qwen3.8-27B-MLX-8bit | 27B | MLX safetensors | 29,080 GB | KL WikiText-2 0,000384; top-1 99,186% | Apache 2.0 |
| Qwen/Qwen3.8-27B (BF16) | 27B | safetensors (Transformers) | No disponible | Referencia BF16 | Apache 2.0 |

No hay informacion en la model card sobre comparativas con modelos de otros autores; solo se proporciona la progresion de cuantizaciones de la propia Xylolabs y la referencia BF16 de Qwen.

## Limitaciones y advertencias

- La model card de la variante MLX no detalla sesgos conocidos, tasa de alucinacion ni idiomas soportados; queda como no disponible.
- Esta variante se publica como solo texto, aunque el modelo base Qwen3.8-27B sea nativamente vision-language: las capacidades de imagen y video no se pueden ejercer con estos pesos.
- La longitud de contexto local no está documentada en la model card de esta variante; la cifra de 1M solo aparece como caracteristica del servicio Qwen Cloud, no como especificacion garantizada en `mlx-lm`.
- La cuantizacion a 6 bits introduce perdida de fidelidad respecto a BF16: KL de 0,001938 en WikiText-2 y 0,005256 en chat, con top-1 de 97,304% y 97,806%. Para tareas sensibles a la precision puede ser necesario usar la variante de 8 bits (29,080 GB).
- Requiere `mlx-lm >= 0.32.2`; la decodificacion especulativa MTP solo esta soportada en `oMLX >= 0.8.6rc1` y debe activarse manualmente.
- El modo thinking esta activado por defecto: incrementa tokens generados y latencia salvo que se desactive con `enable_thinking: false`.
- Licencia Apache 2.0: permite uso comercial, pero el archivo `NOTICE` documenta el metodo de conversion y cuantizacion de Xylolabs y conviene revisarlo en despliegues distribuidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B (revision `@37561816e66b`)
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-27b-mlx-6bit/
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs con el metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Servicio gestionado Qwen Cloud para Qwen3.8-27B: https://www.qwencloud.com/models/qwen3.8-27b
