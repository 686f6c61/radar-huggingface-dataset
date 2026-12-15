# Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix

## Resumen

Qwen3.5-2B-Tenstorrent-Tensix es una cuantización del modelo base Qwen/Qwen3.5-2B (2.000 millones de parámetros) publicada por Xylolabs, orientada específicamente a aceleradores NPU de Tenstorrent con arquitectura Tensix (Wormhole y Blackhole). El modelo conserva la licencia Apache 2.0 del original y se distribuye en formato de tiles Tensix empaquetados (`bfp4-packed/`), con un tamaño total de repositorio de 2,6 GB.

La propuesta técnica es una cuantización en bloque de punto flotante (block-floating-point, BFP) con formato `bfloat4_b` aplicada a las capas DeltaNet, de atención y MLP, mientras que el resto de pesos permanecen en bf16 o float32. Según la model card, la divergencia media en KL respecto al checkpoint BF16 es de 0,0577, lo que sitúa la pérdida de fidelidad en un rango moderado para un esquema de 4 bits en bloque.

Es relevante porque demuestra que modelos multimodales de 2B pueden ejecutarse en hardware no-GPU (NPUs Tensix) mediante cuantización específica de la arquitectura, aunque el ecosistema de ejecución es aún incipiente y depende de herramientas propias de Xylolabs (`tensix-runner`, `tensix-bfp-gptq`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con DeltaNet y atención (según model card del base); cuantización Tensix |
| Parámetros totales | 2B (heredados del modelo base Qwen/Qwen3.5-2B) |
| Parámetros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Block-floating-point `bfloat4_b` en DeltaNet, atención y MLP; resto bf16/float32 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); safetensors como tag del repo; desempacable a bf16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B pertenece a la familia Qwen3.5 del equipo Qwen, descrita en la cita como orientada a "Native Multimodal Agents". La model card de esta cuantización indica que las capas DeltaNet, de atención y MLP se cuantizan a `bfloat4_b` (block-floating-point de 4 bits), mientras que el resto de parámetros se mantienen en bf16 o float32. La cuantización se almacena como bytes de tiles Tensix (TT-NN), no como pesos estándar de PyTorch, y se carga mediante `tensix-runner` (versión `e4361257` o posterior) o se desempaca a bf16 con `tensix_bfp.packed` de `tensix-bfp-gptq`.

No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información disponible. Tampoco se detallan innovaciones de entrenamiento específicas de esta cuantización más allá del propio esquema BFP por bloques y el empaquetado en tiles Tensix. La model card menciona que la carpeta empaquetada contiene valores idénticos a la rejilla sin empaquetar salvo por el signo de cero (-0.0 se carga como +0.0).

## Capacidades

- Generación de texto y razonamiento (heredadas del base Qwen3.5-2B).
- Procesamiento multimodal de imagen y texto (`pipeline_tag: image-text-to-text`).
- Capacidades multilingües limitadas a inglés (en) y coreano (ko) según los metadatos.
- Ejecución en NPUs Tensix (Wormhole, Blackhole) mediante `tensix-runner`.
- Desempaquetado a bf16 para uso en Transformers con `tensix-bfp-gptq`.
- No se documentan en la información disponible capacidades de tool calling, agentes, modo thinking ni audio.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: el modelo está diseñado para ejecutarse en NPUs Tensix (Wormhole, Blackhole) con `tensix-runner`, lo que permite desplegar un modelo de 2B en entornos sin GPU NVIDIA.
- Prototipado de pipelines image-text-to-text en entornos de borde: al ocupar 2,6 GB empaquetado, puede integrarse en dispositivos con NPU Tensix para tareas de descripción de imagen o VQA ligera.
- Evaluación de cuantización BFP4: útil como referencia para investigadores que comparan la pérdida KL (0,0577 frente a BF16) de esquemas block-floating-point en modelos híbridos DeltaNet.
- Conversión y verificación de formatos: el flujo `unpack` a bf16 permite usar el modelo en Transformers para validar que la cuantización Tensix no degrada tareas concretas.
- Investigación en arquitecturas híbridas DeltaNet + atención: el modelo base Qwen3.5-2B sirve para estudiar el comportamiento de estas capas bajo cuantización agresiva.
- Despliegue en inglés y coreano: aplicaciones de generación de texto o image-text-to-text en esos dos idiomas sobre hardware Tensix.

## Benchmarks y rendimiento

La información disponible solo incluye la divergencia KL media respecto a BF16:

| Métrica | Valor |
|---|---|
| Mean KL to BF16 (Xylolabs BFP4, `bfp4-packed/`) | 0,0577 |
| Tamaño empaquetado | 2,600 GB |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica que no hay resultados destacados en Blackhole (TT-QuietBox 2) todavía y remite a `BENCHMARKS.md` del repositorio para comparativas completas.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible como cifra de VRAM; el repositorio empaquetado ocupa 2,6 GB y el modelo base es de 2B parámetros.
- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole, Blackhole), según la model card.
- GPU consumer: no se documenta soporte directo; el uso en GPU requeriría desempacar a bf16 y ejecutar en Transformers, con requisitos propios de un modelo de 2B en bf16 (no especificados en la información).
- Opciones de despliegue: `tensix-runner` (versión `e4361257` o posterior) para ejecución nativa en Tensix; `tensix-bfp-gptq` (`tensix_bfp.packed`) para desempacar a bf16 y usar en Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix | 2B | No disponible | Apache 2.0 | NPUs Tensix (Wormhole, Blackhole) | Cuantización BFP4, KL 0,0577 vs BF16 |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Apache 2.0 | GPU/CPU genéricos | Modelo original sin cuantizar |
| Otras cuantizaciones de Qwen3.5-2B (GGUF, AWQ, etc.) | 2B | No disponible | Apache 2.0 | GPU/CPU | No disponibles en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia media KL de 0,0577 respecto a BF16; puede degradar tareas sensibles a precisión.
- El formato de pesos son tiles Tensix empaquetados, no safetensors estándar utilizables directamente en PyTorch/Transformers sin desempacar.
- Dependencia de herramientas específicas (`tensix-runner` e4361257 o posterior, `tensix-bfp-gptq`), con ecosistema reducido y en evolución.
- Idiomas soportados limitados a inglés y coreano según los metadatos; no se garantiza cobertura de otros idiomas.
- No hay resultados de benchmarks publicados en la información disponible; el rendimiento en tareas concretas no está validado.
- Sin resultados destacados en Blackhole (TT-QuietBox 2) según la model card.
- La model card indica que es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los del modelo base Qwen3.5-2B.
- Restricciones de licencia: Apache 2.0 permite uso comercial; los cambios respecto al base se listan en `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
