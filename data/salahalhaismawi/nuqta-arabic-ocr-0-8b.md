# SalahALHaismawi/Nuqta-Arabic-OCR-0.8B

## Resumen

Nuqta-Arabic-OCR 0.8B es un modelo abierto de reconocimiento óptico de caracteres (OCR) para árabe, desarrollado por Salah AlHaismawi junto con Mohamed Saleh Tulib y Ahmed ElSayed Mohamed Ibrahim. Se trata de un ajuste fino del modelo multimodal Qwen/Qwen3.5-0.8B, orientado a convertir escaneos, fotografías y PDF en árabe (libros, documentos oficiales, artículos, tablas, formularios, DNI y pasaportes) en texto limpio o Markdown con tablas en HTML, respetando el orden de lectura.

Su relevancia actual radica en dos factores. Por un lado, su tamaño reducido: 889.691.200 parámetros reales (menos de mil millones), lo que lo hace desplegable en una GPU pequeña (unos 3 GB en bf16) e incluso en un teléfono en cuantización GGUF (unos 1,6 GB de memoria). Por otro, su tratamiento del *tashkeel* (signos diacríticos del árabe): copia las marcas impresas en la página y casi nunca añade otras, con 0,08-0,16 marcas inventadas por cada 100 letras en texto sin vocalizar.

El modelo se publica bajo licencia Apache-2.0, con pesos en safetensors y compatibilidad con la librería `transformers`, además de una librería propia (`nuqta-ocr`) y un espacio de demostración en Hugging Face. Está acompañado de un artículo en arXiv (2612.03484) y de un banco de pruebas público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (ajuste fino de Qwen/Qwen3.5-0.8B, pipeline image-text-to-text) |
| Parametros totales | 889.691.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (mencionado en la model card, ~1,6 GB); otros formatos no disponibles |
| Idiomas soportados | Árabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (librería transformers); GGUF para despliegue en dispositivo |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un modelo vision-language de menos de mil millones de parámetros, y se ajusta para la tarea concreta de OCR árabe. La model card no detalla la composición exacta del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron etapas de RLHF o DPO. Sí se indica que el entrenamiento emplea un tamaño de entrada de 2,4 megapíxeles: las imágenes con forma de página más pequeñas se amplían hasta ese tamaño, mientras que los recortes de líneas y palabras se reescalan de forma distinta.

Entre las innovaciones técnicas destacadas por el autor figuran la preservación fiel del *tashkeel* (con una tasa muy baja de diacríticos inventados), la generación de tablas en HTML respetando el orden de dibujo (izquierda-derecha o derecha-izquierda, con celdas combinadas), la extracción de campos de DNI y pasaportes con validación del dígito de control ICAO de la MRZ, y una estabilidad notable frente a bucles de repetición (la librería `nuqta-ocr` añade además una protección contra bucles). El modelo se evaluó con el código de puntuación oficial de KITAB-Bench, copiado sin modificaciones.

## Capacidades

- Reconocimiento de texto árabe impreso y manuscrito a partir de imágenes, fotografías y PDF.
- Conversión de documentos a texto limpio o a Markdown con tablas en HTML, respetando el orden de lectura.
- Reconocimiento de tablas con celdas combinadas y dirección mixta (orden de columnas correcto en el 95 % / 96 % de las tablas de prueba renderizadas).
- Preservación fiel del *tashkeel*: copia los diacríticos impresos y apenas añade marcas nuevas (0,08-0,16 por 100 letras en texto sin vocalizar).
- Extracción de campos de documentos de identidad y pasaportes, con validación del dígito de control ICAO de la MRZ.
- Comprensión de documentos (document understanding) y de diagramas.
- Generación de Markdown a partir de PDF (pdf-to-markdown).
- Capacidad conversacional declarada en las etiquetas del modelo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al árabe según los metadatos del modelo.

## Casos de uso

- Digitalización de fondos bibliográficos: el modelo convierte páginas de libros escaneados en texto o Markdown conservando el *tashkeel* original, lo que resulta adecuado para corpus lingüísticos y ediciones académicas que requieren fidelidad diacrítica.
- Procesamiento de documentos oficiales y administrativos: permite extraer el contenido de formularios y documentos escaneados en árabe respetando el orden de lectura, con un CER de 0,13 en Misraj-DocOCR.
- Extracción de tablas de informes y artículos: genera tablas HTML con celdas combinadas y orden de columnas correcto en la gran mayoría de tablas de dirección mixta, útil para pipelines de datos estructurados.
- Verificación de identidad y onboarding: la lectura de DNI y pasaportes con validación de la MRZ (79,2 % de campos correctos en DNI y 84,9 % en pasaportes) permite automatizar la comprobación documental en procesos KYC.
- Despliegue en el borde o en dispositivo: con unos 1,6 GB en GGUF y capacidad de ejecutarse en un teléfono sin conexión, encaja en aplicaciones móviles de digitalización de documentos en entornos sin red.
- Procesamiento on-premises de documentos sensibles: al ejecutarse en una GPU pequeña (unos 3 GB en bf16, aproximadamente 3 s por página con vLLM) y no requerir conexión externa, los documentos no abandonan la red de la organización, lo que facilita el cumplimiento normativo.
- Conversión masiva de PDF a Markdown: con ~0,2 s por línea de texto y soporte de procesamiento por lotes en vLLM, es viable para pipelines de ingesta documental a gran escala.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Nuqta 0.8B | Referencia comparada |
|---|---|---|---|
| KITAB-Bench (13 datasets de OCR árabe) | CER (macro, tamaño de entrada recomendado) | 0,117 | Gemini-2.0-Flash 0,13; AIN-7B 0,20; GPT-4o 0,31 |
| KITAB-Bench (imágenes tal cual) | CER | 0,132 | No disponible |
| Misraj-DocOCR | CER | 0,13 | No disponible |
| Misraj-DocOCR | chrF | 87,4 | No disponible |
| Misraj-DocOCR | TEDS (tablas) | 66,8 | No disponible |
| Misraj-DocOCR | MARS | 77,1 (76,3 con imágenes tal cual) | Baseer v2 77,8; Baseer original 76,9; Gemini-2.5-Pro 70,8; GPT-5 54,8 |

Datos adicionales aportados por el autor: 79,2 % de campos correctos en DNI reales y 84,9 % en pasaportes reales (conjunto reservado, sin solapamiento con el entrenamiento), y 0,08-0,16 diacríticos inventados por cada 100 letras en texto sin vocalizar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en bf16; alrededor de 1,6 GB de memoria en cuantización GGUF.
- GPU recomendadas: una GPU pequeña es suficiente; el autor menciona ejecución en una única GPU pequeña con vLLM. No se detallan modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, dado su tamaño; también en un teléfono con GGUF, según la model card.
- Opciones de despliegue: vLLM (con procesamiento por lotes), `transformers`, librería `nuqta-ocr` (con protección contra bucles) y GGUF para inferencia local.
- Latencia y throughput estimados: unos 3 s por página de documento procesando de una en una con vLLM (más rápido en lote) y unos 0,2 s por línea de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KITAB-Bench CER | Misraj-DocOCR MARS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nuqta-Arabic-OCR 0.8B | 889,7 M | No disponible | 0,117 | 77,1 | Apache-2.0 | Pesos abiertos en Hugging Face |
| Nuqta-Arabic-OCR 4B | No disponible | No disponible | No disponible | No disponible | No disponible | Pesos abiertos en Hugging Face (misma familia) |
| Gemini-2.0-Flash | No disponible (propietario) | No disponible | 0,13 | No disponible | Propietaria | API de Google |
| GPT-4o | No disponible (propietario) | No disponible | 0,31 | No disponible | Propietaria | API de OpenAI |
| GPT-5 | No disponible (propietario) | No disponible | No disponible | 54,8 | Propietaria | API de OpenAI |
| Gemini-2.5-Pro | No disponible (propietario) | No disponible | No disponible | 70,8 | Propietaria | API de Google |
| Baseer v2 (Misraj) | No disponible | No disponible | No disponible | 77,8 | No disponible | No disponible |
| AIN-7B | 7 B (aproximado por el nombre) | No disponible | 0,20 | No disponible | No disponible | No disponible |

La comparación se limita a las cifras publicadas en los benchmarks citados; no se dispone de datos de contexto, licencia ni disponibilidad de la mayoría de los competidores.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada.
- Riesgo de alucinación: el modelo puede inventar diacríticos, aunque la tasa declarada es baja (0,08-0,16 por 100 letras en texto sin vocalizar); en documentos de identidad, entre el 15 % y el 21 % de los campos no se extraen correctamente según los datos del autor.
- Limitaciones de idioma: el modelo está entrenado y evaluado únicamente para árabe; no se garantiza su comportamiento en otros idiomas.
- Limitaciones de contexto: la longitud de contexto no se especifica en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-0.8B y de los datasets empleados.
- Caveats para producción: los benchmarks son ejecuciones del propio autor y no están verificados de forma independiente; las comparaciones con modelos propietarios usan cifras publicadas por terceros. La estabilidad frente a bucles de repetición se declara como buena, pero la librería `nuqta-ocr` añade una protección adicional, lo que sugiere que el modelo base puede presentar ocasionalmente este problema. El rendimiento depende del tamaño de entrada recomendado (2,4 MP), por lo que imágenes de menor resolución deben reescalarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-0.8B
- Modelo de la misma familia (4B): https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B
- Colección Nuqta OCR: https://huggingface.co/collections/SalahALHaismawi/nuqta-ocr-6ad4af255195b706ac93d1d4
- Demo: https://huggingface.co/spaces/SalahALHaismawi/Nuqta-Arabic-OCR
- Sitio web del proyecto: https://salahalhaismawi.github.io/nuqta-ocr/
- Repositorio de la librería y código de benchmark: https://github.com/SalahAlHaismawi/nuqta-ocr
- Artículo (arXiv): https://arxiv.org/abs/2612.03484
- KITAB-Bench: https://github.com/mbzuai-oryx/KITAB-Bench
- Dataset Misraj-DocOCR: https://huggingface.co/datasets/Misraj/Misraj-DocOCR
- Resultados de Misraj (tabla de septiembre de 2026): https://misraj.ai/en/blogs/baseer-arabic-document-ocr-vlm-misraj
