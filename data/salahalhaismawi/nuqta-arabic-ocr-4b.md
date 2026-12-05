# SalahALHaismawi/Nuqta-Arabic-OCR-4B

## Resumen

Nuqta-Arabic-OCR 4B es un modelo abierto de reconocimiento óptico de caracteres (OCR) para árabe, desarrollado por Salah AlHaismawi con la colaboración de Mohamed Saleh Tulib y Ahmed ElSayed Mohamed Ibrahim. Se construye mediante ajuste fino supervisado sobre Qwen/Qwen3.5-4B, un modelo vision-lenguaje de la familia Qwen, y convierte escaneos, fotografías y PDF en árabe en texto limpio o Markdown con tablas HTML, respetando el orden de lectura y la direccionalidad del documento.

El modelo resuelve dos problemas clásicos del OCR árabe: la fidelidad del tashkeel (los signos diacríticos) y la reconstrucción de tablas y documentos estructurados. Según el autor, copia el tashkeel impreso en la página y casi nunca añade marcas inexistentes (0,08–0,16 signos inventados por cada 100 letras en texto sin vocalizar), además de extraer tablas con celdas combinadas y campos de documentos de identidad y pasaportes con validación de los dígitos de control del MRZ según ICAO.

Con 4.754.234.880 parámetros y pesos en safetensors, se distribuye bajo licencia Apache-2.0 y está pensado para despliegue en local: el autor indica que funciona cómodamente en una GPU de 16 GB en bf16 y ofrece builds GGUF para llama.cpp. Es relevante ahora porque compite directamente con modelos propietarios en los benchmarks de referencia del árabe (KITAB-Bench y Misraj-DocOCR) manteniendo los documentos dentro de la red del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (fine-tune de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.754.234.880 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16; builds GGUF para llama.cpp (variantes concretas no disponibles) |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF (repo separado Nuqta-Arabic-OCR-4B-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text, y se especializa mediante ajuste fino para OCR de árabe. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon etapas de RLHF o DPO; únicamente se indica que es un fine-tune del modelo base y que los benchmarks de identidad y pasaporte se evaluaron sobre conjuntos held-out sin solapamiento con el entrenamiento.

La innovación técnica destacada es la fidelidad del tashkeel: el modelo reproduce los signos diacríticos impresos y apenas inventa marcas en texto no vocalizado, con una tasa declarada de 0,16 diacríticos inventados por cada 100 letras. También se resalta la reconstrucción de tablas como HTML en el orden de dibujo (izquierda a derecha o derecha a izquierda) con celdas combinadas, y la validación de los dígitos de control del MRZ en documentos de identidad y pasaportes. El tamaño de entrenamiento recomendado es de 2,4 megapíxeles por página; las imágenes con forma de página menores se amplían a ese tamaño, mientras que los recortes de líneas y palabras se leen tal cual. La librería `nuqta-ocr` añade una protección contra bucles de repetición.

## Capacidades

- OCR de árabe sobre escaneos, fotografías y PDF de libros, documentos oficiales, artículos de investigación, formularios, tablas, tarjetas de identidad y pasaportes.
- Conversión a texto limpio o a Markdown con tablas en HTML, respetando el orden de lectura.
- Reproducción fiel del tashkeel impreso y baja tasa de diacríticos inventados en texto sin vocalizar.
- Reconocimiento de tablas con celdas combinadas y orden de columnas correcto en el 98 % de las tablas de dirección mixta del test renderizado.
- Extracción de campos de documentos de identidad (85,7 % de campos correctos en tarjetas reales) y pasaportes (87,2 % en pasaportes reales), con validación de los dígitos de control del MRZ según ICAO.
- Estabilidad de generación: el autor indica que prácticamente no produce bucles de repetición.
- Procesamiento de imágenes de página completa y de recortes de líneas o palabras.
- Despliegue en local y on-premises, sin que los documentos salgan de la red del usuario.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de fondos bibliográficos árabes: el modelo convierte páginas escaneadas de libros en texto o Markdown con el tashkeel original, lo que resulta adecuado para corpus lingüísticos y ediciones académicas que necesitan conservar la vocalización.
- Gestión documental de oficina pública: procesamiento por lotes de formularios, certificados y expedientes en árabe para extraer texto estructurado y tablas HTML que se puedan indexar en un sistema de búsqueda interno.
- Digitalización de artículos de investigación: conversión de PDF académicos con tablas complejas a Markdown con tablas HTML, preservando el orden de lectura y las celdas combinadas para su publicación o revisión.
- Onboarding y verificación de identidad: lectura de tarjetas de identidad y pasaportes con extracción de campos y validación de los dígitos de control del MRZ, útil en procesos KYC con revisión humana posterior.
- Archivística y cumplimiento normativo: despliegue on-premises en una GPU de 16 GB para que los documentos sensibles no salgan de la red de la organización, con inferencia en bf16 a aproximadamente 1,8 s por página en servicio vLLM por lotes.
- Digitalización de prensa y boletines históricos: OCR de páginas con maquetación compleja y columnas, generando texto en orden de lectura para su incorporación a hemerotecas digitales.
- Extracción de tablas financieras o administrativas: reconocimiento de tablas con celdas combinadas y dirección mixta para alimentar hojas de cálculo o bases de datos relacionales.
- Procesamiento offline en equipos sin conectividad: uso de los builds GGUF con llama.cpp en portátiles o estaciones de trabajo sin GPU dedicada de gran tamaño.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Nuqta-Arabic-OCR 4B | Referencia comparada |
|---|---|---|---|
| KITAB-Bench (13 datasets de OCR árabe) | CER macro (tamano de entrada recomendado) | 0,106 | Gemini-2.0-Flash 0,13; AIN-7B 0,20; GPT-4o 0,31 |
| KITAB-Bench (imágenes tal cual) | CER | 0,111 | no disponible |
| Misraj-DocOCR | MARS | 82,8 | Baseer v2 77,8; Gemini-2.5-Pro 70,8; GPT-5 54,8 |
| Misraj-DocOCR (imágenes tal cual) | MARS | 81,0 | no disponible |
| Misraj-DocOCR | chrF | 89,4 | no disponible |
| Misraj-DocOCR | CER | 0,121 | no disponible |
| Misraj-DocOCR | TEDS (tablas) | 76,1 | no disponible |

El autor indica que las puntuaciones propias se calcularon con el código de evaluación de KITAB-Bench sin modificar y, para Misraj-DocOCR, siguiendo la receta del artículo de Baseer (§7.1) sobre ese mismo código. Las cifras de los competidores son las publicadas por sus autores.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10 GB en bf16 para los 4,75 mil millones de parámetros, más el overhead del codificador visual y de activaciones; el autor indica que se sirve cómodamente en una GPU de 16 GB.
- GPU recomendadas: tarjetas de 16 GB o más, como RTX 4090, RTX A4000 de 16 GB, L4, A10G, A100 o H100; el modelo también puede ejecutarse en GPUs de menor memoria usando los builds GGUF cuantizados.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con bf16; en tarjetas de 8–12 GB se requiere cuantización GGUF.
- Opciones de despliegue: transformers, vLLM (servicio por lotes), llama.cpp con los pesos GGUF, y la librería `nuqta-ocr` (`pip install nuqta-ocr`), que añade protección contra bucles.
- Latencia y throughput: aproximadamente 1,8 s por página de documento en servicio vLLM por lotes en bf16, según el autor.
- Tamaño del repositorio: 9,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KITAB-Bench CER | Misraj-DocOCR MARS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nuqta-Arabic-OCR 4B | 4,75 B | no disponible | 0,106 | 82,8 | Apache-2.0 | Pesos abiertos en Hugging Face, GGUF y demo |
| Gemini-2.0-Flash | no disponible | no disponible | 0,13 | no disponible | Propietaria | API de Google |
| GPT-4o | no disponible | no disponible | 0,31 | no disponible | Propietaria | API de OpenAI |
| AIN-7B | 7 B | no disponible | 0,20 | no disponible | no disponible | no disponible |
| Baseer v2 (Misraj) | no disponible | no disponible | no disponible | 77,8 | no disponible | Producto de Misraj |
| Gemini-2.5-Pro | no disponible | no disponible | no disponible | 70,8 | Propietaria | API de Google |
| GPT-5 | no disponible | no disponible | no disponible | 54,8 | Propietaria | API de OpenAI |

La comparación se limita a las cifras publicadas por cada proveedor; no se dispone de datos de contexto, parámetros ni licencia de la mayoría de los competidores en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son resultados declarados por el autor y no han sido verificados de forma independiente; además, las cifras de Misraj-DocOCR se obtuvieron replicando la receta de evaluación del artículo de Baseer, no con código oficial de Misraj.
- El modelo está especializado exclusivamente en árabe; no se documenta soporte para otros idiomas y su uso con texto en otros alfabetos no está garantizado.
- No se detalla la composición del dataset de entrenamiento, por lo que no se puede evaluar el riesgo de sesgos por dominio, tipografía, época o calidad de escaneo.
- Riesgo de alucinación en campos estructurados: aunque la tasa de diacríticos inventados es baja, la extracción de campos de identidad y pasaporte alcanza el 85,7 % y el 87,2 % de acierto respectivamente, por lo que se recomienda validación humana en flujos críticos.
- No se especifica la longitud de contexto del modelo, lo que limita la planificación de cargas con documentos de muchas páginas en una sola petición.
- El tamaño de entrada recomendado es de 2,4 megapíxeles por página; imágenes de resolución muy superior o muy inferior pueden degradar la precisión si no se ajustan.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen/Qwen3.5-4B, que conviene revisar antes de un despliegue en producción.
- El rendimiento de latencia indicado (1,8 s por página) corresponde a servicio vLLM por lotes en bf16; en configuraciones GGUF sobre CPU la latencia será considerablemente mayor y no se documenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B
- Pesos GGUF: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B-GGUF
- Modelo hermano de 0,8B: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-0.8B
- Colección Nuqta OCR: https://huggingface.co/collections/SalahALHaismawi/nuqta-ocr-6ad4af255195b706ac93d1d4
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SalahALHaismawi/Nuqta-Arabic-OCR
- Sitio web del proyecto: https://salahalhaismawi.github.io/nuqta-ocr/
- Repositorio de la librería y del benchmark: https://github.com/SalahAlHaismawi/nuqta-ocr
- Artículo: https://arxiv.org/abs/2612.03484
- KITAB-Bench: https://github.com/mbzuai-oryx/KITAB-Bench
- Dataset Misraj-DocOCR: https://huggingface.co/datasets/Misraj/Misraj-DocOCR
- Resultados de Misraj (septiembre de 2026): https://misraj.ai/en/blogs/baseer-arabic-document-ocr-vlm-misraj
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
