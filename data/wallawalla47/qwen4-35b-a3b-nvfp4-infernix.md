# wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-Infernix es un artefacto de inferencia empaquetado por wallawalla47 a partir de la cuantización NVFP4 de RadixArk (RadixArk/Qwen4-35B-A3B-NVFP4) del modelo multimodal Qwen4-35B-A3B de Qwen. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, empaquetado en un único fichero para el motor C++/CUDA Infernix, que permite ejecutarlo íntegramente en una sola RTX 5090 de 32 GB con todos los expertos enrutados residentes en VRAM.

La conversión es bit-exacta respecto a los pesos de RadixArk: el modelo de texto y el tower de visión no se modifican, y solo se recuantizan los drafters (MTP y DFlash2) que no alteran la salida de una petición individual. El artefacto incluye además un drafter MTP actualizado (2026-12-07), un drafter DFlash2 con cabeza de propuesta para decodificación especulativa, y una tabla n-gram de 34,5 GB en BF16 P12 para los per-layer embeddings (PLE) que se sirve como volumen separado.

Su relevancia radica en que demuestra inferencia de un MoE multimodal de 35B en GPU de consumo con decodificación especulativa (hasta 764-918 tok/s con DFlash2 en RTX 5090) y cuantización NVFP4 nativa para Blackwell, algo poco habitual en modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer con per-layer embeddings (PLE) y MTP |
| Parametros totales | 35B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (routed experts 4-bit `q4_g64_fp16`, proyecciones densas 8-bit `q8_g32_fp16`), INT8 KV, tablas n-gram en BF16 empaquetadas a 12 bits (P12) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propio del motor Infernix), más `.ngram` para la tabla PLE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos por token, e incluye un tower de visión para entrada image-text-to-text. Incorpora per-layer embeddings (PLE) que leen de una tabla n-gram de 160.003.584 filas, servida como volumen externo en bloques aleatorios de 4 KiB desde NVMe. También dispone de un módulo MTP (multi-token prediction) republished por Qwen el 2026-12-07 para acelerar la generación, y de un drafter DFlash2 de RadixArk con cabeza de propuesta para `--lm-head-draft`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO. La cuantización NVFP4 de RadixArk calibra los expertos enrutados; según el autor, esa calibración está entre un 0,7 % y un 2,5 % más cerca del modelo oficial de Qwen (en KL sobre las mismas rutas) que el checkpoint NVFP4 de NVIDIA, con la misma velocidad de decodificación plana. La conversión a formato Infernix es bit-exacta para el modelo principal y el tower de visión; solo los drafters se recuantizan.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `image-text-to-text`).
- Entrada multimodal de imagen y texto (tower de visión incluido en el artefacto).
- Razonamiento y matemáticas (el autor evalúa con problemas verbales y ecuaciones cuadráticas).
- Generación de código (Python, según los prompts de medición del autor).
- Decodificación especulativa con dos drafters: MTP (`--spec mtp`) y DFlash2 con cabeza de propuesta (`--spec auto`).
- Soporte de cuantización NVFP4 nativa para GPU Blackwell.
- Loop adapter opcional (Looped Qwen4-35B-A3B, de Jason Titus, licencia MIT) para ejecución en bucle.
- Sidecar opcional de refusal-cut (ablation/refusal-cut-v1-qwen4-35b-a3b).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- **Inferencia local en GPU de consumo**: ejecutar un MoE multimodal de 35B en una RTX 5090 (32 GB) con todos los expertos en VRAM, útil para prototipado y despliegue en estaciones de trabajo sin clúster.
- **Generación de código asistida en local**: el modelo responde a prompts de Python con decodificación especulativa (405-481 tok/s con MTP, 764-918 tok/s con DFlash2 en RTX 5090), adecuado para autocompletado y generación interactiva sin depender de la nube.
- **Resolución de problemas matemáticos**: el autor mide con problemas verbales y ecuaciones cuadráticas; el modelo sirve para asistencia paso a paso en tareas cuantitativas.
- **Análisis de imágenes con texto**: al incluir tower de visión y pipeline image-text-to-text, puede describir, resumir o responder preguntas sobre imágenes en flujos conversacionales.
- **Investigación sobre cuantización NVFP4 y decodificación especulativa**: el artefacto y su informe de conversión (`conversion.json`) permiten reproducir y comparar calibraciones (RadixArk vs. NVIDIA) y drafters (MTP vs. DFlash2).
- **Despliegue de chat conversacional con contexto gestionado por el motor**: el formato `.infernix` y la tabla n-gram externa permiten servir conversaciones multi-turno con el motor Infernix, aunque la longitud de contexto no está documentada.
- **Evaluación de calidad de cuantización**: la perplexity reportada (4,7177-4,7195 con KV BF16) permite comparar artefactos NVFP4 y FP8 en tareas de modelado de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de velocidad y calidad de cuantización:

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion plana | 213 tok/s | RTX 5090, KV INT8, artefacto NVFP4-Infernix |
| Decodificacion con MTP (`--spec mtp --draft-tokens auto`) | 405-481 tok/s | RTX 5090, greedy, 512 tokens, KV INT8, 3 prompts |
| Tokens aceptados por ronda (MTP) | 3,19-4,73 | mismas condiciones |
| Decodificacion con DFlash2 (`--spec auto`) | 764-918 tok/s | mismas condiciones |
| Perplejidad | 4,7177-4,7195 | KV BF16 |
| KL frente al modelo oficial | 0,7-2,5 % menor que NVIDIA NVFP4 | mismas rutas, calibracion RadixArk |
| Comparativa Dense8 | 272 tok/s plano, 977-979 tok/s drafted | artefacto Dense8 vs. 213 / 835-853 de este |

## Requisitos de hardware

- **VRAM estimada**: el artefacto principal ocupa 25.975.725.312 bytes (~24,2 GiB) y la tabla n-gram P12 ocupa 34.493.411.328 bytes (~32,1 GiB) en disco/NVMe; el modelo cabe en 32 GB de VRAM con expertos residentes según el autor.
- **GPU recomendadas**: RTX 5090 (32 GB), por soporte NVFP4/Blackwell; no se documentan otras GPU.
- **Consumer GPU**: sí, en RTX 5090; no se indica compatibilidad con GPU anteriores a Blackwell.
- **Almacenamiento**: se recomienda NVMe para el volumen n-gram (`--ngram-volume`), leído en bloques aleatorios de 4 KiB.
- **Despliegue**: motor Infernix (C++/CUDA, repositorio GitHub Wallawalla47/Infernix, commit `d592f0fab` o posterior; el loop adapter requiere `7faa18ab7`). No hay release de Windows que lo ejecute; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 213 tok/s planos, 405-481 tok/s con MTP y 764-918 tok/s con DFlash2 en RTX 5090 (greedy, 512 tokens, KV INT8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Infernix (este) | 35B totales / 3B activos | no disponible | 213 tok/s plano; 405-481 MTP; 764-918 DFlash2 (RTX 5090) | Apache 2.0 | Hugging Face, formato Infernix |
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix | 35B / 3B | no disponible | 272 tok/s plano; 977-979 tok/s drafted; PPL 4,7177 | Apache 2.0 | Hugging Face, formato Infernix |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix | 35B / 3B | no disponible | no disponible (calibración NVIDIA) | Apache 2.0 | Hugging Face, formato Infernix |
| Qwen4-35B-A3B-FP8-Infernix | 35B / 3B | no disponible | no disponible | Apache 2.0 | Hugging Face, formato Infernix |

La comparativa se limita a artefactos del mismo modelo base y autor; no se dispone de datos de benchmarks frente a modelos de otras familias.

## Limitaciones y advertencias

- **Artefacto de hobby**: el propio autor advierte que el artefacto, la receta de conversión, el motor y la model card se hicieron con ayuda de IA y probablemente no estén completos ni sean exactos.
- **Dependencia de motor propietario**: requiere Infernix compilado desde `main` (commit `d592f0fab` o posterior); builds antiguos lo rechazan y no hay release de Windows.
- **Sin benchmarks estándar**: no hay datos de MMLU, HumanEval, GSM8K ni similares; la evaluación se limita a velocidad, perplejidad y KL.
- **Contexto e idiomas no documentados**: no se especifica longitud de contexto ni idiomas soportados.
- **Alucinación y sesgos**: no se documentan análisis de sesgos ni tasas de alucinación; el riesgo es el habitual en modelos generativos sin evaluación publicada.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base y la calibración de RadixArk pueden tener condiciones adicionales no detalladas aquí.
- **Tabla n-gram externa**: el modelo no funciona sin el volumen `.ngram` (32,1 GiB) y se recomienda NVMe; el rendimiento puede degradarse en discos lentos.
- **Sidecar de refusal-cut**: es una ablación opcional que modifica el comportamiento de rechazo; debe evaluarse antes de usarla en producción.
- **Reproducibilidad**: el artefacto se actualizó el 2026-12-07 con el nuevo drafter MTP; descargas anteriores deben repetirse para obtener el drafter actualizado (`artifact_id` `a02b496189da4e44b921954583789f6b`).

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Modelo base (cuantización RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Infernix (GitHub): https://github.com/Wallawalla47/Infernix
- Alternativa Dense8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Alternativa NVIDIA NVFP4: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix
- Alternativa FP8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
