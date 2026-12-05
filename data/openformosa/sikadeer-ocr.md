# OpenFormosa/sikadeer-ocr

## Resumen

Sikadeer-OCR es un modelo de reconocimiento óptico de caracteres (OCR) y comprensión de documentos desarrollado por OpenFormosa. Está diseñado específicamente para el reconocimiento de escritura manual y la comprensión de formularios, con un enfoque particular en el chino tradicional, un nicho poco cubierto por los modelos OCR convencionales, que suelen priorizar el chino simplificado y el inglés. El modelo se distribuye en formato safetensors con pesos en precisión completa y un total de 1.220.889.781 parámetros (aproximadamente 1,22 mil millones), lo que lo sitúa en la gama media de los modelos de visión-lenguaje para OCR.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas, aunque el acceso al repositorio está restringido (gated) y requiere aceptar las condiciones en Hugging Face. Soporta los idiomas chino (zh) e inglés (en), y su pipeline declarado es image-to-text. La fecha de creación del repositorio (diciembre de 2026) y la ausencia de descargas o likes en el momento de la consulta indican que se trata de un lanzamiento muy reciente y con escasa tracción pública todavía.

La relevancia de este modelo radica en su especialización: el chino tradicional es el sistema de escritura predominante en Taiwán, Hong Kong y Macao, y los modelos OCR multilingües habituales rinden peor en él que en chino simplificado. Sikadeer-OCR cubre además la comprensión de formularios (form understanding), una tarea que combina OCR con extracción estructurada de campos, útil para digitalización de documentos administrativos y bancarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión-lenguaje para image-to-text; detalles no publicados) |
| Parametros totales | 1.220.889.781 (~1,22 mil millones) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo en la información proporcionada. Por el pipeline declarado (image-to-text) y las tareas asociadas (OCR, reconocimiento de escritura manual, comprensión de formularios, chino tradicional), se trata con alta probabilidad de un modelo de visión-lenguaje que combina un codificador visual con un decodificador de texto, pero no se confirma el tipo de transformer, la resolución de entrada de imagen, ni si emplea técnicas como attention lineal o decodificación especulativa.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de ajuste supervisado, RLHF o DPO. El tamaño del repositorio (2,4 GB) es coherente con pesos en fp16/bf16 para ~1,22 mil millones de parámetros, sin que se hayan publicado variantes cuantizadas. Cualquier afirmación sobre innovaciones técnicas (por ejemplo, decodificación especulativa o atención eficiente) sería especulativa y no se incluye.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Reconocimiento de escritura manual (handwriting recognition), según los tags del repositorio.
- Comprensión de documentos (document understanding) y de formularios (form understanding), orientada a extracción de información estructurada.
- Soporte específico de chino tradicional, además de inglés.
- Conversión image-to-text como tarea principal del pipeline.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- No se documentan capacidades de audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Digitalización de formularios administrativos en chino tradicional: el modelo puede procesar imágenes de formularios escaneados y extraer los campos rellenados, lo que resulta adecuado para oficinas públicas de Taiwán, Hong Kong o Macao que trabajan con documentación en escritura tradicional.
- Reconocimiento de manuscritos en entornos bancarios: permite transcribir cheques, solicitudes y contratos manuscritos en chino tradicional, un caso donde los OCR genéricos entrenados en simplificado fallan con frecuencia.
- Archivado y búsqueda de documentos históricos: al soportar chino tradicional, puede emplearse para indexar colecciones escaneadas y hacerlas consultables mediante texto.
- Extracción de datos de facturas y recibos: combinando OCR y comprensión de documentos, se pueden extraer importes, fechas y nombres de proveedor para sistemas de contabilidad.
- Procesamiento de correspondencia y expedientes legales: transcripción de documentos manuscritos e impresos en chino tradicional para su revisión por parte de equipos jurídicos.
- Digitalización de registros académicos y sanitarios: conversión de formularios manuscritos en texto estructurado para su integración en bases de datos, aprovechando la licencia Apache 2.0 para despliegue interno sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~1,22 mil millones de parámetros en fp16, los pesos ocupan aproximadamente 2,4 GB; se recomienda al menos 6-8 GB de VRAM para incluir activaciones y el codificador visual.
- GPU recomendadas: NVIDIA RTX 3060/4060 (12/8 GB) o superiores para fp16; A100/H100 no son necesarias por el tamaño del modelo, aunque pueden usarse para servir en lote.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en fp16; con cuantización a 8 bits cabría en 6 GB, aunque no se publican pesos cuantizados oficiales.
- Opciones de despliegue: PyTorch nativo y Transformers (pipeline image-to-text); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Sikadeer-OCR | ~1,22 mil millones | no disponible | zh (tradicional), en | Apache 2.0 | Especializado en escritura manual y formularios; acceso gated |
| Modelos OCR multilingües genéricos (p. ej. familia TrOCR) | variable | no disponible | multilingüe | variable | Mayor cobertura de idiomas, menor especialización en chino tradicional |
| Modelos de visión-lenguaje para documentos (p. ej. Donut) | variable | no disponible | en principalmente | variable | Buen rendimiento en formularios en inglés; cobertura limitada de chino tradicional |

No se dispone de datos de rendimiento comparativos publicados para Sikadeer-OCR, por lo que la comparación se limita a parámetros, licencia y cobertura idiomática.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatización en pipelines de CI/CD.
- Cobertura idiomática limitada a chino (tradicional) e inglés; no se documenta soporte de otras lenguas.
- No se han publicado benchmarks, por lo que el rendimiento real en producción es desconocido y debe validarse con datos propios.
- Riesgo de alucinación inherente a los modelos generativos image-to-text: pueden inventar texto o campos que no aparecen en la imagen, especialmente en documentos degradados.
- No se documentan sesgos conocidos ni el proceso de entrenamiento, lo que dificulta evaluar su robustez ante dominios distintos (por ejemplo, caligrafías muy cursivas o documentos de baja calidad).
- La licencia Apache 2.0 permite uso comercial, pero al ser un lanzamiento reciente y sin tracción pública, conviene auditar su calidad antes de integrarlo en flujos críticos.
- No se publican versiones cuantizadas ni formatos alternativos de pesos, lo que limita el despliegue en entornos con poca VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/OpenFormosa/sikadeer-ocr
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
