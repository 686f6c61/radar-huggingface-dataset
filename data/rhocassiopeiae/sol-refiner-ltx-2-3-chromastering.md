# RhoCassiopeiae/SoL-Refiner-LTX-2.3-Chromastering

## Resumen

SoL-Refiner-LTX-2.3-Chromastering es una cuantización comunitaria en formato GGUF del modelo NVIDIA SoL-Refiner LTX-2.3 One-Step, que a su vez deriva del transformer audiovisual Lightricks LTX-2.3. El modelo original es un refinador video-a-video de un solo paso diseñado para mejorar la calidad perceptual de secuencias de vídeo ya generadas o capturadas, y esta versión publicada por RhoCassiopeiae lo redistribuye en cuantizaciones Q4_K, Q6_K y Q8_0, además de ofrecer variantes "video-only" en las que se han eliminado los tensores de audio.

El checkpoint cuenta con 13.850.422.513 parámetros en formato safetensors, aunque los archivos GGUF distribuidos ocupan entre 8,46 GB (Q4_K video-only) y 21,6 GB (Q8_0 completo). No es un modelo de lenguaje: es un transformer de difusión para refinamiento de vídeo, por lo que no genera texto ni código, y su pipeline declarado es video-to-video. La relevancia actual reside en que permite ejecutar un refinador de vídeo de gama alta en GPUs de consumo mediante cuantización, algo que el checkpoint original en precisión completa difícilmente permite.

La licencia es la LTX-2 Community License Agreement de Lightricks, con posibles términos adicionales de Gemma si el checkpoint incorpora pesos derivados de Gemma 3. Es una modificación comunitaria no oficial, sin soporte de NVIDIA ni de Lightricks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión audiovisual (derivado de Lightricks LTX-2.3), refinador de un solo paso |
| Parámetros totales | 13.850.422.513 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K, Q6_K, Q8_0 (variantes completas y video-only) |
| Idiomas soportados | no disponible (modelo de vídeo, no de texto) |
| Licencia | ltx-2-community-license-agreement (LTX-2 Community License Agreement) |
| Formato de pesos | GGUF (repo original en safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de difusión para vídeo, concretamente un refinador de un solo paso ("One-Step") construido sobre la arquitectura LTX-2.3 de Lightricks y adaptado por NVIDIA Labs dentro de la línea SoL-Refiner. La arquitectura original incluye componentes de audio y cross-attention audio-vídeo, que en las variantes "video-only" de esta cuantización se han eliminado para reducir tamaño y VRAM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un modelo de difusión, esos conceptos no aplican de la misma forma que en LLMs.

La innovación principal del checkpoint original es el refinamiento en un solo paso: en lugar de requerir decenas de pasos de muestreo, el modelo aplica una única pasada de refinamiento sobre el vídeo de entrada. Esta versión comunitaria añade dos contribuciones: la cuantización a Q4_K/Q6_K/Q8_0 y la creación de variantes sin tensores de audio. Según la model card, eliminar los tensores de audio no introduce pérdida de cuantización adicional, aunque la equivalencia numérica con las versiones completas depende de la implementación de inferencia.

## Capacidades

- Refinamiento video-a-video de un solo paso: mejora la calidad perceptual de secuencias existentes.
- Procesamiento audiovisual conjunto en las variantes completas (audio + vídeo).
- Procesamiento exclusivamente de vídeo en las variantes video-only.
- No genera texto, código ni matemáticas: no es un modelo de lenguaje.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- Capacidades multilingües: no aplicables.
- No dispone de modo thinking, visión general ni audio generativo en las variantes video-only.

## Casos de uso

- Postproducción de vídeo generado por IA: aplicar el refinador sobre clips producidos por modelos texto-a-vídeo para corregir artefactos y mejorar nitidez antes de la entrega final, aprovechando el refinamiento en un solo paso.
- Restauración y mejora de material de archivo: pasar secuencias de baja calidad por el modelo para reducir ruido y realzar detalle, usando la variante Q8_0 video-only cuando se priorice fidelidad.
- Integración en aplicaciones de codificación y análisis de calidad: el propio autor cita Chromastering, una aplicación de codificación de vídeo con análisis perceptual, donde el refinador se usa como etapa previa o posterior a la compresión.
- Pipelines de upscaling perceptual: combinar el refinador con escaladores tradicionales para mejorar el resultado final en flujos de restauración.
- Preprocesado para datasets de entrenamiento: refinar clips ruidosos antes de incorporarlos a un corpus de entrenamiento de otros modelos de vídeo.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante Q4_K video-only (8,46 GB) permite ejecutar el refinador en GPUs con 12-16 GB de VRAM, algo inviable con el checkpoint completo en precisión original.
- Prototipado rápido en local: usar Q4_K para iterar sobre parámetros de refinamiento antes de pasar a Q8_0 o al modelo original para la salida final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos): Q4_K completo 12,4 GB; Q6_K completo 17,2 GB; Q8_0 completo 21,6 GB; Q4_K video-only 8,46 GB; Q6_K video-only 11,5 GB; Q8_0 video-only 14,3 GB. Hay que sumar la memoria para activaciones y buffers de vídeo, que depende de resolución y número de fotogramas.
- GPU recomendadas: para Q8_0 completo, A100/H100 o GPUs de 24 GB o más; para Q4_K video-only, RTX 4090, RTX 4080, RTX 3090 o similares con 12-16 GB.
- ¿Cabe en GPU de consumo? Sí, las variantes video-only Q4_K y Q6_K caben en GPUs de 12-16 GB; la Q8_0 video-only requiere 16 GB o más; las variantes completas Q6_K y Q8_0 quedan fuera de la mayoría de GPUs de consumo.
- Opciones de despliegue: motores de inferencia compatibles con GGUF y con el conjunto reducido de tensores en las variantes video-only. La model card advierte que las variantes video-only requieren un motor que no dependa de los tensores de audio eliminados. No se especifican motores concretos (llama.cpp, vLLM, etc.) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoL-Refiner-LTX-2.3-Chromastering (esta ficha) | 13,85 B | no disponible | GGUF Q4_K/Q6_K/Q8_0 | LTX-2 Community License | Hugging Face, 367 descargas |
| Efficient-Large-Model/SoL-Refiner-LTX-2.3-One-Step (original) | 13,85 B | no disponible | safetensors | LTX-2 Community License | Hugging Face, oficial NVIDIA |
| Lightricks/LTX-2.3 (base) | no disponible | no disponible | safetensors | LTX-2 Community License | Hugging Face, oficial Lightricks |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una modificación comunitaria no oficial: no cuenta con soporte de NVIDIA ni de Lightricks.
- La cuantización puede alterar la precisión numérica y la calidad de salida; no se garantiza equivalencia con el checkpoint original.
- Las variantes video-only no pueden generar ni procesar audio y requieren un motor de inferencia adaptado al conjunto reducido de tensores.
- La licencia LTX-2 Community License Agreement impone restricciones de uso y redistribución; es obligatorio conservar los textos de licencia, la atribución y los avisos de modificación.
- Si el checkpoint incorpora pesos derivados de Gemma 3, se aplican además los Gemma Terms of Use y la Gemma Prohibited Use Policy.
- No es un modelo de lenguaje: no debe evaluarse con métricas tipo MMLU, HumanEval o GSM8K.
- No se dispone de información sobre sesgos, tasas de alucinación (concepto poco aplicable a difusión de vídeo) ni limitaciones idiomáticas.
- El repositorio no incluye la implementación de cuantización ni su flujo de trabajo, solo los pesos.
- El tamaño del repo (117,3 GB) implica descargas pesadas si se quieren todas las variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhoCassiopeiae/SoL-Refiner-LTX-2.3-Chromastering
- Repositorio GGUF del autor: https://huggingface.co/RhoCassiopeiae/SoL-Refiner-LTX-2.3-GGUF
- Modelo original NVIDIA SoL-Refiner: https://huggingface.co/Efficient-Large-Model/SoL-Refiner-LTX-2.3-One-Step
- Proyecto NVIDIA SoL-Refiner: https://nvlabs.github.io/Sana/Sol-Refiner/
- Modelo base Lightricks LTX-2.3: https://huggingface.co/Lightricks/LTX-2.3
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2
- Aplicación Chromastering: https://www.chromastering.app
