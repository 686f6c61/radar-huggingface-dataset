# Xylolabs/granite-docling-v2-500m-MLX-4bit

## Resumen

Granite Docling V2 500M es un modelo de visión-lenguaje de 500 millones de parámetros desarrollado por el equipo Docling de IBM, diseñado específicamente para convertir imágenes de páginas en DocLang, un lenguaje de marcado que preserva la estructura del documento: tipos de elemento, cajas delimitadoras, orden de lectura y contenido. Sucesor de SmolDocling y Granite-Docling 258M, resuelve el problema del parseo estructurado de documentos (tablas con celdas combinadas, fórmulas LaTeX, código, imágenes con leyendas y texto impreso, cabeceras y pies) en una sola generación.

Esta ficha cubre la cuantización MLX de 4 bits publicada por Xylolabs (`Xylolabs/granite-docling-v2-500m-MLX-4bit`), que ocupa 0.53 GB con el codificador visual y los conectores mantenidos en BF16. Es relevante porque permite ejecutar el parseo de documentos en hardware Apple Silicon con MLX, con un coste de memoria muy reducido, a cambio de una pérdida de precisión medible frente a las cuantizaciones de 6 y 8 bits.

La arquitectura es un modelo image-text-to-text basado en Granite con un router de densidad aprendido que adapta el presupuesto de tokens visuales: 64 tokens por tile en páginas ordinarias y 256 en páginas densas (periódicos, impresión CJK pequeña). El modelo base declara 94.0% de contenido (1 − NED) sobre 20.502 páginas de diez benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer image-text-to-text basado en Granite, con codificador visual y router de densidad adaptativo (granite_docling) |
| Parametros totales | 500M (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (pesos por debajo de 4.5 bpw); codificador visual y conectores en BF16 |
| Idiomas soportados | No disponible en la ficha; la model card del modelo base menciona inglés, chino, japonés, coreano, hindi, ruso, árabe y páginas mixtas chino-inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Granite Docling V2 500M es un modelo multimodal de tipo image-text-to-text que procesa una imagen de página y genera DocLang, un formato de marcado que registra tipo de elemento, posición (caja delimitadora) y orden de lectura junto con el contenido. Cada elemento lleva su tipo y su bounding box; las tablas conservan la estructura completa de celdas (incluidas celdas combinadas y de cabecera), y las fórmulas en línea, subíndices y superíndices se marcan dentro del texto. La innovación destacable es el router de densidad aprendido: lee 64 tokens por tile en páginas ordinarias y re-codifica páginas densas a 256 tokens por tile, adaptando el presupuesto visual al contenido.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card del modelo base cita un informe técnico (arXiv:2611.37727) y menciona que el modelo se ejecuta en Transformers y vLLM, con decodificación especulativa MTP (multi-token prediction) para acelerar la inferencia. La cuantización MLX de 4 bits de Xylolabs mantiene el codificador visual y los conectores en BF16 y cuantifica el resto de pesos por debajo de 4.5 bits por peso.

## Capacidades

- Generación de DocLang a partir de imágenes de páginas: cabeceras, párrafos, listas, tablas con celdas combinadas y de cabecera, fórmulas LaTeX, código, imágenes con leyendas, cabeceras y pies de página.
- Exportación del resultado a Markdown, HTML o JSON mediante `docling-core`.
- Estructura explícita en la salida: cada elemento incluye su tipo y su caja delimitadora.
- Lectura de imágenes: conserva tipo, leyenda y texto impreso dentro de la imagen; el prompt `[<detailed>]` añade una descripción.
- Prompts selectivos: se puede pedir solo tablas, solo fórmulas o solo texto con cajas, y el modelo no decodifica el resto.
- Multilingüe: la model card del modelo base lo declara más fuerte que Granite-Docling 258M fuera del inglés, sobre todo en chino, japonés, coreano, hindi, ruso y árabe, y en páginas mixtas chino-inglés.
- Lectura de escritura manuscrita (notas y formularios), con menor precisión que el texto impreso.
- Inferencia con `mlx-vlm` mediante el comando `python -m mlx_vlm.generate` con prompt `<doclang>`.

## Casos de uso

- Digitalización de archivos empresariales en macOS: escanear facturas, contratos y formularios y convertir cada página a DocLang y luego a Markdown o JSON con `docling-core`, aprovechando el tamaño de 0.53 GB para ejecución local en un portátil Apple Silicon sin GPU dedicada.
- Extracción de tablas de informes financieros: pedir al modelo solo las tablas con un prompt selectivo, de modo que no decodifique el resto de la página y reduzca latencia y tokens generados, conservando celdas combinadas y de cabecera.
- Conversión de documentación técnica con fórmulas: extraer ecuaciones LaTeX, subíndices y superíndices junto con el texto circundante para alimentar una base de conocimiento o un motor de búsqueda técnica.
- Procesamiento de periódicos y páginas densas: el router de densidad re-codifica estas páginas a 256 tokens por tile, lo que permite mantener la precisión en columnas estrechas y tipografía pequeña sin aumentar el coste en páginas ordinarias.
- Accesibilidad y archivado: generar representaciones estructuradas en HTML o JSON de documentos escaneados para lectores de pantalla o para almacenamiento a largo plazo con orden de lectura preservado.
- OCR multilingüe en dispositivos: procesar páginas en chino, japonés, coreano, hindi, ruso o árabe en local, con la ventaja declarada del modelo base frente a Granite-Docling 258M en estos idiomas.
- Digitalización de notas manuscritas y formularios: extraer texto de notas y campos rellenados a mano, con la advertencia de que el texto impreso sigue siendo más preciso.

## Benchmarks y rendimiento

La model card de la cuantización MLX de 4 bits publica métricas de fidelidad frente a BF16, medidas en NVIDIA H200 con PyTorch 2.15.0+cu132 y transformers 5.27.0, sobre WikiText-2, chat, texto reservado y un prompt de página DocLang:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Tokens DocLang |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0.53 GB | 0.070289 | 0.076327 | 0.124805 | 0.090474 | 83.42% | 24/72 |
| Xylolabs MLX 6-bit | 0.63 GB | 0.005002 | 0.005738 | 0.024364 | 0.011701 | 95.05% | 72/72 |
| Xylolabs MLX 8-bit | 0.72 GB | 0.000328 | 0.000319 | 0.008482 | 0.003043 | 98.57% | 72/72 |

La model card del modelo base declara 94.0% de contenido (1 − NED) agrupado sobre 20.502 páginas de diez benchmarks, por delante de Nemotron 3.5 Parse (0.6B) y Unlimited-OCR 2 (3.3B), y una distancia de edición que baja del 23.3% de Granite-Docling 258M al 6.0%. También declara unas 18.5 páginas por segundo en una H100 con vLLM y decodificación especulativa MTP, y unas 14 sin ella. No se han publicado resultados de benchmarks de la cuantización MLX de 4 bits sobre los benchmarks de parseo de documentos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0.5 GB y la model card indica 0.53 GB de pesos en 4 bits; los pesos del codificador visual y los conectores en BF16 añaden una cantidad no cuantificada. El alcance del recuento de parámetros no está verificado.
- GPU recomendadas: el modelo base se ejecuta en NVIDIA H100 (donde se declaran las cifras de rendimiento con vLLM) y las métricas de precisión se midieron en H200; esta build MLX está pensada para Apple Silicon (M1/M2/M3/M4).
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; las cuantizaciones 6-bit (0.63 GB) y 8-bit (0.72 GB) del mismo autor son alternativas si hay memoria disponible.
- Opciones de despliegue: `mlx-vlm` para esta build MLX; el modelo base admite Transformers y vLLM.
- Latencia y throughput estimados: no disponibles para la build MLX; para el modelo base en una H100 con vLLM, unas 18.5 páginas por segundo con MTP y unas 14 sin MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 500M (este, 4-bit MLX) | 500M | No disponible | 83.42% Top-1 y Mean KL 0.090474 frente a BF16 en la evaluacion de Xylolabs | Apache-2.0 | Hugging Face, libreria mlx |
| Granite-Docling 258M | 258M | No disponible | Distancia de edicion del 23.3% (frente al 6.0% de V2 500M según el modelo base) | No disponible | Hugging Face |
| Granite Docling V2 2B | 2B | No disponible | Hermano mayor de la familia; hasta 94.0% de contenido para la familia V2 | No disponible | Hugging Face |
| Nemotron 3.5 Parse | 0.6B | No disponible | Por debajo de Granite Docling V2 en el agregado de 20.502 paginas | No disponible | No disponible |
| Unlimited-OCR 2 | 3.3B | No disponible | Por debajo de Granite Docling V2 en el agregado de 20.502 paginas | No disponible | No disponible |
| SmolDocling-256M-preview | 256M | No disponible | Predecesor de la familia; sin cifras en la informacion disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantización de 4 bits degrada la fidelidad de forma apreciable: 83.42% de Top-1 y 24 de 72 tokens DocLang correctos, frente a 95.05% y 72/72 en 6 bits y 98.57% y 72/72 en 8 bits. Es una build indicada para configuraciones con memoria limitada, no para máxima precisión de parseo.
- La divergencia KL frente a BF16 es más alta en texto reservado (0.124805) que en WikiText-2 (0.070289), lo que sugiere mayor pérdida fuera de la distribución de entrenamiento.
- La model card del modelo base reconoce que la lectura de texto impreso es más precisa que la de escritura manuscrita.
- Riesgo de alucinación y de errores de estructura en tablas complejas o tipografía muy pequeña no cuantificado en la información disponible.
- La lista de idiomas soportados no está publicada en la ficha de esta cuantización; las capacidades multilingües son declaraciones del modelo base.
- Licencia Apache-2.0, que permite uso comercial, pero se debe revisar el fichero NOTICE para conocer la revisión de origen y las modificaciones introducidas por la cuantización.
- El alcance del recuento de parámetros no está verificado por el autor de la ficha; el tamaño de pesos (0.53 GB) y los requisitos de VRAM deben considerarse estimaciones de la model card.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Revision del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m/tree/5c755096c2bda47ca448794fb842f758dd959a58
- Cuantizacion MLX 6-bit del mismo autor: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-6bit
- Cuantizacion MLX 8-bit del mismo autor: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-8bit
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Repositorio docling-core: https://github.com/docling-project/docling-core
- Hermano 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Predecesor Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Predecesor SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
