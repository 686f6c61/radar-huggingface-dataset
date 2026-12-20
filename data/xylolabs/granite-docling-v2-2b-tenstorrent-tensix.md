# Xylolabs/granite-docling-v2-2b-Tenstorrent-Tensix

## Resumen

Granite Docling V2 2B Tenstorrent Tensix es una versión cuantizada del modelo de visión-lenguaje `ibm-granite/granite-docling-v2-2b`, publicada por Xylolabs. El modelo base, desarrollado por el equipo Docling de IBM, convierte la imagen de una página en DocLang, un lenguaje de marcado que conserva el tipo, la posición y el orden de lectura de cada elemento junto con su contenido: encabezados, párrafos, listas, tablas con celdas combinadas, fórmulas LaTeX, código, imágenes con sus pies y el texto impreso en ellas, además de cabeceras y pies de página. El resultado puede exportarse a Markdown, HTML o JSON mediante `docling-core`.

La versión de Xylolabs no modifica la arquitectura, sino el formato de los pesos: empaqueta las matrices en tiles con formato `bfloat8_b` y `bfloat4_b` para hardware Tenstorrent Tensix (Blackhole y Wormhole). Se empaquetan 308 matrices; el resto de capas (embeddings, LM head, MLP de visión de anchura 4304, normas y sesgos) permanecen en BF16. Existen dos carpetas: `bfp8-packed/` (3,63 GB) y `bfp4-packed/` (2,80 GB).

Es relevante porque permite ejecutar un modelo de conversión de documentos de 2B parámetros con una precisión cercana a BF16 (KL de 0,029 en WikiText-2 con bfp8) sobre aceleradores Tenstorrent, y porque el modelo base lidera la comparativa de precisión de contenido (95,8 % de 1 − NED sobre 20.502 páginas de diez benchmarks) frente a sistemas de más del doble de tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (modelo base: granite-docling-v2-2b); pesos empaquetados en tiles Tensix bfp8/bfp4 |
| Parametros totales | 2B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4); en bfp4-packed, el decodificador de texto (192 matrices) usa bfloat4_b calibrado por activaciones y visión/connector (116 matrices) permanecen en bfloat8_b; embeddings, LM head, MLP de visión, normas y sesgos en BF16 |
| Idiomas soportados | No disponibles en la ficha; la model card del base destaca mejoras sobre inglés en chino, japonés, coreano, hindi, ruso y árabe, y en páginas mixtas chino-inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp8-packed/`, `bfp4-packed/`); se pueden verificar y desempaquetar a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base es un VLM de 2B parámetros especializado en análisis de documentos, sucesor de SmolDocling y Granite-Docling 258M. Genera DocLang en una sola pasada, codificando tipo de elemento, caja delimitadora y orden de lectura junto al contenido. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La contribución de Xylolabs es de cuantización: empaqueta 308 matrices en tiles Tensix con `bfloat8_b` y `bfloat4_b`, manteniendo en BF16 las capas sensibles. Según las mediciones publicadas en H200 (PyTorch 2.15.0+cu132, TF32 desactivado) frente a BF16:

| Carpeta | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 | DocLang tokens | Step-0 PCC |
|---|---:|---:|---:|---:|---:|---|---:|
| bfp8-packed | 3,63 GB | 0,029164 | 92,26 % | 0,014018 | 93,44 % | 70/70 | 0,999787 |
| bfp4-packed | 2,80 GB | 0,252727 | 69,70 % | 0,409505 | 68,81 % | 66/70 | 0,990294 |

## Capacidades

- Conversión de imagen de página a DocLang con estructura completa: encabezados, párrafos, listas, tablas (incluidas celdas combinadas y de cabecera), fórmulas LaTeX, código, imágenes con pie y texto interno, cabeceras y pies.
- Exportación del resultado a Markdown, HTML o JSON con `docling-core`.
- Prompt selectivo: se puede pedir solo tablas, solo fórmulas o solo texto con cajas, y el modelo no decodifica el resto.
- Descripción de imágenes mediante el prompt `[<detailed>]`.
- Multilingüe, con mejora notable sobre el modelo de 258M en chino, japonés, coreano, hindi, ruso, árabe y páginas mixtas.
- Lectura de texto manuscrito y formularios, con menor precisión que el texto impreso.
- Decodificación especulativa MTP en vLLM (aproximadamente 10 páginas/s en una H100 con MTP y 7 sin él).
- No se documentan tool calling, agentes ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Digitalización masiva de archivos: procesar lotes de PDFs escaneados convirtiendo cada página a DocLang y exportando a JSON o Markdown con `docling-core`, aprovechando el rendimiento de unas 10 páginas/s en H100.
- Extracción de tablas financieras o técnicas: solicitar solo las tablas para obtener celdas combinadas y cabeceras estructuradas sin decodificar el resto de la página.
- Conversión de artículos científicos: capturar fórmulas LaTeX, figuras con pies y referencias en una única generación, exportando a Markdown para alimentar bases de conocimiento.
- Procesamiento de formularios manuscritos: leer notas y campos escritos a mano en digitalizaciones de archivo, con la advertencia de menor precisión frente a texto impreso.
- Indexación para RAG documental: generar representaciones estructuradas con cajas delimitadoras que permitan búsqueda por posición y tipo de elemento en pipelines de recuperación.
- Transcripción de documentación multilingüe: tratar páginas mixtas chino-inglés o documentos en árabe, hindi o ruso con mayor calidad que el modelo de 258M.
- Despliegue en aceleradores Tenstorrent: ejecutar la versión bfp8 en Blackhole o Wormhole para reducir el tamaño de pesos a 3,63 GB manteniendo un KL de 0,029 respecto a BF16.

## Benchmarks y rendimiento

Datos del modelo base publicados en la model card:

| Metrica | Valor |
|---|---|
| Contenido 1 − NED agrupado (20.502 páginas, 10 benchmarks) | 95,8 % |
| Distancia de edición frente a Granite-Docling 258M | 4,2 % frente a 23,3 % |
| Velocidad en una H100 con vLLM y MTP | ~10 páginas/s |
| Velocidad en una H100 sin MTP | ~7 páginas/s |

Datos de fidelidad de la cuantización (H200, frente a BF16): incluidos en la tabla de la sección de arquitectura. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos empaquetados ocupan 3,63 GB (bfp8) y 2,80 GB (bfp4); a BF16 tras desempaquetar, aproximadamente 4 GB solo de pesos, más overhead de activaciones y visión.
- GPU recomendadas: H100 para el rendimiento citado (~10 páginas/s con vLLM y MTP); H200 para las mediciones de fidelidad; el tamaño de 2B permite GPUs consumer de gama alta (RTX 4090) en BF16 o cuantizaciones adicionales.
- Hardware objetivo de esta versión: aceleradores Tenstorrent Tensix (Blackhole, Wormhole), previa verificación y desempaquetado con `tensix-bfp-gptq`.
- Opciones de despliegue: Transformers, vLLM (con decodificación especulativa MTP) y MLX para el modelo base; para esta versión, el flujo `tensix_bfp.packed verify` y `unpack` a BF16.
- Latencia y throughput: ~10 páginas/s en una H100 con vLLM y MTP; ~7 páginas/s sin MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión de contenido (1 − NED) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B (esta versión, bfp8/bfp4) | 2B | No disponible | 95,8 % (modelo base) | Apache-2.0 | Hugging Face, pesos Tensix |
| Granite-Docling 258M | 258M | No disponible | Distancia de edición 23,3 % (frente a 4,2 %) | Apache-2.0 | Hugging Face |
| SmolDocling-256M-preview | 256M | No disponible | No disponible | No disponible | Hugging Face |
| Granite Docling V2 500M | 500M | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantización bfp4 reduce notablemente la fidelidad: KL de 0,253 en WikiText-2 y top-1 del 69,70 %, frente a 0,029 y 92,26 % en bfp8; para producción se recomienda bfp8 salvo restricciones severas de memoria.
- El texto manuscrito se lee con menor precisión que el impreso.
- Los idiomas soportados no están listados en la ficha; las mejoras multilingües citadas provienen de la model card del modelo base.
- Es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los pesos están en formato empaquetado Tensix y requieren verificación y desempaquetado con `tensix-bfp-gptq` antes de usarse en otros entornos.
- Licencia Apache-2.0, permisiva para uso comercial, heredada del modelo base.
- No se documentan riesgos específicos de alucinación ni sesgos en la información disponible; al ser un modelo de conversión de documentos, los errores se manifiestan como omisiones o malinterpretaciones de estructura.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-2b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe técnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Docling: https://github.com/docling-project/docling
- docling-core: https://github.com/docling-project/docling-core
- Hermano de 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- SmolDocling-256M-preview: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Paper citado en tags: https://arxiv.org/abs/2305.03393
