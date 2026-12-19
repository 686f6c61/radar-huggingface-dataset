# strangelab/docling-rs-pdf-compact

## Resumen

docling-rs-pdf-compact es un paquete de modelos ONNX destilado y compactado para la extraccion offline de texto y tablas de documentos PDF mediante la herramienta docling.rs, mantenido por el usuario strangelab. No es un modelo de lenguaje generativo, sino un conjunto de grafos ONNX (layout, TableFormer, OCR y clasificacion de figuras) derivados de los modelos oficiales de docling-project: docling-layout-heron, docling-models y DocumentFigureClassifier-v2.5.

Su proposito es reducir el directorio de modelos PDF-only de docling.rs de 755,75 MB a 327,54 MB manteniendo la salida identica byte a byte en Markdown y JSON. El autor verifica 5 de 5 conversiones coincidentes con el paquete oficial sobre seis paginas PDF unicas, ejecutadas en macOS arm64 en CPU y sin red. Es relevante para despliegues con restricciones de espacio, entornos aislados o pipelines de extraccion documental que necesitan modelos pequenos y deterministas sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de grafos ONNX para layout, TableFormer, OCR y clasificacion de figuras (no es un transformer generativo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (procesa paginas PDF, no secuencias de texto) |
| Tipos de cuantizacion | no disponible; se eliminan variantes de precision solapadas y fallbacks de reconocimiento antiguos |
| Idiomas soportados | no disponible |
| Licencia | other (mixed-component-licenses) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El paquete agrupa los grafos ONNX que utiliza la ruta PDF verificada de docling.rs 2.94.2: deteccion de layout, reconocimiento de tablas con TableFormer, OCR de pagina, clasificacion de imagenes y orientacion de lineas de texto. Todos los ficheros de modelo son byte-identicos a sus exportaciones upstream procedentes del snapshot inmutable models-v1-4bf6ab59c6bf de docling.rs.

No se ha entrenado ningun modelo nuevo: la compactacion consiste en conservar los grafos que usa la ruta PDF verificada y eliminar variantes de precision redundantes, fallbacks de reconocimiento antiguos y componentes opcionales como audio, tokenizer de chunking u otros modelos opcionales. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO, ya que el paquete reutiliza modelos upstream sin reentrenamiento.

## Capacidades

- Extraccion de texto de PDF con prosa seleccionable y paginas con texto embebido en imagenes.
- Reconocimiento de tablas mediante TableFormer, con celdas emitidas en Markdown y JSON (verificado con dos paginas de tablas Insee y 154 celdas).
- OCR de pagina y de imagenes, incluyendo documentos solo-imagen como un W-9 con 949 palabras emitidas.
- Clasificacion de figuras e imagenes dentro del documento.
- Deteccion de orientacion de lineas de texto.
- Salida en Markdown y JSON con coincidencia byte a byte respecto al paquete oficial.
- Ejecucion completamente offline, con red deshabilitada durante la verificacion.
- Soporte de las opciones estandar del CLI de docling.rs: TableFormer, OCR de pagina, clasificacion de imagenes y orientacion de lineas.
- No es un modelo generativo: no realiza generacion de texto, razonamiento, codigo, tool calling ni conversacion multi-turno.

## Casos de uso

- Digitalizacion de formularios administrativos: extraer texto y estructura de PDFs escaneados como el W-9 verificado, usando OCR de pagina y clasificacion de figuras en un entorno sin red.
- Extraccion de tablas financieras o estadisticas: procesar paginas con tablas densas (por ejemplo, las paginas Insee con 154 celdas) y obtener Markdown o JSON listos para ingesta en bases de datos.
- Pipelines de ingesta documental en produccion: sustituir el directorio de modelos oficial por este paquete compacto para reducir el tamano de la imagen de contenedor en unos 428 MB sin cambiar la salida.
- Despliegue en entornos air-gapped: ejecutar docling.rs en maquinas sin acceso a internet descargando previamente el directorio con el CLI de Hugging Face.
- Procesamiento en equipos de sobremesa con CPU: la verificacion se realizo en macOS arm64 en CPU, lo que lo hace adecuado para portatiles y servidores sin GPU.
- Archivado y busqueda documental: convertir lotes de PDF a Markdown y JSON para indexacion posterior, aprovechando la determinismo byte a byte de la salida.
- Automatizacion de revision de contratos o expedientes: extraer texto y tablas de paginas concretas mediante la opcion `--pages` del CLI, por ejemplo rangos de paginas de un formulario oficial.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Directorio de modelos (MB) | 327,54 |
| Directorio de modelos de referencia (MB) | 755,75 |
| Conversiones con Markdown y JSON identicos byte a byte al stock | 5 de 5 |
| Paginas PDF unicas cubiertas | 6 |
| Entorno de prueba | docling.rs PDF-only en macOS arm64, CPU, red deshabilitada |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el paquete no es un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada: no aplica; la ruta verificada se ejecuta en CPU. El directorio de modelos ocupa 327,54 MB en disco.
- GPU recomendadas: no se especifican; la verificacion se hizo en macOS arm64 en CPU.
- Compatibilidad con GPU de consumo: no disponible; al ser grafos ONNX podria ejecutarse con proveedores de ejecucion ONNX, pero el autor no lo documenta.
- Opciones de despliegue: CLI docling-rs 2.94.2 con la variable de entorno `DOCLING_RS_MODELS_DIR` apuntando al directorio descargado; descarga mediante `hf download strangelab/docling-rs-pdf-compact --local-dir ./docling-rs-pdf-models`.
- Latencia y throughput: no disponibles en la informacion proporcionada; solo se indica que las cinco conversiones se completaron en CPU con red deshabilitada.

## Comparativa con modelos similares

| Modelo | Tamano del directorio | Tipo | Licencia | Notas |
|---|---|---|---|---|
| strangelab/docling-rs-pdf-compact | 327,54 MB | Paquete ONNX PDF-only compacto | other (mixed-component-licenses) | Salida identica byte a byte al stock en 5/5 conversiones |
| Directorio oficial PDF-only de docling.rs | 755,75 MB | Paquete ONNX PDF-only completo | Licencias mixtas de componentes upstream | Referencia usada en la verificacion; incluye variantes de precision y fallbacks |
| docling-project/docling-models, docling-layout-heron, DocumentFigureClassifier-v2.5 | no disponible | Modelos base individuales | Licencias upstream | Componentes de los que deriva este paquete |

No se dispone de datos de otros paquetes compactos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre la ruta PDF verificada: no incluye audio, tokenizer de chunking, grafos OCR alternativos, FP32 forzado ni otros modelos opcionales; para esos casos hay que usar el instalador oficial de modelos upstream.
- La licencia es mixta por componentes (mixed-component-licenses); es necesario revisar MODELS_NOTICE.md de docling.rs v2.94.2 antes de uso comercial.
- La verificacion se limita a cinco conversiones y seis paginas PDF unicas en macOS arm64; no hay evidencia publicada de comportamiento en otros sistemas operativos, arquitecturas o tipos de documento.
- Los resultados del model-index estan marcados como no verificados de forma independiente.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o cobertura de idiomas; al ser un pipeline de extraccion, los errores se manifiestan como texto o tablas mal reconocidos, no como contenido inventado.
- Requiere instalar el CLI docling-rs 2.94.2 por separado; el directorio de modelos no es autonomo.
- Los ficheros son byte-identicos a las exportaciones upstream, por lo que cualquier limitacion de los modelos base de docling-project se hereda sin cambios.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/docling-rs-pdf-compact
- Verificacion (verification.json): https://huggingface.co/strangelab/docling-rs-pdf-compact/blob/main/verification.json
- Aviso de licencias de componentes: https://github.com/docling-project/docling.rs/blob/v2.94.2/docs/MODELS_NOTICE.md
- Release docling.rs 2.94.2: https://github.com/docling-project/docling.rs/releases/tag/v2.94.2
- Snapshot de modelos upstream: https://github.com/docling-project/docling.rs/releases/tag/models-v1-4bf6ab59c6bf
- Modelo base docling-layout-heron: https://huggingface.co/docling-project/docling-layout-heron
- Modelo base docling-models: https://huggingface.co/docling-project/docling-models
- Modelo base DocumentFigureClassifier-v2.5: https://huggingface.co/docling-project/DocumentFigureClassifier-v2.5
