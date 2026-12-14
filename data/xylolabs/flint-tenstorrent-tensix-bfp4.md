# Xylolabs/flint-Tenstorrent-Tensix-BFP4

## Resumen

flint-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo base RecursiveSI/flint, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una distribución de pesos optimizada para hardware NPU de Tenstorrent, cuantizados en formato block floating point de 4 bits (bfloat4_b) para las capas de atención, MLP y expertos enrutados/compartidos, manteniendo el resto en bf16. El repositorio ocupa 79,6 GB, aunque el conjunto empaquetado en `bfp4/` son 23,299 GB.

La motivación es clara: permitir desplegar el modelo base en hardware Tenstorrent con una degradación de calidad controlada. La model card reporta una KL media de 0,374 frente a la referencia BF16, medida sobre 16.320 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia coreana), tanto en texto plano como con la plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M.

La relevancia actual está en la creciente diversidad de aceleradores de inferencia más allá de NVIDIA, y en la necesidad de formatos de cuantización específicos para cada uno. Este repositorio incluye scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`) y utilidades para cargar tensores directamente en `ttnn`, lo que facilita la integración en pipelines de despliegue sobre Tenstorrent.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base RecursiveSI/flint; presumiblemente transformer, no confirmado) |
| Parámetros totales | no disponible (el recuento del repo no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat4_b (block floating point 4 bits) en atención, MLP y expertos enrutados/compartidos; bf16 en el resto |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` y `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base RecursiveSI/flint en la información proporcionada. La referencia a "expertos enrutados/compartidos" en la model card sugiere que el modelo base emplea una arquitectura de mezcla de expertos (MoE), pero este extremo no se confirma explícitamente ni se detallan el número de parámetros, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica de esta distribución es el proceso de cuantización a bfloat4_b para Tensix. El formato block floating point agrupa valores en bloques con un exponente compartido, lo que reduce el error frente a la cuantización escalar uniforme a 4 bits. Los pesos se empaquetan para su carga directa en `ttnn` con layout TILE y memoria DRAM, y el repositorio incluye scripts para empaquetar matrices (`pack_tensix.py`) y verificar la rejilla de cuantización (`verify_grid.py`), con opción `--device` para validar el round-trip de los valores empaquetados.

## Capacidades

- Generación de texto: el pipeline declarado es `text-generation`, con soporte de plantilla de chat (`apply_chat_template`).
- Conversación multi-turno: la model card valida la calidad KL tanto en texto plano como con la plantilla de chat aplicada.
- Multilingüismo parcial: la evaluación de calidad cubre inglés y coreano; no se especifica la lista completa de idiomas soportados.
- Inferencia sobre hardware Tenstorrent: carga de tensores directamente en `ttnn` con `bfloat4_b` y verificación de empaquetado.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Wormhole y Blackhole: el modelo está empaquetado específicamente para estas NPU, permitiendo ejecutar inferencia de texto en hardware distinto de GPU NVIDIA con pesos ya optimizados.
- Sustitución de GPU en entornos con restricciones de suministro: organizaciones que ya operan hardware Tenstorrent pueden servir este modelo sin necesidad de reconvertir pesos ni reentrenar.
- Evaluación comparativa de cuantización: el repositorio incluye `BENCHMARKS.md` y scripts de verificación que permiten medir la degradación KL frente a BF16 y Q4_K_M en cargas propias.
- Prototipado de asistentes conversacionales: el soporte de plantilla de chat y la validación de KL en modo chat lo hacen apto para experimentar con diálogo multi-turno en inglés y coreano.
- Investigación en formatos block floating point: sirve como referencia práctica de cuantización bfloat4_b aplicada a atención, MLP y expertos, útil para estudiar el impacto del formato en la calidad.
- Integración en pipelines de Transformers: la carga vía `AutoModelForCausalLM` con `dtype="bfloat16"` y Transformers 5.22.2 o superior permite incorporarlo a flujos existentes de Hugging Face antes de portarlo a Tensix.

## Benchmarks y rendimiento

La única métrica publicada en la información disponible es la divergencia KL frente a BF16:

| Métrica | Valor |
|---|---|
| KL media a BF16 (bfp4) | 0,374 |
| Posiciones evaluadas | 16.320 |
| Corpus de evaluación | WikiText-2 test (inglés) y Wikipedia coreana |
| Modos evaluados | Texto plano y plantilla de chat |
| Límite de KL media | 1,5 veces la referencia Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El resto de comparativas se remite a `BENCHMARKS.md`, no incluido en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de VRAM; el modelo está pensado para memoria DRAM de NPU Tenstorrent. El conjunto empaquetado `bfp4/` ocupa 23,299 GB, mientras que el repositorio completo son 79,6 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole.
- GPU consumer: no aplica como objetivo principal; la carga vía Transformers con `device_map="auto"` sugiere que puede ejecutarse en GPU, pero no se especifican requisitos de VRAM para ese modo.
- Opciones de despliegue: Transformers 5.22.2 o superior para el quickstart; `ttnn` (tt-metal) para ejecución nativa en Tensix; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. La model card menciona una referencia Q4_K_M como límite de calidad, pero no detalla qué modelo o implementación corresponde a esa referencia ni ofrece una tabla comparativa completa (remite a `BENCHMARKS.md`, no incluido).

## Limitaciones y advertencias

- La cuantización bfloat4_b introduce degradación medible: KL media de 0,374 frente a BF16, con un límite aceptado de 1,5 veces la referencia Q4_K_M.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño del modelo ni los requisitos de VRAM a partir de él.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas específicas más allá de la cobertura de evaluación (inglés y coreano).
- El modelo está optimizado para hardware Tenstorrent; su ejecución en GPU u otros aceleradores no es el objetivo declarado y puede no aprovechar el formato bfloat4_b.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `NOTICE` para conocer los cambios respecto al modelo base.
- El repositorio fue renombrado el 2026-11-27 desde `flint-Tenstorrent-Tensix-BFP4`; los archivos ahora residen en `bfp4/`, lo que puede afectar a rutas en scripts existentes.
- Requiere Transformers 5.22.2 o superior para el quickstart; versiones anteriores pueden no cargar correctamente los metadatos de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks (referenciado en la model card, no incluido): `BENCHMARKS.md` en el repositorio del modelo
