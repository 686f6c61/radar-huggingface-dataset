# strangelab/ovisocr3-mlx-compact-vision

## Resumen

OvisOCR3 MLX Compact Vision es una cuantización de 4 bits del modelo OvisOCR3 de ATH-MaaS, adaptada por el usuario strangelab para ejecutarse en Apple silicon mediante la librería MLX-VLM. El modelo original es un sistema de OCR y parsing de documentos con arquitectura multimodal (image-text-to-text) basada en Qwen 3.5, especializado en extraer markdown estructurado de páginas de PDF, reconocer tablas y, de forma destacable, unir tablas que continúan a través de un salto de página. Esta variante concreta reduce el tamaño del fichero de pesos de 625,2 MB a 533,8 MB (un ahorro de 91,4 MB) comprimiendo 50 capas de visión a 8 bits mientras mantiene los tensores del modelo de lenguaje en 4 bits byte a byte idénticos al modelo de referencia.

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un OCR de documentos con reconocimiento de tablas multi-página en hardware de consumo Apple (Mac con chip M-series), sin GPU dedicada, con una calidad declarada idéntica al modelo de referencia de 4 bits en las pruebas del autor. El modelo base OvisOCR3 se distribuye bajo licencia Apache 2.0, y esta cuantización conserva esa licencia.

El repositorio ocupa 0,6 GB e incluye tokenizador, vocabulario y prompts de sistema. Está pensado para pipelines de digitalización de documentos donde la privacidad importa (procesamiento local) y donde las tablas que cruzan páginas son un caso problemático habitual en extractores OCR convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text basada en Qwen 3.5 (vision encoder + language model), cuantizada para MLX |
| Parametros totales | no disponible (el autor indica que el recuento no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | no aplica (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en tensores del modelo de lenguaje; 8 bits en 50 capas de visión (visión compacta) |
| Idiomas soportados | no disponible en la model card (los ejemplos de benchmark incluyen documentos en neerlandés, francés, inglés y un anexo estadístico del Reino Unido) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), fichero de pesos de 533,8 MB; descarga completa del repositorio 560,7 MB |

## Arquitectura y entrenamiento

El modelo es una cuantización del OvisOCR3 original de ATH-MaaS, que combina un codificador visual con un modelo de lenguaje de la familia Qwen 3.5 para tareas de image-text-to-text. La adaptación de strangelab no reentrena el modelo: aplica cuantización selectiva, comprimiendo 50 capas de visión a 8 bits y manteniendo los tensores del lenguaje en 4 bits sin modificar respecto al modelo de referencia (arlenecc/OvisOCR3-0.8B-MLX-4bit). El resultado es un fichero de pesos un 14,6 % más pequeño con, según el autor, idénticos resultados en las pruebas de tablas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original, más allá de lo que declare la model card de ATH-MaaS/OvisOCR3. La model card de esta cuantización incluye dos prompts de sistema (document_markdown.txt y crosspage_table.txt) que forman parte del flujo de inferencia y que se distribuyen en el repositorio. El pipeline recomendado usa mlx-vlm 0.8.1 con decodificación greedy (temperature=0) y un límite de 16.384 tokens de generación, con un rango de píxeles de imagen entre 448×448 y 2880×2880.

## Capacidades

- Extracción de markdown estructurado a partir de imágenes de páginas de PDF, incluyendo detección de regiones y referencias a recortes (bbox).
- Reconocimiento de tablas y reconstrucción de su estructura en HTML.
- Unión de tablas que continúan a través de un salto de página (cross-page tables), devolviendo las páginas de entrada y el HTML fusionado.
- Diferenciación entre tablas que continúan y tablas separadas con columnas similares (evita falsas uniones: 0/6 en las pruebas del autor).
- Procesamiento local en Apple silicon mediante MLX, sin dependencia de servicios en la nube.
- Soporte de conversación multimodal multi-imagen (image-text-to-text conversacional).
- Modo thinking desactivado en el pipeline recomendado (enable_thinking=False); no se documentan otras capacidades de razonamiento extendido.
- No se documentan capacidades de tool calling, function calling, agentes, audio o vídeo.

## Casos de uso

- Digitalización de contratos y pliegos de licitación: el modelo puede procesar páginas consecutivas de un PDF y fusionar tablas de precios o cláusulas que se parten entre páginas, un caso frecuente en documentación administrativa (el ejemplo reproducible del autor usa un PDF de TenderNed).
- Extracción de tablas financieras en informes de precios: adecuado para informes franceses y neerlandeses con tablas que continúan en la página siguiente, donde el modelo logró 4/5 y 5/6 aciertos en las muestras verificadas.
- Procesamiento local con requisitos de privacidad: al ejecutarse en MLX sobre un Mac, los documentos no salen del equipo, lo que encaja en entornos legales, sanitarios o de auditoría interna.
- Pipeline de enriquecimiento de archivos documentales: convertir lotes de PDF a markdown con referencias a recortes de imagen para alimentar motores de búsqueda internos o sistemas RAG.
- Análisis de anexos estadísticos y censos: el benchmark incluye informes sanitarios y censales de EE. UU. y un anexo estadístico del Reino Unido, lo que sugiere utilidad en extracción de series tabulares de publicaciones oficiales.
- Prototipado rápido en equipos de desarrollo con portátiles Apple: la descarga de 560,7 MB y la instalación de mlx-vlm permiten montar una demo de OCR de tablas en minutos sin infraestructura GPU.
- Verificación de extracciones críticas: el flujo recomendado permite revisar la propiedad y el contenido de cada celda contra el original, útil en procesos donde un error de fila tiene consecuencias (facturación, cumplimiento).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en el benchmark Strange Lab de tablas entre páginas, sobre 17 pares de páginas adyacentes de seis PDF públicos, en Apple silicon, con los mismos prompts para ambos modelos MLX:

| Metrica | Referencia 4-bit | Compact vision |
|---|---:|---:|
| Fichero de pesos (MB) | 625,2 | 533,8 |
| Descarga completa del repositorio (MB) | no disponible | 560,7 |
| Continuaciones de tabla detectadas | 11/11 | 11/11 |
| Continuaciones con ambas muestras de texto en las filas correctas | 9/11 | 9/11 |
| Falsas uniones en otros pares de páginas | 0/6 | 0/6 |

Desglose por conjunto de prueba (idéntico en ambos modelos):

| Prueba | Continuaciones encontradas | Ambas muestras en filas correctas | Falsas uniones |
|---|---:|---:|---:|
| Informes de compras neerlandeses y de precios franceses | 5/5 | 4/5 | 0/4 |
| Informes independientes de EE. UU. y Reino Unido | 6/6 | 5/6 | 0/2 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para este modelo.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el fichero de pesos es de 533,8 MB; la descarga completa con tokenizador y prompts es de 560,7 MB. A ello hay que sumar la memoria del runtime MLX y de las imágenes de entrada (hasta 2880×2880 píxeles por página en el pipeline recomendado). No se dispone de una cifra oficial de memoria total en ejecución.
- GPU recomendadas: Apple silicon (chips M-series) con MLX; el autor no documenta compatibilidad con CUDA ni con GPU NVIDIA.
- ¿Cabe en GPU de consumo? Está diseñado explícitamente para hardware de consumo Apple; no se documenta su comportamiento en GPU de consumo NVIDIA.
- Opciones de despliegue: mlx-vlm 0.8.1 (runtime recomendado), huggingface-hub 2.4.0 para la descarga. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| strangelab/ovisocr3-mlx-compact-vision | no disponible | no disponible | MLX safetensors, 4-bit + visión 8-bit | Apache 2.0 | 533,8 MB de pesos; 11/11 continuaciones, 9/11 filas correctas |
| arlenecc/OvisOCR3-0.8B-MLX-4bit | 0,8B (según nombre del repo) | no disponible | MLX safetensors, 4-bit | no disponible en la información | 625,2 MB de pesos; mismos resultados de tablas según el autor |
| ATH-MaaS/OvisOCR3 | no disponible | no disponible | safetensors (modelo base) | Apache 2.0 | Origen de pesos y prompts; sin cuantización MLX |

## Limitaciones y advertencias

- Los resultados de benchmark son declarados por el autor y están marcados como no verificados; la muestra es pequeña (17 pares de páginas, 11 continuaciones y 6 controles).
- El propio autor advierte que se debe revisar la propiedad y el contenido de cada celda contra el original cuando la exactitud sea crítica.
- El HTML generado debe tratarse como no confiable al renderizarlo (riesgo de inyección si se muestra sin sanear).
- El pipeline recomendado lanza un error si la transcripción alcanza el límite de 16.384 tokens; documentos con tablas muy densas pueden truncarse.
- No se documentan los idiomas soportados ni el contexto máximo; los ejemplos cubren neerlandés, francés e inglés, pero no hay garantías para otras lenguas.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de robustez; al ser una cuantización, puede degradar ligeramente respecto al modelo original en casos límite no cubiertos por el benchmark.
- Compatibilidad limitada a MLX y Apple silicon; no hay soporte documentado para CUDA, vLLM o llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base ATH-MaaS/OvisOCR3 y de los prompts incluidos.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/ovisocr3-mlx-compact-vision
- Benchmark de tablas entre páginas (sección de la model card): https://huggingface.co/strangelab/ovisocr3-mlx-compact-vision#cross-page-table-benchmark
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Revisión concreta del modelo base usada como origen: https://huggingface.co/ATH-MaaS/OvisOCR3/tree/5b252386ba615bd464a5a26597560eaba87dae5c
- Modelo de referencia 4-bit MLX: https://huggingface.co/arlenecc/OvisOCR3-0.8B-MLX-4bit
- Revisión concreta del modelo de referencia: https://huggingface.co/arlenecc/OvisOCR3-0.8B-MLX-4bit/tree/e322b68bca200f40d50147678e6ce6a00e01b700
- PDF de ejemplo (TenderNed, aclaración de licitación): https://www.tenderned.nl/papi/tenderned-rs-tns/v2/publicaties/441502/documenten/14368606/content
