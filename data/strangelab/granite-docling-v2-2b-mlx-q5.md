# strangelab/granite-docling-v2-2b-mlx-q5

## Resumen

Granite Docling V2 2B MLX Q5 es una cuantización comunitaria del modelo multimodal ibm-granite/granite-docling-v2-2b de IBM, publicada por el usuario strangelab. El modelo original es un sistema image-text-to-text especializado en parsing de documentos: convierte imágenes de páginas (PDF renderizado, capturas, escaneos) en Markdown estructurado, con especial énfasis en reconocimiento de tablas, fórmulas y estructura de layout. Esta versión concreta está empaquetada para MLX, el framework de Apple para ejecución en silicio de la serie M.

La aportación de esta ficha no es un modelo nuevo, sino una recompresión: usa pesos de lenguaje en 5 bits y embeddings de tokens atados en 6 bits, mientras que los 463 tensores de visión en BF16 se mantienen idénticos byte a byte a la release MLX de 8 bits de IBM. El archivo principal de pesos ocupa 2,163 GB, un 22,2 % menos que el de IBM (2,779 GB) y un 7,8 % menos que la build pública de 6 bits. Con 2.201.851.376 parámetros, el objetivo es ejecutar parsing documental de calidad en un Mac sin GPU dedicada.

Es relevante para desarrolladores que quieran integrar Docling con modelos VLM locales en Apple Silicon y para quienes prioricen el tamaño de descarga sobre la fidelidad absoluta en tablas muy densas. La licencia Apache 2.0 del checkpoint original se mantiene, lo que facilita uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (arquitectura del base ibm-granite/granite-docling-v2-2b; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 2.201.851.376 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos de lenguaje en 5 bits, embeddings de tokens atados en 6 bits, tensores de vision en BF16 (463 tensores identicos a la release MLX 8-bit de IBM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repo | 2,2 GB (archivo principal de pesos: 2,163 GB) |
| Modelo base | ibm-granite/granite-docling-v2-2b (relacion: quantized) |
| Libreria de inferencia | MLX (mlx-vlm 0.8.1) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el numero de tokens de entrenamiento ni la composicion del dataset del modelo base en la informacion proporcionada. La model card de esta cuantizacion remite explicitamente a la model card original de IBM para arquitectura y casos de uso soportados. Lo que si se documenta es el proceso de cuantizacion: conversion desde el checkpoint original Apache 2.0 de IBM usando MLX-VLM 0.8.1, con pesos de lenguaje a 5 bits, embeddings atados a 6 bits y vision preservada en BF16 sin alteracion.

La innovacion tecnica destacable de este paquete es la preservacion exacta de los tensores de vision (identicos byte a byte a la release MLX de 8 bits de IBM) combinada con una reduccion agresiva de los pesos de lenguaje, lo que permite bajar el tamano de descarga manteniendo buena parte de la precision en reconocimiento de tablas. La model card menciona tambien la posibilidad de usar un drafter MTP (multi-token prediction) opcional en Docling; los experimentos de precision reportados se hicieron con MTP desactivado.

## Capacidades

- Conversion de imagenes de documentos (PDF renderizado, escaneos, capturas) a Markdown estructurado.
- Reconocimiento de tablas con preservacion de filas, columnas y posicion de celdas.
- Parsing de estructura de layout: secciones, parrafos, listas y contenido tabular.
- Procesamiento image-text-to-text conversacional segun el pipeline declarado.
- Integracion con Docling mediante el preset `granite_docling_v2_2b` y el motor MLX.
- Ejecucion local en Apple Silicon sin GPU dedicada.
- Soporte de tool calling, agentes multi-paso, vision general, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada (la model card no lista idiomas; los ejemplos de evaluacion incluyen tablas en frances de Insee, pero no se declara cobertura linguistica).

## Casos de uso

- Digitalizacion de tablas financieras y presupuestarias: el modelo convierte crops de PDF en Markdown con celdas posicionadas, adecuado para pipelines contables donde importa la posicion exacta del valor. La model card reporta 295/305 valores numericos recuperados en la celda correcta sobre tablas de Insee a 180 DPI.
- Extraccion de tablas de articulos cientificos: con 562/605 aciertos en 15 tablas frescas de articulos, sirve para poblar bases de datos de resultados experimentales, aunque requiere verificacion en tablas de muchas columnas.
- Procesamiento local de PDF en Mac para equipos de investigacion: al ejecutarse sobre MLX en Apple Silicon, permite parsing documental sin enviar documentos a la nube, util para material confidencial.
- Integracion en Docling para conversion masiva: el snippet de la model card muestra como sustituir el repo por defecto en el preset de 2B, lo que facilita desplegar esta cuantizacion en flujos Docling existentes.
- Extraccion de tablas de informes oficiales (por ejemplo, estadisticas publicas): los experimentos con tablas mensuales y anuales de Insee demuestran recuperacion de valores con puntuacion decimal impresa, util para replicar series estadisticas.
- Prototipado rapido de pipelines RAG sobre documentos: la salida Markdown estructurada alimenta directamente indexadores y bases vectoriales, con un modelo de 2,2 GB que cabe en un portatil.
- Validacion cruzada de extracciones: al comparar la salida de esta cuantizacion con la de IBM 8-bit se detectan discrepancias estructurales en tablas densas, lo que sirve como control de calidad en produccion.

## Benchmarks y rendimiento

Los datos de la model card son medidas de precision de extraccion, no benchmarks estandar de LLM. Se comparan tres variantes (IBM MLX 8-bit, esta cuantizacion y una build publica MLX 6-bit), todas con Docling 2.156.0 y MTP desactivado. El criterio exige etiqueta de fila unica y misma posicion de celda para cada valor comprobado.

| Entrada | IBM MLX 8-bit | Esta cuantizacion (Q5) | MLX 6-bit publica |
|---|---:|---:|---:|
| Encuesta reportada | 113/114 | 113/114 | 113/114 |
| 15 tablas frescas de articulos | 568/605 | 562/605 | 561/605 |
| Cinco tablas anteriores de articulos | 224/333 | 209/333 | 207/333 |
| Tablas Insee (4 crops, valores numericos) | 295/305 | 295/305 | no reportado |

Notas de la model card: en la encuesta, las dos tablas de cuerpo conservaron su anchura de 39 columnas; la build 6-bit publica anadio siete columnas a una tabla. Los 15 fallos adicionales en el panel anterior provinieron de una unica tabla de 37 columnas. En el ejemplo del PDF de horarios adjunto, tanto IBM MLX como este paquete devolvieron dos tablas de 9x5 cuando cada tabla fuente tenia 10 filas y cuatro columnas, cometiendo el mismo error estructural. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: el archivo principal de pesos ocupa 2,163 GB; en la practica se necesita memoria unificada adicional para el contexto y las activaciones. No se especifica un minimo oficial en la informacion proporcionada.
- Plataforma: Apple Silicon con MLX (libreria mlx y mlx-vlm 0.8.1). No se documenta soporte para CUDA en esta release.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente a esta build MLX; para esas GPU habria que usar el checkpoint original de IBM en otro runtime.
- Cabe en consumer GPU: el modelo esta pensado para Mac con memoria unificada; no se detalla que modelos concretos de Mac se han probado.
- Opciones de despliegue: Docling 2.156.0 con motor MLX (MlxVlmEngineOptions) y mlx-vlm 0.8.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/granite-docling-v2-2b-mlx-q5 (esta ficha) | 2.201.851.376 | no disponible | Parsing documental, MLX 5-bit | Apache 2.0 | Hugging Face, 2 descargas |
| ibm-granite/granite-docling-v2-2b (MLX 8-bit de IBM) | mismo base | no disponible | Parsing documental, MLX 8-bit | Apache 2.0 | Hugging Face |
| Build publica MLX 6-bit (referenciada en la model card, sin identificador) | mismo base | no disponible | Parsing documental, MLX 6-bit | no disponible | Hugging Face |

Frente a la release de IBM, esta cuantizacion reduce el archivo de pesos un 22,2 % (2,163 GB frente a 2,779 GB) a costa de una perdida modesta de precision en tablas densas (562/605 frente a 568/605 en tablas frescas; 209/333 frente a 224/333 en el panel anterior). Frente a la build 6-bit publica, es un 7,8 % mas pequena y obtiene una precision ligeramente superior en los paneles medidos (562 frente a 561 y 209 frente a 207). No se dispone de comparativas con otros modelos de parsing documental en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad en tablas densas: los 15 fallos adicionales del panel anterior se concentran en una tabla de 37 columnas; conviene verificar la posicion de celdas cuando los valores individuales importan.
- Errores estructurales compartidos con IBM: en el PDF de horarios de ejemplo, ambas variantes devolvieron dos tablas de 9x5 en lugar de tablas de 10 filas y cuatro columnas, por lo que la cuantizacion no corrige fallos del modelo base.
- No es un modelo de proposito general: esta especializado en parsing documental; no se documentan capacidades de codigo, matematicas, agentes o tool calling.
- Idiomas soportados no declarados: aunque se evalua con tablas en frances, no hay lista oficial de idiomas; el uso en otros idiomas requiere validacion propia.
- Longitud de contexto no disponible: no se puede garantizar el procesamiento de documentos muy extensos en una sola pasada.
- Dependencia de versiones concretas: la model card fija Python 3.12, Docling 2.156.0 y mlx-vlm 0.8.1; otras versiones pueden alterar el comportamiento.
- Solo MLX: no hay pesos GGUF ni soporte CUDA documentado en esta release, lo que limita el despliegue fuera de Apple Silicon.
- Licencia Apache 2.0 heredada del checkpoint original: permite uso comercial, pero conviene revisar los terminos del modelo base de IBM y de Docling.
- Riesgo de alucinacion en celdas: como todo VLM, puede generar valores plausibles en celdas ilegibles; la model card insiste en comprobar la colocacion contra la fuente.
- Madurez baja: 2 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/strangelab/granite-docling-v2-2b-mlx-q5
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Checkpoint original de IBM (revision citada): https://huggingface.co/ibm-granite/granite-docling-v2-2b/tree/1a542535d21bf6cc423f9b0fa96e94641b65217a
- Informe de la encuesta (Docling issue 5705): https://github.com/docling-project/docling/issues/5705
- Informe del PDF de horarios (Docling issue 3698): https://github.com/docling-project/docling/issues/3698
- Dataset de tablas de articulos PubTables-v2: https://huggingface.co/datasets/kensho/PubTables-v2
- Tablas mensuales de Insee: https://www.insee.fr/fr/statistiques/8726809
- Tablas anuales de Insee: https://www.insee.fr/fr/statistiques/8726461
- PDF de ejemplo (ScheduleTable): https://github.com/user-attachments/files/29341447/ScheduleTable.pdf
