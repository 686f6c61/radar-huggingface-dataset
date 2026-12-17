# Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-8B-Tenstorrent-Tensix-BFP4 es una exportación cuantizada en bloque de punto flotante (block-floating-point, BFP) de Qwen/Qwen3-8B, empaquetada en tiles (tile-packed) para las NPU Tensix de Tenstorrent. La publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y requiere el runtime tensix-runner (commit `e4361257` o posterior) para su ejecución en hardware Blackhole y Wormhole.

El modelo base Qwen3-8B es un transformer causal denso de 8.200 millones de parámetros (6.950 millones sin embeddings), 36 capas y atención con GQA (32 cabezas de query, 8 de key/value), con 32.768 tokens de contexto nativo ampliables a 131.072 mediante YaRN. La exportación ofrece dos carpetas: `bfp4-packed/` (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`; 7,164 GB, KL medio 0,0342) y `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en `bf16`; 9,881 GB, KL medio 0,0010).

Su relevancia radica en que habilita la inferencia de un LLM de 8B en aceleradores Tenstorrent con cuantización nativa de tiles, con benchmarks medidos en Blackhole p300c (hasta 109,79 tok/s en decoding con TP2 y 7.859 tok/s en prefill con TP4), licencia Apache 2.0 y un coste energético declarado de 1,109 J/token en configuración de un chip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), cuantizado en bloque de punto flotante con tiles Tensix |
| Parametros totales | 8,2B (6,95B sin embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativa; 131.072 con YaRN |
| Tipos de cuantizacion | `bfloat4_b`, `bfloat8_b` (block floating point en tiles); resto en `bf16` |
| Idiomas soportados | no disponible en la ficha; el modelo base Qwen3 declara soporte de más de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); descomprimibles a `bf16` para Transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-8B: 36 capas, GQA con 32 cabezas de query y 8 de key/value, y 8,2B parámetros totales. Sobre esa base, Xylolabs aplica una cuantización block-floating-point con empaquetado en tiles Tensix, donde el MLP usa `bfloat4_b` y la atención `bfloat8_b` en la variante `bfp4-packed/`, o ambas en `bfloat8_b` en `bfp8-packed/`, manteniendo el resto de tensores en `bf16`. Los pesos se almacenan en safetensors con disposición de tiles específica para `ttnn`/`tt-metal` y se pueden desempaquetar a `bf16` con `python -m tensix_bfp.packed unpack` del repositorio tensix-bfp-gptq.

Los datos de entrenamiento del modelo base incluyen pretraining y post-training (según la model card de Qwen3), con soporte de conmutación entre modo de razonamiento y modo directo mediante etiquetas think dentro de un único modelo, además de alineación de preferencias humanas. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El proceso de cuantización reporta un KL medio de 0,0342 para `bfp4-packed/` y de 0,0010 para `bfp8-packed/`, medido sobre 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia coreana).

## Capacidades

- Generación de texto en modo de razonamiento y modo directo, con conmutación mediante etiquetas think en un mismo modelo.
- Razonamiento lógico, matemáticas y generación de código, con mejoras declaradas frente a QwQ (en modo razonamiento) y Qwen2.5 instruct (en modo directo).
- Capacidades de agente e integración con herramientas externas en ambos modos, con rendimiento destacado entre modelos abiertos en tareas agénticas complejas.
- Soporte de tool calling / function calling.
- Multilingüe: más de 100 idiomas y dialectos con instrucciones y traducción, según la model card de Qwen3.
- Alineación de preferencias orientada a escritura creativa, role-playing y diálogos multi-turno.
- Ejecución en NPU Tensix (Blackhole y Wormhole) mediante tensix-runner, con paridad greedy 32/32 verificada en 1 chip y TP2.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: desplegar Qwen3-8B en Blackhole p300c con `bfp4-packed/` para obtener 68,86 tok/s en decoding y 3.864 tok/s en prefill con un solo chip y 80,8 W de consumo.
- Servicio de chat multi-turno con contexto largo: aprovechar los 32.768 tokens nativos (o 131.072 con YaRN) para conversaciones extensas con historial y documentos adjuntos.
- Escalado horizontal con tensor parallelism: usar TP2 (109,79 tok/s en decoding) o TP4 (7.859 tok/s en prefill) para servir a varios usuarios concurrentes en un TT-QuietBox 2.
- Asistentes de programación y revisión de código: el modo razonamiento y el soporte de tool calling permiten integrar el modelo en pipelines de CI/CD para generar parches y ejecutar pruebas.
- Razonamiento matemático y análisis de problemas: activar el modo razonamiento mediante etiquetas think para tareas de varios pasos con verificación intermedia.
- Atención al cliente automatizada: con 32.768 tokens de contexto y alineación para diálogos multi-turno, gestionar conversaciones con historial y base de conocimiento.
- Traducción y atención multilingüe: el modelo base cubre más de 100 idiomas, útil para soporte y localización en entornos con varios idiomas.
- Despliegue en entornos con restricciones energéticas: el consumo medido de 80,8 W por chip (1,109 J/token) lo hace adecuado para instalaciones con presupuesto térmico limitado.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decoding plano, kernels trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.864 | 68,86 | 60,61 | 80,8 | 1,109 |
| `bfp4-packed/` | 2 (TP2) | 5.554 | 109,79 | 94,84 | 147,9 | 1,266 |
| `bfp4-packed/` | 4 (TP4) | 7.859 | 86,46 | 93,51 | 207,8 | 2,106 |
| `bfp8-packed/` | 1 | 3.594 | 53,64 | 48,27 | 81,9 | 1,503 |

Calidad de cuantización (KL medio sobre 16.240 posiciones en inglés y coreano):

| Carpeta | Tamaño (GB) | Mean KL |
|---|---:|---:|
| `bfp4-packed/` | 7,164 | 0,0342 |
| `bfp8-packed/` | 9,881 | 0,0010 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta exportación cuantizada.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (Blackhole p300c y Wormhole); no está pensado para GPU convencionales.
- Tamaño en disco: 7,164 GB para `bfp4-packed/` y 9,881 GB para `bfp8-packed/` (tamaño total del repositorio: 14,5 GB).
- Configuraciones probadas: 1 chip, 2 chips (TP2) y 4 chips (TP4) en TT-QuietBox 2.
- Runtime: tensix-runner `e4361257` o posterior, con `ttnn` 0.83.0 para los benchmarks publicados.
- Despliegue: `hf download` para descargar la carpeta y `tensix-runner run` para ejecutar; para Transformers, desempaquetar a `bf16` con `python -m tensix_bfp.packed unpack`.
- Rendimiento: hasta 109,79 tok/s en decoding (TP2) y 7.859 tok/s en prefill (TP4); paridad greedy 32/32 en 1 chip y TP2.
- VRAM estimada para GPU: no disponible (modelo orientado a NPU Tensix).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4 | 8,2B | 32.768 (131.072 con YaRN) | BFP4/BFP8 en tiles Tensix | Apache 2.0 | Hugging Face, 78 descargas |
| Qwen/Qwen3-8B | 8,2B | 32.768 (131.072 con YaRN) | bf16 | Apache 2.0 | Hugging Face (modelo base) |
| Exportación `bfp8-packed/` del mismo repo | 8,2B | 32.768 (131.072 con YaRN) | BFP8 en atención y MLP | Apache 2.0 | Hugging Face, 9,881 GB |

No se dispone de datos de benchmarks comparativos con otros modelos cuantizados de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Atada al hardware y runtime de Tenstorrent: requiere tensix-runner `e4361257` o posterior y `ttnn`; no ejecuta directamente en GPU ni en llama.cpp/Ollama sin desempaquetar a `bf16`.
- La cuantización `bfp4-packed/` introduce una pérdida medible (KL medio 0,0342 frente a 0,0010 de `bfp8-packed/`), relevante en tareas sensibles a precisión.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) para esta exportación; la evaluación se limita a KL y throughput.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en la model card.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- La model card no detalla los idiomas soportados por la exportación; el soporte multilingüe se hereda del modelo base.
- Licencia Apache 2.0 con cambios listados en `NOTICE`; el proyecto es comunitario e independiente, sin afiliación ni respaldo de Tenstorrent Inc.
- Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.; su uso en la ficha no implica patrocinio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Paper de referencia block-floating-point: https://arxiv.org/abs/2309.00071
- Paper de referencia Qwen3: https://arxiv.org/abs/2505.09388
