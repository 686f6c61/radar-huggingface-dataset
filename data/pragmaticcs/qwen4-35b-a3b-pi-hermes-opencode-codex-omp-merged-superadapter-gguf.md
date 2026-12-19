# pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF

## Resumen

`pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF` es un repositorio de adaptadores LoRA fusionados (formato GGUF, librería PEFT) construido sobre el modelo base `Qwen/Qwen4-35B-A3B`. Lo publica el usuario `pragmaticcs` y su propósito es combinar en un único adaptador los cinco LoRA especializados en *harnesses* de programación agéntica (Pi, Hermes Agent, Codex CLI, OpenCode y omp) procedentes de la colección `harness-hub`, de modo que no sea necesario intercambiar checkpoints según la herramienta.

El adaptador resultante actúa exclusivamente sobre las 40 matrices de proyección de atención completa (QSA) repartidas en 10 capas (`layers.{3, 7, 11, 15, 19, 23, 27, 31, 35, 39}.self_attn.{q_proj, k_proj, v_proj, o_proj}`), dejando intactos los expertos MoE, las capas de atención lineal Gated DeltaNet (GDN) y la torre de visión del modelo base. La fusión se realiza mediante proyección en espacio núcleo sin pérdida (SVD en `float64`) y un algoritmo de denoising denominado `SWUDI-A`, con variantes de rango 32, 64, 96, 128 y 160.

Es relevante porque propone un patrón de "super-adaptador" para modelos MoE híbridos con atención lineal, y porque el repositorio ofrece builds GGUF listos para `llama.cpp`, lo que facilita el despliegue local de un modelo de 35B totales con activación dispersa. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen4-35B-A3B: transformer híbrido con capas de atención completa (QSA) y capas de atención lineal Gated DeltaNet (GDN), más torre de visión y expertos MoE. El adaptador es un LoRA fusionado sobre las proyecciones QSA |
| Parametros totales | 35B en el modelo base (según el identificador `Qwen4-35B-A3B`); el adaptador no añade parámetros en inferencia tras la fusión |
| Parametros activos | A3B (aproximadamente 3B activos) en el modelo base, según el identificador |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (builds del repositorio); el adaptador se exporta en `float32` antes de la conversión |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio) y adaptadores PEFT/LoRA en `float32` (repositorio fuente) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer híbrido que alterna capas de atención completa (QSA) con capas de atención lineal Gated DeltaNet (GDN), e incorpora expertos MoE (35B totales, ~3B activos) y una torre de visión. Las cabezas de atención del modelo base tienen 16 query heads, 2 KV heads (`head_dim = 256`) y `attn_output_gate = true`, con un cuello de botella GQA de 8:1 en `k_proj` y `v_proj`. Las formas de las proyecciones objetivo son `q_proj: [8192, 2048]`, `k_proj: [512, 2048]`, `v_proj: [512, 2048]` y `o_proj: [2048, 4096]`.

Los cinco adaptadores de origen (`pi`, `hermes`, `codex`, `opencode`, `omp`) se entrenaron con rango `r = 32` y `alpha = 64` (escalado 2.0) sobre exactamente las mismas 40 matrices de proyección QSA. La fusión combina los cinco con peso `w = 1.0` cada uno: primero se escala simétricamente cada factor (`B̂ = √s·B`, `Â = √s·A`), después se concatenan los factores y se calculan SVD finas en `float64` reteniendo valores singulares por encima de `1e-12 × σ_max` para obtener bases ortonormales compartidas `Q_B` y `Q_A`, y finalmente se reconstruye el adaptador en el espacio núcleo. El rango máximo sin pérdida es `5 × 32 = 160`, y se exportan variantes `r32`, `r64`, `r96`, `r128` y `r160` (de ~26,3 MiB a ~131,3 MiB en `float32`), todas con `lora_alpha = r`, `use_rslora = false`, `use_dora = false` y `lora_dropout = 0.0`. No se detalla en la información disponible el dataset de entrenamiento de los adaptadores ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en el modelo base (capacidades específicas del base no detalladas en la información disponible).
- Programación agéntica: los adaptadores de origen están especializados en *harnesses* de coding (Pi, Hermes Agent, Codex CLI, OpenCode, omp), por lo que el adaptador fusionado está orientado a flujos de trabajo con herramientas de código.
- Soporte de tool calling y function calling: implícito en la orientación a *harnesses* agénticos, aunque no se documenta explícitamente en la model card.
- Razonamiento multi-paso y uso de agentes: los adaptadores de origen llevan el sufijo `xhigh-preview`, asociado a un modo de esfuerzo de razonamiento alto, según la nomenclatura del repositorio.
- Capacidades multilingües: no disponible.
- Capacidades de visión: el modelo base incluye torre de visión, pero el adaptador no la modifica; no se documenta si el adaptador preserva el uso de visión.
- Compatibilidad con `llama.cpp` mediante los builds GGUF publicados.

## Casos de uso

- Asistente de programación en terminal con Codex CLI: el adaptador incluye el LoRA entrenado para el *harness* Codex, de modo que el modelo puede mantener el formato de herramientas y el estilo de interacción de esa CLI sin cambiar de checkpoint.
- Agente autónomo con Hermes Agent: al integrar el adaptador de Hermes, el modelo puede ejecutar bucles de agente con llamadas a herramientas en el formato esperado por ese *harness*, útil para tareas de edición de repositorios y ejecución de comandos.
- Flujos de trabajo en OpenCode: el adaptador de OpenCode permite usar el modelo dentro de ese entorno de desarrollo asistido por IA con el protocolo de herramientas nativo.
- Automatización con Pi y omp: los adaptadores de Pi y omp cubren otros dos *harnesses* de coding, lo que permite un único checkpoint para pipelines que alternan entre herramientas.
- Despliegue local en `llama.cpp`: los builds GGUF permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo, útil para desarrollo offline o entornos con requisitos de privacidad.
- Evaluación de técnicas de fusión de LoRA: el repositorio documenta el algoritmo de proyección en espacio núcleo y las variantes de rango, lo que lo convierte en un caso de estudio reproducible para investigar *super-adapters* sobre modelos MoE híbridos.
- Servicio de generación de texto con API compatible con OpenAI: el modelo base y el adaptador pueden servirse mediante backends que soporten GGUF o PEFT, para tareas generales de generación y código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base `Qwen4-35B-A3B` (35B totales, ~3B activos) y de la cuantización GGUF elegida, que no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repo (0,8 GB) corresponde al adaptador y a los builds GGUF del adaptador, no a los pesos completos del modelo base.
- Opciones de despliegue: `llama.cpp` (los builds GGUF están orientados a `llamacpp`, según los tags) y PEFT/LoRA sobre el modelo base para el adaptador sin fusionar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pragmaticcs/Qwen4-35B-A3B-...-SuperAdapter-GGUF` (este) | 35B totales / ~3B activos (base) | no disponible | sin benchmarks publicados | apache-2.0 | GGUF y PEFT en Hugging Face |
| `harness-hub/Qwen3.8-27B-super-adapter` | 27B (base Qwen3.8) | no disponible | no disponible | no disponible | Hugging Face (citado como inspiración) |
| Adaptadores individuales de `harness-hub` para Qwen4-35B-A3B (pi, hermes, codex, opencode, omp) | 35B totales / ~3B activos (base) | no disponible | no disponible | no disponible | Hugging Face |
| `Qwen/Qwen4-35B-A3B` (modelo base) | 35B totales / ~3B activos | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; el adaptador no modifica los expertos MoE ni las capas GDN, por lo que el comportamiento del modelo base se mantiene en esas partes.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: el repositorio declara `apache-2.0`, pero la licencia del modelo base `Qwen/Qwen4-35B-A3B` no se detalla en la información disponible y debe verificarse antes de uso comercial.
- El adaptador solo afecta a 40 matrices de atención completa; no modifica los expertos MoE, las capas GDN ni la torre de visión, por lo que su efecto se limita al comportamiento de atención en las capas indicadas.
- Las variantes de rango (`r32` a `r160`) implican un compromiso entre tamaño y retención de capacidad; la card recomienda `r32` para compatibilidad con `--max-lora-rank 32` y `r160` para la fusión de rango completo sin compresión.
- El repositorio tiene 0 descargas y 0 likes, y los adaptadores de origen llevan el sufijo `xhigh-preview`, lo que sugiere un estado experimental o preliminar.
- El tamaño del repo (0,8 GB) no incluye los pesos completos del modelo base; es necesario descargar `Qwen/Qwen4-35B-A3B` por separado.
- No se documenta el dataset de entrenamiento de los adaptadores ni el proceso de alineación (RLHF/DPO).

## Enlaces

- Repositorio GGUF: https://huggingface.co/pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF
- Repositorio fuente del adaptador fusionado: https://huggingface.co/pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección de adaptadores de harness-hub: https://huggingface.co/collections/harness-hub/qwen4-35b-a3b-harness-adapters-6b16b6b92b3f8d00f457135a
- Adaptador Pi: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview
- Adaptador Hermes: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview
- Adaptador Codex: https://huggingface.co/harness-hub/Qwen4-35B-A3B-codex-adapted-xhigh-preview
- Adaptador OpenCode: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
- Adaptador omp: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted-xhigh-preview
- Referencia de super-adapter para Qwen3.8 27B: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Papers citados en los tags (arXiv): 2106.09685, 2509.17786, 2503.08099, 2606.07289, 2606.03723, 2412.00081, 2502.04959
