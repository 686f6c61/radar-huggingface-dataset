# Vibrant8849/PaperVoice

## Resumen

PaperVoice es un paquete de modelos ONNX publicado por Vibrant8849 que da soporte al proyecto de código abierto PaperVoice, un lector de PDFs de investigación que funciona íntegramente en local sobre CPU, con resaltado de palabras sincronizado con el audio y narración de fórmulas matemáticas. No se trata de un único modelo de lenguaje, sino de un conjunto de componentes especializados que cubren el pipeline completo: detección de layout de página, OCR para documentos escaneados, reconocimiento de fórmulas a LaTeX, recuperación de estructura de tablas y síntesis de voz neuronal.

El componente de voz es Kokoro-82M (arquitectura StyleTTS 2, 82 millones de parámetros, 24 kHz), distribuido en tres variantes ONNX optimizadas para CPU: una versión de referencia, una con STFT acelerado por Conv1D y una con 48 activaciones Snake periódicas fusionadas. El resto del inventario incluye Docling Heron RT-DETR para layout, PP-OCRv6 small con clasificador de dirección vía RapidOCR, PP-FormulaNet+ S (~58 millones de parámetros) para fórmulas y TableFormer Fast para tablas.

La relevancia del paquete radica en su enfoque de despliegue: todo corre en CPU sin GPU, con verificación criptográfica SHA-256 de cada archivo en el primer arranque y métricas de rendimiento declaradas sobre un Intel Core i5 de 4 núcleos (RTF de 0,313 a 0,447, es decir, más de 2,2 veces más rápido que el tiempo real). El repositorio ocupa 2,3 GB y los pesos están en formato ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos: StyleTTS 2 (voz Kokoro-82M), RT-DETR (layout Heron), PP-OCRv6 (detección y reconocimiento), PP-FormulaNet+ S (fórmulas), TableFormer (tablas) |
| Parametros totales | 82 M (Kokoro-82M); ~58 M (PP-FormulaNet+ S); resto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos ONNX ya convertidos; no se documentan variantes de cuantización) |
| Idiomas soportados | Inglés (en) |
| Licencia | other (los componentes upstream son Apache-2.0 y CDLA-Permissive-2.0; la voz clásica Piper en_US-lessac-medium es solo para investigación) |
| Formato de pesos | ONNX, más tokenizer.json, voices-v1.0.bin y snake_op.dll |

## Arquitectura y entrenamiento

El paquete agrupa cinco subsistemas con arquitecturas distintas. La voz Kokoro-82M sigue StyleTTS 2 y se distribuye en tres ficheros ONNX de 325,5 MB cada uno: el de referencia, una variante `fast` con STFT acelerado por Conv1D (378 ms menos por frase) y una variante `fused_snake` con 48 activaciones Snake periódicas fusionadas que alcanza 1,99 s de latencia por frase y RTF de 0,313. Las personalidades de voz se codifican como vectores de estilo en `voices-v1.0.bin` (28,2 MB). En Windows se incluye `snake_op.dll`, un operador C++ con AVX2/FMA enlazado estáticamente para ONNX Runtime.

El resto del pipeline usa modelos convertidos a ONNX con preprocesado en NumPy puro: Heron RT-DETR (114,6 MB) para detectar párrafos, encabezados, tablas y matemáticas en pantalla; PP-OCRv6 small con clasificador de dirección vía RapidOCR para documentos escaneados; PP-FormulaNet+ S (318,4 MB) para convertir recortes de fórmulas a LaTeX, declarado unas 50 veces más rápido en CPU que CodeFormulaV2; y TableFormer Fast (encoder de 89,2 MB más dos cabeceras de 42,6 y 42,7 MB) para reconstruir la rejilla de tablas académicas. No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; los pesos proceden de los proyectos upstream citados.

## Capacidades

- Síntesis de voz neuronal en inglés a 24 kHz con prosodia natural y correlación de forma de onda declarada de r = 1,000000 y SNR superior a 95 dB.
- Selección de personalidad de voz mediante vectores de estilo (por ejemplo, `af_heart`).
- Streaming por cláusulas de 130 caracteres, con tiempo hasta el primer sonido de 3,28 a 4,79 s en CPU de portátil.
- Detección de layout de página: párrafos, encabezados de sección, tablas y matemáticas en pantalla.
- OCR de documentos escaneados con clasificación de orientación de texto.
- Reconocimiento de fórmulas matemáticas a LaTeX desde recortes de página.
- Recuperación de estructura de tablas: filas, columnas y coordenadas de celda.
- Resaltado de palabras sincronizado con el audio (read-along) como capacidad del sistema completo.
- Ejecución 100% offline en CPU, sin dependencia de GPU ni de servicios externos.
- No se documenta soporte de tool calling, agentes, visión general, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura accesible de artículos científicos: el sistema convierte un PDF de investigación en audio narrado con resaltado palabra a palabra, lo que permite seguir el texto visualmente mientras se escucha; encaja por el pipeline integrado de layout, OCR y TTS sobre CPU.
- Narración de fórmulas matemáticas: PP-FormulaNet+ S convierte recortes de fórmulas a LaTeX y el motor de voz las locuta, útil para revisar papers con contenido matemático denso sin pantalla.
- Digitalización de PDFs escaneados: PP-OCRv6 small con clasificador de dirección extrae texto de documentos sin capa de texto, adecuado para archivos antiguos o fotocopias.
- Extracción de tablas académicas: TableFormer Fast recupera la rejilla y las coordenadas de celda, lo que permite reconstruir tablas de resultados en formato estructurado para su posterior análisis.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse solo en CPU con RTF de 0,313 a 0,447, un servidor modesto puede narrar documentos en paralelo sin coste de acelerador.
- Herramientas de estudio y revisión: la combinación de resaltado sincronizado y audio facilita la revisión de literatura en entornos con poca conectividad o requisitos de privacidad, ya que todo el procesamiento es local.
- Integración en pipelines documentales: los componentes ONNX pueden invocarse por separado (layout, OCR, fórmulas, tablas) dentro de flujos de extracción de información científica.

## Benchmarks y rendimiento

| Metrica | Valor declarado |
|---|---|
| Time-to-first-sound (TTFS) | 3,28 s – 4,79 s (streaming de cláusulas de 130 caracteres) |
| Real-time factor (RTF) | 0,313 – 0,447 (más de 2,2 veces más rápido que tiempo real) |
| Uso de CPU | 25% (2 hilos intra-op dedicados) |
| Fidelidad acústica | r = 1,000000, SNR > 95 dB |
| Latencia por frase (fused_snake) | 1,99 s |
| Aceleración fast vs. referencia | 378 ms menos por frase |
| PP-FormulaNet+ S vs. CodeFormulaV2 | ~50 veces más rápido en CPU |

Hardware de referencia: Intel Core i5 de 4 núcleos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el paquete no es un modelo de lenguaje generativo.

## Requisitos de hardware

- Inferencia solo en CPU; no se requiere VRAM de GPU.
- Tamaño total del repositorio: 2,3 GB, con ficheros individuales de 325,5 MB (voz), 318,4 MB (fórmulas), 114,6 MB (layout) y 89,2 MB (tablas).
- Hardware de referencia declarado: Intel Core i5 de 4 núcleos; funciona en portátiles convencionales.
- No se documentan GPU recomendadas ni compatibilidad con A100, H100 o RTX 4090; el diseño está orientado a CPU.
- Despliegue mediante ONNX Runtime; en Windows se usa el operador personalizado `snake_op.dll` con AVX2/FMA.
- No se documenta integración con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: RTF de 0,313 a 0,447 y TTFS de 3,28 a 4,79 s según la variante y el hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaperVoice (este paquete) | Pipeline documental + TTS ONNX | 82 M (voz) + ~58 M (fórmulas) + resto no disponible | No aplica | other | Hugging Face, 0 descargas |
| Kokoro-82M (hexgrad) | TTS | 82 M | No aplica | Apache-2.0 | Hugging Face |
| Piper (en_US-lessac-medium) | TTS | No disponible | No aplica | Solo investigación | Repositorio oficial de Piper |
| Docling (docling-project) | Pipeline de layout y tablas | No disponible | No aplica | Apache-2.0 / CDLA-Permissive-2.0 | Hugging Face |

La comparación directa con modelos de lenguaje no procede: PaperVoice no genera texto ni razona, sino que orquesta componentes de percepción documental y síntesis de voz. Frente a Kokoro-82M aislado, PaperVoice añade las variantes optimizadas y el resto del pipeline; frente a Piper, la voz principal es Apache-2.0 en origen, aunque la voz clásica Piper queda restringida a investigación.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- No es un modelo de lenguaje: no genera texto, no razona, no hace tool calling ni soporta agentes.
- La licencia del repositorio es "other", no una licencia estándar; es necesario revisar los términos de cada componente upstream antes de un uso comercial.
- La voz clásica Piper `en_US-lessac-medium` está licenciada solo para investigación y se descarga bajo demanda desde el repositorio oficial de Piper.
- El operador `snake_op.dll` es específico de Windows y de arquitecturas con AVX2/FMA; en otras plataformas hay que usar las variantes sin fusión.
- Las métricas de rendimiento declaradas proceden de un único hardware de referencia (Intel Core i5 de 4 núcleos) y pueden no reproducirse en otros equipos.
- El reconocimiento de fórmulas y tablas puede fallar en documentos con maquetación atípica o baja calidad de escaneo; no se documentan tasas de error.
- Riesgo de errores de OCR en documentos escaneados de baja resolución, con impacto directo en el texto narrado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- No se documentan sesgos del modelo de voz ni del OCR; al ser pesos derivados de proyectos upstream, heredan sus limitaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Vibrant8849/PaperVoice
- Proyecto PaperVoice en GitHub: https://github.com/Gowravsharma/PaperVoice
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Docling Heron ONNX: https://huggingface.co/docling-project/docling-layout-heron-onnx
- Docling Models (TableFormer): https://huggingface.co/docling-project/docling-models
- PaddleOCR (PP-OCR y PP-FormulaNet+): https://github.com/PaddlePaddle/PaddleOCR
