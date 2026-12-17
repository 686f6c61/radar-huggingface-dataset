# Soulfate24/LFM3-Omni-2B-Paretrix-GGUF

## Resumen

LFM3-Omni-2B-Paretrix-GGUF es una coleccion de cuantizaciones GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario Soulfate24 bajo el paraguas de su suite de cuantizacion Paretrix. El modelo base es un modelo "any-to-any" de LiquidAI con unos 1.728 millones de parametros que combina capacidades de texto, vision y audio, incluyendo speech-to-speech, y esta disenado para despliegue en el borde (edge). El repositorio incluye ademas un borrador de decodificacion especulativa (DSpark Lite, 142 MiB) entrenado sobre las propias respuestas del modelo.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de una optimizacion de inferencia: Paretrix aplica cuantizacion hibrida guiada por activaciones con un enfoque de Pareto, midiendo el impacto de mover cada clase de tensor a cada tipo de cuantizacion y planificando cada "rung" mediante un problema de mochila exacto. El resultado es una escalera de variantes (desde Q8_0 hasta Femto-21pc) con metricas de perplejidad, KLD y top-p publicadas, lo que permite elegir el compromiso tamano/calidad de forma empirica.

El modelo soporta 23 idiomas (incluido el espanol) y se distribuye bajo licencia lfm1.0, con pesos en formato GGUF listos para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-Omni-2B, familia "liquid"; detalles de arquitectura no especificados en la informacion) |
| Parametros totales | 1.728.801.600 (aprox. 1,73 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible para el modelo base; el borrador DSpark se entrena con ventana de 32.768 tokens y las pruebas usan prefijo de 16.000 tokens |
| Tipos de cuantizacion | Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Quality-36pc, Q5_K_M-imx, Compact-33pc, Mini-30pc, IQ4_XS-imx, Nano-27pc, Pico-24pc, IQ3_M-imx, Femto-21pc (cuantizacion hibrida Paretrix e imatrix) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr (23 idiomas) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (compatible con llama.cpp); el modelo base usa safetensors/transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base LFM3-Omni-2B en la informacion proporcionada: la model card de esta ficha se centra en el proceso de cuantizacion y no describe el backbone (transformer, hibrido, SSM, etc.), los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO. Lo que si se indica es que el modelo es de tipo "any-to-any" con soporte de audio, vision y speech-to-speech, orientado a inferencia en el borde.

La innovacion tecnica destacable de este repositorio es el proceso Paretrix: alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), cada clase de tensor se mueve de forma aislada a cada tipo de cuantizacion y se mide frente a los logits en BF16; un problema de mochila exacto planifica cada rung a partir de esas celdas y un duelo en el regimen de veredicto (contexto 4096x8) decide si el plan sustituye al campeon. Ademas, se incluye un borrador DSpark Lite (`dspark-lite32K-Paretrix-Balanced.gguf`, 142 MiB) entrenado a partir del borrador Lite de LFM3-1.7B sobre las respuestas del propio modelo a prompts de texto, con una tabla de readout (`d2t`) sobre los 32.768 tokens mas frecuentes.

## Capacidades

- Generacion de texto multimodal "any-to-any": entrada y salida que pueden combinar texto, audio y vision.
- Speech-to-speech: el pipeline declarado es any-to-any, con soporte explicito de audio y conversacion por voz.
- Vision: el tag "vision" indica capacidad de procesar imagenes.
- Conversacion multi-turno orientada a despliegue en el borde ("edge", "conversational").
- Multilingue: 23 idiomas, incluido el espanol.
- Decodificacion especulativa: compatible con el borrador DSpark Lite mediante llama-server (`--spec-type draft-dspark`), con aceleraciones medidas de x1,65 (KV q8_0) y x1,81 (KV q5_1).
- Inferencia via llama.cpp con plantilla de chat.
- No se documenta en la informacion disponible soporte de tool calling, function calling, modo de razonamiento explicito ni capacidades de agentes.

## Casos de uso

- Asistente de voz en dispositivo: el modelo puede gestionar conversaciones speech-to-speech en el borde; con variantes como Mini-30pc (1021 MiB) o Compact-33pc (1114 MiB) cabe en GPU de consumo y mantiene un KLD bajo (0,0222 y 0,0136 respectivamente), lo que lo hace adecuado para asistentes locales sin conexion.
- Atencion al cliente multilingue: con 23 idiomas y capacidad conversacional, puede atender consultas en espanol, ingles, arabe, chino, etc., en despliegues con recursos limitados.
- Analisis de imagenes en el borde: el tag de vision permite clasificar o describir imagenes en aplicaciones locales (por ejemplo, asistencia a personas con discapacidad visual) usando la variante Q8_0 o Fidelity-48pc si la precision es critica.
- Transcripcion y respuesta por voz en tiempo real: combinando el modelo con el borrador DSpark Lite se obtienen tasas de 218-239 t/s en una RTX 4060 de 8 GB, suficiente para interaccion conversacional de baja latencia.
- Prototipado de pipelines any-to-any: la escalera de cuantizaciones permite empezar con Femto-21pc (738 MiB) para pruebas rapidas en CPU y subir a Precision-42pc (1397 MiB) cuando se valida la calidad.
- Despliegue en dispositivos con memoria restringida: variantes como Pico-24pc (833 MiB) o Nano-27pc (927 MiB) permiten ejecutar el modelo en hardware con menos de 1 GB de pesos, a costa de un KLD de 0,0390-0,0704.
- Evaluacion comparativa de cuantizaciones: el repositorio publica PPL, KLD, RMS delta-p y top-p por variante, lo que sirve como caso de estudio para investigadores que quieran medir el impacto de la cuantizacion hibrida.

## Benchmarks y rendimiento

La model card publica metricas de calidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval). La tabla siguiente reproduce los datos disponibles:

| Variante | MiB | PPL | Delta PPL | KLD | RMS delta-p | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 12,8832 | +0,0242 | 0,0011 | 0,85% | 98,2% |
| Fidelity-48pc | 1594 | 12,8958 | +0,0368 | 0,0016 | 1,02% | 98,0% |
| Precision-42pc | 1397 | 12,8698 | +0,0108 | 0,0030 | 1,45% | 97,1% |
| Q6_K-imx (stock) | 1362 | 12,8545 | -0,0045 | 0,0035 | 1,55% | 96,9% |
| Quality-36pc | 1210 | 12,8885 | +0,0295 | 0,0073 | 2,23% | 95,7% |
| Q5_K_M-imx (stock) | 1200 | 12,8725 | +0,0135 | 0,0086 | 2,40% | 95,1% |
| Compact-33pc | 1114 | 12,9163 | +0,0573 | 0,0136 | 3,09% | 93,8% |
| Mini-30pc (recomendada) | 1021 | 13,1005 | +0,2416 | 0,0222 | 3,99% | 92,0% |
| IQ4_XS-imx (stock) | 957 | 13,1991 | +0,3402 | 0,0413 | 5,46% | 90,1% |
| Nano-27pc | 927 | 13,2491 | +0,3902 | 0,0390 | 5,33% | 89,4% |
| Pico-24pc | 833 | 13,3307 | +0,4717 | 0,0704 | 7,10% | 86,7% |
| IQ3_M-imx (stock) | 829 | 13,2256 | +0,3667 | 0,1004 | 8,40% | 84,5% |
| Femto-21pc | 738 | 13,5855 | +0,7265 | 0,1442 | 10,03% | 81,3% |

La estrella (recomendada) se asigna, entre los rungs con KLD inferior a 0,045, al que tiene un top-p mas cercano al 91,5%. La regla de seleccion corresponde a Paretrix 3.4.0 y en la tabla aparece marcada Mini-30pc, aunque el texto de la seccion DSpark menciona que el borrador se midio contra Compact-33pc, la recomendada de la version 3.3.

Rendimiento de decodificacion especulativa (objetivo Compact-33pc, borrador DSpark Lite 142 MiB, llama.cpp build 13024, prefijo de 16.000 tokens, `--spec-draft-n-max 5`, RTX 4060 8 GB, media de dos barridos):

| Draft | Modulo | KV q8_0 | KV q5_1 |
|---|---:|---:|---:|
| dspark-lite32K (entrenado desde LFM3-1.7B) | 142 MiB | 239,1 t/s (x1,65) | 218,1 t/s (x1,81) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 738 MiB (Femto-21pc) y 1761 MiB (Q8_0) solo para los pesos; hay que sumar el KV cache, que depende del contexto y de su tipo de cuantizacion (q8_0 o q5_1).
- GPU recomendadas: no se especifican modelos concretos; las mediciones se hicieron en una RTX 4060 de 8 GB, que es suficiente para todas las variantes con contexto de 16.000 tokens.
- Cabe en GPU de consumo: si, desde tarjetas de 4-8 GB para las variantes Mini-30pc y superiores; las variantes pequenas (Pico-24pc, Femto-21pc) pueden ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de decodificacion especulativa DSpark (`--spec-type draft-dspark --spec-draft-n-max 5`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 239,1 t/s con KV q8_0 y 218,1 t/s con KV q5_1 usando el borrador DSpark Lite sobre Compact-33pc en RTX 4060; no se publican cifras de latencia ni de throughput sin borrador.
- Tamano del repositorio: 20,1 GB (incluye todas las variantes y el borrador).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card compara las variantes Paretrix entre si y frente a cuantizaciones stock (Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx), pero no frente a otros modelos de la misma categoria, por lo que la comparativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo base de LiquidAI, los sesgos heredados del modelo original no se detallan aqui.
- Riesgo de alucinacion: no se cuantifica; las variantes de baja precision (Femto-21pc con KLD 0,1442 y top-p 81,3%) degradan notablemente la fidelidad respecto a Q8_0 (KLD 0,0011, top-p 98,2%).
- Limitaciones de contexto o idioma: la longitud de contexto del modelo base no se especifica; el borrador DSpark se entrena con 32.768 tokens y las pruebas usan 16.000, por lo que el rendimiento especulativo fuera de ese rango no esta verificado. El soporte multilingue se declara para 23 idiomas, pero no se aportan metricas por idioma.
- Restricciones de licencia: licencia lfm1.0 (etiquetada como "other"); no se detallan en la informacion disponible las condiciones de uso comercial, por lo que debe consultarse el enlace LICENSE del repositorio antes de un despliegue en produccion.
- Caveats para produccion: el repositorio requiere `custom_code` en transformers y esta pensado para llama.cpp; la variante recomendada (Mini-30pc) tiene un salto de PPL de +0,2416 frente a Q8_0, considerablemente mayor que Compact-33pc (+0,0573), por lo que conviene validar la calidad en la tarea concreta. Las metricas de decodificacion especulativa se midieron en una unica GPU (RTX 4060 8 GB) y con un build concreto de llama.cpp (13024), por lo que pueden variar en otro hardware o version. No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran esas capacidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/LFM3-Omni-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Suite de cuantizacion Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Generador DSpark: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite (archivo `16_dspark-generator.py`)
- llama.cpp: https://github.com/ggml-org/llama.cpp
