# qvac/VisionPsy2-490M

## Resumen

VisionPsy2-490M es un modelo de lenguaje y visión (image-text-to-text) de aproximadamente 490 millones de parámetros, desarrollado por Tether AI Research (Tether Data, S.A. de C.V.) dentro del ecosistema QVAC. Se obtiene mediante un proceso de poda multietapa a partir de Qwen3.5-0.8B, con el objetivo de ofrecer inferencia de muy baja latencia en hardware de borde y dispositivos móviles con memoria limitada. La relevancia actual del modelo reside en su posicionamiento en el tramo sub-0.5B: según la model card, ocupa el primer puesto en 25 de 26 benchmarks públicos frente a modelos de su clase y supera a alternativas de hasta 2.3B parámetros en la evaluación interna del autor.

El modelo combina un codificador visual nativo de Qwen3.5 (Vision Transformer de 12 capas, parches de 16×16, dimensión oculta 768) con un decodificador de 16 capas que alterna atención lineal Gated DeltaNet y bloques de atención completa. La poda se aplica en tres ejes (profundidad, anchura de las MLP y vocabulario), seguida de destilación de logits y de estados ocultos, y de un ajuste supervisado multimodal final. El resultado es un modelo de 487.670.592 parámetros con una ventana de contexto de 131.072 tokens y licencia Apache 2.0.

Su interés práctico está en el consumo de memoria: la model card reporta 776 MiB de RSS máximo en un Samsung Galaxy S26+ a resolución 512×512, con 0,17 s de tiempo hasta el primer token y 173,5 tok/s de decodificación en un iPhone 17. Esto lo sitúa como candidato para aplicaciones de visión conversacional embebidas, donde el coste por inferencia y la huella de memoria son restricciones de primer orden.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con decodificador híbrido: atención lineal Gated DeltaNet + bloques de atención completa; codificador visual ViT de 12 capas |
| Parámetros totales | 487.670.592 (~490M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | bfloat16 nativo; builds GGUF desde BF16 hasta 4-bit |
| Idiomas soportados | No disponible (vocabulario podado a tokens latinos/ASCII, emoji y especiales; la model card afirma cero degradación en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El decodificador parte de las 24 capas de Qwen3.5-0.8B y se reduce a 16 mediante una poda progresiva de profundidad guiada por el denominado 2-Sign Test, en tres etapas (24 → 20 → 18 → 16 capas), con recuperación mediante destilación de logits tras cada etapa. Posteriormente se aplica una poda de anchura limitada a las MLP, conservando intactas las cabezas de atención y de Gated DeltaNet, usando poda de canales por sensibilidad de Taylor y destilación de estados ocultos. La tercera etapa es una cirugía estructural del vocabulario: se eliminan los tokens BPE no latinos y se recortan los embeddings atados, lo que reduce el recuento de 594M a 490M parámetros según el autor, sin degradación en inglés. El proceso termina con un ajuste supervisado multimodal sobre una mezcla de instrucciones multimodales decontaminada.

El conector visual es un fusionador espacial de parches con submuestreo 2×2 y proyección MLP de dos capas (3072 → 1024). La resolución de imagen es dinámica, con un rango de 64 a 16.384 tokens visuales por imagen. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto e imagen-a-texto conversacional (pipeline image-text-to-text).
- Comprensión de documentos y OCR: TextVQA, DocVQA, InfoVQA, ChartQA, OCRBench, OmniDocBench y CC-OCR aparecen en la evaluación del autor.
- Percepción visual general: MMBench v1.1, MME-P, SEEDBench, RealWorldQA, BLINK, MME-RealWorld, MUIRBench y MMIU.
- Razonamiento y conocimiento multimodal: MMStar, MME-C, MMMU, AI2D, ScienceQA, MathVista, MMVet y BabyVision.
- Seguimiento de instrucciones y grounding: MM-IFEval y POPE (F1).
- Soporte de contexto largo de hasta 131.072 tokens, útil para conversaciones multi-turno o documentos extensos.
- Capacidades multilingües: no disponible; el vocabulario está restringido a latín/ASCII, emoji y tokens especiales.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.
- Entrada de audio o vídeo: no disponible.

## Casos de uso

- Asistente de accesibilidad en móvil: el modelo puede describir escenas capturadas por la cámara en tiempo real con 0,17 s de TTFT y 776 MiB de RSS, lo que permite integrarlo en aplicaciones Android o iOS sin depender de la nube.
- Digitalización de documentos en dispositivo: con soporte para DocVQA, OCRBench y OmniDocBench, puede extraer texto y estructura de facturas, tickets o formularios capturados con el móvil, manteniendo los datos en el terminal.
- Lectura de gráficos y tablas: ChartQA e InfoVQA en el conjunto evaluado lo hacen adecuado para interpretar capturas de paneles de control o informes financieros en aplicaciones de análisis ligero.
- Verificación visual en comercio electrónico: comparar una foto de producto con una descripción o detectar discrepancias mediante preguntas de sí/no, aprovechando su rendimiento en POPE y MM-IFEval.
- Soporte a tareas de campo: técnicos que fotografían equipos o etiquetas y necesitan una respuesta inmediata sin conectividad, gracias a la ventana de 131k tokens para acumular historial de una sesión de trabajo.
- Filtrado y moderación de imágenes en el borde: clasificación y descripción de contenido visual en dispositivos con poca memoria, donde un modelo de 1B o superior no cabría.
- Preprocesamiento de pipelines RAG multimodales: generar descripciones y extraer texto de imágenes antes de indexarlas en un sistema de recuperación, reduciendo el coste frente a invocar un modelo mayor.

## Benchmarks y rendimiento

La model card presenta puntuaciones normalizadas (0–100) agregadas por área de capacidad sobre 26 benchmarks públicos. No se ofrecen resultados individuales por benchmark en la información disponible.

| Área de capacidad | VisionPsy2-490M | LFM2.5-VL-450M | VisionPsy-Nano-460M v1 | nanoVLM-460M-8k | SmolVLM2-500M |
|---|---|---|---|---|---|
| Documento y OCR | 68,1 | 57,7 | 58,6 | 55,2 | 46,2 |
| Percepción visual | 61,5 | 49,6 | 48,2 | 44,0 | 44,2 |
| Razonamiento y conocimiento | 51,9 | 42,2 | 44,8 | 38,2 | 38,8 |
| Seguimiento de instrucciones | 67,6 | 64,6 | 65,8 | 51,3 | 46,7 |
| Media global (26 benchmarks) | 60,98 | 51,16 | 51,81 | 46,22 | 43,25 |

El autor también compara la media global con modelos mayores: AndesVL-1B (60,20), Qwen3.5-0.8B (59,70), InternVL3.5-1B (58,90), LFM2.5-VL-1.6B (58,74), Gemma4-E2B-it (57,63) y Perception-LM-1B (54,08). Estas cifras proceden exclusivamente de la evaluación interna del autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los 487,7M parámetros ocupan aproximadamente 1 GB de pesos; con overhead de activaciones y KV cache para contexto largo, se recomienda al menos 2 GB. En cuantización 4-bit GGUF, el peso baja a unos 300 MB.
- Memoria en dispositivo: la model card reporta 776 MiB de RSS máximo en un Samsung Galaxy S26+ a 512×512.
- GPU de servidor: A100, H100 o L40S para despliegues de alta concurrencia con vLLM; cualquier GPU consumer con 4 GB o más (RTX 3050, RTX 4060, RTX 4090) es suficiente para inferencia en BF16.
- GPU consumer: cabe holgadamente en cualquier GPU con 4 GB o más, e incluso en iGPU y NPU de smartphones según las cifras del autor.
- Despliegue: Transformers, vLLM y llama.cpp según el repositorio del autor; builds GGUF publicados para llama.cpp y QVAC SDK.
- Latencia y throughput declarados: 0,17 s de TTFT y 173,5 tok/s en iPhone 17; 120,5 tok/s en Galaxy S26+. No hay datos de throughput en GPU de servidor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media global (26 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VisionPsy2-490M | ~490M | 131.072 | 60,98 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| LFM2.5-VL-450M | ~450M | No disponible | 51,16 | No disponible | No disponible en la información |
| VisionPsy-Nano-460M v1 | ~460M | No disponible | 51,81 | No disponible | No disponible en la información |
| nanoVLM-460M-8k | ~460M | 8.192 (por el sufijo del nombre) | 46,22 | No disponible | No disponible en la información |
| SmolVLM2-500M | ~500M | No disponible | 43,25 | No disponible | No disponible en la información |

Los datos de la columna de rendimiento proceden de la model card de VisionPsy2-490M y no han sido verificados de forma independiente. Para el resto de modelos no se dispone de especificaciones detalladas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan en la información disponible; al derivar de Qwen3.5-0.8B y ajustarse sobre una mezcla multimodal, puede heredar sesgos del modelo base y del dataset de ajuste.
- Alucinación: no se reportan tasas específicas; como modelo sub-0.5B, la fiabilidad en tareas de razonamiento abierto y conocimiento factual es limitada, y la puntuación de razonamiento y conocimiento (51,9) es la más baja de las cuatro áreas evaluadas.
- Idioma: el vocabulario se poda a tokens latinos/ASCII, emoji y especiales, por lo que el soporte de idiomas no latinos (chino, árabe, cirílico, etc.) es previsiblemente nulo o muy degradado. No se declaran idiomas oficialmente soportados.
- Contexto: aunque se declaran 131.072 tokens, no se documenta el rendimiento real en contextos largos ni la degradación esperada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B y de los datos de ajuste antes de un despliegue en producción.
- Evaluación: todos los benchmarks proceden de la evaluación interna del autor; no hay verificación independiente ni resultados por benchmark individuales.
- Capacidades ausentes: no se documenta soporte de tool calling, agentes multi-paso, audio ni modo de razonamiento explícito, lo que limita su uso en pipelines agénticos complejos.
- Producción: el tamaño reducido implica menor robustez ante instrucciones ambiguas o dominios especializados; se recomienda validación específica del caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qvac/VisionPsy2-490M
- Builds GGUF: https://huggingface.co/qvac/VisionPsy2-490M-GGUF
- Repositorio de código (Transformers, vLLM, llama.cpp): https://github.com/tether-ai-research/qvac-visionpsy2
- Página de modelos de Tether AI Research: https://qvac.tether.io/models
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
