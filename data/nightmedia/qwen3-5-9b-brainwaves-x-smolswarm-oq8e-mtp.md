# nightmedia/Qwen3.5-9B-Brainwaves-X-SmolSwarm-oQ8e-mtp

## Resumen

Qwen3.5-9B-Brainwaves-X-SmolSwarm-oQ8e-mtp es un modelo de fusión experimental publicado por nightmedia el 24 de diciembre de 2026. Se construye combinando dos modelos base mediante mergekit con una técnica que el autor denomina "stacked NuSLERP manifold": nightmedia/Qwen3.5-9B-Brainwaves-X y HuggingFaceSwarms/SmolSwarm-9B. El resultado es un modelo multimodal de 9.000 millones de parámetros orientado a tareas de razonamiento, generación de código, matemáticas y escritura creativa.

La relevancia de esta ficha radica en su naturaleza experimental y en la información cuantitativa disponible: el autor publica resultados de cuantización en 8 y 6 bits (formatos oQ8e, q8-hi, mxfp8, qx86, q6, oQ6e, oQ5e, oQ4e) junto con perplejidad, memoria pico y velocidad de generación para cada variante, lo que permite evaluar el impacto real de la compresión sobre el rendimiento. El modelo emplea multi-token prediction (MTP) para decodificación especulativa y declara soporte multimodal image-text-to-text y contexto largo (hasta 1M tokens según los tags del autor).

La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors, con compatibilidad declarada con transformers y con la librería MLX (etiqueta omlx). Los idiomas declarados son inglés, chino, japonés y español.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con fusión de expertos mediante stacked NuSLERP manifold; multi-token prediction (MTP) |
| Parametros totales | No disponible (el autor no publica el recuento verificado; el nombre comercial indica 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1M tokens (etiqueta del autor); 256k tokens también declarado en tags |
| Tipos de cuantizacion | bf16, q8-hi, oQ8e-mtp, mxfp8, qx86-hi, q6-hi, oQ6e-mtp, oQ5e-mtp, oQ4e-mtp |
| Idiomas soportados | en, zh, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un merge experimental que combina dos checkpoints de 9B: nightmedia/Qwen3.5-9B-Brainwaves-X y HuggingFaceSwarms/SmolSwarm-9B. La técnica descrita es una fusión de manifiesto apilado NuSLERP (stacked NuSLERP manifold) realizada con mergekit. No se detalla el proceso de entrenamiento original de los modelos base (composición del dataset, número de tokens, uso de RLHF o DPO) más allá de las etiquetas que mencionan destilación desde "coder-flash" y "claude", y "polaris/polaris-alpha".

La innovación técnica más destacable es la implementación de multi-token prediction (MTP) con decodificación especulativa, que permite generar varios tokens por paso y aparece reflejada en el sufijo "-mtp" del nombre. El autor publica una matriz comparativa de las cuantizaciones sobre siete benchmarks de razonamiento y comprensión (arc, arc/e, boolq, hswag, obkqa, piqa, wino), mostrando en la variante bf16 los valores: arc 0.692, arc/e 0.877, boolq 0.904, hswag 0.768, obkqa 0.514, piqa 0.805, wino 0.710. La perplejidad de referencia bf16 es 4.086 ± 0.026, con una memoria pico de 24,69 GB y 800 tokens/s.

## Capacidades

- Generación de texto conversacional multi-turno con etiquetas think para razonamiento en cadena (long-cot).
- Razonamiento matemático y STEM, según los tags del autor (math, stem, research).
- Generación y edición de código (coding) con soporte de contextos extensos.
- Capacidades multimodales image-text-to-text (procesamiento conjunto de imagen y texto).
- Escritura creativa: generación de tramas, subtramas, ficción, guiones, continuar escenas y roleplay.
- Razonamiento en cadena (chain-of-thought) y "thinking mode" mediante etiquetas think.
- Multi-token prediction con decodificación especulativa para acelerar la generación.
- Capacidades multilingües: inglés, chino, japonés y español.

## Casos de uso

- Asistencia a la conversación con contexto muy largo: el autor declara hasta 1M tokens de ventana, lo que permite mantener historiales extensos de chat, documentos o repositorios completos dentro de una única sesión sin técnicas de truncado agresivo.
- Generación de código en pipelines de integración: el modelo puede usarse para autocompletar o revisar código en workflows de CI/CD, con la ventaja de que las cuantizaciones oQ8e-mtp mantienen casi intactas las métricas del bf16 (perplejidad 4.086 ± 0.026) reduciendo la memoria pico de 24,69 GB a 16,30 GB.
- Escritura creativa y ficción interactiva: los tags y la model card destacan generación de tramas, subtramas, continuaciones de escenas y roleplay multi-persona, útil para plataformas de escritura asistida o juegos de rol en texto.
- Razonamiento matemático y STEM en entornos educativos: la capacidad de cadena de razonamiento (etiquetas think) permite exponer el proceso de resolución en respuestas explicadas.
- Análisis multimodal imagen-texto: el pipeline image-text-to-text habilita aplicaciones de descripción de imágenes, resumen de figuras o generación de código a partir de diagramas.
- Experimentación con cuantizaciones en Apple Silicon: el soporte omlx/mlx y las variantes oQ8e, oQ6e, oQ5e y oQ4e permiten desplegar modelos de 9B en Mac con memoria unificada limitada (12,21 GB a 13,17 GB de pico según el autor).
- Investigación sobre fusiones de modelos y decodificación especulativa: el modelo sirve como caso de estudio de fusión NuSLERP y de implementación MTP, con métricas públicas para replicar el experimento.

## Benchmarks y rendimiento

El autor publica una matriz de benchmarks por cuantización. Las métricas son porcentajes expresados como proporciones decimales (0-1). No se especifica el protocolo de evaluación ni el número de ejemplos, por lo que deben interpretarse como datos del autor sin validación independiente.

| Cuantizacion | arc | arc/e | boolq | hswag | obkqa | piqa | wino |
|---|---|---|---|---|---|---|---|
| bf16 | 0.692 | 0.877 | 0.904 | 0.768 | 0.514 | 0.805 | 0.710 |
| q8-hi | 0.694 | 0.875 | 0.903 | 0.767 | 0.514 | 0.805 | 0.710 |
| oQ8e-mtp | 0.694 | 0.876 | 0.904 | 0.767 | 0.512 | 0.805 | 0.711 |
| mxfp8 | 0.692 | 0.872 | 0.903 | 0.768 | 0.510 | 0.805 | 0.712 |
| qx86-hi | 0.690 | 0.874 | 0.904 | 0.767 | 0.510 | 0.803 | 0.709 |
| q6-hi | 0.696 | 0.873 | 0.905 | 0.766 | 0.514 | 0.806 | 0.710 |
| oQ6e-mtp | 0.691 | 0.876 | 0.904 | 0.767 | 0.512 | 0.803 | 0.710 |
| oQ5e-mtp | 0.695 | 0.872 | 0.905 | 0.766 | 0.516 | 0.800 | 0.715 |
| oQ4e-mtp | 0.695 | 0.869 | 0.902 | 0.767 | 0.508 | 0.801 | 0.715 |

| Cuantizacion | Perplejidad | Memoria pico | Tokens/s |
|---|---|---|---|
| bf16 | 4.086 ± 0.026 | 24.69 GB | 800 |
| q8-hi | 4.087 ± 0.026 | 16.86 GB | 666 |
| oQ8e-mtp | 4.086 ± 0.026 | 16.30 GB | 682 |
| mxfp8 | 4.090 ± 0.026 | 16.02 GB | 658 |
| qx86-hi | 4.091 ± 0.026 | 15.72 GB | 725 |
| q6-hi | 4.093 ± 0.026 | 14.62 GB | 635 |
| oQ6e-mtp | 4.088 ± 0.026 | 14.29 GB | 671 |
| oQ5e-mtp | 4.095 ± 0.026 | 13.17 GB | 634 |
| oQ4e-mtp | 4.122 ± 0.026 | 12.21 GB | 618 |

No se han publicado resultados de benchmarks externos (por ejemplo, MMLU, HumanEval, GSM8K) en la información disponible. Las pruebas brainwaves (arc, boolq, hswag, obkqa, piqa, wino) son la única referencia publicada.

## Requisitos de hardware

- Memoria pico declarada por cuantización (inferencia): bf16 24,69 GB; q8-hi 16,86 GB; oQ8e-mtp 16,30 GB; mxfp8 16,02 GB; qx86-hi 15,72 GB; q6-hi 14,62 GB; oQ6e-mtp 14,29 GB; oQ5e-mtp 13,17 GB; oQ4e-mtp 12,21 GB.
- GPU recomendadas: no disponibles de forma explícita; con base en la memoria pico declarada, la variante bf16 no cabe en GPU de consumo de 16-24 GB, mientras que las cuantizaciones de 5-8 bits (12-16 GB) son aptas para GPUs de 16 GB.
- Cabe en GPU de consumo: sí, en variantes cuantizadas oQ8e-mtp (16,30 GB), q6-hi (14,62 GB), oQ6e-mtp (14,29 GB), oQ5e-mtp (13,17 GB) y oQ4e-mtp (12,21 GB), siempre que la tarjeta disponga de al menos esa memoria libre.
- Opciones de despliegue: transformers (librería declarada) y MLX/omlx (etiquetas omlx y mlx, orientadas a Apple Silicon). No se declara soporte específico de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Throughput declarado (tokens/s): bf16 800; qx86-hi 725; oQ8e-mtp 682; oQ6e-mtp 671; q8-hi 666; mxfp8 658; q6-hi 635; oQ5e-mtp 634; oQ4e-mtp 618.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Brainwaves-X-SmolSwarm-oQ8e-mtp | 9B (nombre, no verificado) | 1M / 256k (tags) | arc 0.694, boolq 0.904, piqa 0.805 (oQ8e-mtp) | Apache 2.0 | Hugging Face (173 descargas) |
| Qwen3.5-9B-Brainwaves-X (componente) | 9B | no disponible en la informacion | arc 0.700, boolq 0.906, piqa 0.802 (mxfp8) | Apache 2.0 | Hugging Face |
| SmolSwarm-9B (componente) | 9B | no disponible en la informacion | arc 0.602, boolq 0.891, piqa 0.776 (mxfp8) | no disponible en la informacion | Hugging Face |

Los dos modelos base tienen ya métricas superiores en arc y boolq al modelo fusionado, mientras que el modelo fusionado se posiciona entre ambos y aporta el soporte MTP y de cuantización. No se dispone de comparaciones con otros modelos de la comunidad en la misma categoría.

## Limitaciones y advertencias

- Naturaleza experimental: el autor etiqueta el modelo como "experimental"; los resultados no han sido validados de forma independiente.
- Métricas sin protocolo: no se documenta el conjunto de evaluación, número de ejemplos ni metodología del análisis brainwaves, por lo que los valores deben tratarse con cautela.
- Riesgo de alucinación: no documentado en la información disponible, pero relevante en un modelo de fusión para escritura creativa y razonamiento abierto.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas: soporte declarado únicamente para en, zh, ja y es; el rendimiento en idiomas no listados no está garantizado.
- Contexto: las etiquetas mencionan 1M y 256k tokens, pero no se aclara cuál es el contexto efectivamente entrenado y verificado.
- Licencia: Apache 2.0, sin restricciones adicionales documentadas para uso comercial, aunque se trata de un merge de dos modelos cuyos términos conviene verificar por separado.
- Producción: no se declara soporte de servidores de inferencia estándar (vLLM, TGI, llama.cpp) en la model card, lo que limita su uso en despliegues de alto rendimiento sin trabajo adicional.
- El modelo emplea etiquetas think; algunos clientes o parsers pueden requerir configuración específica para gestionar el modo de razonamiento.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X-SmolSwarm-oQ8e-mtp
- Modelo base 1: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X
- Modelo base 2: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Imagen de cabecera: https://cdn-uploads.huggingface.co/production/uploads/67b0caceb06805a4370c44c5/RM5R6k6LVxXSyeE2-QjTq.png
- Repositorio mergekit (herramienta de fusión mencionada): no disponible en la información proporcionada.
- Paper o blog técnico: no disponible en la información proporcionada.
- Demo: no disponible en la información proporcionada.
