# wyzhaoc/FlowFigTabMiner-models

## Resumen

FlowFigTabMiner-models es un repositorio de pesos de modelos de visión por computador publicados por el usuario wyzhaoc en Hugging Face. No se trata de un modelo de lenguaje generativo, sino de un conjunto de pesos especializados que alimentan la herramienta FlowFigTabMiner, un pipeline multimodal que extrae registros estructurados de reacciones de química de flujo a partir de figuras y tablas incrustadas en artículos científicos en PDF.

El repositorio agrupa detectores y segmentadores basados en la familia YOLO11 (variantes m y s) para tareas como limpieza de figuras, detección de gráficos de dispersión y mapas de calor, segmentación y filtrado de tablas, localización de cajas de moléculas y segmentación de esquemas de reacción (flechas, moléculas, condiciones y marcas). También incluye el lector de estructuras moleculares MolNexTR (Chen et al., 2024) y los modelos de inferencia de PaddleOCR 3.x (PP-OCRv5 det, PP-OCRv4 rec, orientación y UVDoc).

Su relevancia radica en que demuestra un caso de uso muy específico de visión artificial aplicada a la literatura científica: convertir información gráfica (esquemas de reacción, tablas, figuras) en datos estructurados y reutilizables. El repositorio está asociado a una publicación en *Chemical Science* (2026) y se distribuye bajo licencia MIT, con un tamaño de repositorio de 1,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo: detectores/segmentadores YOLO11 (m y s), lector de estructuras MolNexTR y modelos OCR PaddleOCR 3.x (PP-OCRv5 det, PP-OCRv4 rec, orientación, UVDoc) |
| Parametros totales | No disponible (múltiples modelos; no se reporta el total agregado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en formato nativo `.pt` y `.pth` |
| Idiomas soportados | No disponibles (OCR orientado a texto en figuras y tablas de artículos científicos) |
| Licencia | MIT |
| Formato de pesos | `.pt` (YOLO11), `.pth` (MolNexTR), modelos de inferencia PaddleOCR en `paddlex/official_models/*` |

## Arquitectura y entrenamiento

El repositorio no contiene un único modelo, sino un ensamblaje de componentes de visión por computador. La columna vertebral son varios detectores y segmentadores YOLO11: `yolo11m-fig-seg-0207-nobreaknocharttext` para limpieza macro de figuras, `yolo11m-fig-scatter-0208` para detección micro de gráficos de dispersión y mapas de calor, `yolo11m-tab-seg-0209-white` y `yolo11m-table-seg-0208` para segmentación y filtrado de tablas, `yolo11s-tab-molecule-0207` para cajas de moléculas en tablas y `tab-scheme-seg` para las partes de esquemas de reacción (flecha, molécula, condición y marca).

A estos detectores se suman el lector de estructuras moleculares MolNexTR (Chen et al., 2024) y los modelos de PaddleOCR 3.x para detección y reconocimiento de texto, orientación y corrección de documentos (UVDoc). El pipeline completo, según la model card, descarga además modelos públicos como `yifeihu/TF-ID-base`, `microsoft/table-transformer-structure-recognition-v1.1-all` y `docling-project/*`, que no se replican en este repositorio.

No se proporcionan en la información disponible detalles sobre el número de tokens, composición del dataset de entrenamiento, técnicas de aumento de datos ni si se empleó ajuste fino supervisado o entrenamiento desde cero para cada detector. La model card tampoco documenta hiperparámetros, épocas ni métricas de validación.

## Capacidades

- Detección y segmentación de figuras científicas en PDF, incluyendo limpieza de figuras macro y detección de gráficos de dispersión y mapas de calor.
- Segmentación y filtrado de tablas dentro de documentos científicos.
- Localización de cajas de moléculas dentro de tablas.
- Segmentación de esquemas de reacción en partes: flechas, moléculas, condiciones y marcas.
- Reconocimiento de estructuras moleculares mediante MolNexTR.
- OCR sobre texto incrustado en figuras y tablas mediante PaddleOCR 3.x (detección, reconocimiento, orientación y corrección de documentos).
- Integración en un pipeline multimodal que transforma figuras y tablas de PDF en registros estructurados de química de flujo.
- No se documentan capacidades de generación de texto, razonamiento, tool calling, agentes ni multilingüismo general.

## Casos de uso

- Extracción automatizada de datos de reacciones de química de flujo: el pipeline usa los detectores YOLO11 y MolNexTR para localizar esquemas de reacción y leer estructuras moleculares, convirtiendo figuras de artículos en registros estructurados.
- Minería de literatura científica a gran escala: los modelos de segmentación de tablas y figuras permiten procesar corpus de PDFs y extraer tablas de rendimientos, condiciones y sustratos de forma sistemática.
- Digitalización de tablas de datos experimentales: los detectores `yolo11m-tab-seg-0209-white` y `yolo11m-table-seg-0208` segmentan y filtran tablas para su posterior OCR con PaddleOCR.
- Reconocimiento de estructuras químicas en publicaciones: MolNexTR lee representaciones gráficas de moléculas y las convierte en estructuras legibles por máquina.
- Construcción de bases de datos de química de flujo: los registros extraídos pueden alimentar bases de datos internas o repositorios públicos para reutilización en investigación.
- Análisis de gráficos de dispersión y mapas de calor: el detector `yolo11m-fig-scatter-0208` localiza estos elementos para extraer tendencias numéricas de figuras.
- Procesamiento por lotes en entornos Docker: la model card indica que la imagen Docker descarga el repositorio en `/app/models` en la primera ejecución, lo que facilita el despliegue reproducible en pipelines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 1,7 GB en disco, pero no se detalla el consumo de memoria en inferencia para cada componente.
- GPU recomendadas: no disponible. Al tratarse de detectores YOLO11 (variantes m y s), MolNexTR y PaddleOCR, es previsible que funcionen en GPU de gama media, pero no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: la model card menciona una imagen Docker que descarga el repositorio en `/app/models` en la primera ejecución. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a modelos de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El repositorio es un ensamblaje específico de detectores YOLO11, MolNexTR y PaddleOCR orientado a un pipeline concreto (FlowFigTabMiner), por lo que no se identifican alternativas directas con datos verificables en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene ventana de contexto en el sentido habitual.
- Los pesos están entrenados para un dominio muy específico (figuras y tablas de química de flujo en artículos científicos); su rendimiento fuera de ese dominio no está documentado.
- No se reportan métricas de precisión, recall, mAP ni tasas de error para ninguno de los detectores.
- No se documentan sesgos conocidos ni riesgos de alucinación, aunque el OCR y el reconocimiento de estructuras moleculares pueden producir errores de lectura en figuras de baja calidad.
- La licencia MIT permite uso comercial, pero el pipeline depende de modelos públicos de terceros (`yifeihu/TF-ID-base`, `microsoft/table-transformer-structure-recognition-v1.1-all`, `docling-project/*`) cuyas licencias deben verificarse por separado.
- No se especifican los idiomas soportados por el OCR; la model card no lo indica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado o reciente.
- La fecha de creación (2026-09-22) y actualización (2026-12-02) son posteriores a la fecha habitual de consulta, lo que debe tenerse en cuenta al evaluar la madurez del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/wyzhaoc/FlowFigTabMiner-models
- Repositorio GitHub del proyecto: https://github.com/wzjeh/FlowFigTabMiner
- Publicación asociada (Chemical Science, 2026): https://doi.org/10.1039/d6sc06681j
- Modelos públicos referenciados: https://huggingface.co/yifeihu/TF-ID-base
- Modelos públicos referenciados: https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-all
- Modelos públicos referenciados: https://huggingface.co/docling-project
