# strangelab/docling-rs-pdf-compact

## Resumen

strangelab/docling-rs-pdf-compact es un paquete de modelos ONNX empaquetado para su uso con docling.rs, la implementación en Rust del pipeline de conversión de documentos Docling. No es un modelo generativo entrenado desde cero, sino una selección curada de los grafos ONNX upstream que el pipeline PDF de docling.rs utiliza en CPU: modelos de layout (docling-layout-heron), reconocimiento de tablas (TableFormer), OCR de página, clasificación de figuras (DocumentFigureClassifier-v2.5) y orientación de líneas de texto. Todos los ficheros son byte-idénticos a sus exportaciones upstream.

El problema que resuelve es de empaquetado y despliegue: el instalador oficial de modelos PDF de docling.rs descarga 755,75 MB, mientras que este directorio compacto ocupa 327,54 MB al eliminar variantes de precisión solapadas y fallbacks de reconocimiento antiguos, manteniendo únicamente los grafos que la ruta PDF verificada utiliza. Esto facilita despliegues offline, imágenes de contenedor más pequeñas y entornos con ancho de banda limitado.

Es relevante para quienes necesitan convertir PDF a Markdown o JSON de forma totalmente local y sin red, con un pipeline CPU-only. La verificación del autor confirma bytes de salida idénticos entre este directorio compacto y el directorio completo de modelos PDF en cinco conversiones que cubren seis páginas únicas, incluyendo tablas y documentos escaneados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble de modelos ONNX: layout (docling-layout-heron), TableFormer, OCR de página, clasificador de figuras (DocumentFigureClassifier-v2.5), orientación de líneas de texto |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; procesa páginas de documento) |
| Tipos de cuantización | Grafos ONNX de precisión fija; el autor indica que se eliminan variantes de precisión solapadas y que para FP32 forzado debe usarse el instalador upstream |
| Idiomas soportados | no disponible |
| Licencia | other (mixed-component-licenses), ver MODELS_NOTICE.md |
| Formato de pesos | ONNX |
| Tamaño del directorio | 327,54 MB (frente a 755,75 MB del instalador oficial PDF-only) |
| Pipeline | image-text-to-text |
| Librería | onnx |
| Modelos base | docling-project/docling-layout-heron, docling-project/docling-models, docling-project/DocumentFigureClassifier-v2.5 |

## Arquitectura y entrenamiento

El paquete no entrena ningún modelo nuevo: agrega exportaciones ONNX upstream procedentes del snapshot inmutable docling.rs models-v1-4bf6ab59c6bf. La arquitectura subyacente es un conjunto de redes especializadas que se ejecutan secuencialmente en el pipeline PDF de docling.rs: un modelo de layout para segmentar la página, TableFormer para estructura de tablas, un motor OCR para texto en imagen, un clasificador de figuras y un modelo de orientación de líneas de texto. Cada componente conserva su arquitectura original; este repositorio solo selecciona y empaqueta los grafos.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, ya que el autor no los documenta y corresponden a los proyectos upstream. La innovación destacable es de ingeniería de empaquetado: se eliminan variantes de precisión redundantes y fallbacks de reconocimiento más antiguos sin alterar los bytes de los ficheros incluidos, y se verifica equivalencia funcional contra el directorio completo.

## Capacidades

- Conversión de PDF a Markdown y a JSON mediante el CLI docling-rs.
- Extracción de prosa seleccionable y de texto embebido en imágenes mediante OCR de página (opción --picture-ocr).
- Reconocimiento de estructura de tablas con TableFormer (verificado con dos páginas de tablas Insee y 154 celdas emitidas).
- Clasificación de figuras e imágenes dentro del documento (DocumentFigureClassifier-v2.5).
- Detección de orientación de líneas de texto.
- Funcionamiento completamente offline y en CPU, sin acceso a red.
- Soporte de las opciones estándar del CLI verificado: TableFormer, OCR de página, clasificación de figuras y orientación de líneas.
- No es un modelo conversacional: no ofrece tool calling, agentes, razonamiento multi-step ni generación de lenguaje libre.

## Casos de uso

- Digitalización de formularios oficiales: convertir PDF como el formulario DMV dl600 a Markdown con OCR de imagen, útil para archivar documentación administrativa en texto estructurado sin conexión.
- Extracción de tablas financieras o estadísticas: con TableFormer se pueden recuperar estructuras de tablas de informes (el autor verificó páginas Insee con 154 celdas), adecuado para pipelines de datos que necesitan tablas parseadas.
- Procesamiento de documentos escaneados: el OCR de página permite extraer texto de PDF sin capa de texto, como el formulario W-9 verificado con 949 palabras emitidas.
- Despliegue en contenedores ligeros: el directorio de 327,54 MB reduce el tamaño de imágenes Docker para servicios de conversión de documentos en entornos con almacenamiento o ancho de banda restringidos.
- Automatización offline en entornos air-gapped: al no requerir red, encaja en organismos o empresas que procesan documentos sensibles sin salida a Internet.
- Indexación para RAG sobre documentación PDF: la salida Markdown/JSON estructurada alimenta pipelines de recuperación sin depender de servicios en la nube.
- Procesamiento por lotes en CPU: al ejecutarse en CPU con docling.rs, permite convertir grandes volúmenes de PDF en servidores sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor aporta una verificación de equivalencia funcional: cinco conversiones sobre seis páginas únicas produjeron bytes idénticos de Markdown y JSON con este directorio y con el directorio completo de modelos PDF-only, en la release arm64 macOS, con la red deshabilitada y con el sistema bloqueando lecturas del directorio de modelos estándar en la variante compacta.

## Requisitos de hardware

- Inferencia en CPU: el pipeline está diseñado para ejecutarse en CPU sin GPU.
- VRAM: no aplica; no requiere GPU.
- Memoria RAM: no disponible en la información proporcionada.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Almacenamiento: 327,54 MB para el directorio de modelos.
- Opciones de despliegue: CLI docling-rs (release 2.94.2), con descarga mediante la CLI de Hugging Face y la variable DOCLING_RS_MODELS_DIR apuntando al directorio local.
- Latencia y throughput: no disponibles; el autor solo reporta la verificación de equivalencia, no tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/docling-rs-pdf-compact | Paquete ONNX para docling.rs (PDF) | 327,54 MB | no aplica | other (mixta) | Hugging Face |
| Instalador oficial PDF-only de docling.rs | Paquete de modelos upstream | 755,75 MB | no aplica | según componentes upstream | GitHub releases docling.rs |
| Directorio completo con audio y chunking | Paquete de modelos upstream | superior a 755,75 MB | no aplica | según componentes upstream | GitHub releases docling.rs |

La comparativa se limita a variantes del mismo ecosistema Docling, ya que no se dispone de información sobre alternativas externas equivalentes en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre ni mantiene conversaciones; su función es exclusivamente la conversión de documentos.
- Solo cubre la ruta PDF verificada; no incluye audio, tokenizador de chunking ni otros modelos opcionales, que requieren el instalador upstream.
- No permite FP32 forzado ni grafos OCR alternativos; para esos casos debe usarse el instalador oficial.
- La licencia es mixta por componente (mixed-component-licenses); es imprescindible revisar MODELS_NOTICE.md antes de uso comercial.
- Idiomas soportados no documentados; el rendimiento OCR por idioma no está especificado.
- Riesgo de errores en OCR y en tablas complejas inherente a los componentes upstream; la verificación del autor cubre solo seis páginas.
- Sesgos conocidos: no disponibles.
- La verificación se realizó únicamente en arm64 macOS; no hay datos de otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/docling-rs-pdf-compact
- Aviso de licencias de componentes: https://github.com/docling-project/docling.rs/blob/v2.94.2/docs/MODELS_NOTICE.md
- Release docling.rs 2.94.2: https://github.com/docling-project/docling.rs/releases/tag/v2.94.2
- Snapshot de modelos docling.rs: https://github.com/docling-project/docling.rs/releases/tag/models-v1-4bf6ab59c6bf
- Modelo base layout: https://huggingface.co/docling-project/docling-layout-heron
- Modelos base Docling: https://huggingface.co/docling-project/docling-models
- Clasificador de figuras: https://huggingface.co/docling-project/DocumentFigureClassifier-v2.5
