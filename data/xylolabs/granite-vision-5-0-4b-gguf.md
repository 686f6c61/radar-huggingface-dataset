# Xylolabs/granite-vision-5.0-4b-GGUF

## Resumen

Granite Vision 5.0 4B es un modelo de lenguaje y visión (VLM) compacto desarrollado por IBM, orientado a la comprensión de documentos visuales. Este repositorio concreto, publicado por Xylolabs, contiene la versión cuantizada en formato GGUF del modelo base `ibm-granite/granite-vision-5.0-4b`, lista para ejecutarse con llama.cpp y pensada para entornos de inferencia local y despliegue ligero.

El modelo resuelve tareas de extracción de información a partir de elementos visuales complejos: gráficos, tablas, formularios, facturas y diagramas. Se posiciona como complemento de herramientas de conversión de documentos como Docling, de forma que el convertidor parsea la página y Granite Vision enriquece el resultado extrayendo y resumiendo los elementos visuales que contiene.

La arquitectura combina un modelo de lenguaje de la familia Granite 4.1 de 3B con un codificador visual SigLIP2 (so400m-patch16-384), dando un total de 3.402.836.480 parámetros. La ventana de contexto es de 32K tokens y la licencia es Apache-2.0. Esta versión GGUF ocupa entre 1,371 GB (Q2_K) y 3,620 GB (Q8_0), lo que la hace viable en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer de lenguaje Granite 4.1 3B + codificador visual SigLIP2 so400m-patch16-384) |
| Parametros totales | 3.402.836.480 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (proyector visual en BF16 y Q8_0) |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector visual mmproj en BF16 y Q8_0 |

## Arquitectura y entrenamiento

El modelo es un VLM que empareja un modelo de lenguaje de la familia Granite 4.1 de 3B parámetros con un codificador visual SigLIP2 (so400m-patch16-384). El modelo base se obtuvo por fine-tuning sobre `ibm-granite/granite-4.1-3b` y `google/siglip2-so400m-patch16-384`. Está especializado en comprensión de documentos visuales y se entrenó con el dataset `ibm-granite/ChartNet`, orientado a la interpretación de gráficos. La model card del modelo base no detalla el número total de tokens de entrenamiento ni la composición completa del dataset.

La versión de este repositorio es una cuantización GGUF del modelo base. Incluye el proyector visual en BF16 (o en Q8_0), pero no incluye el modelo de texto en BF16. La cuantización Q8_0 es idéntica tensor a tensor a la Q8_0 de IBM. El autor publica métricas de divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2, datos de chat y texto reservado, lo que permite evaluar la pérdida de fidelidad de cada nivel de cuantización.

## Capacidades

- Comprensión de imágenes y texto combinados (image-text-to-text).
- Extracción de datos de gráficos en formato CSV y generación de resúmenes.
- Conversión de tablas complejas a formatos estructurados.
- Extracción de campos de formularios y facturas (key-value pairs).
- Descripción de imágenes, figuras y diagramas.
- Comprensión de documentos visuales como complemento de convertidores tipo Docling.
- Soporte multilingüe en doce idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Conversación multi-turno (etiqueta conversational en los metadatos).
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Extracción de datos de gráficos: el modelo puede recibir una imagen de un gráfico y devolver los datos subyacentes en CSV junto con un resumen, lo que resulta adecuado para informes financieros o dashboards que solo están disponibles como imagen.
- Digitalización de tablas complejas: convierte tablas de documentos escaneados en formatos estructurados, integrándose en pipelines de extracción de datos donde se necesita preservar la estructura de filas y columnas.
- Procesamiento de facturas y formularios: captura campos clave (key-value pairs) de facturas y formularios, útil en flujos de contabilidad y gestión documental.
- Enriquecimiento de pipelines de conversión de documentos: combinado con Docling, el convertidor parsea la página y Granite Vision extrae y resume los elementos visuales (figuras, diagramas, tablas), mejorando el resultado final.
- Descripción de figuras y diagramas técnicos: genera descripciones textuales de imágenes y diagramas para documentación técnica o accesibilidad.
- Procesamiento local en GPU de consumo: gracias a sus cuantizaciones de 2 a 3,6 GB, puede desplegarse en una RTX 4090 o RTX 3090 (24 GB) con contexto de 32K para tareas de extracción documental en local.
- Búsqueda y recuperación documental multimodal: junto con Granite Embedding Vision, permite indexar y localizar contenido entre texto e imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 1,371 GB | 0,272738 | 75,980% | 0,312677 | 79,824% | 0,440010 | 68,088% |
| Q3_K_M | 1,726 GB | 0,111102 | 83,975% | 0,097082 | 88,627% | 0,133012 | 81,510% |
| IQ4_XS | 1,895 GB | 0,040492 | 90,441% | 0,033502 | 92,775% | 0,046115 | 89,775% |
| Q4_K_S | 1,998 GB | 0,036030 | 90,760% | 0,029389 | 93,471% | 0,037883 | 89,990% |
| Q4_K_M | 2,100 GB | 0,031483 | 91,676% | 0,024903 | 93,931% | 0,031373 | 90,843% |
| Q5_K_M | 2,437 GB | 0,010159 | 95,225% | 0,008486 | 96,588% | 0,010164 | 94,333% |
| Q6_K | 2,796 GB | 0,006735 | 96,064% | 0,005162 | 97,363% | 0,005487 | 96,098% |
| Q8_0 | 3,620 GB | 0,002621 | 97,882% | 0,001736 | 98,245% | 0,001809 | 97,824% |

## Requisitos de hardware

- VRAM estimada: entre 1,371 GB (Q2_K) y 3,620 GB (Q8_0) para los pesos del modelo de texto, más 1,914 GB del proyector visual (mmproj en BF16 o Q8_0).
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada, H100 (80 GB), B200 (192 GB), B300 (288 GB), RTX PRO 6000 Blackwell (96 GB).
- Cabe en GPU de consumo: sí, en una RTX 4090 o RTX 3090 con 24 GB, usando Q8_0 (3,6 GB) y contexto de 32K.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` (requiere build b12531 o superior); también compatible con endpoints según los metadatos.
- Latencia y throughput: no disponibles en la información proporcionada.

Ejemplo de ejecución:

```sh
llama-mtmd-cli -m granite-vision-5.0-4b-Q4_K_M.gguf \
  --mmproj mmproj-model-bf16.gguf --image page.png -p "Describe this image."
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite Vision 5.0 4B (este repo, GGUF) | 3.402.836.480 | 32K | Apache-2.0 | GGUF | Cuantizaciones de 1,371 a 3,620 GB; enfoque en documentos visuales |
| Granite Docling v2 2B | 2B | no disponible | no disponible | no disponible | Convierte páginas completas (texto, layout, orden de lectura, fórmulas y tablas) |
| Granite Docling v2 500M | 500M | no disponible | no disponible | no disponible | Versión ligera de conversión de documentos |
| Granite Embedding Vision 748M r2 | 748M | no disponible | no disponible | no disponible | Indexación y búsqueda multimodal texto-imagen |

Los datos de contexto, licencia y rendimiento de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización: las versiones de baja precisión (Q2_K, Q3_K_M) presentan una pérdida notable de fidelidad (acuerdo top-1 del 68-84% en texto reservado), por lo que se recomienda Q4_K_M o superior para producción.
- El repositorio no incluye el modelo de texto en BF16; solo los pesos cuantizados y el proyector visual.
- Requiere llama.cpp build b12531 o superior; versiones anteriores pueden no funcionar.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en la extracción de datos de gráficos y tablas donde la precisión es crítica.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: aunque soporta doce idiomas, el rendimiento relativo por idioma no está documentado.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los términos del modelo base de IBM.
- El enfoque está acotado a comprensión de documentos visuales; no se documentan capacidades de tool calling, agentes o razonamiento multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Granite Docling v2 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Granite Docling v2 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Granite Embedding Vision: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Docling (repositorio): https://github.com/docling-project/docling
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa completa de cuantizaciones: BENCHMARKS.md en el repositorio
