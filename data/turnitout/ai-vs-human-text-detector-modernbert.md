# Turnitout/ai-vs-human-text-detector-modernbert

## Resumen

El detector AI vs Human de Turnitout es un clasificador binario de texto construido sobre `answerdotai/ModernBERT-base` y afinado por el desarrollador independiente Turnitout. Su función es determinar si un fragmento de texto ha sido escrito por una persona (etiqueta `0`) o generado por un modelo de lenguaje (etiqueta `1`), con una ventana de contexto de 1024 tokens (aproximadamente 750-800 palabras por pasada). Con 149,6 millones de parámetros, se posiciona como una alternativa de contexto largo frente a los detectores clásicos basados en RoBERTa, que suelen limitarse a 512 tokens.

La relevancia del modelo reside en su combinación de tres factores: una arquitectura ModernBERT con atención eficiente que permite procesar documentos completos sin truncar, un conjunto de entrenamiento de 34.506 muestras deduplicadas procedentes de RAID y MAGE, y una validación declarada de 0,9945 de exactitud y F1 sobre 3.451 muestras retenidas. Además, el autor publica un artefacto ONNX cuantizado en INT8 de 143,6 MB que permite ejecutar el modelo directamente en el navegador mediante Transformers.js, lo que reduce la barrera de despliegue para aplicaciones web.

El modelo se distribuye con licencia MIT y está etiquetado únicamente para inglés. No obstante, el autor reporta pruebas de cordura sobre escritura de estudiantes ESL (inglés como segunda lengua) con probabilidades de 0,0 % de clasificación como IA, un dato relevante porque los detectores de IA suelen penalizar erróneamente a hablantes no nativos. La ficha siguiente recoge exclusivamente los datos publicados en la model card y en la información de Hugging Face; cualquier aspecto no documentado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder con atención eficiente y RoPE), fine-tuned para clasificación binaria |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`model_max_length: 1024`) |
| Tipos de cuantizacion | INT8 (`QUInt8`) en ONNX; pesos safetensors en precisión original; fp16 durante entrenamiento |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (incluye `onnx/model_quantized.onnx` de 143,6 MB) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer que sustituye la atención tradicional por mecanismos eficientes con RoPE (rotary positional embeddings) y soporte nativo de contexto largo. Sobre esa base se añade una cabeza de clasificación binaria que produce dos etiquetas: `Human-Written` (0) y `AI-Generated` (1). La convención de etiquetas sigue la de los conjuntos Fakespot y Desklib, según indica el autor. El entrenamiento se realizó durante 2 épocas con `lr=3e-5`, batch efectivo de 32, precisión fp16 y `MAX_LENGTH=1024`.

El dataset de entrenamiento contiene 34.506 muestras deduplicadas con un reparto de 47,8 % humanas y 52,2 % generadas por IA (16.506 humanas y 18.000 de IA), divididas en 31.055 para entrenamiento y 3.451 para validación con split estratificado 90/10. Las fuentes son RAID (`liamdugan/raid`), con 12.000 muestras humanas y 12.000 de IA de múltiples dominios y LLM, y MAGE (`yaful/MAGE`), con 6.000 muestras humanas y 6.000 de IA de ensayos académicos y estudiantiles; en ambos casos se filtraron muestras de al menos 35 palabras. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación posteriores al fine-tuning supervisado.

## Capacidades

- Clasificación binaria de texto: distingue entre texto escrito por humanos y texto generado por IA, devolviendo etiqueta y puntuación de confianza.
- Contexto largo: procesa hasta 1024 tokens por pasada, lo que equivale aproximadamente a 750-800 palabras, suficiente para ensayos breves, artículos o secciones de documentación.
- Multidominio: entrenado con muestras de RAID (múltiples dominios y LLM) y MAGE (ensayos académicos), lo que cubre prosa académica, periodística y conversacional.
- Inferencia en navegador: el artefacto ONNX cuantizado en INT8 permite ejecución cliente-side con Transformers.js v3 (`dtype: "q8"`).
- Integración con pipelines de Python mediante `transformers.pipeline("text-classification", ...)`.
- Robustez declarada ante escritura de hablantes no nativos: el autor reporta 0,0 % de probabilidad de clasificación como IA en dos pasajes de estudiantes ESL.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito; es un clasificador, no un modelo generativo.

## Casos de uso

- Moderación de contenido generado por IA en plataformas educativas: integrar el clasificador en el backend de un LMS para marcar entregas sospechosas antes de la revisión humana, aprovechando la ventana de 1024 tokens para cubrir ensayos completos sin truncar.
- Verificación editorial en medios: pasar artículos recibidos de freelancers por el modelo para detectar texto íntegramente generado por LLM, con la puntuación como señal de triaje y no como veredicto definitivo.
- Filtrado de datasets para entrenamiento: etiquetar corpus web y descartar muestras con alta probabilidad de ser generadas por IA antes de incorporarlas a un pipeline de preentrenamiento o fine-tuning.
- Detección en el navegador sin servidor: usar el artefacto ONNX INT8 con Transformers.js para ofrecer una comprobación local en una web o extensión, sin enviar el texto del usuario a un backend y con un peso de descarga de 143,6 MB.
- Análisis de integridad en revisiones académicas: como señal complementaria en flujos de revisión por pares o trabajos de fin de máster, combinada con otras evidencias y siempre con revisión humana dada la tasa de falsos positivos documentada en la literatura sobre detectores.
- Monitorización de soporte al cliente: clasificar tickets o correos entrantes para separar respuestas humanas de respuestas generadas automáticamente por asistentes, útil en auditorías de calidad de atención.
- Investigación sobre detección de IA: servir como línea base reproducible (licencia MIT, pesos abiertos, ONNX incluido) para comparar con otros detectores en experimentos académicos.

## Benchmarks y rendimiento

Resultados de validación publicados por el autor sobre 3.451 muestras retenidas:

| Metrica | Epoca 1 | Epoca 2 (mejor) |
|---|---|---|
| Train loss | 0,146388 | 0,073691 |
| Validation loss | 0,127949 | 0,034331 |
| Accuracy | 0,9751 | 0,9945 |
| F1 | 0,9751 | 0,9945 |

Desglose por clase en la época 2:

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| Human-Written (0) | 0,99 | 0,99 | 0,99 | 1.651 |
| AI-Generated (1) | 0,99 | 0,99 | 0,99 | 1.800 |
| Exactitud global | — | — | 0,9945 | 3.451 |

Prueba de cordura en texto real (probabilidad de etiqueta `AI-Generated`):

| Conjunto | Resultado |
|---|---|
| ESL_HUMAN (2 pasajes) | 0,0 % en ambos; media 0,0 % |
| ACADEMIC_AI_CHECK (2 pasajes) | 0,0 % en el pasaje corto con citas de censo; 99,7 %-100,0 % en prosa académica generada por IA |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo es un clasificador y esas métricas no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB para los 149,6 M de parámetros; en fp16, unos 0,3 GB; el artefacto ONNX INT8 ocupa 143,6 MB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, L4, T4 y RTX 4090 no suponen ningún reto. El modelo también funciona en CPU con latencias de milisegundos por pasada de 1024 tokens.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4060 y superiores; incluso en iGPU y CPU moderna la inferencia es viable.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime, Transformers.js v3 en navegador (`dtype: "q8"`), y servidores de inferencia estándar como TGI o vLLM aunque no se documenta configuración específica para ellos.
- Latencia y throughput: no se han publicado mediciones concretas en la información disponible; por el tamaño y la cuantización INT8, se espera un throughput alto en lote, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turnitout/ai-vs-human-text-detector-modernbert | 149,6 M | 1024 tokens | ModernBERT fine-tuned, clasificación binaria | MIT | Hugging Face, ONNX INT8, demo web |
| Taab-cyber/AI-vs-Human-Text-Detector-RoBERTa | no disponible | no disponible (típicamente 512 en RoBERTa) | RoBERTa fine-tuned | MIT (según atribución del autor) | GitHub |
| Detectores comerciales (Turnitin, GPTZero) | no disponible | variable | Propietario | Propietaria | SaaS |

La comparativa con alternativas abiertas de la misma categoría es limitada porque la información disponible no incluye sus especificaciones completas. Frente a los detectores basados en RoBERTa, la ventaja declarada es la ventana de 1024 tokens y la disponibilidad de un artefacto ONNX cuantizado para navegador. Frente a soluciones comerciales, la ventaja es la auditabilidad y la licencia MIT, aunque no hay comparación directa de rendimiento publicada.

## Limitaciones y advertencias

- Entrenado y etiquetado solo para inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- La exactitud del 0,9945 procede de un conjunto de validación construido con las mismas fuentes (RAID y MAGE) que el entrenamiento; el rendimiento en dominios fuera de distribución puede ser inferior.
- Los detectores de IA en general presentan tasas de falsos positivos no triviales sobre escritura humana, especialmente en hablantes no nativos y textos muy editados; el autor reporta 0,0 % en dos pasajes ESL, pero la muestra es anecdótica.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza; no debe usarse como única evidencia en decisiones académicas o disciplinarias.
- El texto generado por modelos nuevos o por humanizadores puede evadir la detección; el modelo se entrenó con LLM disponibles en el momento de la recopilación de RAID.
- La licencia MIT permite uso comercial, pero la atribución a `answerdotai/ModernBERT-base` y a `Taab-cyber/AI-vs-Human-Text-Detector-RoBERTa` debe mantenerse según los términos de sus respectivas licencias.
- El repositorio tiene 72 descargas y 0 likes en el momento de la consulta; es un modelo reciente y con poca validación externa independiente.
- El contexto de 1024 tokens implica que documentos más largos deben trocearse, lo que puede diluir la señal y requerir agregación de puntuaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Turnitout/ai-vs-human-text-detector-modernbert
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Demo web del autor: https://huggingface.co/spaces/Turnitout/ai-vs-human-text-detector
- Repositorio de referencia del detector RoBERTa: https://github.com/Taab-cyber/AI-vs-Human-Text-Detector-RoBERTa
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Dataset MAGE: https://huggingface.co/datasets/yaful/MAGE
- Transformers.js: https://github.com/huggingface/transformers.js
- Sitio del autor (humanizador, no directamente relacionado con el detector): https://www.turnitout.org/
