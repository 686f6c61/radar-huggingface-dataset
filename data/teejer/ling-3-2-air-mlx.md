# teejer/Ling-3.2-air-mlx

## Resumen

Ling-3.2-air es un modelo de lenguaje de tipo hybrid-MoE desarrollado por inclusionAI. Esta ficha documenta la conversión comunitaria a formato MLX en 4 bits publicada por el usuario teejer bajo el identificador `teejer/Ling-3.2-air-mlx`, pensada para ejecutar el modelo en Apple Silicon mediante el motor mlx-serve. El modelo original cuenta con 124B parámetros totales y aproximadamente 5,5B activos por token, lo que lo sitúa en la categoría de MoE disperso de gran tamano pero con coste de inferencia relativamente contenido.

La conversión preserva la arquitectura `bailing_hybrid`, una combinación de atención KDA (lineal) y MLA (Multi-head Latent Attention) sobre 42 capas, con 512 expertos enrutados y 1 compartido. Incluye además la cabeza MTP (Multi-Token Prediction) del release original, que mlx-serve aprovecha como cabecera de decodificación especulativa. El pack es solo texto; la torre de visión se distribuye en un repositorio hermano (`teejer/Ling-3.2-air-mlx-vl`).

Es relevante porque demuestra la viabilidad de servir un MoE de 124B en hardware de consumo profesional de Apple (verificado en un M3 Ultra con 512 GB), con cuantización 4-bit de grupo 64 y un incremento medido de throughput del 31% gracias a la decodificación especulativa. La licencia es la del release upstream (`ling-3.2-air-upstream`), no una licencia estándar de código abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `bailing_hybrid`: hybrid-MoE con atención KDA + MLA, 42 capas |
| Parámetros totales | 124B (modelo original); 804.784.640 en el tensor safetensors del repo (dato del Hub, no representativo del total) |
| Parámetros activos | ~5,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit affine, group size 64, scales/biases en bf16 |
| Idiomas soportados | no disponible |
| Licencia | `ling-3.2-air-upstream` (other; sigue el release upstream) |
| Formato de pesos | safetensors (MLX), 13 shards, ~68 GB |

## Arquitectura y entrenamiento

La arquitectura es `bailing_hybrid`, un transformer híbrido que combina capas de atención KDA (atención lineal con convoluciones depthwise) y capas MLA. El modelo tiene 42 capas, 512 expertos enrutados más 1 compartido, y conserva las listas de clamp SwiGLU por capa (`expert_swiglu_limit_list`, `share_expert_swiglu_limit_list`) y `rope_interleave: true` en `config.json`, necesarias para la corrección numérica. La conversión mantiene el `kv_b_proj` crudo en lugar de la forma absorbida (`embed_q`/`unembed_out`) que usa `bailing_moe_v3` de mlx-lm.

El proceso de conversión partió del checkpoint FP8 block-128 (`e4m3` + `weight_scale_inv`) del release, con decode e4m3fn exacto (0.0 de diferencia máxima frente a torch en tensores muestreados), apilado de expertos enrutados a `mlp.switch_mlp.*`, transposición de las convoluciones depthwise de KDA al layout MLX y recuantización a 4-bit g64. Se mantuvieron en precisión ancha embeddings, `lm_head`, gates del router, proyecciones MLA, normas y biases. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF/DPO en la información proporcionada.

La innovación técnica destacable es la inclusión de la capa NextN en `model.layers.42.*` (`eh_proj`, `enorm`, `hnorm`, normas, MLA + MoE), que mlx-serve carga como cabecera de decodificación especulativa con un 78% de aceptación de drafts. Otros motores ignoran esos tensores.

## Capacidades

- Generación de texto y razonamiento en modo thinking activado por defecto (split en `reasoning_content`).
- Soporte de tool calling estilo GLM, heredado del release.
- Integración completa con streaming y prefix-cache en mlx-serve (suite de 23/23 verificada).
- Decodificación especulativa mediante la cabeza MTP (+31% de throughput de decode).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: no incluida en este pack; disponible en el repositorio hermano `teejer/Ling-3.2-air-mlx-vl` con torre de visión bf16 y M-RoPE.
- Razonamiento multi-paso y uso como agente: soportado por herencia del release, sin detalles adicionales.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: el MoE con ~5,5B activos permite servir un modelo de 124B en un M3 Ultra con 512 GB, manteniendo tool calling y streaming para integrarse en editores o CLIs.
- Agentes autónomos con tool calling: el soporte de function calling estilo GLM y la prefix-cache de mlx-serve permiten cadenas multi-paso con reutilización de contexto entre llamadas.
- Razonamiento con modo thinking: útil en tareas de análisis, planificación y resolución de problemas donde el split `reasoning_content` permite separar el razonamiento de la respuesta final.
- Procesamiento de documentos largos: aunque la longitud de contexto no está documentada, el comportamiento de contexto largo se hereda del release; conviene validarlo empíricamente antes de producción.
- Experimentación e investigación en MLX: el pack sirve como referencia para estudiar hybrid-MoE con KDA+MLA y decodificación especulativa vía MTP en hardware Apple.
- Despliegue privado sin GPU NVIDIA: alternativa para equipos con Apple Silicon que necesitan un modelo grande sin salir del ecosistema local.
- Evaluación comparativa de motores: útil para contrastar mlx-serve frente a mlx-lm (requiere absorción previa de `kv_b_proj`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento proporcionado es interno a la conversión: +31% de throughput de decode y 78% de aceptación de drafts con la cabeza MTP en mlx-serve.

## Requisitos de hardware

- VRAM/espacio: ~68 GB de pesos en 4-bit g64 repartidos en 13 shards; el repo ocupa 73,2 GB.
- Hardware verificado: Apple M3 Ultra con 512 GB de memoria unificada.
- GPU NVIDIA: no aplica de forma nativa; el formato es MLX y requiere Apple Silicon.
- Cabe en consumer GPU: no en el sentido habitual; requiere memoria unificada de al menos ~80-100 GB recomendable para margen de contexto y caché.
- Motores de despliegue: mlx-serve (soporte nativo vía plugin `bailing_hybrid`); mlx-lm requiere transformar `kv_b_proj` a `embed_q`/`unembed_out`.
- Latencia y throughput: no disponibles salvo el +31% relativo de decode con MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ling-3.2-air (MLX 4-bit, este) | 124B | ~5,5B | no disponible | ling-3.2-air-upstream | safetensors MLX |
| Ling-3.2-air (upstream) | 124B | ~5,5B | no disponible | ling-3.2-air-upstream | safetensors FP8 |
| Ling-3.2-air-mlx-vl | 124B + torre visión | ~5,5B | no disponible | ling-3.2-air-upstream | safetensors MLX |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Conversión no oficial de la comunidad; los pesos se modifican por cuantización y transformaciones de layout, aunque el autor declara que no hay otros cambios.
- Solo texto: la visión requiere el pack hermano `-vl`.
- La licencia `ling-3.2-air-upstream` es "other"; es imprescindible revisar los términos del release upstream antes de uso comercial.
- Longitud de contexto e idiomas soportados no documentados en esta ficha; validar antes de producción.
- Riesgo de alucinación y sesgos: no documentados específicamente; aplican los del modelo base.
- El modo thinking está activado por defecto, lo que incrementa tokens generados y latencia si no se gestiona.
- Requiere mantener `rope_interleave: true` y las listas de clamp SwiGLU en `config.json` para una numérica correcta.
- Dependencia de mlx-serve para aprovechar la cabeza MTP; otros motores la ignoran y pierden la mejora de throughput.
- El dato de 804.784.640 parámetros del Hub corresponde a un tensor safetensors concreto, no al total del modelo; no debe interpretarse como tamaño real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/teejer/Ling-3.2-air-mlx
- Modelo base upstream: https://huggingface.co/inclusionAI/Ling-3.2-air
- Pack con visión: https://huggingface.co/teejer/Ling-3.2-air-mlx-vl
- Motor mlx-serve: https://github.com/ddalcu/mlx-serve
- PR de soporte VL en mlx-serve: https://github.com/ddalcu/mlx-serve/pull/1334
- PR de cabecera MTP en mlx-serve: https://github.com/ddalcu/mlx-serve/pull/1316
- Repositorio del conversor y validador: https://github.com/Teejer/ling-3.2-air-mlx
