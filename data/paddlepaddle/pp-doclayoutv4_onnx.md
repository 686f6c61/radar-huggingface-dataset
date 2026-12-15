# PaddlePaddle/PP-DocLayoutV4_onnx

## Resumen
PP-DocLayoutV4_onnx es la exportación a ONNX del modelo PP-DocLayoutV4, un módulo de análisis de maquetación (layout analysis) desarrollado por PaddlePaddle dentro del ecosistema PaddleOCR y pensado para integrarse en el pipeline de PaddleOCR-VL-1.8. Su tarea es la detección de objetos sobre imágenes de documentos: identifica regiones como texto, títulos, tablas, figuras, ecuaciones o encabezados, y determina el orden de lectura, lo que resulta imprescindible antes de aplicar OCR o modelos de visión-lenguaje sobre documentos complejos.

El modelo se distribuye en formato ONNX (con el modelo base original disponible por separado), lo que facilita su despliegue en motores de inferencia independientes de PaddlePaddle y en entornos de producción con requisitos de portabilidad. El repositorio ocupa aproximadamente 0,5 GB y acumula más de 6.000 descargas, lo que indica una adopción moderada en flujos de digitalización documental.

Es relevante ahora porque el análisis de maquetación se ha convertido en la etapa crítica de los pipelines de document AI: sin una detección fiable de bloques y orden de lectura, el OCR y los LLM de visión producen resultados degradados en documentos con columnas, tablas o elementos gráficos. La licencia Apache 2.0 y el soporte multilingüe (inglés, chino y otros idiomas) lo hacen apto para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de detección de objetos para layout documental; arquitectura concreta no especificada en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no aplica (modelo de visión/detección, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el repositorio contiene una versión ONNX del modelo base; no se detallan esquemas de cuantización) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |
| Libreria | PaddleOCR |
| Pipeline | object-detection |
| Tamano del repositorio | 0,5 GB |
| Modelo base | PaddlePaddle/PP-DocLayoutV4 |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo (tipo de backbone, cabezas de detección ni mecanismo de predicción del orden de lectura). Se trata de un modelo de detección de objetos orientado a maquetación documental, exportado a ONNX desde el modelo base PP-DocLayoutV4, lo que sugiere una red de detección entrenada específicamente sobre imágenes de documentos para localizar regiones semánticas (texto, títulos, tablas, figuras, etc.) y establecer su secuencia de lectura.

No se han publicado en la información proporcionada datos sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO (poco habituales en modelos de detección). Tampoco se documentan innovaciones técnicas específicas más allá de la propia tarea de layout detection con orden de lectura y su empaquetado en ONNX para portabilidad.

## Capacidades
- Detección de regiones de maquetación en imágenes de documentos (bloques de texto, títulos, tablas, figuras, ecuaciones, encabezados y pies, entre otros).
- Predicción del orden de lectura de los bloques detectados, necesaria para reconstruir el flujo lógico del documento.
- Integración en pipelines de OCR como etapa previa al reconocimiento de texto (PaddleOCR-VL-1.8).
- Soporte multilingüe a nivel de documento (inglés, chino y otros idiomas), aunque la detección de layout es en gran medida independiente del idioma.
- Exportación ONNX para inferencia en motores compatibles con ONNX Runtime, sin dependencia obligatoria de PaddlePaddle en producción.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso
- Digitalización de documentos escaneados: el modelo detecta y separa bloques (texto, tablas, figuras) antes de aplicar OCR, mejorando la precisión en documentos con maquetación compleja.
- Extracción de documentos con múltiples columnas: al predecir el orden de lectura, permite reconstruir correctamente el flujo de artículos, informes o periódicos antes de pasarlos a un modelo de lenguaje.
- Procesamiento de facturas y formularios: identifica regiones clave (cabeceras, tablas de importes, totales) para dirigir el OCR y la extracción estructurada a las zonas relevantes.
- Pipelines de document AI con PaddleOCR-VL: actúa como módulo de layout dentro del pipeline oficial, alimentando las etapas posteriores de reconocimiento y comprensión.
- Despliegue en entornos con ONNX Runtime: al estar en formato ONNX, puede integrarse en servicios de inferencia heterogéneos (CPU/GPU) sin atarse al framework PaddlePaddle.
- Análisis de documentos científicos y técnicos: detecta ecuaciones, figuras y tablas para segmentar correctamente artículos y facilitar su indexación o conversión a Markdown.
- Preprocesado para RAG documental: la segmentación por bloques y el orden de lectura permiten trocear documentos de forma coherente antes de la indexación vectorial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,5 GB, lo que sugiere un modelo de tamaño moderado apto para GPU de gama media, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio (0,5 GB) es plausible que quepa en GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); PaddleOCR como librería asociada; otros motores compatibles con ONNX no confirmados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, PP-DocLayoutV4_onnx pertenece a la categoría de modelos de layout detection para documentos, donde alternativas habituales del ecosistema son otros modelos de la familia PaddleOCR y detectores de layout de código abierto, pero no se aportan cifras que permitan compararlos.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| PP-DocLayoutV4_onnx | no disponible | no aplica | apache-2.0 | ONNX | Hugging Face |
| PP-DocLayoutV4 (base) | no disponible | no aplica | apache-2.0 | no disponible | Hugging Face |
| Alternativas de layout detection | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling; su uso está limitado a detección de layout y orden de lectura.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre documentos, puede degradarse en maquetaciones atípicas o imágenes de baja calidad.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de detecciones erróneas (falsos positivos/negativos) en regiones ambiguas.
- Limitaciones de idioma: aunque se declara soporte multilingüe, la información solo detalla inglés y chino; el rendimiento en otros idiomas no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar los términos completos.
- Caveats para producción: no se documentan requisitos de hardware, latencia ni métricas de precisión; es necesario validar el modelo en el dominio documental concreto antes de desplegarlo. Al ser una exportación ONNX, puede presentar diferencias numéricas menores frente al modelo base en PaddlePaddle.

## Enlaces
- Hugging Face: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_onnx
- Modelo base: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- ModelScope: https://modelscope.cn/models/PaddlePaddle/PP-DocLayoutV4
- Paper (referencia arXiv indicada en tags): arxiv:2612.04209
