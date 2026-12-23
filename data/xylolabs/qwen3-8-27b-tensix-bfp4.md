# Xylolabs/Qwen3.8-27B-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tensix-BFP4 es un empaquetado cuantizado del modelo Qwen/Qwen3.8-27B, publicado por Xylolabs, con pesos preparados específicamente para las NPU de Tenstorrent (arquitecturas Wormhole y Blackhole, núcleos Tensix). El modelo base Qwen3.8-27B es un modelo causal multimodal (lenguaje + visión) de 27.000 millones de parámetros, denso, con arquitectura híbrida que combina capas Gated DeltaNet y Gated Attention en un layout de 16 bloques de 3:1 (3 capas DeltaNet + 1 capa de atención por bloque, 64 capas totales, dimensión oculta 5120).

La aportación de este repositorio no es el modelo en sí, sino el formato: pesos empaquetados en punto flotante de bloque (block floating point) `bfloat4_b` y `bfloat8_b`, junto con kernels y un runner (`tensix-runner`) que permiten ejecutar el modelo en hardware Tenstorrent. La variante BFP4 reduce el tamaño empaquetado a 19,414 GB (frente a 32,770 GB en BFP8), con una pérdida media de KL de 0,02894 frente a 0,00074 en BFP8. Es relevante ahora porque abre la puerta a desplegar un modelo de 27B multimodal en aceleradores no-GPU con límites de potencia de 180 W por placa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido causal con encoder de visión; layout 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), 64 capas, dimensión oculta 5120 |
| Parametros totales | 27B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (la versión alojada en Qwen Cloud anuncia 1M por defecto) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (atención, DeltaNet y MLP) y `bfloat8_b` (atención, DeltaNet, MLP y LM head); resto en `bf16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (coincide con el modelo base) |
| Formato de pesos | Safetensors empaquetados para Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un modelo de lenguaje causal con encoder de visión, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). Su arquitectura es híbrida: 64 capas organizadas en 16 bloques, cada uno con tres capas Gated DeltaNet seguidas de una capa Gated Attention, todas intercaladas con FFN. El vocabulario tiene 248.320 tokens (con padding) y la dimensión oculta es 5120. El modelo base declara soporte nativo de imágenes y vídeos, incluidas tareas STEM, documentos y vídeos de hasta una hora de duración.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Sí se documenta que Qwen3.8 incorpora control flexible de razonamiento: el modo think está activado por defecto, puede desactivarse por petición, la profundidad de razonamiento se ajusta con `reasoning_effort` y el contexto de razonamiento histórico se conserva mediante `preserve_thinking`. La cuantización de este repositorio aplica block floating point sobre las matrices de atención, DeltaNet, MLP y LM head, manteniendo el resto en BF16, con métricas de fidelidad publicadas (KL media de 0,02894 en BFP4 y 0,00074 en BFP8).

## Capacidades

- Generación de texto y razonamiento con modo think configurable por petición.
- Comprensión nativa de imágenes y vídeos (pipeline `image-text-to-text`).
- Programación y tareas profesionales de largo horizonte, según el modelo base.
- Ejecución agéntica con planificación autónoma y manejo de retroalimentación del entorno.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Control de profundidad de razonamiento mediante `reasoning_effort` y retención de razonamiento histórico con `preserve_thinking`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado explícitamente en la información disponible.

## Casos de uso

- Inferencia multimodal en NPU Tenstorrent: el repositorio está pensado para ejecutar Qwen3.8-27B en Wormhole y Blackhole con `tensix-runner`. Es adecuado cuando no se dispone de GPU y se busca un acelerador de bajo consumo (180 W por placa en Blackhole p300c).
- Despliegue en borde o entornos con límite de potencia: la variante BFP4 ocupa 19,414 GB empaquetados y consume 3,550 J/token en una sola placa Blackhole, lo que permite integrar un modelo de 27B en cajas con presupuesto térmico y eléctrico restringido.
- Escalado en clúster mediante tensor parallelism: con 4 placas Blackhole en TP4 se alcanzan 2.231 tok/s en prefill (pp512) y 51,56 tok/s de generación (tg128), útil para servir varios usuarios o lotes mayores.
- Análisis de documentos e imágenes técnicas: el modelo base entiende diagramas STEM y documentos, y el runner soporta `--image` desde la versión v0.2.0, lo que permite construir pipelines de extracción de información sobre capturas y PDFs renderizados.
- Prototipado de agentes autónomos: las mejoras del modelo base en planificación y manejo de retroalimentación del entorno lo hacen apto para tareas de varios pasos, siempre que se valide la fidelidad numérica tras la cuantización BFP4.
- Investigación en cuantización: el repositorio incluye métricas KL y herramientas de desempaquetado a BF16 (`tensix-bfp-gptq`), lo que facilita estudios comparativos entre BFP4, BFP8 y BF16.
- Evaluación de fidelidad de kernels: los datos de coincidencia greedy (32/32 frente a transformers, PCC por capa ≥ 0,999978) permiten usar el repositorio como referencia para validar implementaciones de kernels Tensix.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de 180 W, batch 1, decodificación trazada sin MTP):

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.007,73 | 21,26 | 18,08 | 21,93 | 77,8 | 3,550 |
| `bfp4-packed/` | 2 | 1.600,89 | 31,92 | 31,42 | 33,60 | 142,9 | 4,251 |
| `bfp4-packed/` | 4 | 2.231,02 | 51,56 | 48,89 | 48,45 | 231,6 | 4,781 |
| `bfp8-packed/` | 4 | 2.054,60 | 38,72 | 38,07 | 38,53 | 252,9 | 6,564 |

Fidelidad de la cuantización:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atención, DeltaNet y MLP en `bfloat4_b`; LM head en `bfloat8_b`; resto `bf16` | 19,414 | 0,02894 |
| `bfp8-packed/` | Atención, DeltaNet y MLP en `bfloat8_b`; resto `bf16` | 32,770 | 0,00074 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (núcleos Tensix). No está pensado para GPU convencional en su formato empaquetado.
- Tamaño de pesos empaquetados: 19,414 GB en BFP4 y 32,770 GB en BFP8. El repositorio completo ocupa 47,9 GB.
- Configuración mínima validada: 1 placa Blackhole p300c (180 W) con BFP4, 21,26 tok/s en tg128.
- Configuración escalada: 2 y 4 placas Blackhole con tensor parallelism (TP2 y TP4), hasta 51,56 tok/s en tg128 con BFP4 y 4 placas.
- VRAM en GPU: no disponible; este formato no está orientado a GPU. La versión BF16 desempaquetada podría ejecutarse en GPU con suficiente memoria, pero no se documentan requisitos.
- Despliegue: `tensix-runner` (v0.2.0 o superior para entrada de imagen) con `tensix-kernels`, sobre TT-NN 0.83.0. Desempaquetado a BF16 con `tensix-bfp-gptq`. El modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero esas rutas aplican al modelo sin empaquetar.
- Consumo: 77,8 W (1 chip), 142,9 W (2 chips) y 231,6 W (4 chips) en BFP4; 252,9 W en BFP8 con 4 chips.
- Eficiencia energética: 3,550 J/token (1 chip BFP4) frente a 6,564 J/token (4 chips BFP8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Tensix-BFP4 | 27B (denso) | No disponible | BFP4/BFP8 empaquetado para Tensix | Apache 2.0 | Hugging Face, 58 descargas |
| Qwen/Qwen3.8-27B (base) | 27B (denso) | No disponible (1M en Qwen Cloud) | BF16 Transformers, vLLM, SGLang | Apache 2.0 | Hugging Face, servicio gestionado |
| Versión BFP8 de este repositorio | 27B (denso) | No disponible | BFP8 empaquetado para Tensix | Apache 2.0 | Incluida en el mismo repo |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una pérdida media de KL de 0,02894, muy superior a la de BFP8 (0,00074); para tareas sensibles a la precisión numérica conviene evaluar BFP8 o BF16.
- El formato empaquetado solo es ejecutable en hardware Tenstorrent con `tensix-runner` y `tensix-kernels`; no es un checkpoint estándar de Transformers hasta desempaquetarlo.
- El modelo base puede alucinar; no se documentan tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible en la información proporcionada; la cifra de 1M corresponde a la versión gestionada en Qwen Cloud, no necesariamente a este checkpoint.
- Tool calling y function calling no están documentados explícitamente para este repositorio.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- Las modificaciones respecto al modelo base se documentan en `NOTICE`; la licencia Apache 2.0 se mantiene.
- Los datos de rendimiento corresponden a versiones concretas del código fuente (diciembre de 2026) y a TT-NN 0.83.0; pueden variar con actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.8-27b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com/models/qwen3.8-27b
