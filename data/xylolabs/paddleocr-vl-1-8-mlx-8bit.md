# Xylolabs/PaddleOCR-VL-1.8-MLX-8bit

## Resumen

PaddleOCR-VL-1.8-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo PaddleOCR-VL-1.8, desarrollado originalmente por PaddlePaddle (Baidu) y adaptado por Xylolabs para su ejecución en Apple Silicon mediante la librería `mlx-vlm`. Se trata de un modelo multimodal de tipo imagen-a-texto orientado específicamente al análisis y extracción de contenido de documentos (OCR y document parsing), con capacidad conversacional.

El modelo base resuelve el problema del reconocimiento óptico de caracteres y la estructuración de documentos complejos: extrae texto, tablas y layout de imágenes de páginas, y puede mantener interacción conversacional sobre el contenido extraído. La versión cuantizada reduce el peso del repositorio a 1,1 GB, lo que permite su despliegue en equipos con memoria limitada, en particular portátiles y estaciones con chips Apple M-series.

Su relevancia actual radica en que ofrece una alternativa local y de código abierto (licencia Apache-2.0) para pipelines de digitalización documental, sin dependencia de servicios en la nube, con un equilibrio medido entre tamaño y fidelidad respecto al modelo BF16 original (KL media de 0,005431 y Top-1 del 94,68 % según la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal imagen-texto basado en PaddleOCR-VL; detalles de la arquitectura interna no especificados en la información proporcionada) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica también variantes de 4 bits y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base PaddleOCR-VL-1.8 (tipo de transformer, mecanismos de atención, componentes de visión). Se sabe que es un modelo multimodal de pipeline `image-text-to-text` con capacidad conversacional y que la versión aquí descrita es una cuantización de 8 bits calibrada para `mlx-vlm` sobre Apple Silicon, derivada de la revisión `7ce6ff8e4aac` del modelo base.

Respecto al entrenamiento, la model card del autor indica que el modelo base PaddleOCR-VL-1.8 parte de PaddleOCR-VL-1.6, pero no se proporcionan datos sobre número de tokens, composición del dataset ni si hubo RLHF o DPO. La cuantización se evaluó en NVIDIA H200 (PyTorch 2.15.0+cu132, TF32 desactivado) comparando frente a BF16 en WikiText-2, chat y texto held-out (40x512 cada conjunto), con métricas de divergencia KL y acuerdo Top-1.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Document parsing: extracción de texto y estructura de páginas.
- Generación de texto conversacional a partir de imagen (pipeline image-text-to-text).
- Interacción multimodal imagen-texto con formato conversacional.
- Ejecución local en Apple Silicon mediante MLX.
- No se documentan en la información disponible capacidades de tool calling, agentes, matemáticas avanzadas, audio o modo de razonamiento explícito.

## Casos de uso

- Digitalización de archivos administrativos: extracción de texto de facturas, formularios y expedientes escaneados en local, sin enviar documentos a servicios externos, aprovechando el tamaño reducido (1,1 GB) para ejecución en portátiles Apple Silicon.
- Pipeline de OCR en producción documental: integración en flujos de ingesta que convierten PDFs e imágenes en texto estructurado, con la ventaja de una licencia Apache-2.0 que permite uso comercial sin restricciones adicionales.
- Asistente conversacional sobre documentos: el modelo puede responder preguntas sobre el contenido de una página o imagen en formato conversacional, útil en herramientas de consulta documental interna.
- Procesamiento en el borde (edge): despliegue en estaciones de trabajo con memoria limitada gracias a la cuantización de 8 bits, manteniendo un acuerdo Top-1 del 94,68 % frente al modelo BF16.
- Extracción de tablas y layout: análisis de documentos con estructura tabular para alimentar bases de datos o sistemas de gestión documental.
- Prototipado e investigación en OCR: evaluación rápida de un modelo OCR multimodal de código abierto en entornos de desarrollo con `mlx-vlm`, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

La model card del autor publica métricas de fidelidad de la cuantización frente a BF16 (medidas en NVIDIA H200, PyTorch 2.15.0+cu132, TF32 desactivado), no benchmarks de tareas OCR estándar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0,70 GB | 0,363060 | 0,610685 | 0,429683 | 0,467809 | 53,26 % |
| Xylolabs MLX 6-bit | 0,90 GB | 0,025840 | 0,111693 | 0,043137 | 0,060223 | 82,21 % |
| Xylolabs MLX 8-bit | 1,09 GB | 0,001888 | 0,004708 | 0,009697 | 0,005431 | 94,68 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio pesa 1,1 GB en 8 bits; el autor indica 1,09 GB de pesos cuantizados. La memoria total necesaria para inferencia no está especificada, pero será del orden de los pesos más overhead de activaciones y contexto.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (chips M-series). La evaluación de fidelidad se realizó en NVIDIA H200, pero la ejecución práctica se documenta con `mlx-vlm` en Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no se documenta compatibilidad con GPU NVIDIA de consumo para este formato concreto.
- Opciones de despliegue: `mlx-vlm` (librería MLX); no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/PaddleOCR-VL-1.8-MLX-8bit | no disponible | no disponible | Mean KL 0,005431; Top-1 94,68 % frente a BF16 | Apache-2.0 | Hugging Face (MLX) |
| Xylolabs/PaddleOCR-VL-1.8-MLX-6bit | no disponible | no disponible | Mean KL 0,060223; Top-1 82,21 % | Apache-2.0 | Hugging Face (MLX) |
| Xylolabs/PaddleOCR-VL-1.8-MLX-4bit | no disponible | no disponible | Mean KL 0,467809; Top-1 53,26 % | Apache-2.0 | Hugging Face (MLX) |
| PaddlePaddle/PaddleOCR-VL-1.8 (BF16) | no disponible | no disponible | referencia BF16 | Apache-2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización de 8 bits introduce una divergencia mínima pero no nula frente a BF16 (KL media 0,005431; Top-1 94,68 %), por lo que en tareas de alta precisión conviene validar frente al modelo original.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de idioma en la información disponible; al ser un modelo OCR, la fidelidad de extracción dependerá de la calidad de la imagen de entrada.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las obligaciones de atribución y el archivo NOTICE del repositorio.
- La ejecución está orientada a Apple Silicon mediante `mlx-vlm`; no se garantiza compatibilidad con otros backends.
- La model card incluye notas internas del autor (TODO) sobre confirmación de la cadena de licencia y del modelo base, lo que indica que parte de los metadatos está pendiente de verificación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-8bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Librería mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/paddleocr-vl-1.8-mlx-8bit/
- Variante 4-bit: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-6bit
