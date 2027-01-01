# XiajieGuo/vyutpatti-tangut-cursive-ocr

## Resumen

Vyutpatti-Tangut-OCR es un conjunto de modelos ONNX especializados en reconocimiento óptico de caracteres (OCR) para tangut (西夏文), una escritura logográfica histórica del reino de Xia Occidental que hoy no cuenta con hablantes nativos. Lo desarrolla XiajieGuo y se distribuye bajo licencia MIT en Hugging Face, con un pipeline de `image-to-text` ejecutable íntegramente en CPU mediante ONNX Runtime.

El paquete cubre dos tareas: lectura de fuentes primarias y modernas (xilografías de los periodos Song, Yuan, Ming y Qing, manuscritos de Khara-Khoto en cursiva y glosarios bilingües tangut-han) y producción de salida filológica estructurada (transcripciones Unicode, glosas interlineales de Leipzig, tablas académicas de cuatro y tres líneas del CASS, restauración de lagunas `□` y exportación a XeLaTeX). Incluye nueve modelos ONNX principales que suman unos 373,6 MB con una carga en frío de aproximadamente 0,42 s, más un backend opcional de visión-lenguaje en GPU (`Vyutpatti-Tangut-DocVLM-7B-v3`) para reconstrucción de maquetación de página completa.

Su relevancia actual es alta en humanidades digitales y filología: la digitalización del tangut se ha visto limitada por la ausencia de motores OCR específicos, y este proyecto combina reconocimiento de línea, verificación de glifos, restauración de trazos desenfocados y un modelo de lenguaje bidireccional para reparar caracteres dañados, todo sin dependencias de PyTorch ni telemetría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos ONNX especializados (reconocimiento de línea, verificación de glifos ConvNeXt+ArcFace, SE-ResUNet de restauración de trazos, Transformer bidireccional enmascarado de 8 capas y modelos de n-gramas); no disponible el detalle arquitectónico completo de cada módulo |
| Parámetros totales | No disponible en la información proporcionada; el tamaño del repositorio es de 1,5 GB y los nueve modelos ONNX principales suman ~373,6 MB |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible para los módulos OCR; el BiLM-v6.1 opera sobre cadenas de texto con enmascaramiento bidireccional sin longitud máxima especificada |
| Tipos de cuantización | Pesos ONNX; el módulo StrokeRestore-v5.1 se ofrece en FP32 (4,13 MB). Existe el extra `[compat]` para reparar pesos INT8 en onnxruntime <= 1.23, lo que indica soporte INT8 en algunos módulos |
| Idiomas soportados | txg (tangut), zh (chino), en (inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecución con onnxruntime); exportación de salida a JSON, Markdown de Leipzig, LaTeX y HTML |

## Arquitectura y entrenamiento

El sistema es una cascada de modelos especializados que no dependen de un único modelo base. El reconocimiento histórico de xilografías y columnas verticales se realiza con `Line-Historical-V-v4.8` y `Line-Han-V-v5.0`, con corrección automática de inclinación de ±6°, rechazo de bordes de marco y sombras de lomo, segmentación de columnas verticales de derecha a izquierda y reconocimiento con paso de 96 px y stride 4. La rama de manuscritos utiliza `Line-Manuscript-V-v4.9` con fusión vertical arbitrada por desacuerdo (tope de 0,70 en conflicto) y verificación de glifos `Glyph-v6.0`, un modelo ConvNeXt+ArcFace robusto a desenfoque caligráfico que cubre 6.176 glifos tangut más 402 radicales IDS.

La restauración de trazos en documentos desenfocados la aporta `StrokeRestore-v5.1`, una SE-ResUNet en FP32 de 4,13 MB activada según la nitidez de la imagen; según la model card reduce los errores en un 34,6% en escaneos con desenfoque de 16 px frente a la v5.0 y no se activa en escaneos nítidos. Para reescorar candidatos y reparar lagunas existe `BiLM-v6.1`, un Transformer bidireccional enmascarado de 8 capas entrenado sobre un corpus tangut filtrado de 1,02 M de elementos con perplejidad 8,95, complementado con modelos de n-gramas 5-grama tangut y han. También se incluyen reconocedores horizontales para impresos modernos y bilingües (`Line-h-v4.7` con `MAX_W=2048`) y un reconocedor de siete modalidades para PDF reales (IPA, códigos de rima Sofronov, sánscrito IAST y etiquetas de Leipzig).

La información disponible no detalla el número de tokens de entrenamiento ni los procedimientos de alineación (RLHF/DPO); al tratarse de modelos OCR y de verificación, no se documenta tal alineación.

## Capacidades

- Reconocimiento OCR de xilografías históricas tangut y han clásico de los periodos Song, Yuan, Ming y Qing, con corrección automática de inclinación y rechazo de marcos.
- Lectura de manuscritos de Khara-Khoto en escritura a pincel y semicursiva mediante una rama dedicada.
- Verificación de glifos contra un inventario de 6.176 caracteres tangut y 402 radicales IDS.
- Restauración de trazos en escaneos desenfocados con propagación a la verificación de glifos.
- Reconocimiento horizontal de impresos modernos mixtos (tangut, han, cirílico e índices).
- Reconocimiento de siete modalidades en PDF reales: IPA, códigos de rima de Sofronov, sánscrito IAST y etiquetas de Leipzig.
- Extracción de tablas interlineales con parrilla o sin bordes y decodificación MAP cruzando filas (tangut × IPA de Gong × rima de Sofronov × glosa).
- Restauración de caracteres faltantes o dañados (`□`) mediante el modelo de lenguaje bidireccional BiLM-v6.1 en modo `--mode restore`.
- Generación de glosas interlineales de Leipzig, tablas académicas de cuatro y tres líneas del CASS y exportación a XeLaTeX compilable.
- Auditoría de QA en HTML con codificación de color rojo, amarillo y verde.
- CLI y API de Python puras en CPU, con autocomprobación `--doctor` y bucle de aprendizaje activo.
- Backend opcional en GPU para recuperación de maquetación de página completa (DocVLM-7B-v3) y un rescorer causal de 4B opcional.

## Casos de uso

- Digitalización de fondos bibliotecarios: el motor reconoce columnas verticales de xilografías Song, Yuan, Ming y Qing con corrección de inclinación de ±6°, lo que permite procesar lotes de escaneos históricos sin intervención manual por página.
- Transcripción de manuscritos de Khara-Khoto: la rama de manuscritos con fusión arbitrada por desacuerdo y verificación de glifos es adecuada para originales escritos a pincel con tinta irregular, donde los OCR genéricos fallan.
- Edición filológica de glosarios bilingües tangut-han: el reconocedor de siete modalidades captura tangut, han, IPA, códigos de rima de Sofronov y sánscrito IAST en una misma página, lo que permite generar ediciones interlineales directamente.
- Restauración de textos dañados: el modo `--mode restore` emplea el BiLM-v6.1 para reconstruir caracteres perdidos marcados como `□` en transcripciones parciales, utilizable en fragmentos corroídos o con lagunas documentales.
- Publicación académica automática: la cadena `vyutpatti-md2tex` y el exportador XeLaTeX generan archivos `.tex` compilables que preservan el diseño original, lo que reduce el trabajo de maquetación en monografías y artículos.
- Control de calidad de transcripciones: la auditoría HTML en rojo, amarillo y verde señala discrepancias entre la lectura y las glosas propuestas, lo que sirve para revisión humana priorizada en proyectos de digitalización masiva.
- Docencia e investigación en escrituras no estándar: el conjunto completo funciona en CPU sin PyTorch ni GPU, lo que lo hace viable en portátiles de investigadores y en aulas con recursos limitados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks en formato tabular (MMLU, HumanEval, GSM8K u otras métricas OCR estándar). Los únicos datos cuantitativos incluidos son internos: la versión `StrokeRestore-v5.1` reduce un 34,6% los errores en escaneos con desenfoque de 16 px respecto a la v5.0, con una tasa de activación del 0,0% en escaneos nítidos; el BiLM-v6.1 presenta una perplejidad de 8,95 sobre el corpus tangut filtrado de 1,02 M; el conjunto ONNX carga en frío en aproximadamente 0,42 s y pesa unos 373,6 MB.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en el modo principal, que se ejecuta íntegramente en CPU con ONNX Runtime.
- GPU recomendadas: ninguna requerida. Para el backend híbrido opcional DocVLM-7B-v3 se necesita una GPU con VRAM suficiente para un modelo de 7B (no disponible la cifra exacta en la información).
- Compatibilidad con GPU de consumo: el modo principal funciona en cualquier máquina con CPU; el modo DocVLM híbrido requiere GPU de gama alta, no especificada.
- Opciones de despliegue: onnxruntime sobre CPU mediante la CLI `vyutpatti-ocr`, `vyutpatti-table-ocr`, `vyutpatti-md2tex` y `vyutpatti-feedback`, o bien la API de Python; el backend VLM opcional se activa con el extra `pip install -e ".[vlm]"` y el modo `--docvlm-hybrid`.
- Latencia y throughput estimados: carga en frío de aproximadamente 0,42 s en CPU; no se proporcionan cifras de latencia por página ni de throughput.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables de OCR específicamente entrenados para tangut; la alternativa habitual son motores OCR genéricos (Tesseract, PaddleOCR, TrOCR), que no cubren el inventario de 6.176 glifos ni las tablas interlineales académicas. La tabla siguiente resume las diferencias conocidas frente a esas alternativas genéricas:

| Modelo | Idiomas | Contexto/especificidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vyutpatti-Tangut-OCR | txg, zh, en | Específico para tangut, xilografías y tablas académicas | MIT | Hugging Face y GitHub |
| Tesseract | Multilingüe general | No entrenado para tangut | Apache 2.0 | Amplia |
| PaddleOCR | Multilingüe, incluye han | Sin soporte tangut documentado | Apache 2.0 | Amplia |
| TrOCR | Principalmente latino y han | No específico para escrituras históricas logográficas | MIT | Hugging Face |

Los datos de parámetros y benchmarks de las alternativas no se detallan en la información disponible, por lo que la comparación se limita a disponibilidad, licencia y cobertura idiomática.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al tratarse de un OCR entrenado sobre corpus históricos, es esperable un sesgo hacia los estilos caligráficos presentes en las fuentes de entrenamiento.
- Riesgo de alucinación: en modo `--mode restore` el BiLM-v6.1 propone caracteres para lagunas, por lo que las restauraciones deben revisarse filológicamente antes de publicarse.
- Limitaciones de contexto o idioma: el sistema está diseñado para tangut, chino e inglés; no se documenta soporte para otras escrituras históricas ni para variantes no cubiertas por el inventario de glifos.
- Restricciones de licencia: licencia MIT, sin restricciones documentadas para uso comercial; se recomienda conservar el aviso de copyright.
- Caveats para producción: los pesos INT8 pueden requerir el extra `[compat]` en onnxruntime <= 1.23 con Python 3.10; el modo híbrido DocVLM requiere GPU y dependencias adicionales; la información no especifica límites de longitud de página ni tasas de error por tipo de documento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-cursive-ocr
- Repositorio de código: https://github.com/LeonieGUO/vyutpatti-tangut-ocr.git
- Modelo OCR relacionado: https://huggingface.co/XiajieGuo/vyutpatti-tangut-ocr
- Backend DocVLM-7B-v3: https://huggingface.co/XiajieGuo/vyutpatti-tangut-docvlm-7b-v3
