# Soulfate24/LFM3-VL-2B-DSpark-Paretrix-GGUF

## Resumen

LFM3-VL-2B-DSpark-Paretrix-GGUF es una colección de cuantizaciones GGUF experimentales del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario Soulfate24 dentro de su suite Paretrix. El modelo base es un modelo híbrido de 2B parámetros (1.728.801.600 pesos efectivos según metadatos del Hub) orientado a dispositivos edge y a tareas de conversación e image-text-to-text. Esta versión redistribuye los bits de cuantización según mediciones de activaciones, en lugar de aplicar un único esquema uniforme, y añade borradores de decodificación especulativa DSpark para acelerar la inferencia.

La publicación es relevante porque ofrece escalones de cuantización (desde Q8_0 de 1761 MiB hasta Femto-21pc de 738 MiB) con métricas explícitas de perplejidad, divergencia KLD y aceptación top-p frente a los logits BF16, lo que permite a desarrolladores elegir un punto de la frontera de Pareto entre tamaño y fidelidad. Incluye además dos borradores DSpark (oficial y Lite de 142 MiB) que, según las mediciones del autor, multiplican la velocidad de generación entre ×1,20 y ×1,79 en una RTX 4060 de 8 GB con KV en q5_1.

Se distribuye con licencia lfm1.0 (etiqueta `other` en el Hub), soporta 16 idiomas (entre ellos español) y su pipeline declarado es image-text-to-text, con integración específica para llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Liquid/LFM3 (tags: liquid, lfm3), con componente de visión; no se detallan capas ni mecanismo de atención en la información disponible |
| Parámetros totales | 1.728.801.600 (metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (las mediciones de decodificación especulativa usan un prefijo de 16.000 tokens, `-c 16384`, y el borrador Lite usa un vocabulario de 32.768 tokens) |
| Tipos de cuantización | GGUF Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc; además stock Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, hi, ru, pl, vi, th, id (16) |
| Licencia | lfm1.0 (etiqueta `other` en el Hub) |
| Formato de pesos | GGUF (también `dspark-lite32K-BF16.gguf` en BF16 como fuente del borrador) |
| Tamaño del repositorio | 19,8 GB |
| Pipeline | image-text-to-text |
| Librería | transformers (con `custom_code`), llama.cpp |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-VL-2B pertenece a la familia LFM3 de LiquidAI (marcada con los tags `liquid` y `lfm3`) y combina capacidades de texto y visión bajo un pipeline image-text-to-text. La información disponible no detalla el número de capas, el tipo concreto de atención ni la composición del dataset de preentrenamiento del modelo base. Sí se indica que existe un módulo específico denominado DSpark, que actúa como borrador de decodificación especulativa, y una variante Lite entrenada sobre las propias respuestas del modelo a prompts de texto, con una readout sobre los 32.768 tokens más frecuentes (`d2t`).

La innovación técnica central de esta publicación es la suite Paretrix: una cuantización consciente de activaciones en la que cada clase de tensor se mueve individualmente a cada tipo de cuantización y se mide frente a los logits BF16; a continuación, un problema de mochila exacto (knapsack) planifica cada escalón y un duelo en el régimen de veredicto decide si el plan sustituye al campeón. El autor declara 33 dominaciones estrictas de Pareto. Los borradores DSpark cuantizados permiten decodificación especulativa con `--spec-type draft-dspark` en llama.cpp, y el borrador Lite fue entrenado por un script (`16_dspark-generator.py`) partiendo del draft Lite de LFM3-1.7B.

## Capacidades

- Generación de texto y conversación multi-turno, marcada explícitamente con el tag `conversational`.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text, tag `vision`).
- Decodificación especulativa mediante borradores DSpark, con soporte en llama.cpp (`--spec-type draft-dspark`).
- Multilingüismo en 16 idiomas, incluido el español.
- Pensado para despliegue en dispositivos edge (tag `edge`) con modelos de ~2B parámetros.
- Cuantización híbrida orientada a Pareto, con distintos equilibrios tamaño/fidelidad.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Asistentes conversacionales en edge: el modelo puede ejecutarse en tarjetas de 8 GB o menos gracias a sus escalones de cuantización (desde 738 MiB hasta 1761 MiB), lo que permite integrarlo en aplicaciones locales sin depender de la nube.
- Descripción y respuesta a preguntas sobre imágenes en entornos con recursos limitados: el pipeline image-text-to-text y el tamaño de 2B lo hacen adecuado para tareas de captions, OCR asistido o consultas visuales en dispositivos embebidos.
- Aceleración de inferencia en llama.cpp: combinando Compact-33pc o Quality-36pc con los borradores DSpark se obtienen multiplicadores medidos de ×1,20 a ×1,79 en una RTX 4060 8 GB, útil para demos interactivas de baja latencia.
- Evaluación de estrategias de cuantización: investigadores pueden usar los escalones Paretrix y las métricas KLD/top-p publicadas para comparar cuantización híbrida consciente de activaciones frente a cuantización uniforme estándar.
- Aplicaciones multilingües de traducción o atención al cliente en español, francés, alemán, árabe, chino, hindi y otros idiomas soportados por el modelo base.
- Búsqueda de configuraciones de compromiso: la tabla de escalones con PPL, KLD y aceptación top-p permite seleccionar el tamaño mínimo que mantiene la fidelidad requerida (por ejemplo, Nano-27pc con KLD 0,0879 frente a IQ4_XS-imx con 0,1524).

## Benchmarks y rendimiento

El autor publica la tabla de calidad por escalón de cuantización, con perplejidad (PPL), diferencia respecto a la referencia (ΔPPL), divergencia KLD y aceptación top-p. Los valores marcados con † indican que la perplejidad medida es inferior a la del Q8_0 de referencia.

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 72,5538† | −0,2753 | 0,0023 | 1,01 % | 97,6 % |
| Fidelity-48pc | 1586 | 72,3604† | −0,4688 | 0,0037 | 1,24 % | 96,8 % |
| Precision-42pc | 1397 | 72,7719† | −0,0572 | 0,0067 | 1,70 % | 95,6 % |
| Q6_K-imx (stock) | 1362 | 71,6176† | −1,2116 | 0,0105 | 2,06 % | 94,9 % |
| Quality-36pc | 1210 | 72,6525† | −0,1766 | 0,0174 | 2,70 % | 93,2 % |
| Q5_K_M-imx (stock) | 1200 | 74,2463 | +1,4172 | 0,0292 | 3,58 % | 91,7 % |
| Compact-33pc (recomendado) | 1116 | 70,1715† | −2,6577 | 0,0304 | 3,67 % | 91,4 % |
| Mini-30pc | 1021 | 71,9673† | −0,8619 | 0,0559 | 4,86 % | 88,4 % |
| IQ4_XS-imx (stock) | 957 | 81,4097 | +8,5806 | 0,1524 | 7,95 % | 82,0 % |
| Nano-27pc | 927 | 68,1664† | −4,6627 | 0,0879 | 6,24 % | 85,4 % |
| Pico-24pc | 832 | 69,7715† | −3,0576 | 0,1687 | 8,71 % | 80,3 % |
| IQ3_M-imx (stock) | 829 | 77,6518 | +4,8226 | 0,2685 | 10,71 % | 75,6 % |
| Femto-21pc | 738 | 68,7865† | −4,0426 | 0,2755 | 10,74 % | 74,3 % |

La estrella (⭐) indica el escalón recomendado: entre los que tienen KLD inferior a 0,045, el de top-p más cercano a 91,5 %.

Rendimiento en decodificación especulativa (medido con Quality-36pc como objetivo, KV q8_0 del borrador, llama.cpp build 13415, prefijo de 16.000 tokens, `--spec-draft-n-max 5`, RTX 4060 8 GB, prompts de texto):

| Objetivo | Borrador | Tamaño | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| LFM3-VL-2B Quality-36pc | Oficial DSpark | 223 MiB | 167,9 t/s · ×1,20 | 158,0 t/s · ×1,58 |
| LFM3-VL-2B Quality-36pc | dspark-lite32K | 142 MiB | 210,3 t/s · ×1,50 | 191,7 t/s · ×1,79 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del escalón elegido, entre 738 MiB (Femto-21pc) y 1761 MiB (Q8_0) para los pesos, más la caché KV; con un prefijo de 16.000 tokens y KV en q8_0 o q5_1 se midió funcionamiento fluido en una GPU de 8 GB.
- GPU recomendadas: RTX 4060 8 GB (configuración de referencia de las mediciones), GPUs consumer con 8 GB o más; para contextos extensos o lotes grandes se recomienda más VRAM (A100, H100, RTX 4090).
- Cabe en GPU consumer: sí, todos los escalones caben en tarjetas de 8 GB, incluido Q8_0 si se deja margen para la caché KV.
- Opciones de despliegue: llama.cpp (build 13415 para decodificación especulativa DSpark; el README también cita build 12420 en los badges de la suite), `llama-server` con `--spec-type draft-dspark --spec-draft-n-max 5`; soporte en `transformers` con `custom_code` para el modelo base; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput medidos: 167,9 t/s con borrador oficial y KV q8_0, 191,7 t/s con borrador Lite y KV q5_1 (×1,79 sobre el objetivo sin borrador) en RTX 4060 8 GB con prefijo de 16.000 tokens.

## Comparativa con modelos similares

| Alternativa | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B (base, BF16) | 1,73B | no disponible | BF16 | lfm1.0 | Hugging Face (LiquidAI) |
| LFM3-VL-2B-DSpark (borrador oficial) | no disponible | n/a | BF16 / GGUF Paretrix-Balanced (223 MiB) | lfm1.0 | Hugging Face (LiquidAI) |
| dspark-lite32K | no disponible | n/a | GGUF Paretrix-Balanced (142 MiB) y BF16 | lfm1.0 | incluido en este repositorio |
| Q8_0 / Q6_K-imx / IQ4_XS-imx / IQ3_M-imx stock | 1,73B | n/a | GGUF uniforme | lfm1.0 | incluidos en este repositorio |

No se dispone de datos sobre otros modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia lfm1.0 (etiqueta `other` en el Hub): es necesario revisar el archivo LICENSE del repositorio para confirmar las condiciones de uso comercial antes de desplegar en producción.
- El autor indica que `dspark-lite32K` fue entrenado sobre las propias respuestas del modelo a prompts de texto, por lo que su comportamiento en dominios visuales o fuera de ese distribución puede no estar validado.
- Las mediciones de decodificación especulativa se hicieron únicamente sobre prompts de texto; el impacto del borrador en tareas con imagen no está documentado.
- Los escalones más pequeños (Femto-21pc, Pico-24pc, Nano-27pc) muestran KLD de 0,0879 a 0,2755 y top-p de 74,3 % a 85,4 %, lo que implica degradación de la fidelidad de los logits respecto a BF16.
- La cuantización consciente de activaciones se validó en régimen de veredicto de contexto 4096×3; su comportamiento con contextos mucho más largos no está documentado.
- El repositorio es de un tercero (Soulfate24) y no de LiquidAI, aunque se declara como cuantización del modelo oficial; se recomienda fijar revisión y verificar checksums.
- Riesgo de alucinación y sesgos propios del modelo base: no se documentan evaluaciones de seguridad, sesgos ni tasas de alucinación en la información disponible.
- La etiqueta `custom_code` en `transformers` implica que la carga requiere `trust_remote_code`; auditar el código antes de ejecutarlo.
- El pipeline cubre tareas de imagen y texto; no se documentan soportes de audio, tool calling ni modo de razonamiento explícito.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/LFM3-VL-2B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Borrador DSpark oficial: https://huggingface.co/LiquidAI/LFM3-VL-2B-DSpark
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
