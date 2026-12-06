# Project-Ikusei/Tane-Archivist-Gemma-4-9B-A3B-PLE-QAT

## Resumen

Tane-Archivist-Gemma-4-9B-A3B-PLE-QAT es un modelo derivado de Google Gemma 4 E2B-it desarrollado por Project Ikusei, un proyecto independiente que aplica técnicas de sparse upcycling para convertir un backbone denso en una mezcla de expertos (MoE) de grano fino. El modelo parte del checkpoint Tane-Heretic-Gemma-4-E2B (una versión de Gemma 4 E2B-it con ablación ortogonalizada de la dirección de rechazo) y lo transforma en un MoE con 9,07 mil millones de parámetros totales y 2,67 mil millones activos, incorporando además cabezas de predicción multi-token (MTP).

La especialización declarada es la digitalización y estructuración de archivos: transcripción de manuscritos, extracción de metadatos, generación de esquemas Dublin Core o BibTeX y síntesis documental para bibliotecarios, historiadores y gestores de registros. El entrenamiento de dominio se realizó sobre 60 millones de tokens del dataset Project-Ikusei-Archivist-Mix, seguido de una fase de Quantization-Aware Training de 15 millones de tokens más una pasada de verificación de 10 millones.

El modelo se distribuye bajo licencia Apache 2.0, soporta entrada image-text-to-text (visión) y declara capacidades de audio en sus etiquetas, aunque la model card no detalla la implementación de audio. Es relevante por combinar tres técnicas poco habituales en un mismo checkpoint: upcycling disperso, MTP y QAT para 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de grano fino con sparse upcycling (1 experto compartido full-width + 32 expertos enrutados de 1/8 del ancho FFN) y cabezas MTP |
| Parametros totales | 9,07 B |
| Parametros activos | 2,67 B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, AWQ, EXL2 (entrenados con QAT a 4 bits) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); no se confirma GGUF en la informacion disponible |

## Arquitectura y entrenamiento

El pipeline parte de google/gemma-4-E2B-it, al que se aplica primero una ablación ortogonalizada de la dirección de rechazo (denominada "Heretic") para eliminar respuestas de rechazo sin degradar la inteligencia base, produciendo el rootstock Tane-Heretic-Gemma-4-E2B. Sobre ese backbone denso intacto se realiza el upcycling: el backbone se conserva como un único experto compartido de ancho completo, se añaden 32 expertos enrutados de grano fino con 1/8 del ancho FFN y se conectan cabezas de predicción multi-token (MTP).

El entrenamiento se divide en dos fases: 60 millones de tokens de datos intercalados multi-fuente del dataset Project-Ikusei-Archivist-Mix v1.0 para entrenar router, expertos y cabezas MTP, y una fase final de QAT con 15 millones de tokens para formatos de 4 bits (Q4_K_M, AWQ, EXL2), seguida de una pasada de verificación de 10 millones de tokens. La model card no especifica el número total de tokens de entrenamiento del modelo base ni detalles sobre RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento general heredados de Gemma 4 E2B-it.
- Procesamiento image-text-to-text: transcripción de imágenes escaneadas, manuscritos y documentos multi-columna.
- Extracción y estructuración de metadatos en formatos Dublin Core, BibTeX, JSON y CSV.
- Predicción multi-token (MTP) para decodificación más eficiente.
- Capacidades de audio declaradas en las etiquetas del modelo, sin detalle de implementación en la model card.
- Modelo abliterated: se han eliminado las respuestas de rechazo del modelo base.
- Soporte multilingüe limitado al inglés según el campo `language`.
- No se documenta soporte explícito de tool calling ni de razonamiento agéntico multi-paso.

## Casos de uso

- Digitalización de archivos históricos: transcripción de manuscritos y documentos escaneados aprovechando la pipeline image-text-to-text y la especialización del dataset Archivist.
- Catalogación bibliotecaria: generación automática de registros Dublin Core y BibTeX a partir de portadas y páginas de créditos escaneadas.
- Extracción de tablas y esquemas: conversión de tablas en documentos históricos a JSON o CSV estructurado para su ingestión en bases de datos.
- Investigación institucional: síntesis documental con base en fuentes primarias para historiadores y gestores de registros, apoyándose en el entrenamiento de dominio sobre Archivist-Mix.
- Enriquecimiento de repositorios digitales: procesamiento por lotes de colecciones para generar metadatos normalizados y detectar campos faltantes.
- Despliegue en hardware limitado: gracias a los 2,67 B de parámetros activos y a la QAT a 4 bits, puede ejecutarse en GPUs de consumo para tareas de digitalización en instituciones sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en Q4_K_M (9,07 B totales a 4 bits), alrededor de 18 GB en FP16 (9,07 B × 2 bytes).
- GPU recomendadas: RTX 4090, RTX 3090 o superiores para FP16; RTX 3060 12 GB o RTX 4060 Ti 16 GB suficientes en Q4.
- Cabe en GPU de consumo en cuantización de 4 bits; en FP16 requiere GPU de 24 GB o superior.
- Opciones de despliegue: transformers (librería declarada), llama.cpp/Ollama para Q4_K_M, vLLM/TGI para AWQ y EXL2 en ExLlamaV2.
- Latencia y throughput: no disponibles; el uso de 2,67 B parámetros activos y MTP debería reducir el coste por token frente a un denso de 9 B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tane-Archivist-Gemma-4-9B-A3B-PLE-QAT | 9,07 B | 2,67 B | no disponible | Apache 2.0 | MoE upcycled, MTP, QAT 4 bits, visión |
| google/gemma-4-E2B-it | no disponible | denso | no disponible | Gemma license | Modelo base upstream |
| Project-Ikusei/Tane-Heretic-Gemma-4-E2B | no disponible | denso | no disponible | Apache 2.0 | Rootstock abliterated sin upcycling |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en inglés según el campo `language`; el rendimiento en castellano no está garantizado.
- La ablación de rechazo (abliterated) elimina las respuestas de rechazo del modelo base, lo que puede aumentar el riesgo de generar contenido inapropiado o dañino sin salvaguardas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en transcripción de documentos degradados o manuscritos ambiguos.
- La fase de entrenamiento de dominio es relativamente corta (60 M tokens más QAT), por lo que la especialización puede ser superficial frente a fine-tunes con volúmenes mayores.
- No se documenta la longitud de contexto soportada, lo que impide planificar tareas con documentos largos.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria ni reportes de terceros.
- Aunque la licencia es Apache 2.0, el modelo base Gemma 4 puede estar sujeto a términos adicionales de Google que conviene revisar antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Project-Ikusei/Tane-Archivist-Gemma-4-9B-A3B-PLE-QAT
- Hub del proyecto: https://huggingface.co/Project-Ikusei
- Dataset Archivist Mix: https://huggingface.co/datasets/Project-Ikusei/Project-Ikusei-Archivist-Mix
- Rootstock Heretic: https://huggingface.co/Project-Ikusei/Tane-Heretic-Gemma-4-E2B
- Modelo base upstream: https://huggingface.co/google/gemma-4-E2B-it
