# nightmedia/Qwen3.5-9B-Brainwaves-Coder-Flash-OneJev1.6

## Resumen

Qwen3.5-9B-Brainwaves-Coder-Flash-OneJev1.6 es un modelo de lenguaje experimental publicado por el usuario nightmedia en Hugging Face, resultado de la fusión mediante mergekit de tres modelos derivados de la familia Qwen3.5: nightmedia/Qwen3.5-9B-Brainwaves, Jackrong/Qwopus3-5-9B-Coder-Flash y OmniJev/OneJev1.6-9B. El objetivo declarado es combinar las capacidades de razonamiento y escritura creativa de Brainwaves con la especialización en código de Coder-Flash y el perfil conversacional de OneJev1.6, todo ello sobre una base de 9.653.104.368 parámetros en precisión bf16.

El modelo se presenta con pipeline image-text-to-text, lo que sugiere capacidades multimodales heredadas de la arquitectura Qwen3.5, aunque la model card no detalla explícitamente el funcionamiento de la torre de visión. Incorpora etiquetas think para razonamiento con cadena de pensamiento larga (long-cot), soporte declarado de contexto de hasta 1M tokens (con 256k mencionado como alternativa), y técnicas de decodificación especulativa mediante multi-token prediction (MTP). La licencia es Apache 2.0.

Es relevante ahora porque ejemplifica la práctica emergente de los merges comunitarios de modelos abiertos: un solo checkpoint que agrega capacidades dispares (código, matemáticas, escritura de ficción, roleplay) sin reentrenamiento desde cero, y que incluye en su propia model card una evaluación comparativa de cuantizaciones (bf16, mxfp8, q8-hi, q6-hi, oQ6e-mtp, mxfp4) con perplejidad, memoria pico y throughput. Con solo 151 descargas y 0 likes en el momento de la consulta, debe considerarse un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (familia qwen3_5), multimodal image-text-to-text; fusión con mergekit |
| Parametros totales | 9.653.104.368 (9,65 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 1M tokens (declarado en tags); 256k también mencionado |
| Tipos de cuantizacion | bf16, mxfp8, q8-hi, q6-hi, oQ6e-mtp, mxfp4 (evaluadas en la model card) |
| Idiomas soportados | en, zh, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es una fusión (merge) de tres checkpoints, no un entrenamiento desde cero. Los componentes base son nightmedia/Qwen3.5-9B-Brainwaves (orientado a razonamiento y escritura creativa), Jackrong/Qwopus3-5-9B-Coder-Flash (especializado en código, con etiquetas que aluden a destilación de Claude) y OmniJev/OneJev1.6-9B (perfil conversacional). La técnica de fusión es mergekit, sin que la model card especifique el método exacto (SLERP, TIES, DARE, etc.) ni los pesos relativos de cada componente. La arquitectura subyacente es la de Qwen3.5 en variante de 9B, con pipeline multimodal image-text-to-text.

No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO en ninguna de las etapas. Las innovaciones técnicas declaradas se limitan a las heredadas de la familia base: razonamiento con cadena de pensamiento larga (etiquetas think), decodificación especulativa mediante multi-token prediction (variante oQ6e-mtp) y soporte de contexto extendido. La model card incluye evaluaciones de cuantización que muestran que mxfp8 y q8-hi preservan la perplejidad del bf16 (4,098 y 4,106 frente a 4,096), mientras que mxfp4 degrada ligeramente (4,327).

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino, japonés y español.
- Razonamiento con cadena de pensamiento larga (long-cot) mediante etiquetas think.
- Generación y asistencia de código, heredada del componente Coder-Flash.
- Matemáticas y razonamiento STEM (GSM8K reportado en 96,3% en la variante oQ6e-mtp).
- Procesamiento image-text-to-text según el pipeline declarado, aunque sin detalle de la torre visual.
- Escritura creativa: generación de ficción, tramas, subtramas, continuación de escenas, storytelling y roleplay.
- Decodificación especulativa con multi-token prediction para acelerar la inferencia.
- Soporte declarado de contexto largo (hasta 1M tokens).
- Soporte de tool calling y function calling: no disponible (no se menciona en la model card).

## Casos de uso

- Asistencia de código en editor: el componente Coder-Flash permite autocompletado y generación de funciones en pipelines de desarrollo, con HumanEval reportado en 79,3% en la variante cuantizada oQ6e-mtp.
- Resolución de problemas matemáticos paso a paso: el modo long-cot con etiquetas think y el 96,3% en GSM8K lo hacen adecuado para tutoría y verificación de cálculos en entornos educativos.
- Escritura de ficción y generación de tramas: las etiquetas de creative writing, plot generation y scene continue indican un ajuste específico para narración, útil en herramientas de autor o generación de guiones.
- Roleplay y narrativa interactiva: el perfil conversacional de OneJev1.6 y el soporte multilingüe permiten construir experiencias de juego de rol textual con continuidad de contexto.
- Análisis de documentos largos: el contexto declarado de hasta 1M tokens permite procesar informes, libros o bases de código extensas en una sola pasada, aunque conviene validar el rendimiento real en esa longitud.
- Investigación sobre fusiones de modelos: sirve como caso de estudio reproducible para estudiar cómo interactúan capacidades de código, matemáticas y escritura creativa al combinarse mediante mergekit.
- Evaluación comparativa de cuantizaciones: la model card ofrece datos de perplejidad, memoria y throughput para seis formatos, útil para decidir el formato de despliegue en hardware limitado.

## Benchmarks y rendimiento

Resultados reportados en la model card para la variante oQ6e-mtp (salvo donde se indique):

| Benchmark | Resultado |
|---|---|
| ARC_Challenge (sample 300/1172) | 97,0% |
| Winogrande (sample 300/1267) | 85,7% |
| HumanEval (full 164) | 79,3% |
| TruthfulQA (full 817) | 78,0% |
| BBQ (full 10864) | 96,7% |
| SafetyBench (full 11435) | 86,8% |
| GSM8K (full 1319) | 96,3% |
| GSM8K (mxfp8, tabla brainwaves) | 90,52% |

Comparativa de cuantizaciones del modelo fusionado (perplejidad, memoria pico, throughput):

| Cuantización | Perplejidad | Memoria pico | Tokens/s |
|---|---|---|---|
| bf16 | 4,096 ± 0,026 | 24,69 GB | 878 |
| mxfp8 | 4,106 ± 0,026 | 16,02 GB | 724 |
| q8-hi | 4,098 ± 0,026 | 16,86 GB | 730 |
| q6-hi | 4,101 ± 0,026 | 14,62 GB | 718 |
| oQ6e-mtp | 4,101 ± 0,026 | 14,29 GB | 710 |
| mxfp4 | 4,327 ± 0,028 | 11,55 GB | 727 |

La model card también aporta resultados del componente Brainwaves por separado y del baseline Qwen3.5-9B Instruct, que muestran mejoras en ARC, ARC/e, HellaSwag, OpenBookQA y Winogrande respecto a la base. No se han publicado comparaciones con otros modelos de la misma categoría en la información disponible.

## Requisitos de hardware

- VRAM estimada: 24,69 GB en bf16, 16,02 GB en mxfp8, 16,86 GB en q8-hi, 14,62 GB en q6-hi, 14,29 GB en oQ6e-mtp y 11,55 GB en mxfp4 (datos de memoria pico de la model card, presumiblemente en una GPU de referencia no especificada).
- GPU profesionales: A100 40/80 GB, H100, L40S y similares cubren bf16 con holgura.
- GPU de consumo: una RTX 4090 (24 GB) queda justa para bf16; en mxfp4 (11,55 GB) cabe en RTX 4080, 4070 Ti Super o incluso 4070 de 12 GB, con margen limitado.
- Despliegue: transformers es la librería declarada; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Throughput reportado: 878 tokens/s en bf16 y 710-730 tokens/s en las cuantizaciones, sin especificar el hardware de medida.
- La decodificación especulativa con multi-token prediction (variante oQ6e-mtp) está pensada para reducir latencia, aunque el throughput medido es similar al de q6-hi.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B-Brainwaves-Coder-Flash-OneJev1.6 | 9,65 B | 1M (declarado) | Apache 2.0 | Fusión experimental, multimodal, benchmarks propios |
| Qwen3.5-9B-Brainwaves | ~9 B | no disponible | Apache 2.0 | Componente base; resultados inferiores en ARC y GSM8K |
| Qwen3.5-9B Instruct (baseline) | ~9 B | no disponible | Apache 2.0 | Base oficial; ARC 0,571 y Winogrande 0,671 en mxfp8 |
| Jackrong/Qwopus3-5-9B-Coder-Flash | ~9 B | no disponible | no disponible | Componente especializado en código |
| OmniJev/OneJev1.6-9B | ~9 B | no disponible | no disponible | Componente conversacional |

No se dispone de comparaciones con modelos de otros autores (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como experimental; no hay garantías de estabilidad ni de calidad en producción.
- Procedencia de la fusión: al combinar tres checkpoints sin documentar el método ni los pesos, el comportamiento puede ser impredecible en dominios no cubiertos por los componentes.
- Riesgo de alucinación: no se reportan evaluaciones específicas de factualidad más allá de TruthfulQA (78,0%), un valor moderado que indica margen de error.
- Idiomas: solo se declaran en, zh, ja y es; el rendimiento en español no está cuantificado y podría ser inferior al de inglés.
- Contexto de 1M tokens: el dato aparece en tags y no se acompaña de evaluaciones tipo needle-in-a-haystack; el rendimiento efectivo en contextos muy largos no está verificado.
- Capacidades multimodales: el pipeline image-text-to-text se declara, pero no se documenta la torre visual ni se aportan benchmarks de visión.
- Sesgos: no se publican análisis de sesgo más allá de BBQ (96,7%) y SafetyBench (86,8%), insuficientes para garantizar un comportamiento alineado.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la ausencia de documentación sobre los datos de entrenamiento de los componentes base impide verificar la procedencia y las obligaciones de atribución.
- Trazabilidad: 151 descargas y 0 likes sugieren poca validación por parte de la comunidad; conviene auditar el checkpoint antes de integrarlo en sistemas críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-Coder-Flash-OneJev1.6
- Modelo base 1: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves
- Modelo base 2: https://huggingface.co/Jackrong/Qwopus3-5-9B-Coder-Flash
- Modelo base 3: https://huggingface.co/OmniJev/OneJev1.6-9B
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
