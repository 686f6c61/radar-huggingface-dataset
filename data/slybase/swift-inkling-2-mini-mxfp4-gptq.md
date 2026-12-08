# slybase/Swift-Inkling-2-Mini-MXFP4-GPTQ

## Resumen

Swift-Inkling-2-Mini-MXFP4-GPTQ es una cuantización de 4 bits del modelo ukisai/Swift-Inkling-2-Mini, publicada por el usuario slybase. No se trata de un modelo nuevo, sino de un checkpoint pre-cuantizado que incluye además el drafter DFlash2 para decodificación especulativa, de modo que una sola descarga sirve el modelo completo con aceleración por drafting. El objetivo es ofrecer una alternativa de mejor calidad al método de cuantización en carga (round-to-nearest) que aplica por defecto la imagen de vLLM para AMD RDNA4, manteniendo la misma velocidad de decodificación.

El checkpoint empaqueta las proyecciones de atención y la LM head en MXFP4 (códigos E2M1 con escala E8M0 por cada 32 elementos) generados mediante GPTQ, mientras que los expertos enrutados de las capas 0-19 se conservan en NVFP4 byte a byte idénticos al modelo Swift, y los de las capas 20-23 se recuantizan offline a NVFP4 con escalas por bloques de mínimos cuadrados. El resto de componentes (router, normas, controladores, embeddings, visión y proyecciones pequeñas) permanece en bf16.

El modelo tiene 26.388.647.472 parámetros totales (unos 26,4 mil millones) y ocupa 17,6 GB en disco incluyendo el drafter. Está pensado específicamente para GPUs AMD RDNA4 (Radeon AI PRO R9700, gfx1201) con la imagen vllm-sly-radiance >= 1.15.7, y solo soporta tensor parallel 1. Su relevancia radica en que demuestra que una cuantización offline con GPTQ sobre la rejilla MXFP4 reduce aproximadamente dos tercios la pérdida de calidad respecto a la cuantización en carga, sin coste adicional de latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) en las capas 0-23, con proyecciones densas de atención y LM head; incluye drafter DFlash2 para decodificación especulativa |
| Parametros totales | 26.388.647.472 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 307.200 tokens (configurado con `--max-model-len 307200` en el ejemplo de despliegue) |
| Tipos de cuantizacion | MXFP4 (GPTQ) en proyecciones de atención y LM head; NVFP4 en expertos enrutados; bf16 en router, normas, controladores, embeddings, visión y proyecciones pequeñas; bf16 en el drafter DFlash2 |
| Idiomas soportados | no disponible (la model card menciona evaluación en alemán e inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards de máximo 2 GB, con `model.safetensors.index.json`); formato `weight_packed` + `weight_scale` para las proyecciones densas MXFP4 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) en el que las proyecciones de atención y la LM head son densas, mientras que las capas 0-23 contienen expertos enrutados. El checkpoint no entrena el modelo desde cero: parte de los pesos bf16 de ukisai/Swift-Inkling-2-Mini y aplica GPTQ sobre la rejilla MXFP4 a las 145 tensores de las proyecciones de atención y la LM head. Para calcular las Hessians (x^T x por peso denso) se recogieron aproximadamente 1 millón de tokens de una mezcla de prompts con alta proporción de código y agentes, ejecutada sobre el modelo base Inkling-2-Mini (del que Swift es un fine-tune). El error ponderado por Hessian resultante es de 0,153 para GPTQ frente a 0,555 del mejor round-to-nearest.

Los expertos enrutados de las capas 0-19 se mantienen en NVFP4 byte a byte idénticos a Swift; los de las capas 20-23 (la "coda") se recuantizan offline a NVFP4 con escalas por bloques calculadas por mínimos cuadrados, ya que Swift los distribuye en MXFP8. El router, las normas, los controladores, el embedding, la torre de visión y las proyecciones pequeñas permanecen en bf16. Se incluye además el drafter DFlash2 de incoai/Inkling-2-Mini-DFlash2 (commit 4f9088ea) sin modificar, lo que habilita decodificación especulativa con k = 7. La innovación principal es el formato `weight_packed` / `weight_scale` para pesos densos MXFP4, que el vLLM estándar no reconoce y que requiere la imagen vllm-sly-radiance.

## Capacidades

- Generación de texto conversacional y continuaciones de código y prosa, evaluadas en la model card sobre tokens de código, prosa y Markdown en alemán e inglés.
- Razonamiento con parser de razonamiento dedicado (`--reasoning-parser inkling`), lo que implica soporte de etiquetas think en la plantilla de chat.
- Tool calling y function calling nativos (`--enable-auto-tool-choice --tool-call-parser inkling`).
- Decodificación especulativa integrada mediante el drafter DFlash2, con método `dflash` y 7 tokens especulativos por paso.
- Soporte de caché KV en fp8 y prefix caching para contextos largos.
- Capacidad multimodal de visión presente en los pesos (torre de visión en bf16), aunque el ejemplo de despliegue la desactiva explícitamente con `--limit-mm-per-prompt '{"image":0}'`.
- Capacidades multilingües: la model card solo documenta evaluación en alemán e inglés; el resto de idiomas no está especificado.

## Casos de uso

- Despliegue de inferencia en GPUs AMD RDNA4: el checkpoint está diseñado para Radeon AI PRO R9700 (gfx1201) con vllm-sly-radiance >= 1.15.7, lo que permite servir un modelo de 26,4 mil millones de parámetros en 4 bits en una sola tarjeta de consumo profesional con aproximadamente 17 GB en disco.
- Generación de código en producción: el modelo conserva mejor calidad en las proyecciones de atención y LM head gracias a GPTQ, y la evaluación de velocidad muestra 239,2 tok/s en decodificación de código (frente a 221,9 del checkpoint original), lo que lo hace adecuado para autocompletado y generación en pipelines de CI/CD.
- Asistentes conversacionales de contexto largo: con hasta 307.200 tokens de ventana y prefix caching, puede gestionar conversaciones multi-turno o documentos extensos; la model card reporta 131,2 tok/s de decodificación a ~120k de contexto.
- Agentes con tool calling: el parser `inkling` permite integrar llamadas a funciones en flujos de agentes multi-paso, con decodificación especulativa que acepta 4,90 tokens por actualización (frente a 4,68 del original).
- Razonamiento con modo thinking: el parser de razonamiento permite separar la traza de pensamiento de la respuesta final, útil en tareas de análisis y resolución de problemas.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de GPTQ sobre MXFP4 frente a round-to-nearest en carga, con métricas de dNLL, KL y acuerdo top-1 publicadas.
- Prototipado en hardware AMD: al requerir solo tensor parallel 1 y una única GPU, es adecuado para entornos de desarrollo y pruebas donde no hay clústeres multi-GPU.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de calidad de cuantización y de velocidad medidas en una R9700 con vllm-sly-radiance 1.15.6 y el loader pre-cuantizado, comparando contra el checkpoint Swift exacto en bf16:

| Build | dNLL vs exacto | KL(exacto ‖ build) | Acuerdo top-1 | KL en decodificación |
|---|---|---|---|---|
| Este checkpoint | +0,0108 ± 0,0045 | 0,0297 | 94,5 % | 0,018 |
| RTN en carga (por defecto de la imagen) | +0,0304 ± 0,0053 | 0,0408 | 93,2 % | 0,029 |
| Escalas MSE + coda offline (sin GPTQ) | +0,0252 ± 0,0052 | 0,0400 | 93,4 % | 0,026 |

La evaluación de calidad usó 15.627 tokens con teacher forcing (código, prosa y Markdown en alemán e inglés), logprobs top-20 y divergencia KL sobre 8 prompts de decodificación libre. La model card estima que dos tercios de la pérdida restante provienen de los expertos NVFP4 de la coda (capas 20-23).

En velocidad, con configuración de producción (DFlash2, k = 7, caché KV fp8, prefix caching, CUDA graphs), medida el 2026-12-04 en ventanas consecutivas de GPU:

| Medición | Original + valores por defecto | Este checkpoint | Delta |
|---|---|---|---|
| Decodificación BetterBench ponderada (tok/s) | 215,7 | 224,0 / 223,4 | +3,7 % |
| Decodificación BetterBench en código (tok/s) | 221,9 | 239,2 / 238,5 | +7,6 % |
| Tokens aceptados por actualización (ponderado) | 4,68 | 4,90 | +4,7 % |
| Decodificación a ~120k de contexto (media tok/s) | 127,9 | 131,2 | +2,6 % |
| Tiempo por actualización a ~120k de contexto | 27,07 ms | 27,12 ms | +0,2 % |
| Prefill de ~115k tokens, 4 documentos | 43,75 s | 43,87 s | +0,3 % |
| Decodificación, prompt corto / contexto 34k (tok/s) | 155,3 / 116,8 | 159,0 / 138,7 | no disponible |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 17,6 GB en disco; con caché KV fp8 y contexto de hasta 307.200 tokens, la configuración de ejemplo usa `--gpu-memory-utilization 0.92`, por lo que se necesita una GPU con al menos 24-32 GB de VRAM para contextos largos y más para el máximo configurado.
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA4, gfx1201) es el objetivo declarado. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en la R9700; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: exclusivamente vllm-sly-radiance >= 1.15.7 (imagen `ghcr.io/slybase/vllm-sly-radiance:1.15.7-rocm10.1`). El vLLM estándar no reconoce el formato `weight_packed` / `weight_scale`. Tensor parallel 1 únicamente.
- Latencia y throughput: 224,0 tok/s de decodificación ponderada y 239,2 tok/s en código; 131,2 tok/s a ~120k de contexto; prefill de ~115k tokens en 43,87 s; 27,12 ms por actualización de decodificación a ~120k de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-MXFP4-GPTQ (este) | 26,4 B | 307.200 | MXFP4 (GPTQ) + NVFP4 | apache-2.0 | Hugging Face, requiere vllm-sly-radiance |
| ukisai/Swift-Inkling-2-Mini (original) | 26,4 B | no disponible | bf16 denso + MXFP8 en coda | apache-2.0 | Hugging Face, vLLM con cuantización en carga |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | bf16 | no disponible | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 (drafter) | no disponible | no disponible | bf16 | no disponible | Hugging Face |

No se dispone de datos de benchmarks estándar para comparar rendimiento cognitivo con alternativas de la misma categoría; la comparación disponible se limita a métricas de calidad de cuantización y velocidad frente al checkpoint Swift original.

## Limitaciones y advertencias

- El checkpoint solo funciona con la imagen vllm-sly-radiance >= 1.15.7; el vLLM estándar no reconoce el formato de pesos densos MXFP4 (`weight_packed` / `weight_scale`).
- Solo soporta tensor parallel 1, lo que limita el despliegue a una única GPU y descarta configuraciones multi-GPU.
- Está orientado a AMD RDNA4 (gfx1201); no hay soporte documentado para NVIDIA, ROCm en otras arquitecturas ni CPU.
- La model card estima que dos tercios de la pérdida de calidad restante provienen de los expertos NVFP4 de la coda (capas 20-23), que se mantienen por velocidad; la calidad no es equivalente al modelo en bf16.
- El ejemplo de despliegue desactiva la entrada de imágenes (`--limit-mm-per-prompt '{"image":0}'`), por lo que la capacidad de visión no está validada en esta configuración.
- Idiomas soportados no documentados; la evaluación se limita a alemán e inglés.
- Riesgo de alucinación y sesgos: no hay información específica en la model card sobre evaluación de sesgos o tasas de alucinación.
- El nombre del comando de descarga en la model card (`slybase/Swift-Inkling-2-Mini-MXFP4-GPTQ-DFlash2`) no coincide con el ID del repositorio (`slybase/Swift-Inkling-2-Mini-MXFP4-GPTQ`), lo que puede causar errores al descargar.
- Licencia apache-2.0, que permite uso comercial; el fichero NOTICE documenta los cambios de cuantización y la inclusión del drafter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slybase/Swift-Inkling-2-Mini-MXFP4-GPTQ
- Modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Modelo original de la cadena: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio vllm-sly-radiance: https://github.com/SlyBase/vllm-sly-radiance
- Documentación del formato pre-cuantizado: https://github.com/SlyBase/vllm-sly-radiance/blob/main/docs/INKLING2-MINI.md#pre-quantized-checkpoint
