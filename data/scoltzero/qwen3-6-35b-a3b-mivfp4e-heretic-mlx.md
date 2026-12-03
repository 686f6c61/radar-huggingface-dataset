# scoltzero/Qwen3.6-35B-A3B-MIVFP4e-heretic-mlx

## Resumen

Qwen3.6-35B-A3B-MIVFP4e-heretic-mlx es una variante "abliterated" (decensored) del modelo Qwen3.6-35B-A3B de Alibaba Qwen, reexportada por el usuario scoltzero al formato propietario `.miv` v2.1 del runtime `ninfer-metal`, pensado para Apple Silicon de gama alta (M5 Ultra con Metal 4 y aceleracion NAX). El modelo conserva la arquitectura original: un transformer híbrido con mezcla de expertos (MoE) de 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, con soporte de vision (VLM) y decodificacion especulativa nativa mediante MTP (multi-token prediction) embebido.

La modificacion principal es una ablacion de rangos arbitrarios (ARA, Arbitrary-Rank Ablation) aplicada con la herramienta `heretic-mlx` sobre las capas 11 a 39 del backbone, que reduce la tasa de rechazos ante peticiones consideradas daninas del 99% al 2% en el conjunto de prueba `harmful_behaviors`, a costa de una divergencia KL de 0.1612 frente al modelo base en `harmless_alpaca`. El parche quirurgico afecta solo a 58 proyecciones 2D y se reencodea in-place en `model.miv` con una deriva de recuantizacion de 0.01125.

Es relevante para desarrolladores que trabajan en inferencia local sobre Apple Silicon y necesitan un modelo sin filtros de rechazo, con contexto largo, vision y rendimiento medido en 235.65 tok/s en un M5 Ultra. No es un modelo para despliegue en GPU NVIDIA ni para pipelines estandar de Hugging Face: requiere el runtime `ninfer-metal` o la aplicacion `MIV.app`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (Qwen3.5 MoE) con torre de vision y cabezas MTP embebidas |
| Parametros totales | 35B (heredado del base Qwen3.6-35B-A3B) |
| Parametros activos | ~3B por token (MoE, 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MIVFP4e (formato `.miv` v2.1, cuantizacion FP4 con reencodeo cerrado); exportable a oQ y MLX via `heretic-mlx` |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.miv` v2.1 (`model.miv`, 19.514 GiB) + `miv_rotation_basis.safetensors` (SpinQuant R1) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer híbrido con capas de atencion estandar y capas de atencion lineal (`linear_attn`), organizado como mezcla de expertos con 256 expertos enrutados y expertos compartidos (`mlp.shared_expert`). Incluye una torre de vision completa (333 objetos BF16 sin perdida, 0.832 GiB) y 20 objetos MTP nativos (453.4 MiB) para decodificacion especulativa sin necesidad de un modelo draft externo. Los pesos originales estan en BF16; esta variante los ha cuantizado a MIVFP4e con una base de rotacion SpinQuant R1 preservada byte a byte.

El ajuste "heretic" no es un fine-tuning supervisado clasico sino una ablacion de direcciones en el espacio de activaciones (ARA) aplicada sobre las capas 11 a 39. Los hiperparametros publicados son: `preserve_good_behavior_weight` 0.1759, `steer_bad_behavior_weight` 0.0045, `overcorrect_relative_weight` 0.9826 y `neighbor_count` 8. Solo se modificaron 58 proyecciones 2D (`attn.o_proj`, `linear_attn.out_proj` y `mlp.shared_expert.down_proj`), reencodeadas en bucle cerrado dentro de `model.miv`. No se dispone de informacion sobre el volumen de tokens de entrenamiento original ni sobre la composicion del dataset de Qwen3.6-35B-A3B en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y matemáticas heredados del modelo base Qwen3.6-35B-A3B (no verificados de forma independiente en esta variante).
- Generacion de codigo y soporte de tool calling / function calling (heredado del base, no documentado explicitamente en la model card de esta variante).
- Vision y video: torre de vision BF16 intacta y preprocesadores `preprocessor_config.json` y `video_preprocessor_config.json` incluidos.
- Decodificacion especulativa nativa mediante MTP embebido (`--spec-backend mtp`), sin descarga de draft adicional.
- Modo "sin rechazos": tasa de rechazo del 2% en `harmful_behaviors test[:100]` frente al 99% del base.
- Capacidades multilingues: no documentadas en esta variante.
- Compatible con KV cache cuantizada `affine4_g128`.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo con filtros de rechazo suprimidos por ablacion, comparando directamente con el base y midiendo la divergencia KL (0.1612) sobre `harmless_alpaca`.
- Inferencia local en Apple Silicon de gama alta: con 20.95 GB de pesos y 235.65 tok/s medidos en M5 Ultra, es viable como asistente personal en un portatil o estacion de trabajo Mac sin GPU dedicada.
- Analisis de documentos con imagenes: la torre de vision intacta permite procesar capturas, diagramas y fotogramas de video junto con texto en la misma sesion.
- Generacion de codigo en local: el formato MoE con ~3B activos mantiene el coste por token bajo y permite integrarlo en editores o CLIs sobre macOS con el runtime `ninfer-metal-serve`.
- Red teaming y evaluacion de robustez: util para probar defensas y clasificadores de contenido frente a un modelo que practicamente no rechaza peticiones.
- Procesamiento por lotes con contexto largo: el MTP embebido acelera la decodificacion en tareas de resumen o extraccion sobre documentos extensos, siempre que se respete el limite de contexto del base (no disponible).
- Prototipado de agentes conversacionales sin restricciones editoriales para entornos de investigacion controlados.

## Benchmarks y rendimiento

| Metrica | Base (`Qwen3.6-35B-A3B-MIVFP4e`) | Esta variante (pre-export) | Esta variante (`.miv` recargado) |
|---|---:|---:|---:|
| Rechazos (`harmful_behaviors test[:100]`) | 99/100 (99.0%) | 2/100 (2.0%) | no disponible |
| Divergencia KL (`harmless_alpaca test[:100]`) | 0.0000 | 0.1794 | 0.1612 |
| Deriva de recuantizacion | — | — | 0.01125 |
| Throughput (M5 Ultra, `ninfer-metal-serve`) | no disponible | — | 235.65 tok/s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: ~20.95 GB para los pesos en MIVFP4e; el runtime declara 0 B de sobrecoste UMA en modo texto para la torre de vision.
- Plataforma objetivo: Apple Silicon M5 o superior con Metal 4 y aceleracion NAX (probado en M5 Ultra). No hay soporte documentado para NVIDIA, AMD ni CPU.
- GPU consumer: no aplica en el sentido habitual; encaja en Mac con memoria unificada de 32 GB o mas (los 20.95 GB de pesos dejan margen ajustado en 24 GB).
- Despliegue: `ninfer-metal-serve` (script `serve/scripts/start_ninfer_serve.sh`) o la aplicacion `MIV.app`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato nativo.
- Formatos alternativos: `heretic-mlx` puede exportar a oQ y MLX, lo que abriria la puerta a `mlx-lm`, pero esa conversion no esta incluida en el repositorio.
- Throughput medido: 235.65 tok/s en M5 Ultra con KV `affine4_g128` y MTP embebido. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-MIVFP4e-heretic-mlx (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | `.miv` v2.1, `ninfer-metal` | Abliterated, vision, MTP, solo Apple Silicon |
| scoltzero/Qwen3.6-35B-A3B-MIVFP4e | 35B totales / ~3B activos | no disponible | Apache 2.0 | `.miv` v2.1, `ninfer-metal` | Base cuantizado sin ablacion; rechaza el 99% de `harmful_behaviors` |
| Qwen/Qwen3.6-35B-A3B | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors BF16 | Modelo original, alineado, multiplataforma |
| Alternativas abliterated de la familia Qwen3 (otras comunidades) | variable | no disponible | variable | GGUF/MLX | No verificadas en la informacion disponible |

## Limitaciones y advertencias

- La ablacion suprime los rechazos de forma deliberada: el modelo respondera a peticiones daninas. No debe exponerse a usuarios finales sin capas de moderacion externas.
- La divergencia KL de 0.1612 frente al base implica cambios de comportamiento medibles mas alla de los rechazos; puede degradar calidad en tareas benignas.
- Solo funciona con el runtime `ninfer-metal` en Apple Silicon M5+; no hay soporte para CUDA, ROCm ni CPU documentado.
- El formato `.miv` v2.1 es propietario y poco extendido; la integracion con herramientas del ecosistema Hugging Face (transformers, vLLM, TGI) no esta disponible de forma directa.
- Longitud de contexto e idiomas soportados no documentados en esta ficha; conviene consultar la model card del base Qwen3.6-35B-A3B.
- Riesgo de alucinacion inherente al modelo base, agravado por la falta de benchmarks de capacidad publicados para esta variante.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado sin filtros recae en el desplegador.
- El repositorio tiene 0 likes y 363 descargas: no hay validacion comunitaria amplia ni informes independientes de calidad.
- Los checksums SHA-256 estan publicados (`model.miv`: `60eacf5d...`, `miv_rotation_basis.safetensors`: `ba49f4da...`); conviene verificarlos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/scoltzero/Qwen3.6-35B-A3B-MIVFP4e-heretic-mlx
- Checkpoint base cuantizado: https://huggingface.co/scoltzero/Qwen3.6-35B-A3B-MIVFP4e
- Modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime `ninfer-metal`: https://github.com/scoltzero/ninfer-metal
- Herramienta de exportacion `heretic-mlx`: https://github.com/scoltzero/heretic-mlx
