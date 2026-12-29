# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-all

## Resumen

Este repositorio contiene una conversión a NInfer v4 del modelo Qwen3.8-Flash-Next-GSQ-RCO-Coder, un modelo MoE multimodal (texto e imagen) de Qwen, publicado originalmente por ISTA-DASLab en formato GGUF y adaptado por WaveCut para el runtime NInfer-all. La variante GSQ-RCO aplica poda de expertos (conserva 256 de los 512 expertos enrutados por capa) y cuantización de precisión mixta que ronda los 3,5 bits por peso, lo que da lugar a una huella global equivalente de 1,89 bits por parámetro (etiqueta IQ1_M), aunque ningún tensor se almacena en ese tipo.

El paquete es un único archivo `.ninfer` de 30,75 GiB que integra los pesos de texto, la torre de visión, un drafter DFlash2 de incoai y un bloque MTP para decodificación especulativa. Requiere el runtime NInfer-all (versión 2026-12-17.1 o posterior) y una tabla de n-gramas FP8 adicional de 48,38 GiB. Su objetivo es ejecutar un modelo MoE de código con visión en una sola GPU de 24 GB manteniendo los expertos en memoria de host o en disco.

Es relevante porque demuestra que la poda selectiva de expertos combinada con cuantización agresiva y decodificación especulativa permite desplegar modelos MoE grandes en hardware de consumo, a costa de un runtime propio y de una licencia comunitaria con condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con torre de visión, bloque MTP y drafter DFlash2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los scripts de ejemplo usan `--max-context 32768` |
| Tipos de cuantizacion | IQ1_M (equivalente global de 1,89 bits/parámetro); expertos enrutados a ~3,5 bits/parámetro; tabla de n-gramas FP8; MTP en Q8_0 shared; drafter DFlash2 en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (`other`) |
| Formato de pesos | `.ninfer` (NInfer v4); los pesos base de origen están en GGUF |

Datos adicionales del repositorio:

| Dato | Valor |
|---|---|
| Tamaño del repo | 66,0 GB |
| Archivo principal | `Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-ninferall-v4.ninfer` (30,75 GiB) |
| Tabla de n-gramas requerida | `Edge0-ngram-table-FP8-ninfer-v3.ninfer` (48,38 GiB) |
| Runtime mínimo | NInfer-all 2026-12-17.1 (primer release que lee v4); validado con 2026-12-24.3 |
| Librería | `ninfer` |
| Pipeline | `image-text-to-text` |
| Descargas / likes | 5.170 / 6 |
| Creación / actualización | 2026-10-05 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer de mezcla de expertos con capacidades de visión. La variante GSQ-RCO de ISTA-DASLab realiza una poda de expertos que conserva 256 de los 512 expertos enrutados por capa, seleccionados por su utilidad para código, uso agéntico de herramientas, visión y razonamiento espacial, y los almacena con precisión mixta de aproximadamente 3,5 bits por peso. La etiqueta IQ1_M indica el presupuesto efectivo de 1,89 bits por parámetro del modelo original, no el tipo de almacenamiento de ningún tensor.

La conversión de WaveCut empaqueta en un solo archivo el modelo de texto, la torre de visión, el drafter DFlash2 de incoai (cuantizado a Q4_0) y un bloque MTP en Q8_0 shared de Unsloth para decodificación especulativa. Además, la ejecución depende de una tabla de n-gramas FP8 externa de 48,38 GiB, lo que sugiere un mecanismo de decodificación asistida por n-gramas junto con el drafter y el bloque MTP. No se proporcionan datos de entrenamiento, composición del dataset ni detalles de RLHF o DPO. La model card indica que esta es la segunda compilación de pesos de ISTA-DASLab (octubre de 2026) y que, respecto a la primera, presenta menos bucles degenerados y mejores puntuaciones en código.

## Capacidades

- Generación de texto y razonamiento general en el dominio de código y uso agéntico.
- Generación y asistencia de código, incluyendo tareas de razonamiento espacial y visión aplicada a código.
- Entrada multimodal de imagen y texto (`image-text-to-text`) mediante la torre de visión incluida en el archivo.
- Uso de herramientas y escenarios agénticos: la poda de expertos se orientó explícitamente a "agentic tool use".
- Decodificación especulativa nativa mediante drafter DFlash2, bloque MTP y tabla de n-gramas FP8 externa.
- Ejecución con expertos enrutados en memoria de host o en disco, lo que permite inferencia en GPU de 24 GB.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en una estación de trabajo con una única GPU de 24 GB: el modelo puede servir autocompletado y generación de funciones manteniendo los expertos enrutados en RAM de host (`--expert-residency host`), lo que reduce la VRAM necesaria a la de los pesos densos y la caché KV.
- Entornos con poca memoria de host: con `--expert-residency disk` los expertos permanecen en el archivo `.ninfer`, permitiendo arrancar el modelo en máquinas con menos RAM a cambio de mayor latencia por lectura de disco.
- Revisión de capturas de pantalla y diagramas: al incluir torre de visión, el modelo puede recibir una imagen de interfaz o de arquitectura junto con una pregunta en texto y devolver código o explicaciones.
- Flujos agénticos de edición de repositorio: la poda de expertos priorizó el uso de herramientas y el razonamiento multi-paso, por lo que encaja en bucles de agente que invocan herramientas de búsqueda y edición.
- Despliegue mediante contenedor: la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` permite levantar el servidor `ninfer-serve` en Linux o Windows con CUDA 13.4 sin compilar el runtime.
- Evaluación comparativa de técnicas de compresión: el repositorio sirve como referencia reproducible para medir el impacto de poda de expertos y cuantización de ~3,5 bits sobre calidad de código, usando la primera y la segunda compilación de pesos como puntos de comparación.
- Servicio con contexto de 32k tokens: los ejemplos de la model card arrancan con `--max-context 32768`, adecuado para ficheros de código de tamaño medio y conversaciones multi-turno largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona cualitativamente que la segunda compilación de ISTA-DASLab presenta "menos bucles y mejores puntuaciones de código" que la primera, sin cifras.

## Requisitos de hardware

- VRAM: el modelo está diseñado para ejecutarse en una sola tarjeta NVIDIA de 24 GB. El archivo de pesos ocupa 30,75 GiB, por lo que no cabe íntegro en VRAM y los expertos enrutados se colocan en host o en disco.
- Memoria de host: con `--expert-residency host` la model card indica reservar 25,1 GB de RAM para los expertos; la tabla de n-gramas FP8 añade 48,38 GiB de archivo en disco.
- GPU recomendadas: una GPU NVIDIA con 24 GB de VRAM (el autor lo ilustra con "one 24 GB card"); no se detallan modelos concretos más allá de la imagen CUDA 13.4.
- Consumer GPU: sí cabe en tarjetas de 24 GB, una vez separados los expertos a host o disco.
- Despliegue: únicamente NInfer-all (binarios Linux/Windows o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.ninfer`.
- Latencia y throughput: no disponibles. La decodificación especulativa con DFlash2 y MTP está orientada a mejorar el rendimiento, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-all (este) | no disponible (equivalente de 1,89 bits/parámetro) | no disponible; ejemplos con 32.768 | `.ninfer` (NInfer-all) | qwen-community-license-1.0 | HF, runtime NInfer-all |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF | no disponible | no disponible | GGUF | no disponible | HF |
| incoai/Qwen3.8-Flash-Next-DFlash2 | drafter, no es un LLM completo | no disponible | no disponible | no disponible | HF |
| Unsloth/Qwen3.8-Flash-Next-GGUF | no disponible | no disponible | GGUF (incluye bloque MTP) | no disponible | HF |

Los tres modelos comparables son fuentes de los componentes de este paquete (pesos base, drafter y bloque MTP respectivamente), no alternativas equivalentes de despliegue completo.

## Limitaciones y advertencias

- Requiere un runtime específico: solo funciona con NInfer-all 2026-12-17.1 o posterior; no es portable a vLLM, llama.cpp ni Ollama en el formato `.ninfer`.
- Dependencia externa obligatoria: la tabla de n-gramas FP8 de 48,38 GiB debe descargarse aparte; sin ella el ejemplo de ejecución no funciona.
- Poda de expertos agresiva: se descartan 256 de los 512 expertos enrutados por capa, orientados a código, agentes y visión; el rendimiento en otros dominios puede degradarse respecto al modelo Qwen3.8-Flash-Next original.
- Cuantización muy agresiva (equivalente de 1,89 bits/parámetro, expertos a ~3,5 bits): es esperable una pérdida de calidad frente a cuantizaciones de 4-8 bits, así como mayor riesgo de bucles o incoherencias, que la model card reconoce al destacar la mejora de la segunda compilación.
- Mezcla de versiones y compilaciones: existe un archivo v3 antiguo con la primera compilación de pesos; la propia model card advierte de reemplazarlo si se descargó.
- Licencia qwen-community-license-1.0 (categoría `other`): no es una licencia open source estándar; hay que revisar sus condiciones de uso comercial antes de producción.
- Idiomas y sesgos: no se publica información sobre idiomas soportados ni sobre sesgos conocidos; riesgo de alucinación inherente a modelos de lenguaje y no cuantificado por el autor.
- Sin benchmarks públicos en la información disponible, por lo que no es posible verificar las afirmaciones de calidad frente a alternativas.
- El propio autor menciona que financia las alquileres de GPU para las pruebas de NInfer-all con fondos propios, lo que introduce un riesgo de continuidad de mantenimiento y soporte del runtime.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-all
- Archivo de pesos v4: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-all/blob/main/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-ninferall-v4.ninfer
- Tabla de n-gramas FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Pesos base GGUF de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF (revisión `9f47b00b7e93`)
- Modelo Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter DFlash2 de incoai: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Drafter DFlash2 en GGUF Q4_0: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF (revisión `cbe1b23f1466`)
- MTP Q8_0 shared de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF/tree/766911a6b7369840a91dbcd95f9f997acaab6cd6/MTP (revisión `766911a6b736`)
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release validada 2026-12-24.3: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-24.3
- Guía de configuración: https://iamwavecut.github.io/ninfer-all/docs/qwen3-8-flash-next.html
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all:cuda13.4`
- Artículos referenciados en los tags: arXiv 2604.18556 y arXiv 2605.00649 (no se dispone de URL directa en la información proporcionada)
