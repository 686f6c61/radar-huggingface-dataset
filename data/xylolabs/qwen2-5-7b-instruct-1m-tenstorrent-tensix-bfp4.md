# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4

## Resumen

Este repositorio contiene una cuantización del modelo Qwen2.5-7B-Instruct-1M, desarrollada por Xylolabs, orientada específicamente a la ejecución sobre aceleradores Tenstorrent Tensix (NPUs). No se trata de un modelo nuevo, sino de una adaptación de los pesos del modelo base de Qwen para que funcionen con el stack de software de Tenstorrent (tt-metal, tt-nn, tt-forge) mediante formatos de coma flotante por bloques (block floating point, BFP). El modelo base Qwen2.5-7B-Instruct-1M es un transformer denso de 7 mil millones de parámetros con una ventana de contexto extendida de hasta 1 millón de tokens, diseñado por el equipo Qwen para tareas de generación de texto e instrucciones.

La relevancia de esta ficha radica en que permite ejecutar un modelo de contexto largo sobre hardware alternativo a las GPU de NVIDIA, algo poco habitual en el ecosistema open source. Xylolabs ofrece dos variantes de cuantización: BFP4 (MLP en bfloat4_b, atención en bfloat8_b y el resto en bf16, con 6,269 GB empaquetados y una divergencia KL media de 0,03451 frente a BF16) y BFP8 (atención y MLP en bfloat8_b, con 9,121 GB y KL de 0,00154). Los pesos se almacenan como tiles Tensix y requieren el runner propietario `tensix-runner` para su carga.

El modelo conserva la licencia Apache 2.0 del modelo base, pero su uso está intrínsecamente ligado al hardware Tensix y a las herramientas de Xylolabs, lo que limita su portabilidad a entornos GPU convencionales. La información disponible sobre benchmarks de rendimiento del modelo base es limitada en esta ficha, y los datos de cuantización se centran en la fidelidad respecto a BF16 más que en métricas de tarea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-7B-Instruct-1M) |
| Parámetros totales | 7B (según modelo base; recuento sin verificar en este repo) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M tokens (modelo base) |
| Tipos de cuantización | BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16) y BFP8 (atención y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | Inglés (etiqueta del repo); el modelo base Qwen2.5 soporta múltiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); no safetensors estándar para inferencia directa |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct-1M, un transformer denso de 7B parámetros entrenado por el equipo Qwen. La variante 1M extiende la ventana de contexto hasta 1 millón de tokens mediante técnicas de entrenamiento con contexto largo, descritas en el informe técnico arXiv:2501.15383. No se dispone en esta ficha de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esa información corresponde a la documentación del modelo base y no se incluye en la model card de esta cuantización.

La innovación principal de este repositorio es la cuantización en formato block floating point (BFP) para los tensores de MLP y atención, almacenados como tiles Tensix nativos. El proceso de cuantización se realiza con la herramienta `tensix-bfp-gptq` de Xylolabs, que produce pesos empaquetados cargables por `tensix-runner` (versión e4361257 o posterior). La fidelidad se mide mediante divergencia KL sobre 16.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con valores de 0,03451 para BFP4 y 0,00154 para BFP8 respecto a BF16. Los pesos empaquetados conservan los valores idénticos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generación de texto e instrucciones en inglés, heredadas del modelo base Qwen2.5-7B-Instruct-1M.
- Razonamiento de contexto largo: ventana de hasta 1M tokens en el modelo base, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües del modelo base Qwen2.5 (aunque la etiqueta de idioma de este repo es solo inglés).
- Ejecución sobre NPUs Tenstorrent Tensix mediante `tensix-runner`.
- Conversión a checkpoint bf16 para Transformers mediante `tensix_bfp.packed unpack`, lo que permite usar el modelo en entornos estándar tras desempaquetar.
- No se documentan en esta ficha capacidades de tool calling, agentes, visión o audio específicas de esta cuantización; deben consultarse en la documentación del modelo base.

## Casos de uso

- Procesamiento de documentos largos en hardware Tenstorrent: el modelo puede ingerir hasta 1M tokens de contexto, lo que permite analizar contratos, informes o bases de código completas en una sola pasada sobre NPUs Tensix, sin depender de GPU NVIDIA.
- Despliegue en entornos con aceleradores Tenstorrent: organizaciones que ya operan hardware Tensix pueden servir un modelo de 7B con contexto extendido usando la variante BFP8 (9,121 GB) para mayor fidelidad o BFP4 (6,269 GB) para menor huella.
- Investigación en cuantización BFP: el repositorio sirve como referencia para estudiar el impacto de bfloat4_b y bfloat8_b en la divergencia KL respecto a BF16, con métricas publicadas sobre WikiText-2 y Wikipedia en coreano.
- Generación de texto en inglés para asistentes conversacionales: el modelo base está ajustado para instrucciones, por lo que puede gestionar diálogos multi-turno con contexto amplio.
- Prototipado de pipelines de inferencia en tt-metal/tt-nn: los desarrolladores pueden integrar `tensix-runner` en sus flujos y comparar BFP4 frente a BFP8 según requisitos de latencia y calidad.
- Conversión y evaluación en Transformers: tras desempaquetar a bf16 con `tensix_bfp.packed`, el modelo puede evaluarse con herramientas estándar de Hugging Face para validar la pérdida de calidad antes de desplegar en Tensix.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (divergencia KL respecto a BF16) sobre 16.184 posiciones de inglés y coreano:

| Variante | Formatos | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP bfloat4_b; atención bfloat8_b; resto bf16 | 6,269 | 0,03451 |
| Xylolabs BFP8 | Atención y MLP bfloat8_b; resto bf16 | 9,121 | 0,00154 |

No se han publicado en la información disponible resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) para esta cuantización. Los datos de rendimiento del modelo base Qwen2.5-7B-Instruct-1M deben consultarse en su documentación original.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (no GPU convencionales). El modelo está empaquetado como tiles Tensix y requiere `tensix-runner` e4361257 o posterior.
- Huella de almacenamiento: 6,269 GB para BFP4 y 9,121 GB para BFP8 (tamaños de carpeta empaquetada).
- VRAM estimada para inferencia: no disponible para GPU; depende del acelerador Tensix utilizado y no se documenta en la model card.
- GPU recomendadas: no aplica; el formato no es directamente compatible con CUDA. Para usar en GPU sería necesario desempaquetar a bf16 con `tensix_bfp.packed unpack`, lo que requeriría memoria equivalente a un modelo de 7B en bf16 (aproximadamente 14 GB de pesos más overhead de activaciones y contexto).
- ¿Cabe en GPU de consumo? Tras desempaquetar a bf16, un modelo de 7B requiere alrededor de 14-16 GB, por lo que cabría en GPUs con 16 GB o más (por ejemplo, RTX 4080/4090) con cuantización adicional; no está diseñado para ejecución directa en consumer GPU.
- Opciones de despliegue: `tensix-runner` (nativo Tensix); `tensix-bfp-gptq` para desempaquetar a bf16 y usar con Transformers/vLLM/llama.cpp tras conversión adicional.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-1M BFP4/BFP8 (este) | 7B | 1M (base) | BFP4/BFP8 Tensix | Apache 2.0 | NPU Tenstorrent Tensix |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7B | 1M | bf16 | Apache 2.0 | GPU/CPU estándar |
| Otras cuantizaciones de Qwen2.5-7B (GPTQ, AWQ, GGUF) | 7B | 1M (si derivan de 1M) | 4/8 bits estándar | Apache 2.0 | GPU/CPU |

La comparativa directa con alternativas de la misma categoría (cuantizaciones para hardware no NVIDIA) es limitada: no se dispone en la información proporcionada de otros repositorios comparables para Tensix. Las cuantizaciones GPTQ/AWQ/GGUF de Qwen2.5-7B son alternativas en ecosistema GPU/CPU, pero no son intercambiables con este formato.

## Limitaciones y advertencias

- Dependencia de hardware propietario: los pesos están empaquetados como tiles Tensix y solo se cargan con `tensix-runner`; no son utilizables directamente en GPU o CPU sin desempaquetar a bf16.
- Pérdida de calidad medible: BFP4 presenta una divergencia KL media de 0,03451 frente a BF16, considerablemente mayor que BFP8 (0,00154); para tareas sensibles a la precisión se recomienda BFP8 o el modelo base.
- Idiomas: la etiqueta del repo indica solo inglés, aunque el modelo base Qwen2.5 es multilingüe; la evaluación KL incluye coreano, pero no se garantiza un rendimiento óptimo en otros idiomas.
- Riesgo de alucinación: inherente al modelo base de 7B; no se documentan mitigaciones específicas en esta cuantización.
- Sesgos: no se documentan análisis de sesgo en la model card; deben asumirse los del modelo base Qwen2.5.
- Licencia: Apache 2.0 permite uso comercial, pero el uso práctico está condicionado por la disponibilidad de hardware Tensix y las herramientas de Xylolabs.
- Contexto: aunque el modelo base soporta 1M tokens, no se especifica en esta ficha si la cuantización preserva completamente ese límite ni el coste de memoria en Tensix para contextos extremos.
- Fecha de creación del repo (2026-11-12) y actualizaciones recientes (2026-12-14) indican un proyecto en evolución; verificar compatibilidad de versiones de `tensix-runner`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Informe técnico Qwen2.5-1M: https://arxiv.org/abs/2501.15383
- BENCHMARKS.md (en el repo): ./BENCHMARKS.md
