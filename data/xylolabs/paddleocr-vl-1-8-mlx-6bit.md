# Xylolabs/PaddleOCR-VL-1.8-MLX-6bit

## Resumen

PaddleOCR-VL-1.8-MLX-6bit es una cuantización en 6 bits del modelo PaddleOCR-VL-1.8, orientada a la librería MLX de Apple y empaquetada por Xylolabs para su uso con `mlx-vlm` sobre Apple Silicon. El modelo base, desarrollado por PaddlePaddle (equipo de PaddleOCR), es un modelo de imagen-a-texto especializado en reconocimiento óptico de caracteres y análisis de documentos (document parsing), con arquitectura `paddleocr_vl` y pipeline `image-text-to-text`.

El interés de esta variante concreta es su tamaño reducido: los pesos cuantizados ocupan 0,90 GB en el repositorio, lo que permite ejecutar OCR y parsing de documentos en equipos con memoria unificada limitada, sin GPU dedicada. La cuantización está calibrada específicamente para `mlx-vlm` y se distribuye bajo licencia Apache-2.0, la misma del modelo base.

La model card reporta métricas de fidelidad de la cuantización frente a BF16 (divergencia KL y acuerdo Top-1) medidas en NVIDIA H200 con PyTorch, lo que permite evaluar el compromiso entre tamaño y precisión antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | paddleocr_vl (modelo de imagen-a-texto para OCR y parsing de documentos; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX), calibrada para mlx-vlm; existen variantes 4-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible (la model card del modelo base menciona mayor cobertura de idiomas, sin listado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 0,90 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base PaddleOCR-VL-1.8: se conoce la etiqueta de arquitectura `paddleocr_vl` y que se trata de un modelo multimodal de imagen-a-texto orientado a OCR y parsing de documentos, pero no se especifican número de capas, mecanismo de atención, componentes de visión ni tamaño de parámetros. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

Sobre el proceso de cuantización sí hay datos: los pesos 6-bit fueron calibrados para `mlx-vlm` sobre Apple Silicon, partiendo de la revisión `7ce6ff8e4aac` de PaddlePaddle/PaddleOCR-VL-1.8. La model card incluye una nota interna que indica que el entrenamiento de la versión 1.8 parte de PaddleOCR-VL-1.6, aunque no se aportan más detalles del procedimiento.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Parsing de documentos: extracción estructurada de texto a partir de páginas escaneadas o capturas.
- Generación de texto condicionada a imagen (pipeline `image-text-to-text`).
- Modo conversacional declarado en las etiquetas del repositorio.
- Ejecución en Apple Silicon mediante MLX y `mlx-vlm`.
- Cobertura multilingüe: la model card del modelo base menciona una mayor cobertura de idiomas, pero no se lista qué idiomas concretos.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de archivo administrativo: procesar páginas escaneadas de expedientes y extraer el texto para indexarlo en un sistema de búsqueda, aprovechando que el modelo está especializado en parsing de documentos y cabe en memoria unificada de un Mac.
- Extracción de datos de facturas y recibos: enviar la imagen de cada documento y obtener el texto para un posterior parseo de campos, en un flujo por lotes ejecutado localmente sin GPU dedicada.
- Pipeline de OCR en una aplicación de escritorio para macOS: integrar `mlx-vlm` en una app nativa y procesar capturas o PDFs renderizados sin depender de servicios en la nube, con 0,90 GB de pesos.
- Procesamiento de formularios y documentación técnica: extraer texto de manuales o fichas escaneadas para alimentar un repositorio documental interno.
- Preprocesado para RAG documental: convertir imágenes de páginas en texto antes de chunking e indexación, en entornos donde no se permite enviar documentos a APIs externas.
- Validación de calidad de digitalización: ejecutar el modelo sobre lotes de páginas y comparar la salida con el texto de referencia para detectar páginas mal escaneadas o ilegibles.
- Prototipado e investigación en visión-documento: usar la variante 6-bit para experimentos rápidos en un portátil Apple Silicon antes de escalar a la versión BF16 en hardware dedicado.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de cuantización frente a BF16, medidas en NVIDIA H200 (PyTorch 2.15.0+cu132, TF32 desactivado) sobre WikiText-2 (40x512), chat (40x512) y texto reservado (40x512):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0,70 GB | 0,363060 | 0,610685 | 0,429683 | 0,467809 | 53,26% |
| Xylolabs MLX 6-bit | 0,90 GB | 0,025840 | 0,111693 | 0,043137 | 0,060223 | 82,21% |
| Xylolabs MLX 8-bit | 1,09 GB | 0,001888 | 0,004708 | 0,009697 | 0,005431 | 94,68% |

No se han publicado en la información disponible resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para esta cuantización.

## Requisitos de hardware

- VRAM/memoria: los pesos 6-bit ocupan 0,90 GB; el consumo total en inferencia depende de la imagen de entrada, la longitud de salida y el runtime, y no está cuantificado en la información disponible.
- GPU recomendadas: no hay recomendaciones específicas publicadas. El destino declarado es Apple Silicon mediante MLX; las métricas de cuantización se midieron en NVIDIA H200 con PyTorch, pero esa medición es de fidelidad, no de despliegue.
- Cabe en GPU de consumo: el tamaño de 0,90 GB es compatible con equipos Apple Silicon de memoria unificada modesta; no se aportan cifras de consumo pico ni requisitos mínimos de RAM.
- Opciones de despliegue: `mlx-vlm` (vía `python -m mlx_vlm.generate`), con el flujo documentado en la model card; el modelo base puede desplegarse con los runtimes habituales de PaddleOCR, no detallados aquí.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/PaddleOCR-VL-1.8-MLX-6bit | no disponible | no disponible | MLX safetensors, 0,90 GB | apache-2.0 | Cuantización 6-bit, Mean KL 0,060223, Top-1 82,21% |
| Xylolabs/PaddleOCR-VL-1.8-MLX-4bit | no disponible | no disponible | MLX safetensors, 0,70 GB | apache-2.0 | Menor huella, Mean KL 0,467809, Top-1 53,26% |
| Xylolabs/PaddleOCR-VL-1.8-MLX-8bit | no disponible | no disponible | MLX safetensors, 1,09 GB | apache-2.0 | Mayor fidelidad, Mean KL 0,005431, Top-1 94,68% |
| PaddlePaddle/PaddleOCR-VL-1.8 (base) | no disponible | no disponible | no disponible | apache-2.0 | Modelo de referencia en BF16 |

No se dispone de datos de parámetros, contexto ni benchmarks de tarea para comparar con otras familias de modelos OCR, por lo que la comparativa se limita a las variantes del mismo autor y al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; en tareas de OCR conviene validar la salida contra la imagen, especialmente con la variante 4-bit, cuyo Top-1 cae al 53,26%.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada y el listado de idiomas no está disponible; la model card del base solo afirma una cobertura más amplia sin concretar.
- Restricciones de licencia: Apache-2.0 permite uso comercial; deben respetarse las obligaciones de atribución y el archivo NOTICE del repositorio.
- Caveats para producción: el modelo está calibrado para `mlx-vlm` en Apple Silicon; las métricas de fidelidad se midieron en H200 con PyTorch, por lo que el rendimiento real en MLX puede diferir. El repositorio declara `custom_code`, lo que implica revisar el código antes de integrarlo. El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- La model card contiene notas internas del autor con elementos pendientes de confirmar (cadena de licencia y modelo base), lo que indica documentación incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-6bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Revisión del modelo base citada: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8/tree/7ce6ff8e4aac449e61f6086641912161b09216ae
- Variante 4-bit: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-8bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/paddleocr-vl-1.8-mlx-6bit/
- Runtime mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Paper referenciado: arxiv:2612.04209
- Benchmarks y CSV de precisión: BENCHMARKS.md y accuracy-by-size.csv en el repositorio de Hugging Face
