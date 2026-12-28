# SalahALHaismawi/Nuqta-Arabic-OCR-0.8B

## Resumen

Nuqta-Arabic-OCR 0.8B es un modelo abierto de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) para árabe, desarrollado por Salah AlHaismawi junto con Mohamed Saleh Tulib y Ahmed ElSayed Mohamed Ibrahim. Con menos de 1.000 millones de parámetros, convierte imágenes de páginas escaneadas, fotografías y PDFs en árabe (libros, documentos oficiales, artículos, tablas, formularios, tarjetas de identidad y pasaportes) en texto limpio o Markdown con tablas en HTML, respetando el orden de lectura.

El modelo parte de Qwen/Qwen3.5-0.8B y se ajusta específicamente para OCR árabe con el objetivo de preservar fielmente el tashkeel (diacríticos) impresos en la página, evitando inventarlos, lo que es una debilidad conocida de los modelos generalistas. Su relevancia radica en que un modelo por debajo de 1B de parámetros supera en KITAB-Bench (CER 0.117) a Gemini-2.0-Flash (0.13) y GPT-4o (0.31) en la tarea, y en Misraj-DocOCR (MARS 77.1) se sitúa justo detrás de Baseer v2 (77.8) y por delante de Gemini-2.5-Pro y GPT-5.

Se distribuye con licencia Apache-2.0 y pesos en safetensors para la librería transformers. Su tamaño lo hace apto para despliegue en dispositivos con recursos limitados, incluidos móviles sin conexión con cuantización GGUF (alrededor de 1,6 GB de memoria), y permite ejecución completamente local para documentos sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer derivada de Qwen3.5-0.8B (pipeline image-text-to-text) |
| Parametros totales | 0.8B (según denominación del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mencionado (cuantizaciones específicas no disponibles) |
| Idiomas soportados | ar (árabe) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF mencionado en la model card |

## Arquitectura y entrenamiento

Nuqta-Arabic-OCR 0.8B es un modelo visión-lenguaje basado en la arquitectura de Qwen3.5-0.8B y ajustado (finetune) específicamente para tareas de OCR árabe. El pipeline declarado es `image-text-to-text`, con entrada de imagen (página, línea, recorte) y salida de texto o Markdown, incluyendo tablas codificadas en HTML. La model card indica un tamaño de entrenamiento de página de 2,4 megapíxeles y una política de "recommended input size": las imágenes con forma de página inferiores a ese tamaño se amplían, mientras que los recortes de líneas y palabras se reescalan. No se detallan los datos exactos de entrenamiento (número de tokens, composición del dataset ni si hubo RLHF/DPO) en la información disponible.

Entre las innovaciones destacadas por el autor figuran la fidelidad al tashkeel (0,08–0,16 diacríticos inventados por cada 100 letras en texto sin vocalizar), la conversión de tablas a HTML respetando el orden de dibujo (de izquierda a derecha o de derecha a izquierda) y celdas combinadas, la extracción de campos de tarjetas de identidad y pasaportes con validación del dígito de control ICAO del MRZ, y la ausencia prácticamente total de bucles de repetición. Existe una librería propia, `nuqta-ocr`, que añade un guard de bucles sobre el modelo. El artículo técnico asociado se publica en arXiv:2612.03484.

## Capacidades

- OCR de árabe sobre escaneos, fotografías y PDFs (libros, documentos oficiales, artículos de investigación).
- Conversión a texto limpio o Markdown, incluyendo tablas en HTML con celdas combinadas y respeto al orden de lectura.
- Preservación fiel del tashkeel (diacríticos) impresos en la página, con bajas tasas de diacríticos inventados.
- Reconocimiento de tablas: orden de columnas correcto en el 95 % / 96 % de tablas mixtas renderizadas en pruebas.
- Lectura de tarjetas de identidad and pasaportes, con validación del dígito de control ICAO del MRZ.
- Reconocimiento de texto manuscrito (etiqueta `handwriting` declarada en el modelo).
- Conversión de PDF/documento a Markdown (etiqueta `pdf-to-markdown`).
- Reconocimiento de diagramas (ejemplo publicado en la model card).
- Generación estable con prácticamente sin bucles de repetición; la librería `nuqta-ocr` aporta un guard adicional.
- Ejecución local y on-premises, sin necesidad de enviar documentos fuera de la red.

## Casos de uso

- Digitalización de libros árabes: el modelo convierte páginas escaneadas o fotografías en texto/Markdown con el tashkeel preservado tal y como aparece impreso, adecuado para bibliotecas y proyectos de preservación documental.
- Procesamiento de documentos oficiales y administrativos: extracción de texto de formularios y actas en orden de lectura para pipelines de gestión documental, con la ventaja de ejecutarse en local para cumplir requisitos de privacidad.
- Extracción de datos de tarjetas de identidad y pasaportes: lectura de campos con validación del dígito de control ICAO del MRZ, útil en verificaciones de identidad con controles de integridad.
- Reconocimiento de tablas en artículos e informes: salida en HTML con celdas combinadas y orden de columnas correcto, facilitando la conversión de documentos a Markdown estructurado.
- OCR sobre manuscritos árabes: etiqueta `handwriting` declarada, adecuado para digitalización de notas y documentos escritos a mano.
- Digitalización en entornos sin conexión: con aproximadamente 1,6 GB de memoria en formato GGUF, puede ejecutarse en un móvil sin conexión, útil para trabajo de campo o entornos sin infraestructura.
- Análisis de PDFs a escala: con vLLM y procesamiento en lote, cada página tarda alrededor de 3 segundos de forma individual, lo que permite digitalizar colecciones completas en una GPU pequeña.
- Integración en aplicaciones de document AI: la librería `nuqta-ocr` (`pip install nuqta-ocr`) y la API de transformers permiten incrustar el OCR en aplicaciones propias con guard de bucles incluido.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Nuqta 0.8B | Comparativa declarada |
|---|---|---|---|
| KITAB-Bench (13 datasets OCR árabes) | CER macro (recommended input size) | 0.117 | Gemini-2.0-Flash 0.13; AIN-7B 0.20; GPT-4o 0.31 |
| KITAB-Bench | CER (imágenes tal cual) | 0.132 | — |
| Misraj-DocOCR | CER | 0.13 | — |
| Misraj-DocOCR | chrF | 87.4 | — |
| Misraj-DocOCR | TEDS (tablas) | 66.8 | — |
| Misraj-DocOCR | MARS | 77.1 (76.3 con imágenes tal cual) | Baseer v2 77.8; Baseer original 76.9; Gemini-2.5-Pro 70.8; GPT-5 54.8 |
| Tarjetas de identidad reales | % de campos correctos | 79.2 % | — (conjunto held-out sin solapamiento) |
| Pasaportes reales | % de campos correctos | 84.9 % | — (conjunto held-out sin solapamiento) |
| Texto sin vocalizar | diacríticos inventados por 100 letras | 0.08–0.16 | — |
| Tablas mixtas renderizadas | orden de columnas correcto | 95 % / 96 % | — |

Notas de metodología según el autor: los resultados de Nuqta se calcularon con el código de scoring de KITAB-Bench sin modificar; para Misraj-DocOCR se siguió la receta del artículo de Baseer (§7.1) sobre ese mismo código, porque Misraj no publicó código de scoring. Las cifras de los competidores son las publicadas por sus autores.

## Requisitos de hardware

- Inferencia en bf16: aproximadamente 3 GB de VRAM en una GPU pequeña.
- GGUF: alrededor de 1,6 GB de memoria, lo que permite ejecución en móvil sin conexión según el autor.
- Latencia: aproximadamente 3 segundos por página de documento procesada de una en una con vLLM (más rápido en lote); aproximadamente 0,2 segundos por línea de texto.
- Cabe en GPU de consumo: por su tamaño (0,8B y 3 GB en bf16), es apto para GPU de consumo con al menos 4–6 GB de VRAM, aunque no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: transformers (librería nativa), vLLM (latencia y lote reportados por el autor), GGUF para ejecución local/móvil; la librería `nuqta-ocr` añade un guard de bucles. Otros runtimes (llama.cpp, Ollama, TGI) no se especifican.

## Comparativa con modelos similares

| Modelo | Parametros | KITAB-Bench CER | Misraj-DocOCR MARS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nuqta-Arabic-OCR 0.8B | 0.8B | 0.117 | 77.1 | Apache-2.0 | Hugging Face |
| Baseer v2 (Misraj) | no disponible | no disponible | 77.8 | no disponible | no disponible |
| Baseer original (Misraj) | no disponible | no disponible | 76.9 | no disponible | no disponible |
| Gemini-2.0-Flash | no disponible (propietario) | 0.13 | no disponible | propietaria | API de pago |
| Gemini-2.5-Pro | no disponible (propietario) | no disponible | 70.8 | propietaria | API de pago |
| GPT-4o | no disponible (propietario) | 0.31 | no disponible | propietaria | API de pago |
| GPT-5 | no disponible (propietario) | no disponible | 54.8 | propietaria | API de pago |
| AIN-7B | 7B | 0.20 | no disponible | no disponible | no disponible |

Los datos de los competidores son las cifras publicadas por sus autores, según la model card. La principal ventaja comparativa de Nuqta 0.8B es su tamaño reducido (0,8B, ejecutable en local) combinado con un CER competitivo frente a modelos propietarios mucho mayores.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- El modelo está entrenado únicamente para árabe (`ar`); no se ha validado su rendimiento en otros idiomas.
- La longitud de contexto no está documentada, lo que limita la planificación de documentos de página completa muy densos.
- Como todo modelo de OCR, puede cometer errores en imágenes de baja calidad, manuscritos o documentos atípicos; la tasa de campos correctos en tarjetas de identidad y pasaportes es del 79,2 % y 84,9 % respectivamente, por lo que no debe usarse como única fuente de verificación en flujos críticos sin revisión humana.
- Aunque la fidelidad al tashkeel es alta, todavía puede inventar ocasionalmente diacríticos (0,08–0,16 por 100 letras en texto sin vocalizar).
- La licencia Apache-2.0 permite uso comercial e industrial; no se indican restricciones adicionales de uso.
- La tokenización y el reescalado recomendados (input size) deben respetarse para obtener los resultados publicados.
- No se detalla la composición exacta del conjunto de entrenamiento ni sesgos específicos; conviene evaluar el modelo sobre el dominio propio antes de desplegarlo en producción.
- El repo ocupa aproximadamente 3,6 GB y el recuento de parámetros no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-0.8B
- Artículo (arXiv): https://arxiv.org/abs/2612.03484
- Colección Nuqta OCR: https://huggingface.co/collections/SalahALHaismawi/nuqta-ocr-6ad4af255195b706ac93d1d4
- Variante 4B: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B
- Demo (Space): https://huggingface.co/spaces/SalahALHaismawi/Nuqta-Arabic-OCR
- Web del proyecto: https://salahalhaismawi.github.io/nuqta-ocr/
- Repositorio de código y benchmarks: https://github.com/SalahAlHaismawi/nuqta-ocr
- KITAB-Bench: https://github.com/mbzuai-oryx/KITAB-Bench
- Dataset Misraj-DocOCR: https://huggingface.co/datasets/Misraj/Misraj-DocOCR
- Tabla de resultados de Misraj (septiembre 2026): https://misraj.ai/en/blogs/baseer-arabic-document-ocr-vlm-misraj
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
