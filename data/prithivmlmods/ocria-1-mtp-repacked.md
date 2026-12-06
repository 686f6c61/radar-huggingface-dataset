# prithivMLmods/OCRia-1-MTP-Repacked

## Resumen

OCRia-1-MTP-Repacked es un reempaquetado de los pesos BF16 del modelo OCRia-1, un modelo de vision-lenguaje de 4B parámetros desarrollado por LlamaIndex sobre la base de Qwen3.5-4B. Su propósito es el parseo de documentos de alta fidelidad: transcribe imágenes de páginas (PDF escaneados, capturas, diagramas) directamente a Markdown estructurado sin necesidad de motores OCR externos ni capas de texto subyacentes. Este repositorio concreto, publicado por prithivMLmods, no modifica los pesos originales sino que los reempaqueta en formato MTP (multi-token prediction) para habilitar decodificación especulativa en stacks de inferencia compatibles.

El modelo resuelve un problema recurrente en pipelines de ingestión documental: la conversión fiable de tablas con celdas combinadas, gráficos, diagramas y fórmulas matemáticas a formatos estructurados. Según la model card, ocupa el primer puesto entre los modelos de pesos abiertos en ParseBench 2 (85,24 global sobre 4.317 páginas) y ParseBench 1 (84,65 global sobre 2.078 páginas), lo que lo sitúa como referencia en su categoría.

La relevancia de este reempaquetado radica en que combina un modelo de parseo documental de referencia con un formato de pesos optimizado para decodificación especulativa, manteniendo la licencia personalizada OCRia-1 y el soporte para vLLM, Transformers y Ollama. El contexto máximo no está especificado en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) basada en Qwen3.5-4B, con reempaquetado MTP para decodificación especulativa |
| Parámetros totales | 5.295.564.288 (aproximadamente 5,3B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (pesos originales); GGUF disponible en repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | ocria-1-license (licencia personalizada; gratuita para investigación, uso personal y organizaciones no competidoras con menos de 2M USD de ingresos y financiación anuales) |
| Formato de pesos | safetensors (BF16, archivo único de 10,6 GB); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

OCRia-1 se construye sobre Qwen3.5-4B, un transformer multimodal que procesa imágenes de página completa y genera texto estructurado. El entrenamiento combinó tres fases: ajuste supervisado (SFT) sobre 100.979 páginas reales y sintéticas, aprendizaje por refuerzo GRPO con recompensas verificables específicas por dimensión (calidad de tablas, fidelidad de fórmulas, estructura de diagramas) y promediado de checkpoints. Esta combinación busca alinear la salida con criterios objetivos de estructuración, no solo con similitud textual.

La innovación de este repositorio concreto es el reempaquetado MTP (multi-token prediction), que añade cabezas de predicción multi-token para habilitar decodificación especulativa en text-generation-inference y otros stacks compatibles. Esto permite generar varios tokens por paso de verificación, reduciendo la latencia en cargas de parseo documental donde las salidas son largas (Markdown con tablas HTML, bloques Mermaid y LaTeX). El modelo soporta además grounding visual post-hoc mediante `ocria_grounding`, que permite localizar en la imagen los elementos transcritos.

## Capacidades

- Parseo de documentos de página completa a Markdown estructurado directamente desde imagen, sin OCR externo.
- Conversión de tablas complejas (multi-nivel, celdas combinadas con `colspan`/`rowspan`) a elementos HTML `<table>`.
- Transcripción de gráficos y plots a tablas HTML estructuradas.
- Conversión de diagramas a bloques Mermaid.
- Reconocimiento de matemáticas y escritura manual a LaTeX.
- Captura de formato fino: tachado, subrayados, resaltados, casillas de verificación, elementos de página (page furniture) y marcas de agua, mapeados a etiquetas semánticas.
- Grounding visual opcional mediante `ocria_grounding` para localizar elementos en la imagen.
- Soporte de decodificación especulativa vía MTP en stacks de inferencia compatibles.
- Modo de pensamiento (thinking) desactivable; la model card recomienda desactivarlo y usar el system message de `prompt.txt` sin texto de usuario.
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.

## Casos de uso

- Digitalización de archivos PDF escaneados: el modelo convierte cada página en Markdown estructurado sin depender de capas de texto ni de Tesseract, lo que resulta adecuado para documentos históricos o escaneos de baja calidad donde el OCR clásico falla.
- Extracción de tablas financieras: informes anuales con tablas de celdas combinadas se transforman en HTML `<table>` preservando la estructura de filas y columnas, listo para su ingesta en bases de datos o hojas de cálculo.
- Ingestión de documentación técnica para RAG: pipelines de recuperación aumentada pueden alimentarse con Markdown limpio generado a partir de manuales con diagramas, convirtiendo los diagramas en bloques Mermaid que mantienen la semántica visual.
- Procesamiento de papers científicos: fórmulas matemáticas y notación manuscrita se transcriben a LaTeX, facilitando la indexación y búsqueda de contenido técnico.
- Análisis de gráficos en informes: los plots se convierten en tablas HTML, permitiendo extraer series de datos de imágenes de gráficos sin intervención manual.
- Automatización de back-office documental: facturas, formularios y albaranes con casillas y elementos de formato se parsean a Markdown semántico, reduciendo la necesidad de plantillas específicas por tipo de documento.
- Grounding visual para verificación: con `ocria_grounding` se puede auditar qué región de la imagen corresponde a cada fragmento transcrito, útil en flujos con revisión humana.

## Benchmarks y rendimiento

| Benchmark | Puntuación | Detalle |
|---|---|---|
| ParseBench 2 | 85,24 global | Sobre 4.317 páginas; primer modelo de pesos abiertos |
| ParseBench 1 | 84,65 global | Sobre 2.078 páginas; primer modelo de pesos abiertos |
| ParseBench 1 (charts) | 82,47 | Subpuntuación específica de gráficos |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparativas numéricas frente a modelos concretos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 10,6 GB solo para pesos, más overhead de activaciones y del procesador visual; se recomienda un mínimo de 16 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para producción con vLLM y decodificación especulativa; RTX 4090 (24 GB) para desarrollo y despliegues de una sola GPU.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 16 GB o más en BF16; la versión GGUF del repositorio separado permite cuantizaciones menores para GPUs con menos VRAM.
- Opciones de despliegue: vLLM, Transformers, Ollama y text-generation-inference (con soporte MTP para decodificación especulativa); GGUF disponible en https://huggingface.co/prithivMLmods/OCRia-1-GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; el reempaquetado MTP está orientado precisamente a reducir latencia en generación de secuencias largas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos numéricos de modelos comparables de la misma categoría (parseo documental a Markdown), por lo que no se puede establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- Licencia personalizada ocria-1-license: el uso comercial solo es gratuito para organizaciones no competidoras con menos de 2M USD de ingresos y financiación anuales; fuera de ese supuesto se requiere licencia adicional.
- Idiomas: los metadatos indican únicamente inglés; el rendimiento en documentos en castellano u otros idiomas no está documentado.
- Longitud de contexto no especificada: no se puede garantizar el procesamiento de documentos de gran extensión en una sola pasada.
- Riesgo de alucinación en tablas y fórmulas: aunque el entrenamiento con recompensas verificables mitiga errores estructurales, no los elimina; se recomienda validación en flujos críticos.
- Orientado a página única según la model card ("single-page document parsing"); documentos multipágina requieren segmentación previa.
- La model card recomienda usar el system message de `prompt.txt` sin texto de usuario y con el modo de pensamiento desactivado; desviarse de esta configuración puede degradar la calidad.
- El reempaquetado MTP modifica el formato de pesos respecto al original; conviene verificar compatibilidad con la versión de vLLM o TGI antes de desplegar en producción.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/OCRia-1-MTP-Repacked
- Modelo original OCRia-1: https://huggingface.co/llamaindex/OCRia-1
- GGUF con soporte MTP: https://huggingface.co/prithivMLmods/OCRia-1-GGUF
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia OCRia-1: https://huggingface.co/llamaindex/OCRia-1/blob/main/LICENSE
- Prompt de sistema recomendado: https://huggingface.co/llamaindex/OCRia-1/blob/main/prompt.txt
