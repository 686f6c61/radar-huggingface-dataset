# reah74/Muse-Glimmer-1.5-30B-Uncensored-RCO-STQ-Basalt-16GB

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-RCO-STQ-Basalt-16GB es una cuantización no oficial de Muse Glimmer 1.5 30B Uncensored, elaborada por el usuario reah74 y publicada el 23 de diciembre de 2026. El modelo empaqueta en un único archivo el formato propietario Basalt v2 STQ-Trellis PAIR1, diseñado para ejecutar un modelo multimodal de 30.000 millones de parámetros en una sola GPU de 16 GB de VRAM con contexto de hasta 128.000 tokens en texto. El modelo base procede de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, derivado a su vez del checkpoint original de Meta Muse Glimmer 1.5 30B (Apache-2.0).

La ficha incluye tres variantes de precisión mixta: dos basadas en asignaciones de tensor RCO (conocidas como RCO-IQ3_S y RCO-IQ3_XXS, aunque no son archivos GGUF) y una tercera que reproduce un calendario STQ de mayor fidelidad. La versión actual incorpora un borrador de decodificación especulativa DFlash2 cuantizado directamente desde el asistente BF16 de Meta, y la librería de inferencia Basalt (MIT). El modelo recibe la etiqueta `image-text-to-text`, por lo que integra codificador de visión, y declara soporte para inglés y coreano.

Su relevancia estriba en ofrecer un modelo multimodal de 30B con ventana de 128K en hardware de consumo de gama alta (16 GB), logrando velocidades de decodificación de entre 125 y 192 tokens por segundo según variante en la carga de texto de 128K. Con 27.483 descargas acumuladas, es una de las publicaciones activas en esta categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión); 52 capas, proyecciones fusionadas Q/gate/K/V, atención completa, FFN; cuantización STQ PAIR1 Hadamard/trellis con atención cuantizada por tensor; encode
r de visión heredado de Meta Muse Glimmer 1.5 30B |
| Parametros totales | ~30.000 millones (30B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en texto; 64.000 recomendado para visión con DFlash2 en 16 GB de VRAM |
| Tipos de cuantizacion | STQ-Trellis PAIR1 de precisión mixta: RCO-IQ3_XXS (~2,53 bpw), RCO-IQ3_S (~2,77 bpw), STQ 3,00bpw-Attn3,50 (~3,09 bpw); componentes no STQ en NVFP4 (embeddings, cabeza de salida, normas, encoder de visión) y pesos BF16 cuantizados con DFlash2 |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | .basalt (archivo único BASALT v2, librería basalt); pack híbrido con 1028 tensores GGUF no borrador (embeddings NVFP4, cabeza de salida, normas, encoder de visión) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B Uncensored, derivado de Meta Muse Glimmer 1.5 30B (Apache-2.0). Su columna vertebral textual es un transformer denso de 52 capas con proyecciones de atención fusionadas (Q/gate/K/V), proyección de salida de atención, y tres proyecciones FFN por capa (gate, up, down). No se trata de un MoE ni de una arquitectura híbrida SSM. Incluye un codificador de visión heredado del modelo original de Meta, que habilita el pipeline `image-text-to-text`, y un borrador de decodificación especulativa DFlash2 cuantizado de forma independiente desde el asistente BF16 original de Meta.

La cuantización, realizada por reah74, aplica STQ PAIR1 con transformada de Hadamard y trellis a las 260 proyecciones densas (52 capas × atención Q/gate/K/V, salida de atención, FFN gate/up/down) codificadas directamente desde los Safetensors BF16 del modelo sin censurar. Las variantes A y B usan asignaciones de tensores RCO públicas como señal de importancia mapeada a tasas STQ discretas (pasos nominales de 0,125 bpw, pendiente 0,75, desplazamientos 0,36 y 0,34, tasa mínima 2,125 bpw para evitar un acantilado de calidad en PAIR1); la variante C reproduce el calendario de 260 tensores del pack STQ 3,00bpw-Attn3,50 sin asignación RCO, con atención promediando ~3,50 bpw. Los pesos no STQ (embeddings NVFP4, cabeza de salida, normas y encoder de visión) permanecen sin cambios respecto al pack de referencia. No se encontraron notas sobre RLHF, DPO ni número de tokens de entrenamiento del modelo base.

## Capacidades

- Generación de texto multimodal (entrada de imagen y texto, salida de texto), según el pipeline `image-text-to-text`.
- Razonamiento textual y de código en el modelo base de 30B; no hay datos desglosados específicos del pack.
- Decodificación especulativa DFlash2 opcional para acelerar la generación de texto (hasta 192,4 tok/s en la variante B en el benchmark del autor).
- Contexto de hasta 128.000 tokens en texto; 64.000 tokens en visión con decodificación especulativa en GPU de 16 GB.
- Soporte multilingüe: inglés y coreano (etiquetas `language: en, ko`).
- Inferencia en una sola GPU de 16 GB de VRAM, con formatos de precisión mixta que permiten ajustar memoria frente a fidelidad de pesos.
- Compatibilidad con la librería Basalt v2 sin forks ni parches personalizados según el autor.
- No consta soporte declarado de tool calling, function calling, agentes multi-paso, audio ni modo thinking en la documentación proporcionada.

## Casos de uso

- Inferencia multimodal de 30B en una RTX 4090 o GPU de 16 GB para prototipado local: el pack está diseñado para caber en 16 GB manteniendo 128K de contexto en texto, lo que permite evaluar el modelo completo sin infraestructura de servidor.
- Descripción y análisis de imágenes con contexto prolongado: con 64K de contexto en visión y el encoder original, se puede emplear en transcripción de capturas, inspección de documentos visuales o análisis de vídeo fotograma a fotograma con historial largo.
- Generación de texto de terceros con tiempo real alto: la variante B (RCO-IQ3_XXS) alcanza 192,4 tok/s en 128K según la medición del autor, lo que la hace apta para asistentes conversacionales con baja latencia en una sola GPU.
- Cuantización y despliegue experimental de modelos con decodificación especulativa DFlash2: los packs incluyen el borrador cuantizado desde el asistente BF16 de Meta, por lo que sirven como referencia práctica para medir el efecto del draft model en Basalt v2 sobre la misma carga de trabajo.
- Aplicaciones en inglés y coreano: las dos lenguas declaradas cubren casos de atención al cliente, localización de contenidos o traducción con el modelo de 30B, aunque sin evaluación desglosada por idioma.
- Benchmarking de cuantización: la disponibilidad de tres puntos de bpw con NMSE medido (0,01806, 0,02977 y 0,01292 sobre 25 tensores muestreados) permite construir curvas de calidad frente a tamaño y memoria en pipelines de investigación sobre compresión de modelos.
- Evaluación de políticas sin censura en contextos de seguridad de IA: al estar cuantizado desde el modelo "Uncensored", es útil en investigación de alineamiento para estudiar respuestas sin filtrado, siempre que se cumpla la normativa aplicable.

## Benchmarks y rendimiento

Datos publicados por el autor del pack (carga de texto de 128K, una ejecución por variante, con el nuevo borrador DFlash2):

| Variante | STQ bpw real | Tamano de archivo | VRAM pico 128K | Decodificacion 128K | Vision dinamica + spec 16 | NMSE mediano de dequantizacion |
|---|---:|---:|---:|---:|---|---:|
| B - RCO-IQ3_XXS | 2,53311 | 12,222 GiB | 12,71 GiB | 192,4 tok/s | 128K superado | 0,02977 |
| A - RCO-IQ3_S | 2,76505 | 12,902 GiB | 13,38 GiB | 125,5 tok/s | 128K superado | 0,01806 |
| C - STQ 3,00bpw-Attn3,50 | 3,09155 | 13,857 GiB | 14,37 GiB | 148,6 tok/s | 64K superado; 128K fallido | 0,01292 |

El autor advierte que estas cifras no son velocidades garantizadas ni un ranking exhaustivo de inteligencia, y que las pruebas de visión usan un contexto máximo configurado con una solicitud breve de imagen, no un contexto completamente ocupado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12,2 y 13,9 GiB de tamaño de archivo; pico de 12,71 GiB (variante B), 13,38 GiB (A) y 14,37 GiB (C) con contexto 128K en texto. En visión, las variantes A y B soportan 128K dinámico con especulación; la C solo 64K en 16 GB.
- GPU recomendadas: el pack está optimizado específicamente para una GPU de 16 GB; también cabe con más margen en A100 (40/80 GB), H100 y RTX A6000. En GPUs de gama de consumo, encaja en RTX 4090 (24 GB), RTX 4080/4070 Ti Super (16 GB) y variantes de 16 GB equivalentes.
- Compatibilidad con GPU de consumo: sí, en GPUs de 16 GB o superiores; no cabe en GPUs de 8 o 12 GB.
- Opciones de despliegue: engine Basalt v2 (`libreria basalt`), con soporte de DFlash2; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI al no ser archivos GGUF estándar.
- Latencia y throughput estimados: 192,4 tok/s (variante B), 125,5 tok/s (A) y 148,6 tok/s (C) en la carga de texto de 128K del autor; no hay métricas de tiempo a primer token ni de latencia en visión.

## Comparativa con modelos similares

No hay datos medidos de otros checkpoints de Muse Glimmer 1.5 30B en la información disponible, salvo el pack de referencia del mismo autor del que derivan las statSTQ. Se ofrece comparativa cualitativa entre las tres variantes de este repositorio y el modelo sin cuantizar:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Comentario |
|---|---:|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-RCO-STQ-Basalt-16GB (variante B) | 30B | 128K (texto) | STQ-Trellis PAIR1 .basalt (~12,2 GiB) | Apache-2.0 | Pack de terceros en este repo | Menor VRAM y mayor velocidad (192,4 tok/s); más pérdida (NMSE 0,02977) |
| Misma, variante A | 30B | 128K (texto) | STQ PAIR1 .basalt (~12,9 GiB) | Apache-2.0 | Este repo | Equilibrio fidelidad/memoria; 125,5 tok/s |
| Misma, variante C | 30B | 128K texto / 64K vision en 16 GB | STQ PAIR1 .basalt (~13,9 GiB) | Apache-2.0 | Este repo | Mayor fidelidad (NMSE 0,01292); 148,6 tok/s |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | BF16 Safetensors | Apache-2.0 | Modelo base en Hugging Face | Requiere hardware de 60+ GB; no disponible en 16 GB |
| Meta Muse Glimmer 1.5 30B (original) | 30B | no disponible | BF16 / NVFP4 | Apache-2.0 | Modelo en Hugging Face | Fuente de vision y borrador; sin cuantizar |

No se han aportado benchmarks comparativos de inteligencia entre estas variantes ni con otros modelos de 30B.

## Limitaciones y advertencias

- El modelo es un derivado "Uncensored" del base de Meta; su comportamiento sin filtrado puede producir contenido inapropiado según el contexto, y su uso en producción está sujeto a las obligaciones legales y a la política de contenido aplicable.
- Riesgo de alucinación inherente a un modelo de 30B y al proceso de cuantización: el autor indica que el NMSE menor no garantiza un rendimiento superior en tareas.
- Limitación de idioma: solo inglés y coreano declarados; el rendimiento en castellano no está evaluado.
- Limitación de contexto: 128K en texto es posible en 16 GB, pero en visión dinámica con decodificación especulativa la variante C no cabe a 128K (64K sí); no está garantizado con contextos completamente ocupados.
- Las mediciones del autor son de una sola ejecución ("one run per variant") y el propio autor descarta que sirvan como ranking de inteligencia.
- El formato .basalt requiere la engine Basalt v2; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Las etiquetas RCO-IQ3_S e IQ3_XXS se refieren a tablas de asignación de importancia de origen y no al formato de pesos: estos archivos no son GGUF GSQ-RCO ni implementaciones exactas.
- Empaquetado híbrido: los pesos no STQ permanecen sin cambios respecto del pack de referencia; conviene revisar la procedencia de cada componente.
- Aviso del propio pack: la versión recomendada es el conjunto DFlashBF16; los packs RCO originales están superados y las mediciones históricas se conservan solo a modo de comparación.

## Enlaces

- Repositorio del modelo: https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-RCO-STQ-Basalt-16GB
- Variante A: https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-RCO-IQ3_S-STQ-DFlashBF16.basalt
- Variante B: https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-RCO-IQ3_XXS-STQ-DFlashBF16.basalt
- Variante C: https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-STQ-3.00bpw-Attn3.50-DFlashBF16.basalt
- Modelo base sin censurar: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Muse Glimmer 1.5 30B original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente BF16 original de Meta (fuente del borrador DFlash2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Asistente NVFP4 de Meta (packs heredados): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Referencia de asignación de tensores RCO: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/tree/main/tensor-allocation
- Calendario STQ de referencia: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Engine Basalt: https://github.com/jesdga95/basalt
- Formato PAIR1 y codebook (Sushi): https://github.com/beamivalice/sushi
- Atribución trellis (ExLlamaV3): https://github.com/turboderp-org/exllamav3
