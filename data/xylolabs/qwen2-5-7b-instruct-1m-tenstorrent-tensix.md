# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix es una versión cuantizada del modelo Qwen2.5-7B-Instruct-1M de Alibaba Qwen, adaptada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo base resuelve el problema de la inferencia de modelos de 7.000 millones de parámetros con una ventana de contexto de hasta 1 millón de tokens, mientras que esta variante aborda el reto de desplegar dicho modelo en hardware no convencional (NPUs Tensix) mediante cuantización en formatos de bloque de coma flotante (BFP4 y BFP8) nativos del hardware.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: pesos cuantizados en formatos `bfloat4_b` y `bfloat8_b` compatibles con `tt-metal`/`ttnn`, acompañados de scripts de empaquetado (`pack_tensix.py`, `verify_grid.py`) y de una tabla de divergencia KL frente a BF16. Para desarrolladores que trabajan con hardware Tenstorrent, esta es una vía directa para ejecutar un modelo de contexto largo sin reentrenar ni recalibrar manualmente.

El repositorio ocupa 28,3 GB e incluye dos carpetas de formatos (BFP4: 6,262 GB empaquetados; BFP8: 9,114 GB empaquetados), cada una con su propio `quant4.json`/configuración de capas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con atención completa; cuantización BFP para Tensix |
| Parametros totales | 7.000 millones (modelo base Qwen2.5-7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.000.000 de tokens (modelo base Qwen2.5-1M) |
| Tipos de cuantizacion | BFP4 (MLP `bfloat4_b`, atención `bfloat8_b`, resto bf16); BFP8 (atención y MLP `bfloat8_b`, resto bf16) |
| Idiomas soportados | inglés (según model card); el modelo base Qwen2.5 soporta multilingüe, pero esta ficha declara solo `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` y `model.safetensors.index.json` para empaquetado Tensix) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct-1M, un transformer decoder-only de 7.000 millones de parámetros con atención causal estándar y extensión de contexto hasta 1M de tokens (documentada en el blog y el informe técnico Qwen2.5-1M, arXiv:2501.15383). El modelo base fue entrenado por el equipo Qwen con datos multilingües y ajustado por instrucciones (SFT + preferencias) para seguir instrucciones y plantillas de chat.

Esta variante no introduce entrenamiento nuevo: Xylolabs aplica cuantización de bloque de coma flotante (block floating point, BFP) sobre los pesos del modelo base para que encajen en el formato nativo de los tensores Tensix. La innovación técnica es el pipeline de empaquetado: cada matriz se convierte a `ttnn.bfloat4_b` o `ttnn.bfloat8_b`, se reordena en `TILE_LAYOUT` y se verifica con un round-trip (`ttnn.to_torch`) que garantiza igualdad bit a bit tras el empaquetado. La model card reporta la divergencia KL media frente a BF16 sobre 16.184 posiciones de texto inglés y coreano (WikiText-2 test y Wikipedia coreana): 0,03451 para BFP4 y 0,00154 para BFP8.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones, heredado del ajuste instructivo de Qwen2.5.
- Generación de código y matemáticas (capacidades del modelo base Qwen2.5-7B-Instruct).
- Contexto largo: ventana de hasta 1M de tokens en el modelo base, útil para documentos extensos.
- Capacidades multilingües del modelo base (aunque la model card declara solo `en`).
- No se documenta soporte explícito de tool calling, function calling, agentes o visión en la información disponible para esta variante.
- No se documenta modo thinking ni etiquetas think en esta variante.
- Ejecución sobre NPUs Tenstorrent Tensix mediante `ttnn`/`tt-metal`, con scripts de empaquetado y verificación incluidos.

## Casos de uso

- Despliegue en hardware Tenstorrent: usar las carpetas `bfp4/` o `bfp8/` para ejecutar Qwen2.5-7B-Instruct-1M en NPUs Tensix sin recalibrar, aprovechando el formato BFP nativo y los scripts `pack_tensix.py` y `verify_grid.py`.
- Procesamiento de documentos largos: con contexto de hasta 1M de tokens del modelo base, resumir o extraer información de contratos, informes o corpus extensos en una sola pasada.
- Asistente conversacional de atención al cliente: conversaciones multi-turno con historial largo gracias a la ventana extendida, usando la plantilla de chat incluida.
- Generación y revisión de código en pipelines internos: el modelo base Qwen2.5-7B-Instruct tiene capacidad de código; esta variante permite integrarlo en entornos con NPUs Tensix.
- Evaluación comparativa de cuantización: usar las métricas KL reportadas (BFP4 vs BFP8 vs BF16) para decidir el compromiso entre tamaño (6,262 GB vs 9,114 GB) y fidelidad en un despliegue concreto.
- Investigación en hardware alternativo: reproducir el pipeline de empaquetado BFP sobre Tensix para estudiar el impacto de la cuantización de bloque en tareas de generación.
- Prototipado en entornos con restricciones de memoria: la carpeta BFP4 (6,262 GB empaquetados) reduce la huella frente a BF16 para pruebas en dispositivos Tensix de gama baja.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Solo reporta divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| Xylolabs BFP4 | 6,262 | 0,03451 |
| Xylolabs BFP8 | 9,114 | 0,00154 |

KL calculada sobre 16.184 posiciones de texto inglés y coreano (WikiText-2 test, Wikipedia coreana). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP4 ~6,3 GB empaquetados; BFP8 ~9,1 GB empaquetados (más overhead de activaciones y KV cache para contexto largo).
- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix (requiere `ttnn` y `tt-metal`).
- GPU consumer: no aplica directamente; la ejecución está pensada para Tensix. La carga en PyTorch/Transformers con `dtype="bfloat16"` y `device_map="auto"` es posible para inspección, pero el formato BFP está optimizado para Tensix.
- Despliegue: `ttnn`/`tt-metal` con scripts de empaquetado incluidos; también carga estándar vía `transformers` (`AutoModelForCausalLM`) para validación.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix (este) | 7B | 1M (base) | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7B | 1M | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32K (típico) | safetensors BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita al ecosistema Qwen2.5 porque la información disponible no incluye otros artefactos cuantizados para Tensix con los que contrastar. No disponible para modelos de otras familias.

## Limitaciones y advertencias

- Solo se declara idioma inglés en la model card, aunque el modelo base es multilingüe; el rendimiento en otros idiomas no está validado para esta variante.
- La cuantización BFP4 introduce una divergencia KL media de 0,03451 frente a BF16, mayor que BFP8 (0,00154); puede degradar tareas sensibles a precisión.
- El contexto de 1M tokens del modelo base no está validado específicamente para esta variante cuantizada; el KV cache a esa longitud puede exceder la memoria disponible.
- Riesgo de alucinación inherente al modelo base Qwen2.5-7B-Instruct, no mitigado por la cuantización.
- Requiere hardware Tenstorrent Tensix y el stack `ttnn`/`tt-metal`; no es un artefacto plug-and-play para GPUs convencionales.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso `NOTICE` con los cambios respecto al modelo base.
- No se documentan capacidades de tool calling, agentes o visión en esta variante; no asumirlas sin validación.
- Los scripts `pack_tensix.py` y `verify_grid.py` son de Xylolabs bajo Apache 2.0; su uso en producción debe revisarse.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Informe técnico Qwen2.5-1M: https://arxiv.org/abs/2501.15383
- Licencia: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix/blob/main/LICENSE
