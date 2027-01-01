# vamskrish/shamverse-native-vision-ocr

## Resumen
ShamVerse Native Vision/OCR es un repositorio de investigación de Vamshi Krishna Adam (investigador independiente) que documenta un protocolo nativo de OCR y anclaje de páginas (*page grounding*). No es un modelo listo para producción: la model card lo describe explícitamente como una auditoría de documentación y evaluación, sin nuevo entrenamiento ni *release* de producción. El repositorio incluye código, cuadernos y resultados de experimentos controlados en CPU y GPU (Tesla T4), con pesos y métricas verificadas mediante hashes.

El contenido se organiza en tres pistas separadas: una prueba de humo de *page grounding* en CPU (54.240 parámetros, 12 actualizaciones de optimizador, pérdida de 5,5787 a 3,8423, sin CER/WER medidos en documentos reales); ShamVerse Lucent, un reconocedor de líneas CTC CNN/Transformer de 392.417 parámetros entrenado sobre líneas compuestas de glifos EMNIST (CER 13,19 %, WER 37,29 %, exact match de línea completa 47,36 % en 1.024 líneas retenidas); y ShamVerse Lucent Document, un piloto de página completa con segmentador U-Net (386.968 parámetros) más reconocedor (650.128 parámetros), que llega a CER 68,58 % y WER 79,88 % de extremo a extremo en 64 páginas reales, por debajo de Tesseract en el subconjunto comparable (33,01 % / 39,27 %). Es relevante ahora como ejemplo transparente de evaluación rigurosa y de delimitación honesta de alcance en OCR de código abierto, no como herramienta operativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tres pistas: prueba de humo de página (no detallada); Lucent: CNN/Transformer con CTC para reconocimiento de líneas; Lucent Document: U-Net de segmentación de layout + CNN/Transformer CTC |
| Parámetros totales | Prueba de humo: 54.240; Lucent: 392.417; Lucent Document: 1.037.096 (386.968 segmentador + 650.128 reconocedor) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoint en safetensors; carga estricta en CPU verificada) |
| Idiomas soportados | No disponible explícitamente; los datos de Lucent Document son ADIP-DocLayNet-English y los glifos EMNIST son alfanuméricos |
| Licencia | No disponible (la model card remite a LUCENT-RESEARCH-PROTOCOL.md para licencia y controles; los datasets tienen licencias propias: EMNIST Balanced CC BY 4.0, ADIP-DocLayNet-English CDLA-Permissive-1.0) |
| Formato de pesos | safetensors (`lucent-weights.safetensors`, SHA-256 `d7dd770db33cf835a14da06705ac2c54627d1b35a8c31b13e404f41759f33938`) |
| Librería | PyTorch |
| Tamaño del repositorio | 0,0 GB (no empaqueta imágenes crudas ni datasets) |

## Arquitectura y entrenamiento
La pista principal de reconocimiento de líneas, Lucent, es un reconocedor CTC de inicialización aleatoria con una CNN seguida de un Transformer, entrenado sobre líneas de longitud variable derivadas de glifos manuscritos reales de NIST (EMNIST Balanced, 47 clases alfanuméricas más espacio y *blank* CTC). Se entrenó con 1.200 actualizaciones en GPU Tesla T4 (92,2 s de tiempo de plataforma en Kaggle, versión exacta v385874330). Los controles incluyen pesos visuales, orden de página y causalidad del decodificador, con recarga en CPU verificada y predicciones idénticas tras recarga.

La pista de documento completo, Lucent Document v1, añade un segmentador U-Net de layout de 386.968 parámetros al reconocedor de 650.128 parámetros, con inicialización aleatoria y 700 actualizaciones de layout más 1.800 de reconocimiento en Tesla T4 (568,1 s de plataforma, versión v385881857). Los datos son ADIP-DocLayNet-English con partición oficial disjunta por documento fuente (320/32/64 páginas reales; 256/19/40 documentos fuente). No se menciona RLHF ni DPO; las innovaciones destacables son la trazabilidad completa (hashes de checkpoint y de particiones, tensores finitos, *forward passes* finitos) y los controles de evaluación autorales (`metric_audit.py`) que validan las métricas, no la salida del modelo.

## Capacidades
- Reconocimiento de líneas de texto manuscrito compuestas artificialmente a partir de glifos EMNIST (alfanuméricos más espacio).
- Decodificación CTC con vocabulario de 47 clases más espacio y *blank*.
- Segmentación de layout de página (U-Net) en la pista Lucent Document.
- Reconocimiento de líneas alineadas por oráculo y reconocimiento de extremo a extremo de página completa en el piloto v1.
- Reproducibilidad verificable: checkpoints con SHA-256, registros de entrenamiento, predicciones y verificación independiente de hashes y métricas.
- No dispone de *tool calling*, capacidades de agente, modo de razonamiento, visión general, audio ni multilingüismo más allá de los datos EMNIST/DocLayNet-English.
- No hay endpoint activo ni inferencia en producción; el *wrapper* de inferencia con alcance limitado no ha sido ejercitado de forma independiente.

## Casos de uso
- Reproducción de investigación en OCR: ejecutar los cuadernos y scripts fijados (`lucent.py`, `lucent_document.py`, `run-reference.ipynb`) para validar el protocolo completo, los hashes de particiones y las métricas registradas.
- Auditoría metodológica de evaluación: usar `metric_audit.py` y `metric-audit-results.json` como plantilla para verificar que un pipeline de scoring mide lo que dice medir antes de evaluar un modelo.
- Línea base de OCR de líneas manuscritas: Lucent (392.417 parámetros) sirve como referencia mínima con CER 13,19 % y exact match 47,36 % sobre líneas EMNIST compuestas, útil para comparar modelos pequeños de reconocimiento.
- Estudio de segmentación de layout: el U-Net de 386.968 parámetros con IoU50 F1 de 6,72 % y 6/23 regiones de tabla detectadas documenta dónde falla un segmentador pequeño entrenado con 700 actualizaciones, como caso negativo reproducible.
- Análisis de brecha entre evaluación alineada y extremo a extremo: las cifras de CER 2,84 % en líneas alineadas por oráculo frente a 68,58 % en página completa permiten estudiar cuánto error proviene del segmentador y cuánto del reconocedor (la ablación por regiones oráculo da 48,96 %).
- Referencia para extracción de formularios sintéticos: el experimento con 24 formularios sintéticos (18/48 campos exactos, 24/24 formas de rejilla exactas, 252/288 celdas exactas) sirve como punto de partida para diseñar métricas de extracción estructurada, siempre etiquetándolo como evidencia sintética y no de tablas reales.
- Validación de controles de integridad de modelos: el patrón de verificación (SHA-256 de checkpoint, tensores finitos, carga estricta en CPU, predicciones idénticas tras recarga) es reutilizable como plantilla de CI para modelos pequeños.

## Benchmarks y rendimiento

Lucent (reconocimiento de líneas, 1.024 líneas retenidas):

| Métrica | Sin entrenar | Oráculo de centroides segmentado | Lucent |
|---|---:|---:|---:|
| CER | 98,30 % | 42,56 % | 13,19 % |
| WER (tokens separados por espacios) | 99,70 % | 78,00 % | 37,29 % |
| Exact match de línea completa | 0 % | 8,59 % | 47,36 % (485/1024) |

Lucent Document v1 (documento completo):

| Evaluación | CER | WER |
|---|---:|---:|
| Validación real, 200 líneas alineadas por oráculo | 2,84 % | 13,91 % |
| Test real de 64 páginas, extremo a extremo | 68,58 % | 79,88 % |
| Ablación con regiones oráculo, 64 páginas | 48,96 % | 58,12 % |
| Tesseract en el mismo subconjunto de 24 páginas | 33,01 % | 39,27 % |
| Lucent en el mismo subconjunto de 24 páginas | 68,01 % | 79,07 % |

Otras métricas registradas: IoU50 F1 de layout en documentos reales 6,72 %; 6 de 23 regiones de tabla detectadas; ninguna transcripción exacta de página completa. En formularios sintéticos (24): 18/48 campos exactos, 24/24 formas de rejilla exactas y 252/288 celdas exactas. La prueba de humo en CPU reporta una pérdida de 5,5787 a 3,8423 tras 12 actualizaciones de optimizador, sin CER, WER ni exact match de citas medidos en documentos reales.

## Requisitos de hardware
- VRAM estimada: los tres modelos son muy pequeños (54.240, 392.417 y 1.037.096 parámetros), por lo que la inferencia cabe holgadamente en menos de 1 GB de VRAM en precisión completa; no se publican cifras de VRAM.
- GPU recomendadas: entrenamiento documentado en Tesla T4 (92,2 s para Lucent; 568,1 s para Lucent Document). Cualquier GPU consumer moderna es suficiente; la prueba de humo de página se ejecutó en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con soporte de PyTorch, e incluso en CPU para el reconocedor de líneas.
- Opciones de despliegue: PyTorch con carga estricta en CPU verificada; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. El *wrapper* `infer.py` existe con alcance limitado pero no ha sido ejercitado de forma independiente.
- Latencia y throughput: no disponibles; solo se reportan tiempos totales de plataforma en Kaggle, que incluyen el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en OCR de documentos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShamVerse Lucent Document v1 | 1.037.096 | No aplica | CER 68,58 % / WER 79,88 % en 64 páginas reales | No disponible | Repositorio público; sin endpoint |
| Tesseract | No disponible | No aplica | CER 33,01 % / WER 39,27 % en el subconjunto de 24 páginas del mismo test | No disponible en esta información | Ampliamente distribuido |
| ShamVerse Lucent (líneas) | 392.417 | No aplica | CER 13,19 % / exact match 47,36 % en líneas EMNIST compuestas | No disponible | Repositorio público; sin endpoint |

No se dispone de datos para comparar con modelos comerciales o de visión-lenguaje de OCR de página completa, ya que la model card delimita el alcance fuera de esa categoría.

## Limitaciones y advertencias
- No es un modelo de producción: la model card indica que no hay nuevo entrenamiento ni *release* de producción, no hay endpoint activo y el *wrapper* de inferencia no se ha ejercitado de forma independiente.
- Alcance limitado: Lucent solo cubre líneas de escritura compuestas artificialmente a partir de glifos EMNIST; no documentos escaneados reales, tablas ni visión-lenguaje general.
- El piloto de documento completo no alcanzó los criterios de calidad práctica de publicación: CER 68,58 % y WER 79,88 % frente a Tesseract (33,01 % / 39,27 %) en el mismo subconjunto, segmentación de layout con IoU50 F1 de 6,72 % y ninguna transcripción exacta de página completa.
- El experimiento de formularios sintéticos no constituye evidencia de extracción de tablas reales.
- La prueba de humo en CPU no demuestra exactitud de OCR ni recuperación anclada a página.
- Riesgo de alucinación y sesgos: el documento no reporta análisis de sesgo; los datos EMNIST proceden de escritura manual NIST y DocLayNet-English de documentos en inglés, sin cobertura multilingüe documentada.
- Licencia no indicada en la ficha de Hugging Face; la model card remite a `LUCENT-RESEARCH-PROTOCOL.md` para términos de licencia, por lo que el uso comercial no está claro y debe consultarse antes de cualquier despliegue.
- Los datasets no se incluyen en el repositorio: para reproducción hay que respetar los derechos y la atribución de EMNIST Balanced (CC BY 4.0, crédito a Cohen, Afshar, Tapson y van Schaik, NIST) y de ADIP-DocLayNet-English (CDLA-Permissive-1.0).
- El documento no es un artículo de conferencia aceptado; la compilación LaTeX exacta no está verificada (solo el PDF renderizado).
- Folio 2B es un adaptador separado y no forma parte de este estudio nativo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-native-vision-ocr
- Revisión fijada de código fuente y resultados: https://huggingface.co/vamskrish/shamverse-native-vision-ocr/tree/377059dbf8be09a49af11fd69d3f74c879149050
- Mapa de código fuente: https://huggingface.co/vamskrish/shamverse-native-vision-ocr/blob/377059dbf8be09a49af11fd69d3f74c879149050/source-map.json
- Cuaderno de referencia: https://huggingface.co/vamskrish/shamverse-native-vision-ocr/blob/377059dbf8be09a49af11fd69d3f74c879149050/run-reference.ipynb
- Experimento privado en Kaggle (Lucent): https://www.kaggle.com/code/vams2krish/shamverse-lucent-native-ocr-emnist?scriptVersionId=385874330
- Experimento privado en Kaggle (Lucent Document): https://www.kaggle.com/code/vams2krish/shamverse-lucent-native-document-ocr?scriptVersionId=385881857
- Dataset EMNIST Balanced (espejo CC BY 4.0): https://huggingface.co/datasets/Heliosoph/EMNIST/tree/e1ce0ec731a6482d8a708c641c2030d6a6cc1f31
