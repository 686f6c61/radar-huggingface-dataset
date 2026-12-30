# rjevans/Qwen4-35B-A3B-NVFP4

## Resumen

rjevans/Qwen4-35B-A3B-NVFP4 es una cuantización NVFP4 + FP8 de Qwen/Qwen4-35B-A3B, un modelo MoE de aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos (dato inferido del sufijo A3B del ID base, no verificado en la información disponible). Lo desarrolla el usuario rjevans, no el equipo original de Qwen, y se basa en los pesos Apache-2.0 de Alibaba Qwen.

El modelo busca reducir el tamaño de los pesos del Qwen4-35B-A3B original para abaratar la inferencia en GPUs con formato NVFP4 (Blackwell) manteniendo la mayor parte de las capacidades. Es relevante porque aplica cuantización calibrada a expertos enrutados, expertos compartidos, atención, proyecciones de Gated DeltaNet y `lm_head`, algo que otras variantes NVFP4 de este modelo no cubren por completo.

El repositorio ocupa 44,1 GB en 10 shards, e incluye unos 20 GB de PLE (N-gram embedding) en FP8, la parte de visión en BF16 y un drafter MTP integrado. La cuantización híbrida combina NVFP4 W4A4 en los expertos, W4A16_NVFP4 en atención y `lm_head`, y FP8 E4M3 para el PLE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atención completa, Gated DeltaNet lineal y PLE N-gram embedding; drafter MTP integrado; componente visual |
| Parametros totales | ~35B (inferido del ID; no verificado) |
| Parametros activos | ~3B (inferido del sufijo A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (grupo 16) en expertos enrutados y compartidos; W4A16_NVFP4 (grupo 16) en atención, Gated DeltaNet y `lm_head`; FP8 E4M3 en PLE; BF16/FP32 en embed_tokens, routers, normas, `indexer`, `mtp` y visión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de una cuantización del modelo base `Qwen/Qwen4-35B-A3B`, no de un modelo entrenado desde cero. El autor no reporta datos de entrenamiento ni de calibración más allá del método descrito. La arquitectura base combina atención completa (10 capas), Gated DeltaNet lineal (30 capas), un MoE de 40 capas con 256 expertos enrutados por capa, expertos compartidos, PLE N-gram con 128 shards, un drafter MTP embebido y un componente visual.

La cuantización se realizó con `scripts/quantize_qwen4_nvfp4.py` del repositorio rje/smiddy, mediante un método calibrado 16x16 Local-Hessian 4/6 + GPTQ-16 para expertos, atención, DeltaNet y `lm_head`, y FP8 E4M3 para el PLE. En los expertos enrutados y compartidos se aplica NVFP4 W4A4 con `group_size=16` y escalas `weight_scale_2` e `input_scale` ligadas entre gate y up. La similitud coseno mínima reportada entre pesos originales y cuantizados es de 0,992341 (`layers.0.mlp.shared_expert.down_proj`). Los routers, `shared_expert_gate`, `indexer.*`, `*_hyper_connection.*`, normas, `mtp.*` y `model.visual.*` permanecen sin cuantizar en BF16/FP32.

## Capacidades

- No se detallan capacidades específicas en la información proporcionada; dependen del modelo base Qwen4-35B-A3B.
- El base incluye, por estructura declarada, un componente visual (`model.visual.*`) y un drafter MTP (`mtp.*`) que sugieren capacidades multimodal y decodificación especulativa, aunque la model card no las describe explícitamente.
- Soporte de tool calling, agentes, razonamiento, código, matemáticas y multilingüismo: no disponible en la información proporcionada.
- La cuantización preserva routers, expertos compartidos, `shared_expert_gate` e `indexer.*` en precision alta para limitar la degradación de decodificación.

## Casos de uso

- Despliegue de baja latencia en GPU Blackwell: al usar NVFP4 W4A4 en el MoE, encaja mejor en GPUs con soporte nativo NVFP4 y reduce el ancho de banda de memoria frente al base BF16.
- Servicio de chat multimodal: la rama de visión se mantiene en BF16, por lo que se puede exponer el modelo como servicio con entrada de imagen sin cuantizar el encoder.
- Sustituto cuantizado de Qwen4-35B-A3B en pipelines existentes: la nomenclatura de expertos y `ple_embedding` replica la de `nvidia/Qwen4-35B-A3B-NVFP4`, lo que facilita el intercambio de checkpoints si se usa ese formato.
- Inferencia con decodificación especulativa: el drafter MTP está incluido sin cuantizar, así que puede activarse para acelerar generación en entornos que soporten MTP.
- Investigación sobre cuantización MoE: el repo documenta capas, grupos y similitud coseno, útil para comparar NVFP4 frente a FP8 o BF16 en modelos MoE.
- Evaluación de calidad post-cuantización: adecuado para medir degradación en tareas del base antes de llevar una versión cuantizada a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia ligada a los 44,1 GB de repo en 10 shards, con unos 20 GB de PLE en FP8 y el drafter MTP/visión en BF16. El tamaño exacto en VRAM no está confirmado.
- La parte NVFP4 W4A4/W4A16 requiere GPUs con soporte NVFP4 (Blackwell, p. ej. B200/GB200) para inferencia nativa; en GPUs anteriores habría que usar fallback o de-cuantización.
- Opciones de despliegue: no disponibles en la información proporcionada; habría que consultar compatibilidad con vLLM, TensorRT-LLM o llama.cpp según soporte NVFP4.
- Latencia y throughput: no disponibles.
- Tamaño de repo: 44,1 GB, por lo que requiere al menos esa capacidad de almacenamiento.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño repo | Licencia | Notas |
|---|---|---|---|---|
| rjevans/Qwen4-35B-A3B-NVFP4 | NVFP4 + FP8 | 44,1 GB | Apache-2.0 | Cuantiza también atención, DeltaNet, expertos compartidos y `lm_head` |
| nvidia/Qwen4-35B-A3B-NVFP4 | NVFP4 | no disponible | no disponible | Nomenclatura de expertos equivalente; según el autor no cuantiza todos los bloques |
| Qwen/Qwen4-35B-A3B | BF16 (base) | no disponible | Apache-2.0 | Modelo original sin cuantizar |

## Limitaciones y advertencias

- Es una cuantización reversible en calidad: la similitud coseno mínima de 0,9923 indica pérdida aproximada, no medida de rendimiento downstream. No hay benchmarks que confirmen la calidad final.
- Al no cuantizar PLE, visión, MTP, routers ni normas, el repo mantiene unos 20 GB en FP8 + BF16, lo que limita parte del ahorro esperado.
- Licencia Apache-2.0 heredada del base; el autor debe cumplir también las obligaciones de atribución de Alibaba Qwen.
- No se especifican los idiomas soportados ni la longitud de contexto.
- El modelo tiene 0 descargas y 0 likes; no hay evidencia de uso en producción ni validación comunitaria.
- Al ser un modelo de terceros sin verificación oficial de Qwen ni de NVIDIA, la compatibilidad exacta con kernels NVFP4 de TensorRT-LLM/vLLM no está garantizada.
- Sesgos, riesgo de alucinación y restricciones específicas de uso: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/rjevans/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Repositorio de herramientas: https://github.com/rje/smiddy
