# tenet-lab/Tenet-NVIDIA-Nemotron-Labs-Dory2.0-4B-LoopSafe-CKA-GGUF

## Resumen

Tenet-NVIDIA-Nemotron-Labs-Dory2.0-4B-LoopSafe-CKA-GGUF es una recopilación de cuantizaciones GGUF del modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario tenet-lab. El modelo subyacente, desarrollado por NVIDIA, es un language model híbrido de 4.116.202.816 parámetros que combina capas de Gated DeltaProduct (GDP) con capas de atención completa. Su rasgo diferencial es su arquitectura "looped": el modelo ejecuta 24 subcapas recurrentes entre 1 y 4 veces (K=1..4), lo que da lugar a 124 capas virtuales cuando K=4.

La contribución principal de esta ficha no es el modelo en sí, sino la receta de cuantización. Los pipelines estándar de GGUF fallan en Dory2.0 por tres motivos documentados por el autor: los gates de bucle (`loop_*`) quedan sin calibrar en `llama-quantize` (con un +39% de Mean KLD), los asignadores dinámicos de menos de 4 bits colapsan los anclajes de atención a lo largo de los bucles, y la plantilla de chat original serializa `True`/`None` en Python en lugar de `true`/`null` en JSON. Esta recopilación aplica una receta "LoopSafe CKA" que calibra los gates con una importance matrix desplegada a K=4, protege las capas de anclaje y repara la plantilla.

El resultado es relevante para desarrolladores que quieran ejecutar Dory2.0-4B en hardware de consumo con llama.cpp: la variante Q4_K_M ocupa 2.53 GiB (5.28 BPW) y mantiene un ΔPPL de +0.135 frente al BF16 de NVIDIA en K=4, con un Max KLD de 0.909, inferior al de las alternativas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaProduct (GDP) + atención completa, con bucle recurrente (K=1..4); `arch=dory2`, 14 subcapas de entrada + 24 subcapas recurrentes + 14 subcapas de salida (124 capas virtuales en K=4) |
| Parametros totales | 4.116.202.816 (4,1B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | Hasta 128K-256K según el modo de caché recurrente (`per_loop` o `last_loop`); el ejemplo de ejecución usa `--ctx-size 32768` |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K y Q8_0 (variantes LoopSafe CKA); matriz de importancia `K4-imatrix` en 8,1 MiB |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OpenMDW License Agreement 1.1 (openmdw-1.1); pesos originales de NVIDIA Corporation |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Dory2.0 (`arch=dory2`) es un modelo híbrido que alterna subcapas de Gated DeltaProduct (GDP), un mecanismo de estado recurrente, con subcapas de atención completa. La topología consta de 14 subcapas de entrada, 24 subcapas recurrentes que se ejecutan K veces (K=1..4) y 14 subcapas de salida. Con K=4 el modelo efectivo alcanza 124 capas virtuales. El modo de caché KV recurrente puede configurarse como `per_loop` (15 capas KV efectivas) o `last_loop` (6 capas KV), lo que permite reducir el consumo de memoria en contextos de 128K-256K.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La receta de cuantización sí documenta detalles técnicos: los tensores `loop_gate`, `loop_gamma`, `loop_beta` y `loop_adapter_gate` (152 tensores en total) se mantienen en Q8_0 porque su vector de condicionamiento tiene ancho de lote `ne[1] == 1`, por debajo del umbral de 16 que exige `llama-imatrix`; las capas GDP `attn_{q,k,v,gate,output}` y `ssm_out` van en Q5_K; y las capas de anclaje de atención completa (`blk.5, 19, 26, 33`) se protegen en Q6_K para evitar el colapso de anclajes por debajo de 4 bits. La plantilla de chat fue parcheada con `tenet inspect --fix-template` para serializar correctamente `true`/`false`/`null` en JSON, en lugar de `True`/`None` de Python.

## Capacidades

- Generación de texto conversacional en inglés, única lengua declarada.
- Razonamiento multi-paso y agentes: la arquitectura de bucle recurrente está pensada para reutilizar cómputo en pasos iterativos.
- Tool calling en formato XML, compatible con el dialecto `qwen3_coder_dialect` de llama.cpp tras el parcheo de la plantilla de chat.
- Serialización correcta de argumentos booleanos y nulos (`true`/`false`/`null`) tras la corrección aplicada.
- Ejecución en llama.cpp con cuantizaciones desde 2.53 GiB (Q4_K_M) hasta 4.09 GiB (Q8_0).
- Modo de bucle configurable en tiempo de ejecución mediante `--override-kv "dory2.num_loops=int:4"`.
- Gestión de caché KV recurrente con dos modos (`per_loop` y `last_loop`) para ajustar el consumo de memoria según el contexto.
- Inspección y planificación de despliegue con la herramienta `tenet` (comandos `tenet inspect` y `tenet fit`).

## Casos de uso

- Asistente conversacional en local: con la variante Q4_K_M (2.53 GiB) y una ventana de 32.768 tokens, el modelo puede atender conversaciones multi-turno con historial extenso en una GPU de consumo. El modo `per_loop` mantiene la fidelidad del estado recurrente.
- Agentes con tool calling: la plantilla de chat parcheada serializa correctamente parámetros `true`/`false`/`null`, lo que permite integrar el modelo en pipelines que invocan funciones externas vía XML sin errores de parseo en argumentos nulos o booleanos.
- Evaluación de cuantizaciones en I+D: el repositorio incluye una matriz de importancia K=4 y comparativas empíricas de ΔPPL y KLD por variante, lo que sirve de referencia para investigar el impacto de la cuantización en modelos con bucle recurrente.
- Despliegue en entornos con restricciones de memoria: la variante Q4_K_M (2.53 GiB) y el modo `last_loop` reducen el consumo a 6 capas KV frente a 15, lo que permite ejecutar contextos de 128K-256K en GPU con 8-12 GiB de VRAM.
- Prototipado de modelos híbridos GDP/atención: al ser un GGUF de un modelo con estado recurrente, permite probar en llama.cpp arquitecturas que todavía no tienen soporte completo en el tronco principal, usando la rama `nemotron-academia`.
- Generación de texto en inglés para tareas de razonamiento: el bucle K=4 ofrece cómputo iterativo en capas recurrentes, útil en tareas que se benefician de pasos adicionales de refinamiento sin aumentar el número de parámetros.
- Referencia de cuantización LoopSafe: el repositorio documenta la receta de calibración (`loop_*` + `ssm_{alpha,beta}` en Q8_0, anclajes en Q6_K), que puede replicarse para otros modelos con bucles recurrentes.

## Benchmarks y rendimiento

Verificación empírica frente al BF16 de NVIDIA sobre WikiText-2 (16 secuencias de 512 tokens, 4.096 tokens evaluados):

| Variante | Tamaño (BPW) | ΔPPL K=1 | ΔPPL K=2 | ΔPPL K=3 | ΔPPL K=4 | Mean KLD K=4 | Max KLD K=4 | Max Δp K=4 | chat_template |
|---|---|---|---|---|---|---|---|---|---|
| Stock llama.cpp Q4_K_M (+ K=4 imatrix) | 2,50 GiB (5,22) | +0,127 | +0,235 | +0,248 | +0,214 | 0,02651 | 1,479 | 28,29% | parcheado |
| Q4_K_M dinámico comunitario (IQ3_XXS en blk.5) | 2,57 GiB (5,36) | +0,142 | +0,174 | +0,161 | +0,169 | 0,01831 | 1,230 | 45,49% | aviso (`True`/`None`) |
| Tenet GDP-LoopSafe CKA-Q4_K_M | 2,53 GiB (5,28) | +0,148 | +0,147 | +0,132 | +0,135 | 0,01903 | 0,909 | 27,89% | correcto |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la información disponible; la tabla anterior mide únicamente fidelidad de la cuantización frente al BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M 2.53 GiB de pesos; Q5_K_M 2.94 GiB; Q6_K 3.20 GiB; Q8_0 4.09 GiB. A ello se suma la caché KV: hasta 15 capas KV en modo `per_loop` o 6 en `last_loop`, con impacto significativo a partir de 128K-256K de contexto.
- GPU recomendadas: no hay una lista oficial en la información disponible. El tamaño de los pesos (2.53-4.09 GiB) permite ejecución en GPU de consumo; por encima de 8 GiB de VRAM se puede usar la variante Q8_0 y contextos largos con `per_loop`.
- Cabe en GPU de consumo: sí, siempre que el presupuesto de VRAM total (pesos + caché KV + overhead) lo permita; con Q4_K_M y contexto moderado, una GPU de 4-6 GiB podría ser suficiente.
- Opciones de despliegue: llama.cpp (rama `nemotron-academia`, commit `shan18/llama.cpp@c7a2009584`) con `llama-server`; no se menciona vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Recomendación de ejecución: `--ngl 99 --ctx-size 32768 --temp 1.0 --top-p 0.95 --override-kv "dory2.num_loops=int:4,dory2.recurrent_kv_cache_mode=str:per_loop"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-NVIDIA-Nemotron-Labs-Dory2.0-4B LoopSafe CKA-Q4_K_M | 4,1B | NaN | OpenMDW-1.1 | GGUF, llama.cpp (rama nemotron-academia) |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,1B | NaN | OpenMDW-1.1 | Pesos BF16 (modelo base) |
| Stock llama.cpp Q4_K_M + K=4 imatrix | 4,1B | NaN | OpenMDW-1.1 | GGUF, llama.cpp |
| Q4_K_M dinámico comunitario (IQ3_XXS en blk.5) | 4,1B | NaN | OpenMDW-1.1 | GGUF, llama.cpp |

No se dispone en la información proporcionada de otros modelos comparables de arquitectura híbrida similar con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara inglés (`en`); no hay datos de rendimiento en castellano.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; el carácter small (4,1B) aconseja validación en producción.
- Soporte de llama.cpp: hasta que se integre la PR ggml-org/llama.cpp#32766 en el tronco principal, es necesario compilar la rama `nemotron-academia` (commit `shan18/llama.cpp@c7a2009584`). El modelo no funciona en versiones estándar de llama.cpp.
- Configuración obligatoria: hay que pasar `--override-kv` con los parámetros `dory2.num_loops` y `dory2.recurrent_kv_cache_mode` para controlar el bucle y la caché recurrente.
- Memoria a contexto largo: el modo `per_loop` usa 15 capas KV efectivas; en 128K-256K puede consumir más memoria de la esperada. El modo `last_loop` reduce a 6 capas KV a costa de posibles diferencias de calidad no cuantificadas.
- Fidelidad cuantizada: la Q4_K_M mantiene ΔPPL de +0,135 en K=4 frente al BF16, con un Max KLD de 0,909 y un Max Δp de 27,89%. Es aceptable frente a las alternativas, pero no es pérdida cero.
- Sesgos: no hay evaluación de sesgos en la información disponible.
- Licencia: OpenMDW-1.1 (NVIDIA Corporation). Antes de uso comercial conviene revisar el texto completo en https://openmdw.ai/license/1-1/. No se confirma si restringe usos comerciales concretos.
- Repositorio con 0 descargas y 0 likes: es un modelo recién publicado (24-12-2026) sin validación externa de la comunidad.
- La model card advierte de que los pipelines estándar de cuantización provocan fallos en modelos con bucle; si se re-cuantiza el BF16 con herramientas por defecto, esos fallos reaparecen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tenet-lab/Tenet-NVIDIA-Nemotron-Labs-Dory2.0-4B-LoopSafe-CKA-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Discusión sobre el parche de plantilla de chat (PR #2 upstream): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/discussions/2
- PR de llama.cpp (ggml-org/llama.cpp#32766): https://github.com/ggml-org/llama.cpp/pull/32766
- Comentario de revisión en la PR: https://github.com/ggml-org/llama.cpp/pull/32766#issuecomment-8031074868
- Repositorio de la herramienta tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
