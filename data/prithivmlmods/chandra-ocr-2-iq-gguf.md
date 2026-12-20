# prithivMLmods/chandra-ocr-2-IQ-GGUF

## Resumen

chandra-ocr-2-IQ-GGUF es un repositorio de cuantizaciones GGUF del modelo Chandra-OCR-2, desarrollado originalmente por Datalab y reempaquetado por prithivMLmods para su uso en llama.cpp y entornos de inferencia local. Chandra-OCR-2 es un modelo multimodal de tipo image-text-to-text especializado en OCR de alta precisión: convierte imágenes y PDF en Markdown, HTML o JSON estructurado, preservando el layout original del documento.

El modelo base cuenta con aproximadamente 4.326 millones de parámetros y, según la model card, cubre más de 90 idiomas con resultados SOTA en olmocr (85,9 %) y una puntuación multilingüe de 77,8 %, lo que supone una mejora del 12 % frente a Chandra 1. Destaca en la reconstrucción de tablas complejas (incluidas celdas combinadas), ecuaciones matemáticas, escritura manuscrita, elementos de formulario como casillas de verificación y documentos de layout amplio.

La relevancia de este repositorio reside en que ofrece variantes cuantizadas desde 2 bits (IQ2) hasta 8 bits (Q8), además de una variante con Multi-Token Prediction (MTP) que integra decodificación especulativa directamente en los pesos, acelerando la inferencia local sin necesidad de un modelo borrador separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text con Multi-Token Prediction (MTP) y decodificación especulativa |
| Parametros totales | 4.326.350.848 (~4,33 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL |
| Idiomas soportados | Inglés (etiqueta del repo); el modelo base declara más de 90 idiomas |
| Licencia | openrail |
| Formato de pesos | GGUF (con archivo mmproj-bf16.gguf para la proyección multimodal) |

## Arquitectura y entrenamiento

La model card describe Chandra-OCR-2 como un modelo multimodal de tipo image-text-to-text que genera texto estructurado a partir de imágenes y PDF. La arquitectura concreta (transformer, híbrida, etc.) no se detalla en la información disponible, aunque el repositorio incluye un archivo de proyección multimodal (`mmproj-bf16.gguf`, 676 MB) que confirma la presencia de un codificador visual conectado a un modelo de lenguaje.

La innovación técnica destacada es MTP (Multi-Token Prediction): las cuantizaciones MTP GGUF incorporan cabezas de salida adicionales dentro del modelo principal que predicen varios tokens futuros en un solo pase, integrando decodificación especulativa sin un modelo borrador externo. Las cuantizaciones IQ se generaron mediante calibración con una importance matrix (`chandra-ocr-2.imatrix.gguf`, 6,28 MB) para reducir la perplejidad. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- OCR de imágenes y PDF con salida en Markdown, HTML o JSON estructurado.
- Preservación de layout: reconstrucción de tablas complejas, incluidas celdas combinadas.
- Reconocimiento de escritura manuscrita.
- Análisis de ecuaciones matemáticas.
- Detección de elementos de formulario, como casillas de verificación.
- Extracción de diagramas y generación de descripciones de imágenes (captioning).
- Procesamiento de documentos de layout amplio (wide-document layouts).
- Capacidad multilingüe: el modelo base declara más de 90 idiomas.
- Decodificación especulativa integrada mediante MTP para acelerar la inferencia local.
- Compatibilidad con llama.cpp, llama-cli y text-generation-inference.

## Casos de uso

- Digitalización de expedientes financieros: el modelo convierte informes anuales y estados financieros en PDF a Markdown o JSON estructurado, preservando tablas con celdas combinadas, lo que facilita su carga en pipelines de análisis y bases de datos.
- Extracción de datos de artículos de investigación: transforma papers con ecuaciones matemáticas y figuras en Markdown limpio, manteniendo la notación matemática y la estructura de secciones para su indexación o revisión.
- Procesamiento de formularios multilingües: detecta casillas de verificación, campos y texto en documentos administrativos en varios idiomas, generando JSON listo para validación automática.
- Digitalización de archivos históricos escaneados: reconoce escritura manuscrita y documentos degradados, produciendo transcripciones estructuradas para proyectos de preservación digital.
- Automatización de flujos documentales en empresa: integrado mediante llama.cpp o TGI, convierte facturas, contratos y albaranes en datos estructurados que alimentan sistemas ERP o RPA.
- Generación de descripciones de diagramas técnicos: extrae y describe diagramas e imágenes de documentación técnica para bases de conocimiento o asistentes internos.
- Despliegue en entornos con recursos limitados: las variantes IQ2 e IQ3 (entre 1,68 GB y 2,26 GB) permiten ejecutar OCR de calidad razonable en equipos sin GPU dedicada o con VRAM reducida.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| olmocr | 85,9 % | Dato declarado en la model card del modelo base |
| Puntuación multilingüe | 77,8 % | +12 % frente a Chandra 1 |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~2 GB (IQ2_XXS, 1,68 GB de pesos) y ~6 GB (Q8_K_XL, 5,52 GB de pesos), más el archivo de proyección multimodal de 676 MB y el margen de contexto.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM es suficiente para las cuantizaciones de 4 bits; para Q8 se recomienda 8 GB o más. En servidor, A100, H100 o L40S ofrecen margen sobrado.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB) o RTX 4090 (24 GB), incluso en las cuantizaciones más grandes.
- Opciones de despliegue: llama.cpp (llama-cli), text-generation-inference, y según la model card del base, HuggingFace Transformers y vLLM para el modelo sin cuantizar.
- Latencia y throughput: no disponible; la variante MTP con decodificación especulativa está diseñada para acelerar la inferencia local, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chandra-ocr-2-IQ-GGUF | ~4,33 B | no disponible | olmocr 85,9 %; multilingüe 77,8 % | openrail | GGUF en Hugging Face |
| Chandra 1 | no disponible | no disponible | 12 % inferior en multilingüe según la model card | no disponible | modelo base de Datalab |
| Alternativas OCR multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con Chandra 1, del que se indica una mejora del 12 % en la puntuación multilingüe. No se han proporcionado datos de otros modelos OCR comparables.

## Limitaciones y advertencias

- La etiqueta de idioma del repositorio es únicamente inglés, aunque el modelo base declara más de 90 idiomas; conviene validar el rendimiento en castellano antes de usarlo en producción.
- Las cuantizaciones IQ2 e IQ3 presentan pérdida de calidad notable, según la propia model card; para producción se recomiendan IQ4_NL, IQ4_XS, Q4_K_XL, Q5_K_XL o Q6_K_XL.
- Riesgo de alucinación en documentos degradados, manuscritos ambiguos o layouts muy complejos; se recomienda validación humana en flujos críticos.
- La licencia openrail impone condiciones de uso; es necesario revisar el enlace de licencia del modelo base antes de un uso comercial.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento con documentos no ingleses.
- El tamaño del repositorio (38,5 GB) incluye todas las variantes; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/chandra-ocr-2-IQ-GGUF
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Licencia del modelo base: https://huggingface.co/datalab-to/chandra-ocr-2/blob/main/LICENSE
