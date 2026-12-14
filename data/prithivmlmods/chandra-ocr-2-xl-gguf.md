# prithivMLmods/chandra-ocr-2-XL-GGUF

## Resumen

chandra-ocr-2-XL-GGUF es una conversión a formato GGUF del modelo Chandra-OCR-2 de Datalab, un modelo de visión-lenguaje especializado en OCR de documentos. El autor del repositorio es prithivMLmods, que distribuye las cuantizaciones en formato GGUF para su uso con llama.cpp y llama-cli. El modelo base, Chandra-OCR-2, transforma imágenes y PDF en Markdown, HTML o JSON estructurado, preservando la información de layout, tablas, fórmulas matemáticas y escritura manuscrita.

El modelo resuelve el problema de convertir documentos del mundo real (informes financieros, artículos de investigación, escaneos históricos, formularios multilingües) en datos estructurados semánticamente ricos para pipelines de automatización e IA. Según la model card, alcanza un 85,9 % en olmocr y un 77,8 % en la puntuación multilingüe, con una mejora del 12 % respecto a Chandra 1. El modelo base tiene 4.326.350.848 parámetros y la model card declara soporte para más de 90 idiomas, aunque los metadatos del Hub solo listan inglés.

Esta versión GGUF incluye soporte de decodificación especulativa mediante Multi-Token Prediction (MTP), integrada en los propios pesos del modelo, y un proyector multimodal (mmproj) separado para las capacidades de visión. El repositorio ocupa 22,7 GB y ofrece cuantizaciones desde IQ4_XS (2,68 GB) hasta Q8_K_XL (5,52 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) con proyector multimodal; soporte MTP para decodificación especulativa |
| Parámetros totales | 4.326.350.848 |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | 4.096 tokens (según la prueba de ejecución incluida en la model card) |
| Tipos de cuantización | IQ4_NL, IQ4_XS, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL; proyector multimodal en BF16 y Q8_0; matriz de importancia (imatrix) |
| Idiomas soportados | Inglés según metadatos del Hub; la model card del modelo base declara más de 90 idiomas |
| Licencia | OpenRAIL |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal GGUF separado (mmproj) |

## Arquitectura y entrenamiento

Chandra-OCR-2 es un modelo multimodal de tipo visión-lenguaje que combina un codificador visual con un modelo de lenguaje para procesar imágenes y PDF y generar texto estructurado. La versión GGUF de prithivMLmods conserva esta arquitectura mediante dos componentes: el archivo principal del modelo cuantizado y un archivo mmproj (proyector multimodal) que traduce las representaciones visuales al espacio del modelo de lenguaje. El proyector se ofrece en BF16 (676 MB) o en Q8_0 (367 MB).

La innovación técnica destacada en esta conversión es la integración de Multi-Token Prediction (MTP), un formato de GGUF especializado que incorpora cabezas de predicción adicionales dentro de la arquitectura principal para predecir varios tokens futuros en un único pase forward. Esto permite decodificación especulativa sin necesidad de un modelo draft separado, acelerando la inferencia local. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- OCR de imágenes y PDF con salida en Markdown, HTML o JSON estructurado.
- Preservación de información de layout: reconstrucción de tablas complejas (incluidas celdas combinadas), detección de elementos de formulario como casillas de verificación y manejo de layouts de documentos anchos.
- Parsing de ecuaciones matemáticas y reconocimiento de escritura manuscrita.
- Extracción de diagramas y generación de descripciones de imágenes (image captioning).
- Capacidad multilingüe declarada por el modelo base (más de 90 idiomas), aunque los metadatos del Hub solo indican inglés.
- Modo de razonamiento configurable: la model card muestra ejecuciones con `--reasoning off`, lo que indica que existe un modo de razonamiento que puede activarse o desactivarse.
- Decodificación especulativa MTP integrada en los pesos para acelerar la generación local.
- Compatible con endpoints de inferencia y con el pipeline `image-text-to-text` de transformers.

## Casos de uso

- Digitalización de informes financieros: el modelo convierte estados financieros y filings en Markdown o JSON estructurado, reconstruyendo tablas con celdas combinadas y preservando el layout, lo que facilita la extracción automática de métricas para análisis posteriores.
- Procesamiento de artículos científicos: extrae texto, ecuaciones matemáticas y tablas de papers en PDF a formato Markdown, manteniendo la estructura semántica para alimentar bases de conocimiento o pipelines de recuperación.
- Automatización de entrada de formularios: reconoce casillas de verificación, campos y elementos de formulario en documentos escaneados, generando JSON estructurado que puede insertarse directamente en sistemas de gestión documental.
- Digitalización de archivos históricos: el reconocimiento de escritura manuscrita y el soporte multilingüe permiten convertir escaneos históricos en texto buscable y estructurado.
- Pipelines de automatización documental con IA: la salida en JSON o Markdown estructurado sirve como entrada para modelos de lenguaje posteriores, agentes o sistemas RAG que necesitan datos limpios y semánticamente ricos.
- Extracción de diagramas y figuras: la capacidad de captioning y extracción de diagramas permite enriquecer documentos técnicos con descripciones textuales de sus figuras.
- Despliegue local con llama.cpp: las cuantizaciones desde IQ4_XS (2,68 GB) permiten ejecutar OCR de calidad en equipos con GPU de consumo, con decodificación especulativa MTP para reducir la latencia.

## Benchmarks y rendimiento

La model card del modelo base reporta los siguientes resultados:

| Benchmark | Resultado |
|---|---|
| olmocr | 85,9 % |
| Puntuación multilingüe | 77,8 % (+12 % respecto a Chandra 1) |

Prueba de ejecución de la cuantización Q8_K_XL con proyector BF16 en NVIDIA RTX PRO 6000 Blackwell (96 GB VRAM), llama-cli, Flash Attention activado, MTP con `draft_n_max=2` y razonamiento desactivado:

| Métrica | Valor |
|---|---|
| Velocidad media de procesamiento de prompt | 1.314,02 tokens/s |
| Velocidad media de generación | 275,93 tokens/s |
| Tiempo total | 21,7 segundos |
| Longitud de contexto | 4.096 tokens |
| VRAM pico utilizada | 7,29 GiB |
| Utilización pico de GPU | 85 % |
| Capas descargadas a GPU | 99 (`-ngl 99`) |
| Caché KV (K) | q8_0 |

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con cuantizaciones IQ4 (2,68-2,77 GB de pesos más el proyector de 367-676 MB y la caché KV); aproximadamente 6-7 GB con Q8_K_XL (5,52 GB de pesos más proyector), como confirma la prueba con 7,29 GiB de pico.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell para el máximo rendimiento (probado); cualquier GPU con 8 GB o más de VRAM puede ejecutar las cuantizaciones Q4 y Q5; las cuantizaciones IQ4 caben en GPUs de consumo con 4-6 GB.
- Cabe en GPU de consumo: sí, las cuantizaciones IQ4_XS, IQ4_NL y Q4_K_XL caben en tarjetas como RTX 3060, RTX 4060 o RTX 4070; Q8_K_XL requiere al menos 8 GB.
- Opciones de despliegue: llama.cpp (llama-cli), llama-cpp, text-generation-inference, transformers, vLLM (según la model card del modelo base).
- Latencia y throughput: 1.314 tokens/s de procesamiento de prompt y 276 tokens/s de generación en RTX PRO 6000 Blackwell con Q8_K_XL, Flash Attention y MTP; 21,7 s de tiempo total para una ejecución con contexto de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| chandra-ocr-2-XL-GGUF | 4.326 M | 4.096 | OpenRAIL | GGUF | Cuantizaciones locales, MTP, proyector multimodal separado |
| Chandra-OCR-2 (base) | 4.326 M | No disponible | OpenRAIL | Safetensors | Modelo original de Datalab, vía Transformers/vLLM |
| Chandra 1 | No disponible | No disponible | No disponible | No disponible | Versión anterior; Chandra-OCR-2 mejora +12 % en multilingüe según la model card |

No se dispone de datos de otros modelos OCR comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card del modelo base declara más de 90 idiomas, pero los metadatos del Hub solo listan inglés; conviene verificar el rendimiento real en otros idiomas antes de usarlo en producción multilingüe.
- Riesgo de alucinación inherente a los modelos de visión-lenguaje, especialmente en documentos de baja calidad, escaneos degradados o layouts poco habituales.
- La longitud de contexto documentada en la prueba es de 4.096 tokens; documentos muy extensos pueden requerir segmentación o chunking.
- La licencia OpenRAIL incluye restricciones de uso (uso responsable); es necesario revisar el texto completo de la licencia antes de un despliegue comercial.
- El repositorio GGUF es una conversión de terceros (prithivMLmods), no una publicación oficial de Datalab; la calidad de las cuantizaciones puede variar respecto al modelo original en BF16.
- El modo de razonamiento debe desactivarse explícitamente (`--reasoning off`) para obtener el rendimiento mostrado en las pruebas; su activación puede alterar la latencia y el formato de salida.
- Los archivos mmproj son obligatorios para las capacidades de visión; sin ellos el modelo no procesa imágenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/chandra-ocr-2-XL-GGUF
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Licencia: https://huggingface.co/datalab-to/chandra-ocr-2/blob/main/LICENSE
