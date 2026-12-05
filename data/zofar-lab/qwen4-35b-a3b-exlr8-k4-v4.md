# ZOFAR-LAB/Qwen4-35B-A3B-EXLR8-K4-V4

## Resumen

Qwen4-35B-A3B-EXLR8-K4-V4 es una cuantización comunitaria del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por ZOFAR-LAB. Se trata de una versión comprimida a 4.00 bits por peso (bpw) mediante el formato de cuantización EXLR8 en su especificación v4, con variante de codebook `pmcgx` (trellis de pares de 20 bits). El modelo base es un transformer de mezcla de expertos (MoE) con capacidad image-text-to-text, desarrollado originalmente por el equipo Qwen.

La relevancia de esta ficha radica en que reduce el peso en GPU del modelo base a aproximadamente 20,38 GiB en modo texto (21,23 GiB con visión, sin contar PLE ni MTP), lo que permite desplegarlo en GPUs de consumo de 32 GiB como la RTX 5090. La calibración se ha realizado combinando corpus público general con 360 filas de trazas largas de agentes y tool calling (Open-SWE-Traces, GATC y Nemotron), lo que orienta la cuantización hacia distribuciones de activación típicas de sesiones agénticas.

El modelo conserva en BF16 nativo los pesos densos, el vocabulario (embed_tokens y lm_head), la torre de visión y el PLE de streaming de capa 1. La licencia es Apache-2.0, heredada del modelo base. Esta es una release de comunidad sin descargas ni valoraciones en el momento de redactar la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | 3B (aproximado, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXLR8 v4 `pmcgx` K4 (4.00 bpw) en pesos de expertos; BF16 nativo en densos, vocab, vision y PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | EXLR8 v4 (trellis quantized), compatible con `loader/exlr8.py`, `kindlingai/gr8` y `kindlingai/tessera` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas MoE, cada una con 256 expertos enrutados más un experto compartido. Esta release cuantiza los pesos de expertos a 4.00 bpw mediante trellis `pmcgx` (estado de par de 20 bits, 1.048.576 estados, 2 valores por estado, redondeo FP8 E4M3 dentro de la búsqueda Viterbi). Los pesos densos, el vocabulario, la torre de visión y el PLE de streaming de capa 1 (`g6ple-v1`, 38,15 GiB) se mantienen en BF16 nativo. La cabeza MTP se excluye deliberadamente para ahorrar VRAM.

La calibración emplea 962 filas de 2.048 tokens (aproximadamente 1,97M tokens) con el tokenizador y plantilla de chat nativos de Qwen4: 602 filas del corpus público `calib-2m-v1` y 360 filas de trazas largas de agente y tool calling (120 de Open-SWE-Traces, 120 de GATC, 120 de Nemotron). El solver combina Hessiano ponderado por enrutamiento, calibración de desplazamiento en `down_proj` con activaciones cuantizadas y refinamiento ALS en FP16 de las escalas laterales. Los 122.880 unidades de experto K4 en las 40 capas pasan la verificación de checksum `xxhash64` del loader upstream, con error relativo de reconstrucción round-trip entre 3,7e-7 y 6,6e-7.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text, heredado del modelo base Qwen4-35B-A3B.
- Razonamiento multi-paso con modo thinking (etiquetas think) según la model card.
- Tool calling y function calling, con calibración específica sobre trazas de tool calling.
- Capacidades agénticas en contextos largos multi-turno, orientadas por la calibración con Open-SWE-Traces, GATC y Nemotron.
- Procesamiento de imágenes junto a texto (pipeline image-text-to-text).
- Generación de código y trabajo con diffs de código, implícito en las trazas de agente de software incluidas en calibración.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de codificación agéntico: el modelo puede integrarse en flujos de trabajo tipo SWE-bench donde recibe repositorios, ejecuta tool calls y produce diffs de código. La calibración con Open-SWE-Traces y GATC está diseñada precisamente para alinear los expertos con estas distribuciones de activación.
- Automatización de atención al cliente con contexto largo: al conservar el contexto del modelo base y calibrarse sobre conversaciones multi-turno, es adecuado para sesiones de soporte con historial extenso e invocación de herramientas de consulta.
- Despliegue en estación de trabajo con GPU de consumo: con 20,38 GiB en modo texto, cabe en una RTX 5090 de 32 GiB, lo que permite ejecutar un MoE de 35B en local para prototipado y desarrollo.
- Análisis de documentos con imágenes: la torre de visión en BF16 permite procesar capturas, diagramas o formularios junto a texto en pipelines de extracción y resumen.
- Agentes de automatización de navegador o escritorio: la combinación de tool calling calibrado y razonamiento multi-paso encaja en bucles de agente que alternan observación, planificación y acción.
- Evaluación de cuantizaciones en investigación: la release publica métricas de divergencia KL frente a BF16 y frente a la cuantización oficial de Kindling AI, lo que la hace útil como referencia para estudiar el impacto de codebooks trellis de 20 bits frente a 16 bits.
- Servicio de inferencia con motores compatibles: al ajustarse a la especificación `exlr8-v4`, puede servirse con `kindlingai/gr8` o `kindlingai/tessera` en despliegues con TP=1 o TP=2.

## Benchmarks y rendimiento

Los datos disponibles son métricas de divergencia KL frente a los logits BF16 del modelo base, no benchmarks de tareas estándar.

| Split / metrica | Oficial `mul1 k4` | Esta release `pmcgx k4` | Delta |
|---|---:|---:|---:|
| Bitwidth efectivo de expertos | 4,00 bpw | 4,00 bpw | 0,00 bpw |
| Huella en GPU (texto / +visión, sin PLE/MTP) | ~20,4 GiB | 20,38 GiB / 21,23 GiB | ~0 GiB |
| WikiText-2, KL media (menor mejor) | 0,0430 | 0,0465 | +0,0035 (+8,14 % rel.) |
| WikiText-2, KL mediana | 0,01404 | 0,01544 | +0,00140 (+10,00 % rel.) |
| WikiText-2, acuerdo Top-1 (mayor mejor) | 92,15 % | 91,55 % | -0,60 pp |
| WikiText-2, PPL delta vs BF16 | +0,10 % | +0,35 % | +0,25 pp |
| heldout-asst, KL media | 0,0173 | 0,0204 | +0,0031 (+17,88 % rel.) |
| heldout-asst, acuerdo Top-1 | 96,17 % | 96,29 % | +0,12 pp |
| heldout-asst, KL mediana | no disponible | 0,00125 | no disponible |
| heldout-asst, acuerdo Top-5 | no disponible | 99,81 % | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en modo texto: 20,38 GiB (sin PLE ni MTP); con visión: 21,23 GiB.
- El PLE de streaming de capa 1 en BF16 ocupa 38,15 GiB adicionales en host, fuera de la VRAM de pesos.
- Cabe en GPUs de consumo de 32 GiB, como la RTX 5090, según indica la model card.
- GPUs profesionales recomendadas: A100 80 GB, H100 80 GB para despliegues con más margen de contexto y batch.
- Motores de despliegue compatibles: `kindlingai/gr8` y `kindlingai/tessera`, con soporte de TP=1 y TP=2 (`index-slices/`).
- El loader de referencia es `loader/exlr8.py` del repositorio `kindlingai/exlr8`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | BF16 nativo | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-exlr8-k2-k3-k4 (oficial Kindling AI) | 35B totales / 3B activos | no disponible | EXLR8 v4 multi-width (k2/k3/k4) | Apache-2.0 | Hugging Face |
| Esta release (pmcgx K4) | 35B totales / 3B activos | no disponible | EXLR8 v4 K4 standalone | Apache-2.0 | Hugging Face |

Frente a la versión oficial de Kindling AI, esta release usa un codebook `pmcgx` de 20 bits en lugar de `mul1` de 16 bits, calibración con trazas agénticas adicionales y excluye la cabeza MTP. El resultado es una KL media ligeramente superior en WikiText-2 (+8,14 % relativo) pero un acuerdo Top-1 superior en `heldout-asst` (+0,12 pp), lo que sugiere mejor alineación en dominios de asistente y tool calling.

## Limitaciones y advertencias

- La KL media en WikiText-2 es un 8,14 % superior a la cuantización oficial, con un aumento de perplejidad de +0,35 % frente a BF16; en `heldout-asst` la KL media sube un 17,88 % relativo frente a la oficial.
- La cabeza MTP está excluida, por lo que no se dispone de decodificación especulativa nativa; requiere un drafter externo como DFlash2 si se desea.
- El PLE de streaming añade 38,15 GiB en host, lo que condiciona el despliegue en entornos con poca RAM.
- Es una release de comunidad con 0 descargas y 0 valoraciones en el momento de redactar; no ha pasado por validación independiente más allá de los checksums del loader.
- No se han publicado benchmarks de tareas estándar, solo métricas de divergencia KL.
- Los idiomas soportados no están documentados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el formato EXLR8 y los motores de servicio asociados pertenecen a Kindling AI y deben verificarse sus condiciones de uso en producción.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen4-35B-A3B, no documentados en esta ficha.
- La longitud de contexto del modelo base no se especifica en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZOFAR-LAB/Qwen4-35B-A3B-EXLR8-K4-V4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización oficial de referencia: https://huggingface.co/kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4
- Repositorio EXLR8 (formato, spec, loader y writer): https://github.com/kindlingai/exlr8
- Motor de servicio gr8: https://github.com/kindlingai/gr8
- Linaje de cuantización trellis (ExLlamaV3): https://github.com/turboderp-org/exllamav3
