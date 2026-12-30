# rjevans/Muse-Glimmer-30B-NVFP4

## Resumen

Muse-Glimmer-30B-NVFP4 es una cuantización NVFP4 (precisión mixta) del modelo Muse-Glimmer-30B de meta-models, publicada por el usuario rjevans mediante la herramienta smiddy. El modelo base tiene 30.000 millones de parámetros nominales (según el nombre) y arquitectura `muse_glimmer` con codificador de visión, pero la model card no detalla el contexto, los idiomas ni los datos de entrenamiento del modelo original.

La cuantización emplea AWQ-Lite con escalado por canal, búsqueda de escalas 16×16 Four Over Six en FP8 E4M3 y QAD (quantization-aware distillation) en bloques de 24 pasos por capa, con calibración sobre 128 secuencias de 1024 tokens (WikiText-103 y fragmentos de código y chat). El resultado son 19,51 GB de pesos safetensors en 5 shards, con el tower de visión y los RMSNorm en BF16 y las proyecciones lineales en NVFP4 con grupo de 16.

Es relevante porque declara compatibilidad directa con vLLM, TensorRT-LLM y smiddy sin cambios de formato, y proporciona métricas de degradación verificadas frente a BF16 (perplejidad y KL), algo poco habitual en cuantizaciones de terceros. También incluye un drafter especulativo complementario para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` (transformer con codificador de visión, según la model card); detalles internos no disponibles |
| Parametros totales | 30B nominales según el nombre del modelo; recuento sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (grupo 16) y W4A4 en MLP; BF16 en visión y RMSNorm |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 19,51 GB) |

## Arquitectura y entrenamiento

El modelo base es `meta-models/Muse-Glimmer-30B` (Apache-2.0). Según la model card de la cuantización, la arquitectura incluye un tower de visión con adapter y proyección, que se mantienen intactos en BF16, mientras que las proyecciones lineales del bloque transformer se cuantizan: `mlp.gate_proj`, `mlp.up_proj` y `mlp.down_proj` en NVFP4 (group_size=16, con `weight_scale_2` e `input_scale` compartidos), y `self_attn.{q,k,v,gate}_proj`, `self_attn.o_proj`, `embed_tokens` y `lm_head` en W4A16_NVFP4 (group_size=16). Los pesos RMSNorm se conservan en BF16.

La receta de cuantización combina SmoothQuant/AWQ-Lite con escalado por canal absorbido algebraicamente en los pesos de RMSNorm (`1+w`) y en `mlp.up_proj`, seguido de QAD secuencial por bloques con compensación de error en una sola GPU (`X_q -> Y_bf16`, pesos maestros en FP32) y una búsqueda de escalas 16×16 Four Over Six en FP8 E4M3 con recarga posterior de `input_scale` en el MLP. No se especifican tokens de entrenamiento del modelo base, ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base, sin detalle en la model card.
- Visión: presencia de tower de visión, adapter y proyección en BF16, lo que indica soporte multimodal de imagen.
- Código y chat: la calibración incluyó fragmentos de código y conversaciones, aunque no se declaran benchmarks de capacidades.
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento explícito: no disponible.
- Decodificación especulativa: soportada mediante el drafter complementario `rjevans/Muse-Glimmer-30B-NVFP4-assistant` (DFlash1).

## Casos de uso

- Servicio de inferencia en vLLM con peso NVFP4: el layout es compatible 1-for-1 con el modelo NVFP4 oficial de meta-models y con TensorRT-LLM, por lo que puede sustituirlo sin cambiar el pipeline de despliegue.
- Despliegue en GPUs RTX 30xx/40xx con modo W4A16: la modalidad de pesos W4A16 permite ejecutar el modelo en hardware sin soporte de tensor cores FP4 manteniendo una perplejidad de 7,15252 frente a 6,99175 en BF16 (+2,30%).
- Despliegue en GPUs RTX 50xx con MLP W4A4: aprovecha el cómputo FP4 en las capas MLP, con un coste de +3,73% de perplejidad y KL medio de 0,047409 frente a BF16.
- Prototipado e investigación de cuantización: el repositorio incluye la receta completa (AWQ-Lite, Four Over Six, QAD) y el script `quantize_glimmer10_nvfp4.py`, útil como referencia reproducible para cuantizar otros modelos con el mismo formato ModelOpt.
- Tareas multimodales: al mantener el tower de visión en BF16, el modelo conserva la rama de imagen sin degradación por cuantización, apta para tareas de comprensión visual.
- Aceleración con decodificación especulativa: el drafter DFlash1 complementario está pensado para reducir la latencia en generación autoregresiva en servidores con vLLM o TensorRT-LLM.
- Evaluación comparativa de precisión: las métricas de perplejidad, KL y acuerdo top-1 publicadas permiten usar este checkpoint como línea base en estudios de cuantización NVFP4.

## Benchmarks y rendimiento

Resultados de perplejidad en WikiText-2 test (65.472 tokens), publicados en la model card:

| Modo de precisión | PPL WikiText-2 | Delta vs BF16 | KL medio vs BF16 (256 tok) | Acuerdo top-1 |
|---|---:|---:|---:|---:|
| BF16 (referencia) | 6,99175 | — | — | — |
| W4A16 (RTX 30xx/40xx) | 7,15252 | +2,30% | 0,025029 | 0,90234 |
| W4A4 MLP + W4A16 (RTX 50xx) | 7,25233 | +3,73% | 0,047409 | 0,89453 |

Similitud coseno mínima por tensor de pesos: 0,993470 (`model.language_model.layers.51.self_attn.o_proj`). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 19,51 GB en safetensors (incluye visión en BF16); el pico de inferencia real depende de la longitud de contexto y del batch, datos no disponibles.
- GPUs RTX 50xx: modo nativo con MLP W4A4 y tensor cores FP4.
- GPUs RTX 30xx/40xx: modo W4A16, sin cómputo FP4.
- Datacenter: la compatibilidad declarada con vLLM y TensorRT-LLM apunta a Blackwell (B200/GB200) para NVFP4 nativo; el soporte en A100/H100 no se detalla en la model card.
- Consumer GPU: por tamaño de pesos, no cabe en GPUs de 16 GB ni en RTX 4090 de 24 GB con margen para KV cache amplia; requeriría al menos 32 GB de VRAM para pesos más estado de ejecución, según estimación a partir del tamaño del repo.
- Despliegue: vLLM, TensorRT-LLM y la herramienta smiddy (`rje/smiddy`) son los runtimes declarados compatibles; llama.cpp y Ollama no aparecen mencionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato / cuantización | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| rjevans/Muse-Glimmer-30B-NVFP4 (este) | 30B nominales | NVFP4 W4A16/W4A4, 19,51 GB | no disponible | Apache-2.0 | Cuantización de terceros con QAD |
| meta-models/Muse-Glimmer-30B | 30B nominales | safetensors BF16 (presumible) | no disponible | Apache-2.0 | Modelo base original |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B nominales | NVFP4, mismo layout | no disponible | Apache-2.0 | Cuantización oficial del 1.5, layout replicado por este modelo |
| rjevans/Muse-Glimmer-30B-NVFP4-assistant | no disponible | no disponible | no disponible | no disponible | Drafter especulativo complementario |

## Limitaciones y advertencias

- La cuantización introduce un aumento de perplejidad de +2,30% (W4A16) a +3,73% (W4A4) y un acuerdo top-1 del 89-90% frente a BF16; en tareas sensibles a precisión puede haber degradación adicional no medida.
- Las métricas de calidad solo se han medido en WikiText-2; no hay evaluación en tareas instrumentadas (código, matemáticas, visión).
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha: es un checkpoint recién publicado, sin validación comunitaria.
- El recuento de parámetros (30B) no está verificado y proviene del nombre del modelo.
- No se declaran idiomas ni longitud de contexto: no se debe asumir soporte multilingüe amplio sin verificar el modelo base.
- Licencia Apache-2.0 en el checkpoint y en el modelo base; de mantenerse, permite uso comercial, pero conviene revisar las condiciones del modelo original de meta-models.
- Riesgo de alucinación y sesgos inherentes al modelo base: no se proporciona información al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/rjevans/Muse-Glimmer-30B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Cuantización oficial de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter especulativo complementario: https://huggingface.co/rjevans/Muse-Glimmer-30B-NVFP4-assistant
- Repositorio de herramientas de cuantización: https://github.com/rje/smiddy
