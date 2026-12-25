# Xylolabs/granite-docling-v2-500m-MLX-8bit

## Resumen

Granite Docling V2 500M es un modelo de visión-lenguaje de 500 millones de parámetros desarrollado por el equipo Docling de IBM, especializado en la conversión de imágenes de páginas de documentos a DocLang, un lenguaje de marcado que registra el tipo de cada elemento, su posición en la página y su orden de lectura, además del contenido. Está pensado para sustituir a SmolDocling y a Granite-Docling 258M con una precisión muy superior y un tamaño contenido.

La variante descrita aquí es una cuantización de 8 bits en formato MLX realizada por Xylolabs sobre el modelo base `ibm-granite/granite-docling-v2-500m`, con el codificador visual y los conectores mantenidos en BF16. Ocupa 0,72 GB en disco y está pensada para ejecutarse en entornos Apple (MLX) mediante `mlx-vlm`, conservando el 98,57 % de acuerdo top-1 respecto al modelo original.

Su relevancia radica en la combinación de precisión (94,0 % de contenido 1 − NED sobre 20.502 páginas de diez benchmarks), velocidad (unas 18,5 páginas por segundo en una H100 con decodificación especulativa MTP) y un tamaño reducido que permite ejecutarlo en hardware de consumo, lo que facilita pipelines de extracción documental en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer con router de densidad aprendido para asignar presupuesto visual adaptable (64 o 256 tokens por tile) |
| Parametros totales | 500 millones en el modelo base (recuento del modelo original; el repo de la cuantización no publica recuento verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX), con codificador visual y conectores en BF16; existen variantes hermanas de 6 y 4 bits del mismo autor |
| Idiomas soportados | No disponibles en los metadatos; la model card menciona soporte reforzado en chino, japones, coreano, hindi, ruso y arabe, ademas de ingles y paginas mixtas chino-ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (0,72 GB) |

## Arquitectura y entrenamiento

Granite Docling V2 500M genera DocLang a partir de una imagen de pagina, codificando tipo de elemento, caja delimitadora, orden de lectura y contenido en una sola pasada. Incluye un router de densidad aprendido que decide cuántos tokens visuales consumir por tile: 64 en paginas ordinarias y 256 en paginas densas, como periódicos o impresión CJK pequeña. El modelo devuelve encabezados, párrafos, listas, tablas con celdas combinadas y de cabecera, fórmulas LaTeX, código, imágenes con pies y texto interior, y cabeceras y pies de página; el resultado se exporta a Markdown, HTML o JSON con `docling-core`.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La model card destaca mejoras en escritura manuscrita y multilingüismo frente a Granite-Docling 258M, y la decodificación especulativa MTP para acelerar la inferencia por vLLM. La cuantización de Xylolabs modifica exclusivamente los pesos lineales a 8 bits, dejando visión y conectores en BF16, y está documentada con un fichero NOTICE que referencia la revisión de origen (`5c755096c2bd`) y las modificaciones.

## Capacidades

- Generación estructurada de DocLang a partir de imágenes de páginas, con tipo, caja delimitadora y orden de lectura para cada elemento.
- Reconocimiento de tablas complejas (celdas combinadas y de cabecera), fórmulas LaTeX, código, listas y encabezados.
- Descripción de imágenes con el prompt `[<detailed>]`, incluyendo texto impreso dentro de las figuras.
- Prompts selectivos: pedir solo tablas, solo fórmulas o solo texto con cajas, sin decodificar el resto.
- Multilingüísmo reforzado en chino, japonés, coreano, hindi, ruso y árabe, y en páginas mixtas chino-inglés.
- Lectura de notas y formularios manuscritos, con menor precisión que el texto impreso.
- Presupuesto visual adaptable mediante router de densidad aprendido.
- Ejecución en `mlx-vlm` sobre Apple Silicon y en Transformers/vLLM según la model card del modelo original.
- Salida convertible a Markdown, HTML y JSON con `docling-core`.

## Casos de uso

- Digitalización masiva de archivo empresarial en macOS: procesamiento por lotes de escaneos con `mlx-vlm` en equipos Apple, aprovechando el modelo de 0,72 GB para extraer Markdown o JSON estructurado con orden de lectura y coordenadas.
- Extracción de tablas de informes financieros: usando un prompt selectivo de solo tablas, el modelo devuelve celdas combinadas y de cabecera sin generar el resto de la página, lo que reduce errores posteriores en pipelines de conciliación.
- Conversión de artículos científicos a Markdown con fórmulas LaTeX: las expresiones matemáticas en línea y sub/superíndices se marcan dentro del texto, facilitando la ingesta en repositorios tipo arXiv o buscadores académicos.
- Procesamiento de documentos multiidioma: páginas en chino, japonés, coreano, hindi, ruso o árabe, y mezclas chino-inglés, con el presupuesto visual ampliado automáticamente por el router cuando la densidad tipográfica lo requiere.
- Extracción de datos de formularios y notas manuscritas: el modelo lee manuscritos con mayor precisión que la generación anterior, útil para digitalización de formularios de campo o actas.
- Alimentación de sistemas RAG sobre PDFs: el modelo genera DocLang con cajas delimitadoras que permiten citar fragmentos por posición de página y orden de lectura, mejorando la trazabilidad de las respuestas.
- Catalogación de imágenes documentales: con el prompt `[<detailed>]` se obtienen pies de figura y texto interior de gráficos, útil para buscadores internos de patrimonios documentales.

## Benchmarks y rendimiento

La model card del modelo base reporta una métrica agregada: 94,0 % de contenido 1 − NED (1 menos distancia de edición normalizada) agrupado sobre 20.502 páginas de diez benchmarks, por delante de Nemotron 3.5 Parse (0,6B) y Unlimited-OCR 2 (3,3B). La distancia de edición baja del 23,3 % con Granite-Docling 258M al 6,0 %. No se publican resultados individuales de benchmarks como MMLU o HumanEval, que no aplican a esta tarea.

La cuantización de Xylolabs se evalúa frente al modelo BF16 medido en NVIDIA H200 (PyTorch 2.15.0+cu132, transformers 5.27.0):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Media KL | Top-1 | Tokens DocLang |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 0,53 GB | 0,070289 | 0,076327 | 0,124805 | 0,090474 | 83,42 % | 24/72 |
| MLX 6-bit | 0,63 GB | 0,005002 | 0,005738 | 0,024364 | 0,011701 | 95,05 % | 72/72 |
| MLX 8-bit | 0,72 GB | 0,000328 | 0,000319 | 0,008482 | 0,003043 | 98,57 % | 72/72 |

## Requisitos de hardware

- Tamaño en disco del repo: 0,7 GB (pesos de 0,72 GB). La VRAM necesaria no está cuantificada por el autor; para una referencia orientativa de pesos de 0,72 GB más overhead de activaciones y tokens visuales se sitúa por debajo de los 2 GB en inferencia, aunque es una estimación no publicada.
- Entorno objetivo de esta cuantización: Apple Silicon con MLX y `mlx-vlm`; las cifras de precisión se midieron en una H200, no en GPU de consumo.
- La model card del modelo base reporta unos 18,5 páginas por segundo en una H100 con vLLM y decodificación especulativa MTP, y unos 14 páginas por segundo sin MTP.
- Opciones de despliegue: `mlx-vlm` (esta variante), y Transformers y vLLM para el modelo base según su model card.
- La compatibilidad con GGUF o llama.cpp no está indicada en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Formato | Precisión documental | Notas |
|---|---|---|---|---|---|
| Granite Docling V2 500M (MLX 8-bit, Xylolabs) | 500 M | Apache-2.0 | MLX safetensors, 0,72 GB | 94,0 % contenido 1 − NED (modelo base); Top-1 98,57 % frente a BF16 | Orientado a Apple Silicon |
| Granite-Docling 258M | 258 M | No disponible en la información | No disponible | Distancia de edición del 23,3 % | Generación anterior; peor en multilingüe y manuscritos |
| Nemotron 3.5 Parse | 0,6 B | No disponible en la información | No disponible | Por debajo del 94,0 % | Comparado en el agrupado de 20.502 páginas |
| Unlimited-OCR 2 | 3,3 B | No disponible en la información | No disponible | Por debajo del 94,0 % | Mayor tamaño, menor precisión según la model card |
| Granite Docling V2 2B | 2 B | Apache-2.0 (no verificado en la información) | No disponible | El sistema más preciso del gráfico a unas 10 páginas/s | Hermano de mayor tamaño |

## Limitaciones y advertencias

- La model card del modelo base no garantiza precisión superior en texto manuscrito: el impreso sigue siendo más fiable.
- Riesgo de alucinación no cuantificado en la información disponible; la precisión del 94 % implica un 6 % de distancia de edición media en el agrupado de benchmarks.
- No se publica la longitud de contexto del modelo ni los idiomas oficialmente soportados en los metadatos.
- El autor de la cuantización no ha verificado el recuento de parámetros y recomienda no inferir tamaño de pesos ni VRAM a partir de él.
- El rendimiento en Apple Silicon no está publicado; las métricas de velocidad proporcionadas corresponden a H100.
- La cuantización de 4 bits reduce drásticamente la fidelidad (Top-1 83,42 %, 24/72 tokens DocLang) y solo se recomienda para entornos con memoria limitada.
- Licencia Apache-2.0, compatible con uso comercial, pero el fichero NOTICE debe consultarse para conocer las modificaciones de la cuantización.
- Exige una versión de `mlx-vlm` con soporte `granite_docling`; versiones anteriores no cargarán el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m/tree/5c755096c2bda47ca448794fb842f758dd959a58
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-6bit
- Informe técnico: https://arxiv.org/abs/2611.37727
- Paper relacionado: https://arxiv.org/abs/2305.03393
- Explorador de benchmarks: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Núcleo Docling: https://github.com/docling-project/docling-core
- Hermano 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
