# nightmedia/Qwen3.5-9B-Brainwaves-X-SmolSwarm-oQ8e-mtp

## Resumen

Qwen3.5-9B-Brainwaves-X-SmolSwarm-oQ8e-mtp es un modelo experimental fruto de un merge (fusión de pesos) entre nightmedia/Qwen3.5-9B-Brainwaves-X y HuggingFaceSwarms/SmolSwarm-9B, publicado por el usuario nightmedia. Se trata de una variante cuantizada en 8 bits (oQ8e-mtp) orientada a MLX/omlx y con soporte de multi-token prediction y decodificación especulativa, construida sobre la familia Qwen3.5 de 9B parámetros. El pipeline declarado es image-text-to-text, por lo que incorpora capacidad de entrada de imagen junto con texto.

El modelo se distribuye con licencia Apache 2.0 y soporte declarado para inglés, chino, japonés y español. Su relevancia radica en que combina dos linajes de modelos pequeños (9B) mediante una fusión con manifold NuSLERP apilado, buscando preservar capacidades de razonamiento, código, matemáticas y escritura creativa mientras reduce el peso en memoria gracias a la cuantización de 8 bits y a la decodificación especulativa (MTP).

No obstante, se trata de un artefacto de investigación con escasa tracción (299 descargas, 1 like) y documentación atípica: la model card incluye diálogos con otros modelos y referencias a personas históricas como Dalí, Leonardo o Rumi, sin especificar detalles verificables de entrenamiento, dataset o arquitectura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (familia Qwen3.5-9B), con multi-token prediction (MTP) |
| Parametros totales | 9B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens (según tags); 256k también referenciado en tags |
| Tipos de cuantizacion | bf16, q8-hi, oQ8e-mtp, mxfp8, qx86-hi, q6-hi, oQ6e-mtp, oQ5e-mtp, oQ4e-mtp |
| Idiomas soportados | en, zh, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 10.7 GB); también distribuido en formato MLX/omlx |
| Pipeline | image-text-to-text |
| Modelo base | nightmedia/Qwen3.5-9B-Brainwaves-X y HuggingFaceSwarms/SmolSwarm-9B |
| Biblioteca | transformers |

## Arquitectura y entrenamiento

El modelo es un merge de dos modelos de 9B parámetros: Qwen3.5-9B-Brainwaves-X y SmolSwarm-9B. La model card menciona explícitamente una fusión mediante "stacked NuSLERP manifold", una técnica de merge de pesos que combina los espacios latentes de ambos modelos base. El modelo hereda la arquitectura Qwen3.5 (transformer con atención estándar y soporte multimodal image-text-to-text) y añade mecanismos de multi-token prediction (MTP) y decodificación especulativa, orientados a acelerar la generación.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Los tags mencionan "distillation", "coder-flash", "claude", "polaris" y "polaris-alpha", lo que sugiere que los modelos base pudieron haberse destilado a partir de modelos más grandes, pero no hay detalles verificables. La model card incluye además referencias a personas históricas (Dalí, Leonardo, Rumi) como atractores latentes, lo que es una descripción metafórica y no un dato técnico reproducible.

## Capacidades

- Generación de texto y razonamiento en cadena (chain-of-thought, long-cot).
- Capacidad multimodal de entrada: image-text-to-text (procesamiento de imágenes junto con texto).
- Generación de código y tareas de programación (tag "coding").
- Matemáticas y STEM (tags "math", "stem").
- Escritura creativa: ficción, cuentos, ciencia ficción, roleplay, generación de tramas y subtramas, continuación de escenas.
- Capacidades multilingües en inglés, chino, japonés y español.
- Multi-token prediction (MTP) y decodificación especulativa para acelerar la inferencia.
- Modo conversacional multi-turno.
- Soporte de contexto largo (hasta 1M tokens según tags; 256k también mencionado).

## Casos de uso

- Escritura creativa asistida: generar relatos de ficción, tramas y subtramas con prosa vívida, aprovechando los tags específicos de escritura y storytelling del modelo.
- Generación de código en proyectos pequeños: tareas de programación con contexto moderado, integrable en flujos de desarrollo con transformers.
- Análisis de imágenes con descripción textual: gracias al pipeline image-text-to-text, puede describir o razonar sobre imágenes en aplicaciones de accesibilidad o catalogación.
- Razonamiento matemático y STEM en entornos educativos: resolución de problemas paso a paso con cadena de pensamiento.
- Roleplay y asistentes conversacionales: conversaciones multi-turno con contexto largo para mantener coherencia en sesiones extensas.
- Investigación experimental sobre merges de modelos: comparar el rendimiento de esta fusión frente a los modelos base en tareas de razonamiento y generación.
- Despliegue en Apple Silicon con MLX: la cuantización oQ8e-mtp y el formato omlx/mlx permiten ejecución local en hardware de Apple con menor huella de memoria.

## Benchmarks y rendimiento

La model card incluye una tabla "brainwaves" con métricas en varios benchmarks (arc, arc/e, boolq, hswag, obkqa, piqa, wino) y datos de perplejidad, memoria pico y tokens/segundo para distintas cuantizaciones.

| Cuantizacion | arc | arc/e | boolq | hswag | obkqa | piqa | wino | Perplejidad | Memoria pico | Tokens/s |
|---|---|---|---|---|---|---|---|---|---|---|
| bf16 | 0.692 | 0.877 | 0.904 | 0.768 | 0.514 | 0.805 | 0.710 | 4.086 ± 0.026 | 24.69 GB | 800 |
| q8-hi | 0.694 | 0.875 | 0.903 | 0.767 | 0.514 | 0.805 | 0.710 | 4.087 ± 0.026 | 16.86 GB | 666 |
| oQ8e-mtp | 0.694 | 0.876 | 0.904 | 0.767 | 0.512 | 0.805 | 0.711 | 4.086 ± 0.026 | 16.30 GB | 682 |
| mxfp8 | 0.692 | 0.872 | 0.903 | 0.768 | 0.510 | 0.805 | 0.712 | 4.090 ± 0.026 | 16.02 GB | 658 |
| qx86-hi | 0.690 | 0.874 | 0.904 | 0.767 | 0.510 | 0.803 | 0.709 | 4.091 ± 0.026 | 15.72 GB | 725 |
| q6-hi | 0.696 | 0.873 | 0.905 | 0.766 | 0.514 | 0.806 | 0.710 | 4.093 ± 0.026 | 14.62 GB | 635 |
| oQ6e-mtp | 0.691 | 0.876 | 0.904 | 0.767 | 0.512 | 0.803 | 0.710 | 4.088 ± 0.026 | 14.29 GB | 671 |
| oQ5e-mtp | 0.695 | 0.872 | 0.905 | 0.766 | 0.516 | 0.800 | 0.715 | 4.095 ± 0.026 | 13.17 GB | 634 |
| oQ4e-mtp | 0.695 | 0.869 | 0.902 | 0.767 | 0.508 | 0.801 | 0.715 | 4.122 ± 0.026 | 12.21 GB | 618 |

Para comparar, los modelos base presentan:

| Modelo | arc | arc/e | boolq | hswag | obkqa | piqa | wino |
|---|---|---|---|---|---|---|---|
| Qwen3.5-9B-Brainwaves-X (bf16) | 0.696 | 0.877 | 0.905 | 0.775 | 0.522 | 0.804 | 0.725 |
| Qwen3.5-9B-Brainwaves-X (mxfp8) | 0.700 | 0.875 | 0.906 | 0.774 | 0.526 | 0.802 | 0.725 |
| SmolSwarm-9B (mxfp8) | 0.602 | 0.776 | 0.891 | 0.697 | 0.450 | 0.776 | 0.669 |
| SmolSwarm-9B (q8-hi) | 0.602 | 0.769 | 0.891 | 0.698 | 0.452 | 0.774 | 0.674 |

El merge mantiene el rendimiento de Brainwaves-X en la mayoría de métricas, con ligeras caídas en hswag y obkqa, y mejora claramente sobre SmolSwarm-9B. La cuantización oQ8e-mtp reduce la memoria pico de 24.69 GB (bf16) a 16.30 GB con una perplejidad prácticamente idéntica.

## Requisitos de hardware

- VRAM estimada: 24.69 GB en bf16; 16.30 GB en oQ8e-mtp; 12.21 GB en oQ4e-mtp (datos de la model card).
- GPU recomendadas: A100/H100 para bf16 con contexto largo; RTX 4090 (24 GB) para bf16 justo o cuantizaciones de 8 bits; GPUs de 16 GB (RTX 4080, A4000) para oQ8e-mtp.
- Consumer GPU: sí, cabe en RTX 4090 en bf16 (al límite) y en GPUs de 16 GB con cuantización de 8 bits; en GPUs de 12 GB con oQ4e-mtp.
- Apple Silicon: soporte MLX/omlx nativo, ejecutable en Macs con memoria unificada de 16 GB o más.
- Opciones de despliegue: transformers (biblioteca declarada), MLX/omlx; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 800 tokens/s en bf16 y 682 tokens/s en oQ8e-mtp según la model card (mediciones del autor, hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B-Brainwaves-X-SmolSwarm-oQ8e-mtp | 9B | 1M (tags) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-Brainwaves-X | 9B | no disponible | Apache 2.0 | Hugging Face |
| SmolSwarm-9B | 9B | no disponible | no disponible | Hugging Face |
| Qwen3.5-9B (base de la familia) | 9B | no disponible | Apache 2.0 (familia Qwen) | Hugging Face |

El merge iguala o supera ligeramente a SmolSwarm-9B en todos los benchmarks y se mantiene a la par de Brainwaves-X, con la ventaja de la cuantización oQ8e-mtp y el soporte MLX.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como "experimental", con 299 descargas y 1 like; no hay evidencia de validación en producción.
- Documentación atípica: la model card contiene diálogos con otros modelos y referencias a personas históricas, lo que dificulta verificar detalles de entrenamiento.
- Riesgo de alucinación: al ser un merge de modelos pequeños sin datos de evaluación de fidelidad, el riesgo de alucinación es relevante.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad.
- Contexto: aunque los tags mencionan 1M y 256k, no hay verificación independiente del contexto efectivo.
- Licencia: Apache 2.0 permite uso comercial, pero los modelos base podrían tener condiciones adicionales no detalladas.
- Idiomas: solo se declaran en, zh, ja y es; el rendimiento en español no está cuantificado.
- Recuento de parámetros no verificado: el tamaño de 9B proviene de la nomenclatura, no de un recuento oficial.
- Benchmarks del autor: las métricas "brainwaves" no corresponden a benchmarks estándar ampliamente reconocidos y no se especifica el hardware de medición.

## Enlaces

- Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X-SmolSwarm-oQ8e-mtp
- Modelo base 1: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X (referenciado en la model card)
- Modelo base 2: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B (referenciado en la model card)
- Imagen de la model card: https://cdn-uploads.huggingface.co/production/uploads/67b0caceb06805a4370c44c5/RM5R6k6LVxXSyeE2-QjTq.png
