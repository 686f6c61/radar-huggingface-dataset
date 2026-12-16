# wrldsuksgo2mars/GLM-5.3-Flash-FITQp-K4-MC

## Resumen

GLM-5.3-Flash-FITQp-K4-MC es una cuantización de 4 bits del modelo GLM-5.3-Flash-BF16 de Z.AI, publicada por el usuario wrldsuksgo2mars. Se trata de un empaquetado multi-vista (multi-core, MC) que comparte los expertos enrutados en formato FITQ K4 entre tres variantes de núcleo (BF16 original, K8 y K6), reduciendo el peso indexado de 173,86 GiB a 154,52 GiB en la vista más compacta. El modelo base es un transformer con mezcla de expertos (MoE) y atención lineal basada en Kimi Delta Attention (KDA), además de atención dispersa con indexador.

La relevancia de esta ficha radica en que documenta un caso de cuantización especializada orientada a despliegue en producción: el autor publica métricas de fidelidad (divergencia KL y coincidencia top-1) frente al modelo fuente, así como el procedimiento exacto de calibración con 1,84 millones de tokens procedentes de un panel de prompts agénticos. No obstante, se trata de un artefacto con muy poca tracción (1 descarga, 0 likes) y dependiente de un motor de inferencia específico (cuteafd) con soporte para el formato FITQ versión 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (Kimi Delta Attention, KDA), atención dispersa con indexador y capa MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (expertos FITQ K4); núcleo en BF16, K8 o K6 según vista |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (layout MC de cuteafd, formato FITQ 2) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash-BF16 emplea una arquitectura de mezcla de expertos con atención lineal Kimi Delta Attention (KDA) y un mecanismo de atención dispersa con indexador, además de una capa MTP (multi-token prediction). Esta cuantización no reentrena el modelo: aplica una codificación única sobre todas las matrices cuantizadas y conserva el resto de tensores tal como aparecen en el modelo fuente (commit `a5b45eb41df6402735dedc900be14a42e8d5e538`).

La calibración se realizó con activaciones propias del modelo fuente sobre 1.842.467 tokens: 1.426 prompts agénticos (1.097.737 tokens), 250 filas estándar (512.000 tokens) y 12 documentos largos procesados íntegros (232.730 tokens), todo ello del dataset `wrldsuksgo2mars/agentic-quant-panel-v3`. Se usó un fork de GPTQModel (commit `da74eacc1c`) con rotación de entrada de 4.096 (512 en `q_b_proj`, 128 en `down_proj` y `o_proj`), búsqueda con sigma_reg 0.025 y beam de 1.024, y escalas de fila reajustadas tras la búsqueda. Los expertos con menos de 1.024 filas de calibración se completaron con rangos de router 9 a 16 y, si era necesario, con filas identidad.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base GLM-5.3-Flash-BF16.
- Soporte de mezcla de expertos con enrutamiento disperso.
- Atención lineal (KDA) para secuencias largas y atención dispersa con indexador.
- Capa MTP (multi-token prediction) para decodificación especulativa.
- Capacidades agénticas implícitas en el panel de calibración (prompts agénticos), aunque no se documentan explícitamente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Vision tower presente en el modelo (compartido entre vistas), pero sin detalles de capacidades visuales.

## Casos de uso

- Despliegue de inferencia en producción con menor huella de memoria: la vista `k6-compact` reduce el peso indexado a 154,52 GiB frente a 173,86 GiB de la vista `original`, lo que permite servir el modelo en configuraciones de GPU con menos VRAM agregada.
- Evaluación comparativa de fidelidad de cuantización: las métricas KL y top-1 match publicadas permiten a investigadores medir el coste de calidad de K6 frente a K8 y al BF16 fuente en sus propios prompts.
- Servicio de atención al cliente multi-turno: el modelo base es un MoE con atención lineal y dispersa, adecuado para conversaciones largas, aunque la longitud de contexto no está documentada en esta ficha.
- Pipelines agénticos: el panel de calibración se construyó con 1.426 prompts agénticos, lo que sugiere uso previsto en flujos de agentes con múltiples pasos.
- Generación de código y razonamiento: capacidades heredadas del modelo base, si bien no se publican benchmarks específicos en esta ficha.
- Investigación en formatos de cuantización: el paquete incluye `per-module-errors.csv`, `meta.provenance` y `reply-ref-00001-of-00001.safetensors`, útiles para reproducir y auditar el proceso de cuantización.
- Despliegue con decodificación especulativa: la capa MTP en BF16 (vista original) o K4 (vistas compactas) permite acelerar la generación.

## Benchmarks y rendimiento

Panel de fidelidad Standard-v2 frente al modelo fuente, medido en dos RTX PRO 6000 sin drafter, con caché KV FP8 para la atención dispersa y estado FP32 para la atención lineal. KL es la divergencia media en nats (menor es mejor). La vista `original` no fue medida.

| Núcleo | Prefill | KL decode | KL prefill | Top-1 match decode | Top-1 match prefill |
|---|---|---:|---:|---:|---:|
| K6 | exact | 0,02707 | 0,03048 | 0,9532 | 0,9465 |
| K6 | int8 | 0,02792 | 0,02965 | 0,9537 | 0,9477 |
| K8 | exact | 0,02645 | 0,02973 | 0,9515 | 0,9492 |
| K8 | int8 | 0,02860 | 0,03098 | 0,9531 | 0,9457 |

Error NMSE en matriz retenida (peor muestreada): expertos 5,33e-03 (límite 0,01), K6 4,37e-04 (límite 0,001), K8 9,26e-05 (límite 0,0001).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el tamaño del repo es de 204,6 GB; el peso indexado es de 173,86 GiB (vista original), 156,36 GiB (k8-compact) y 154,52 GiB (k6-compact). No se infiere VRAM adicional a partir del recuento de parámetros, que no está verificado.
- GPU recomendadas: el autor midió la fidelidad en dos RTX PRO 6000. No se documentan otras GPU recomendadas.
- Cabe en consumer GPU: no disponible en la información proporcionada; el tamaño de pesos sugiere que no cabe en una única GPU de consumo.
- Opciones de despliegue: motor cuteafd (seleccionando el modelo y la variable `CORE_VIEW` a `original`, `k8-compact` o `k6-compact`). El motor debe soportar FITQ formato 2 y los códigos `fitq_t4`, `fitq_q4k6` y `fitq_plain8`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Peso indexado / tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-FITQp-K4-MC (este) | Cuantización 4-bit MoE, multi-vista | 173,86 / 156,36 / 154,52 GiB | no disponible | MIT | Hugging Face, motor cuteafd |
| GLM-5.3-Flash-BF16 (fuente) | Modelo original BF16 | no disponible | no disponible | MIT | Hugging Face (zai-org) |
| Alternativas de cuantización 4-bit de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Artefacto con muy baja tracción: 1 descarga y 0 likes en el momento de la consulta, sin evidencia de validación comunitaria.
- Dependencia de un motor específico (cuteafd) con soporte de FITQ formato 2; no es portable a motores estándar sin conversión.
- La vista `original` no fue medida en el panel de fidelidad, por lo que no hay métricas de calidad para esa configuración.
- El recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- La calibración se hizo con un panel agéntico concreto; el rendimiento en dominios muy distintos puede degradarse.
- Los expertos con menos de 1.024 filas de calibración se completaron con rangos de router y filas identidad, lo que puede introducir sesgo en esos expertos.
- Riesgo de alucinación: inherente al modelo base; no se documenta mitigación específica.
- Idiomas soportados no documentados en esta ficha.
- Licencia MIT del checkpoint, acompañada de la licencia MIT de Z.AI; el código FITQ es Apache-2.0 y su especificación CC BY 4.0, lo que conviene revisar antes de uso comercial.
- El formato `.fitq` original de Morrowmake no se usa; este paquete emplea el layout MC de cuteafd, lo que puede complicar la interoperabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/GLM-5.3-Flash-FITQp-K4-MC
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Dataset de calibración: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Motor cuteafd: https://github.com/tpurtell/cuteafd
- FITQ (Morrowmake): https://github.com/Morrowmake/fitq
