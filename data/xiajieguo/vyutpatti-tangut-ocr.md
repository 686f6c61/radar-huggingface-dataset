# XiajieGuo/vyutpatti-tangut-ocr

## Resumen
Vyutpatti-Tangut-OCR v5.0 es una suite de OCR de código abierto orientada a filología, desarrollada por XiajieGuo (proyecto Vyutpatti), especializada en documentos históricos en tangut (西夏文), escritura muerta del siglo XI–XIII utilizada en el estado de Xia Occidental. Resuelve un problema muy específico: la transcripción fiable de textos tangut, manuscritos semi-cursivos, impresiones xilográficas de las dinastías Song, Yuan, Ming y Qing, y tablas bilingües tangut–han empleadas en edición académica.

Técnicamente no es un único modelo, sino una constelación de modelos neuronales pequeños exportados a ONNX INT8 (unos 362,5 MB en total) que se ejecutan íntegramente en CPU sin necesidad de PyTorch: reconocedores de línea, reconocedores de glifo, un modelo de lenguaje bidireccional para corrección y reranking, y componentes auxiliares de restauración de trazos. Se complementa con modelos opcionales en GPU para página completa (DocVLM-7B) y un corrector de línea (VLM-3B).

Su relevancia actual es notable por su nicho: la model card reporta récords en el benchmark propio TangutOCR-Bench (8.675 líneas) con 7,93% de CER estricto y 76,46% de coincidencia exacta de línea, además de ganar en los cinco benchmarks históricos de glifos. La licencia MIT y la ausencia de dependencia de PyTorch lo hacen fácilmente integrable en infraestructura de humanidades digitales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos neuronales especializados (line recognizers CTC, clasificadores de glifo, BiLM para corrección/reranking, StrokeRestore v5). Modelos opcionales VLM (DocVLM-7B, VLM-OCR-3B) |
| Parámetros totales | no disponible (suite INT8 de ~362,5 MB; modelos opcionales DocVLM-7B y VLM-3B por nombre) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (operación por línea/glifo; OCR de página completa vía DocVLM-7B) |
| Tipos de cuantización | INT8 (ONNX); sin `ConvInteger` firmado; soporte de cuantizaciones adicionales no disponible |
| Idiomas soportados | Tangut (txg), chino clásico/tradicional (zh), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (runtime `onnxruntime`, Python 3.10+, ONNX Runtime 1.17–1.32); repositorio de 1,4 GB |

## Arquitectura y entrenamiento
El pipeline combina varios modelos entrenados desde cero y exportados a ONNX INT8: `Vyutpatti-Line-Historical-V-v4.8`, `Vyutpatti-Line-Manuscript-V-v4.9` (semi-cursivo), `Vyutpatti-Line-Han-V-v5.0` (columnas verticales han), `Vyutpatti-Line-H-v4.7`, `Vyutpatti-Line-v3.3`, `Vyutpatti-Glyph-v5.0` (glifos tangut), `Vyutpatti-HanGlyph-v5.0` (glifos han), `Vyutpatti-BiLM-v5` con PPL 25,01 y `Han-Ngram-v4.6`. La v5.0 añade enrutamiento específico por script (rescate cruzado en modo mayoritario han), protección de truncado por longitud y un módulo adaptativo `StrokeRestore-v5` con gating por nitidez.

Los datos de entrenamiento son inusualmente específicos y trazables. Para han xilográfico se cosecharon 16.867 columnas reales Song/Yuan/Ming/Qing, 46.884 subcolumnas de glosa y 93.059 glifos verificados de 5.043 caracteres tradicionales a partir de `ByteDance/AncientDoc` (CC0), filtrados con 5-gramas contra todos los subconjuntos de TangutOCR-Bench, y se combinaron con fuentes abiertas Huiwen-mincho y BabelStone Han. Para tangut se añadieron 4.663 glifos xilográficos reales del siglo XII forzados por CTC, procedentes de `IOM RAS Inv. 799` y de la *Lotus Sūtra* de `chiaweilinunil/tangutlines`, hasta un banco de 36.897 glifos históricos. El entrenamiento de `Han-V-v5.0` incluye autodestilación KL anclada en v4.8; otros detalles de RLHF/DPO o número total de tokens no están disponibles.

## Capacidades
- Reconocimiento de líneas y glifos en tangut, incluidos manuscritos semi-cursivos y cursivos.
- Reconocimiento de columnas verticales de han clásico impreso en xilografía de múltiples dinastías.
- Reconocimiento de tablas interlineales bilingües tangut–han (cuatro líneas y tres líneas, según la model card).
- Corrección y reranking lingüístico mediante el BiLM v5 y n-gramas han.
- Restauración adaptativa de trazos con `StrokeRestore-v5` y API con `--doctor` de autodiagnóstico.
- Exportación independiente a XeLaTeX para edición académica.
- Modo híbrido opcional de página completa con `DocVLM-7B` en GPU y corrección de línea con `VLM-OCR-3B`.
- Sin dependencia de PyTorch: inferencia pura en CPU con `onnxruntime`.
- Tool calling, agentes y razonamiento multi-paso: no disponibles (no es un modelo generativo conversacional en el componente principal).

## Casos de uso
- Digitalización de fondos de bibliotecas y museos con colecciones de Xia Occidental: la suite reconoce líneas y glifos tangut a 7,93% de CER sobre 8.675 líneas, suficiente para producir transcripciones revisables por filólogos en lugar de introducir texto a mano.
- Edición de manuscritos semi-cursivos de Khara-Khoto: los modelos específicos de manuscrito y el `StrokeRestore-v5` ayudan con trazos degradados, un escenario habitual en fondos fragmentarios.
- Procesamiento de tablas interlineales de traducción tangut–han usadas por el CASS: los modelos de línea tanto han como tangut permiten estructurar columnas y subcolumnas en una sola pasada.
- Extracción de glosarios y diccionarios históricos: `HanGlyph-v5.0` alcanza 90,00% Top-1 en columnas han de libros no vistos, adecuado para construir índices de términos.
- Pipelines de humanidades digitales en servidores sin GPU: la suite INT8 de 362,5 MB corre en CPU con carga en frío de ~0,40 s, por lo que se puede desplegar en infraestructura modesta.
- Generación de ediciones críticas en LaTeX: la exportación XeLaTeX permite llevar directamente las transcripciones al entorno de publicación filológica.
- Verificación y corrección de OCR previo: el BiLM y los n-gramas reducen errores en salidas de terceros.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Benchmark | Métrica | Resultado |
|---|---|---|
| TangutOCR-Bench completo (8.675 líneas) | CER estricto | 7,93% |
| TangutOCR-Bench completo | CER normalizado Unihan | 7,86% |
| TangutOCR-Bench completo | Coincidencia exacta de línea | 76,46% |
| TangutOCR-Bench completo | Coincidencia exacta Unihan | 76,69% |
| TangutOCR-Bench completo | Han | 86,92% |
| TangutOCR-Bench completo | Tangut Micro | 94,85% |
| 7 subconjuntos históricos | CER combinado | 10,32% (frente a 11,17% de mixocr-v4.9) |
| `Vyutpatti-HanGlyph-v5.0` en libros no vistos | Top-1 / Top-5 / Top-16 | 90,00% / 95,43% / 96,49% |
| `HanGlyph-v5.0` en MTHv2 | Top-1 / Top-16 | 98,76% / 99,92% |
| `Vyutpatti-Line-Han-V-v5.0` en BlindAncientDoc | Exactitud | 90,94% |
| `Vyutpatti-Glyph-v5.0` en Inv. 799 xilográfico no visto | Top-1 / Top-5 | 99,04% / 100,0% |
| `Vyutpatti-Glyph-v5.0` en xilografía siglo XII no vista | Top-1 / Top-24 | 95,65% / 99,34% |
| `Vyutpatti-Glyph-v5.0` en Vimalakīrti no visto | Top-1 | 94,49% |
| `Vyutpatti-Glyph-v5.0` en semi-cursivo Inv. 574 | Top-1 / Top-24 | 86,60% / 97,12% |
| `Vyutpatti-Glyph-v5.0` en cursivo Tang. 5116 | Top-1 / Top-24 | 65,57% / 91,63% |
| `Vyutpatti-BiLM-v5` | PPL | 25,01 |

## Requisitos de hardware
- Inferencia principal en CPU: suite INT8 de ~362,5 MB, sin GPU ni PyTorch, con carga en frío de ~0,40 s y ~0,40 s de inferencia típica por línea según la model card.
- VRAM para el componente CPU: 0 GB; memoria RAM no especificada.
- Modo híbrido opcional: `DocVLM-7B` requiere GPU para página completa; `VLM-OCR-3B` es un corrector de línea ligero. VRAM exacta no disponible, aunque por tamaño de parámetros se estima en torno a 14–16 GB en FP16 para el 7B y 6–8 GB para el 3B (estimación no confirmada por el autor).
- GPU consumer: la suite principal cabe en cualquier CPU; los VLM opcionales caben en RTX 4090 o superiores.
- Despliegue: `onnxruntime` en Python 3.10+ es el runtime oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Throughput: no disponible más allá de la latencia indicada.

## Comparativa con modelos similares

| Modelo | Tipo | Alcance | CER / precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vyutpatti-Tangut-OCR v5.0 | Suite ONNX CPU + VLM opcional | Tangut y han histórico | 7,93% CER estricto (TangutOCR-Bench) | MIT | Hugging Face |
| mixocr-v4.9 | OCR histórico comparado por el autor | Tangut y han histórico | 11,17% CER en los 7 subconjuntos históricos | no disponible | citado en la model card, no verificado |
| MTHv2 (referencia de han histórico) | Benchmark | Han impreso histórico | 98,76% Top-1 de HanGlyph-v5.0 | no disponible | benchmark |
| OCR genérico (Tesseract, PaddleOCR) | OCR general | Multilingüe, sin tangut | no disponible para tangut | variable | público |

No hay en la información proporcionada otros modelos comparables de tangut con datos verificables; las cifras de mixocr-v4.9 proceden del propio autor.

## Limitaciones y advertencias
- El tangut es una escritura muerta con variantes regionales y de periodo; el rendimiento cae en cursivo extremo (65,57% Top-1 en Tang. 5116) y en manuscritos muy deteriorados.
- Los datos de validación, incluidos los benchmarks, proceden en gran parte del propio autor y de corpus de acceso limitado (IOM RAS, CASS). La reproducibilidad independiente no está verificada.
- El repositorio es reciente (creado el 23 de diciembre de 2026) con 0 descargas y 0 likes; no hay evidencia de uso en producción.
- El componente principal no es un modelo generativo conversacional: no ofrece tool calling, agentes ni razonamiento multi-paso; esas capacidades, si las hay, residen en el DocVLM-7B opcional cuya documentación no está en esta ficha.
- Licencia MIT permite uso comercial, pero las fuentes y corpus de entrenamiento tienen licencias propias (por ejemplo, `ByteDance/AncientDoc` CC0; fuentes Huiwen-mincho y BabelStone Han con licencias específicas) que conviene revisar antes de redistribuir pesos.
- La model card contiene afirmaciones superlativas ("World #1") no verificables de forma independiente.
- La ventana de contexto no aplica; el tratamiento de documentos largos depende de segmentación de página con DocVLM-7B, cuyos límites no se detallan.
- Las cuantizaciones disponibles se limitan a INT8 ONNX para el componente CPU; no se documentan versiones FP16 o GGUF.

## Enlaces
- Modelo principal: https://huggingface.co/XiajieGuo/vyutpatti-tangut-ocr
- DocVLM-7B v3: https://huggingface.co/XiajieGuo/vyutpatti-tangut-docvlm-7b-v3
- VLM-OCR-3B: https://huggingface.co/XiajieGuo/vyutpatti-tangut-vlm-ocr-3b
- Corpus tangut citado: https://huggingface.co/chiaweilinunil/tangutlines
- Corpus han citado: `ByteDance/AncientDoc` (CC0, no se proporciona URL directa en la información)
