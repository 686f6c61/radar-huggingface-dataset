# RhizomeResearch/sam3.1

## Resumen

SAM 3.1 es un modelo fundacional de segmentación promptable para imágenes y vídeos desarrollado por Meta (Facebook Research). Detecta, segmenta y rastrea objetos a partir de prompts de texto o de prompts visuales (puntos, cajas y máscaras), unificando en un único modelo tareas que antes requerían arquitecturas separadas. La versión 3.1 incorpora Object Multiplex, un mecanismo de memoria compartida para el seguimiento conjunto de múltiples objetos.

Esta ficha describe la conversión publicada por RhizomeResearch para Meristax, una biblioteca de modelos multimodales en JAX/Equinox. El repositorio no contiene los pesos originales en PyTorch, sino una conversión al layout de parámetros de JAX/Equinox almacenada en safetensors, dividida en dos subcarpetas: `multiplex/` (modelo de visión, 2,08 GB) y `text/` (codificador de texto, 1,41 GB). Es, por tanto, una redistribución independiente, no un lanzamiento oficial de los autores originales.

La relevancia de esta conversión es práctica: permite ejecutar SAM 3.1 fuera del ecosistema PyTorch, sobre aceleradores con JAX, con verificación de integridad por SHA-256 de cada fichero descargado y carga directa en otra precisión o dispositivo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe tratarse como un artefacto reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 3 (vision, subcarpeta `multiplex/`) + transformer de texto causal (subcarpeta `text/`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la carga admite `dtype=` para otra precision) |
| Idiomas soportados | no disponible (prompts de texto tokenizados con tokenizador CLIP BPE) |
| Licencia | SAM License (licencia propia de Meta, no MIT ni Apache-2.0) |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Tamano del repositorio | 3,5 GB (vision 2,08 GB + texto 1,41 GB) |
| Biblioteca | meristax |
| Modelo base | facebook/sam3.1 |
| Pipeline | mask-generation |

## Arquitectura y entrenamiento

SAM 3 es un modelo fundacional unificado para segmentación promptable. Acepta dos modalidades de prompt: texto (conceptos, por ejemplo "autobús escolar amarillo") y visual (puntos, cajas y máscaras). La conversión de Meristax separa el checkpoint en dos componentes: el modelo de visión `sam31_multiplex`, con arquitectura etiquetada como `sam3`, y el codificador de texto `sam31_text`, un transformer de texto causal. Los prompts de texto se tokenizan con el tokenizador CLIP BPE, que requiere el extra `clip` de Meristax.

La novedad específica de la versión 3.1 es Object Multiplex, un enfoque de memoria compartida para el seguimiento conjunto de múltiples objetos, que reduce el coste de rastrear varios objetos simultáneamente en vídeo frente a tratarlos por separado. El paper de referencia es "SAM 3: Segment Anything with Concepts" (arXiv:2511.16719, 2025).

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card solo documenta el proceso de conversión: los pesos se transformaron al layout de parámetros de JAX/Equinox y se almacenaron como safetensors, partiendo de un archivo de Equimo 2.7.0 derivado del checkpoint original `sam3.1_multiplex.pt`. La carga construye el modelo sin asignar primero pesos aleatorios y verifica cada fichero descargado contra su digest SHA-256.

## Capacidades

- Segmentación promptable por texto: genera máscaras a partir de conceptos descritos en lenguaje natural.
- Segmentación promptable por prompts visuales: puntos, cajas y máscaras como entrada.
- Detección y segmentación de objetos en imágenes.
- Seguimiento de objetos en vídeo, con soporte de múltiples objetos simultáneos mediante Object Multiplex.
- Generación de máscaras (pipeline `mask-generation`).
- Procesamiento multimodal visión + lenguaje (codificador de texto separado).
- Ejecución en JAX con vectorización por lotes mediante `jax.vmap` (los modelos Meristax procesan un ejemplo no batcheado por llamada).
- Carga en precisión alternativa o directamente en acelerador mediante los argumentos `dtype=` y `device=`.

No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso tipo agente, audio ni modo de pensamiento extendido.

## Casos de uso

- Anotación automática de datasets de visión: dado un concepto textual, el modelo genera máscaras sobre un corpus de imágenes, lo que acelera el etiquetado de píxeles para entrenar segmentadores posteriores.
- Segmentación interactiva en herramientas de edición: el usuario marca un punto o dibuja una caja y el modelo devuelve la máscara del objeto, integrable en interfaces de retoque fotográfico o vídeo.
- Seguimiento de objetos en vídeo de vigilancia o análisis deportivo: Object Multiplex permite rastrear varios objetos a la vez con memoria compartida, útil para conteo de personas o análisis de trayectorias.
- Extracción de regiones de interés en pipelines de visión industrial: segmentar piezas o defectos a partir de prompts visuales para inspección automatizada.
- Preprocesado para modelos generativos: generar máscaras de objetos para inpainting, composición o segmentación previa a la edición.
- Investigación en JAX: servir como referencia para estudiar y modificar la arquitectura SAM 3 en un stack JAX/Equinox, con pesos verificados por hash y carga controlada de precisión.
- Búsqueda visual por concepto: localizar todos los objetos que responden a una descripción textual en un archivo de imágenes, por ejemplo inventariar vehículos o mobiliario urbano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos suman 3,5 GB en el repositorio (2,08 GB visión + 1,41 GB texto). En fp32 la huella de pesos ronda los 7 GB; en bf16/fp16, unos 3,5 GB, a lo que hay que sumar activaciones y memoria de trabajo para imágenes y vídeo.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de pesos, una GPU consumer con 8-12 GB de VRAM podría alojar los pesos en precisión reducida, aunque el pico real depende de la resolución de imagen, el número de objetos y la longitud del vídeo.
- Cabe en GPU consumer: probablemente sí en fp16/bf16 para imágenes individuales; no confirmado para vídeo con muchos objetos.
- Opciones de despliegue: Meristax (JAX/Equinox) es la vía documentada; admite `jax.vmap` para lotes y `device=` para cargar en acelerador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de segmentación esas herramientas no son el cauce natural.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM 3.1 (esta conversión) | Segmentación promptable imagen/vídeo | no disponible | no disponible | SAM License | Hugging Face (RhizomeResearch/sam3.1) |
| facebook/sam3.1 | Segmentación promptable imagen/vídeo | no disponible | no disponible | SAM License | Hugging Face (oficial) |
| SAM 2 | Segmentación promptable vídeo | no disponible | no disponible | Apache-2.0 (versión original) | Hugging Face / GitHub |
| SAM (v1) | Segmentación promptable imagen | no disponible | no disponible | Apache-2.0 | Hugging Face / GitHub |

La comparación cuantitativa de rendimiento entre estas versiones no está disponible en la información proporcionada. La diferencia principal de esta ficha frente a la versión oficial es el runtime (JAX/Equinox en lugar de PyTorch) y el formato de pesos (safetensors en layout Meristax).

## Limitaciones y advertencias

- Licencia SAM License: no es MIT ni Apache-2.0; los términos pueden cambiar en origen y deben revisarse antes de cualquier uso comercial. El repositorio incluye LICENSE y NOTICE con la atribución exigida.
- Es una conversión independiente, no una release oficial de Meta; no implica aval de los autores originales.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- Riesgo de alucinación de máscaras: como todo segmentador promptable, puede devolver regiones plausibles pero incorrectas ante prompts ambiguos o conceptos ausentes en la imagen.
- Idiomas soportados no documentados; el tokenizador CLIP BPE condiciona el comportamiento multilingüe de los prompts de texto.
- Longitud de contexto y límites de resolución no disponibles; el rendimiento en vídeos largos o con muchos objetos no está cuantificado.
- Sesgos: no documentados en la información proporcionada; cabe esperar los sesgos de los datos de entrenamiento originales de SAM 3.
- Dependencia del ecosistema Meristax: requiere la biblioteca y el extra `clip` para tokenizar prompts de texto; no hay ruta documentada a otros runtimes.
- Los modelos Meristax procesan un ejemplo no batcheado; el batching exige `jax.vmap` explícito, lo que afecta al diseño de pipelines de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RhizomeResearch/sam3.1
- Modelo base oficial: https://huggingface.co/facebook/sam3.1
- Paper SAM 3: https://arxiv.org/abs/2511.16719
- Repositorio oficial SAM 3: https://github.com/facebookresearch/sam3
- Licencia SAM: https://github.com/facebookresearch/sam3/blob/main/LICENSE
- Biblioteca Meristax: https://github.com/RhizomeResearch/meristax
- Archivo Equimo usado en la conversión: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
