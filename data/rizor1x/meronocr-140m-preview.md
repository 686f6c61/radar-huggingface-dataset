# Rizor1x/MeronOCR-140M-Preview

## Resumen
MeronOCR-140M-Preview es un modelo de vision-lenguaje (VLM) compacto de 141 millones de parámetros desarrollado por Rizor1x, orientado a la extracción de información estructurada a partir de imágenes de documentos. Combina un codificador visual SigLIP2-Base-Patch16-NaFlex con un compresor espacial 2×2 y un decodificador causal de 12 capas, lo que le permite transcribir fórmulas matemáticas a LaTeX, extraer tablas en HTML y parsear documentos y recibos en inglés y ruso con un consumo inferior a 1 GB de VRAM.

El modelo se publica como un checkpoint de vista previa (fase 4 de alineamiento), por lo que su vocación es la experimentación y la integración en pipelines de OCR de bajo coste, no la producción crítica. Su arquitectura basada en compresión de tokens visuales (de 1024 a 256 tokens) y un tokenizador BPE con etiquetas atómicas para estructuras (`<table>`, `<tr>`, `\frac{`) lo sitúan en la categoría de modelos de document parsing para edge AI.

Es relevante ahora porque demuestra que tareas de OCR estructurado, tradicionalmente delegadas a modelos de varios miles de millones de parámetros o a pipelines especializados, pueden abordarse con un modelo de 141M y licencia Apache 2.0, lo que reduce drásticamente los requisitos de hardware y los costes de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM encoder-decoder: SigLIP2-Base-Patch16-NaFlex (vision) + OpticalSpatialMerger + decodificador causal Meron-OCR de 12 capas |
| Parametros totales | 141.019.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (referencia); no se documentan otras |
| Idiomas soportados | en, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue un diseño encoder-decoder. El codificador visual es SigLIP2-Base-Patch16-NaFlex (~92,5M de parámetros), que asigna parches de forma dinámica según la relación de aspecto nativa de la imagen (hasta 1024 parches). A continuación, un módulo OpticalSpatialMerger (~2,5M) aplica un pixel-shuffle espacial 2×2 que comprime los tokens visuales 4× (de 1024 a 256) e incorpora embeddings de rejilla 2D factorizados. El decodificador es un transformer causal de 12 capas (~46M) con d=512, d_ffn=1408, GQA (8 cabezas de consulta y 2 de clave/valor), SwiGLU, RoPE y un mecanismo RefreshGate en las capas 3, 7 y 11.

El tokenizador es un ByteLevel BPE propio de 16.420 entradas con etiquetas atómicas especializadas para estructuras de tabla (`<table>`, `<tr>`, `<td>`), fórmulas (`\frac{`, `$$`) y modos de tarea (`<|md|>`, `<|formula|>`, `<|table|>`). La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; únicamente indica que el checkpoint corresponde a la etapa 4 de alineamiento. Tampoco se documentan innovaciones de decodificación especulativa ni atención lineal.

## Capacidades
- Transcripción de fórmulas matemáticas a LaTeX mediante el modo de tarea `formula`.
- Extracción de tablas en HTML estructurado mediante el modo `table`.
- Parseo de documentos y recibos en formato Markdown mediante el modo `md`.
- Procesamiento bilingüe inglés-ruso.
- Manejo de imágenes con relación de aspecto variable gracias a la asignación dinámica de parches de SigLIP2.
- Inferencia en menos de 1 GB de VRAM, apta para entornos con recursos limitados.
- Interfaz de inferencia mediante el método `chat_ocr` con parámetros de tarea y `max_new_tokens`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento extendido.

## Casos de uso
- Digitalización de apuntes científicos: el modelo transcribe ecuaciones manuscritas o impresas a LaTeX, lo que permite incorporarlas directamente a editores como Overleaf o Jupyter sin retipear.
- Extracción de tablas de informes PDF: convierte tablas de artículos o balances en HTML estructurado, facilitando su carga en bases de datos o hojas de cálculo.
- Procesamiento de recibos y facturas: con el modo `md` extrae campos y líneas de tickets en inglés o ruso, útil para sistemas de contabilidad automatizada.
- OCR en dispositivos edge: al requerir menos de 1 GB de VRAM, puede desplegarse en portátiles con GPU integrada o en placas con acelerador para digitalización offline.
- Preprocesado de datasets científicos: extrae fórmulas y tablas de figuras escaneadas para construir corpus de entrenamiento o índices de búsqueda.
- Herramientas de accesibilidad: convierte documentos escaneados en texto estructurado legible por lectores de pantalla, incluyendo contenido matemático.
- Automatización de back-office documental: integrado en un pipeline de gestión documental para clasificar y extraer contenido de formularios y extractos bancarios bilingües.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | NED | Exact Match | Tag F1 |
|---|---|---|---|---|
| OCR matemático | LaTeX-OCR | 92,46 | 40,20 | 100,00 |
| Extracción de recibos y documentos | CORD-v2 | 72,06 | no disponible | 98,00 |
| Extracción de tablas | PubTabNet | 61,21 | no disponible | 91,19 |

## Requisitos de hardware
- VRAM estimada: menos de 1 GB en bfloat16 según la model card; en la práctica, el peso de los safetensors ronda los 0,3 GB, por lo que la inferencia cabe holgadamente en GPUs de gama baja.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3050, RTX 4060, T4 o superiores son suficientes. Para lotes grandes, A100 o H100 no son necesarias pero permiten mayor throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos verificables de modelos comparables en la información proporcionada. Como referencia cualitativa, alternativas habituales en OCR de documentos son Nougat (Meta, ~250M-350M), Donut (Naver, ~200M) y TrOCR (Microsoft, ~300M), pero no se han incluido sus métricas aquí para no introducir datos no verificados.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MeronOCR-140M-Preview | 141M | no disponible | Apache 2.0 | Hugging Face |
| Nougat | no disponible en esta ficha | no disponible | no disponible | no disponible |
| Donut | no disponible en esta ficha | no disponible | no disponible | no disponible |
| TrOCR | no disponible en esta ficha | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Checkpoint de vista previa (etapa 4 de alineamiento): no apto para producción crítica sin validación adicional.
- Solo soporta inglés y ruso; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no se especifica, lo que dificulta planificar documentos de gran tamaño.
- Riesgo de alucinación en estructuras complejas, especialmente en tablas anidadas o fórmulas ambiguas; el Exact Match de 40,20 en LaTeX-OCR indica que la transcripción exacta es limitada.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar el código antes de usarlo en entornos sensibles.
- Licencia Apache 2.0 permite uso comercial, pero al ser un preview el autor podría cambiar la licencia en versiones futuras.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a imágenes degradadas o dominios distintos a los de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Rizor1x/MeronOCR-140M-Preview
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
