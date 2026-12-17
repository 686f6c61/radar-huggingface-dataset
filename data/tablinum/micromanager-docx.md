# tablinum/MicroManager-DOCX

## Resumen

MicroManager-DOCX es un modelo experimental de clasificación tabular publicado por tablinum bajo licencia MIT, orientado a la automatización de documentos de Office y a la revisión de políticas documentales. El modelo forma parte de MicroManager 0.2.0rc1, un paquete que expone un servidor MCP (Model Context Protocol) para ejecutar tareas de inspección y validación sobre ficheros DOCX en local.

Con solo 824 parámetros declarados en los metadatos del Hub, no es un modelo generativo en el sentido habitual: se trata de un clasificador ligero que decide, a partir de un estado de despacho y de una regla de política documental, si procede mantener el estado actual, proponer un cambio o derivar el caso a inspección humana. Su relevancia radica en que se distribuye en formatos de inferencia local (ONNX, LiteRT/TFLite, GGUF) y se integra en flujos de agentes mediante MCP, lo que permite automatizar comprobaciones de cumplimiento sin enviar documentos a servicios en la nube.

El repositorio es extremadamente pequeño (0,0 GB) y el modelo se entrega dentro de un ZIP de arranque de 10.667 bytes junto con ficheros de configuración (`Router.json`, `classifier.onnx`). Está etiquetado como experimental y en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador tabular; no se describe arquitectura de red en la información proporcionada) |
| Parametros totales | 824 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se mencionan formatos ONNX FP32, LiteRT/TFLite y GGUF, sin detalle de cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`classifier.onnx`), LiteRT/TFLite, GGUF; configuración en `Router.json` y `config.json` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo más allá de su naturaleza de clasificador tabular y de los formatos en que se distribuye (ONNX, LiteRT/TFLite y GGUF). El paquete incluye un `Router.json` con el perfil requerido, vocabulario, etiquetas de decisión y entradas de guarda, y un `classifier.onnx` descrito como clasificador opcional de comparación en FP32.

El autor documenta un conjunto de prueba diseñado de 96 órdenes generadas, repartidas en cuatro historias de revisión de 24 casos cada una: borrador más reciente (se propone Hold bajo la aprobación anterior), revisión aprobada más reciente (se mantiene Clear), aprobaciones conflictivas en la misma revisión (requiere inspección) y orden en la fecha de fin exclusiva (requiere inspección). El propio autor advierte que las proporciones de este conjunto no estiman la frecuencia real de estos casos en un negocio. No se indica número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Clasificación tabular de casos de política documental: devuelve acciones como mantener estado, proponer cambio o inspeccionar.
- Revisión de políticas sobre documentos DOCX mediante la herramienta `review_policy` expuesta por el servidor MCP.
- Inspección de documentos DOCX locales con `inspect_office`: cuenta inserciones y eliminaciones controladas, tablas y anclas de comentarios en el cuerpo del documento.
- Ejecución en modo lote: el autor reporta que 96 llamadas individuales tardaron 169,99 ms (mediana) frente a 6,26 ms en una sola llamada por lotes, con decisiones idénticas.
- Inferencia local y offline: soporta ejecución con `HF_HUB_OFFLINE=1` tras extraer el ZIP y apuntar `MICROMANAGER_HOME` al directorio.
- Integración con clientes MCP y configuración para Codex y ZCode.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, audio, tool calling genérico ni multilingüismo más allá del inglés.

## Casos de uso

- Revisión de políticas documentales en local: el modelo permite comprobar si un estado de despacho concuerda con la regla vigente en la fecha de la orden, sin enviar documentos fuera de la máquina, lo que encaja en entornos con requisitos de confidencialidad.
- Automatización de flujos de aprobación en Office: integrado vía MCP, puede evaluar revisiones de un DOCX y proponer Hold o mantener Clear según la aprobación firmada vigente.
- Auditoría de documentos con control de cambios: `inspect_office` cuenta inserciones, eliminaciones, tablas y comentarios, útil para verificar qué cambió entre revisiones antes de aprobar.
- Procesamiento por lotes de expedientes: la llamada por lotes reduce la mediana de 169,99 ms a 6,26 ms para 96 casos, adecuada para validaciones masivas de órdenes o facturas.
- Asistente de cumplimiento en clientes MCP: al exponerse como servidor MCP, puede conectarse a agentes que necesiten consultar reglas documentales antes de ejecutar acciones sobre ficheros.
- Verificación previa a la firma: el modelo señala los casos que requieren inspección humana (aprobaciones conflictivas, fechas límite exclusivas), evitando decisiones automáticas en situaciones ambiguas.
- Entornos sin GPU: al ser un clasificador de 824 parámetros y distribuirse en ONNX y LiteRT, puede ejecutarse en CPU en equipos modestos, incluidos Windows ARM64 según las mediciones del autor.

## Benchmarks y rendimiento

El autor publica mediciones del conjunto de prueba diseñado de 96 órdenes y de la latencia de llamadas MCP, no benchmarks estándar de NLP.

| Escenario | Ordenes | Accion esperada |
|---|---:|---|
| Borrador mas reciente | 24 | Proponer Hold bajo la aprobacion anterior |
| Revision aprobada mas reciente | 24 | Mantener Clear |
| Aprobaciones conflictivas en la misma revision | 24 | Inspeccionar |
| Orden en la fecha de fin exclusiva | 24 | Inspeccionar |

De los 96 casos, 48 requirieron inspección humana y los otros 48 se repartieron a partes iguales entre mantener el estado actual y proponer un cambio.

| Metrica | Llamadas individuales | Llamada por lotes |
|---|---:|---:|
| Mediana de tiempo (96 ordenes) | 169,99 ms | 6,26 ms |
| Ratio | — | 27,1x |

Las mediciones corresponden a llamadas stdio locales en caliente sobre Windows ARM64 con Python 3.12.16 y ruta JSON en CPU. El tiempo incluye el manejo de petición y respuesta, con comprobaciones de política repetidas; excluye arranque, descargas de modelo, parseo de ficheros, llamadas de red y automatización de Office. El propio autor advierte que el hardware y la sobrecarga del cliente afectan al resultado.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; con 824 parámetros y formatos ONNX/LiteRT, la inferencia es viable en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; el autor mide sobre Windows ARM64 con ruta JSON en CPU, lo que sugiere que no requiere aceleración GPU.
- Cabe en GPU de consumo: sí, con toda probabilidad, dado el tamaño del modelo, aunque no hay datos oficiales de VRAM.
- Opciones de despliegue: servidor MCP incluido en el paquete MicroManager 0.2.0rc1 (wheel de GitHub), ejecución con `uvx`, inferencia offline con `HF_HUB_OFFLINE=1` y `MICROMANAGER_HOME`; formatos ONNX, LiteRT/TFLite y GGUF para integración en otros runtimes.
- Latencia y throughput: mediana de 6,26 ms por lote de 96 casos y 169,99 ms para 96 llamadas individuales en las condiciones medidas por el autor.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores tabulares ligeros integrados en servidores MCP para automatización de Office).

## Limitaciones y advertencias

- Modelo experimental (preview 0.2.0rc1): la API, el formato y el comportamiento pueden cambiar sin aviso.
- El conjunto de evaluación es sintético y diseñado (96 órdenes generadas); sus proporciones no estiman la frecuencia real de los casos en producción, según el propio autor.
- Solo soporta inglés.
- Un marcador de cambio en un DOCX no prueba quién lo firmó; el autor recomienda verificar la revisión aprobada de forma independiente.
- En caso de aprobaciones conflictivas o fechas límite exclusivas, el modelo deriva a inspección humana; no debe usarse para resolver automáticamente esos conflictos.
- La release estable solo cubre PowerPoint y no ofrece revisión de políticas; la funcionalidad DOCX depende de la versión experimental.
- Las mediciones de latencia excluyen arranque, descargas, parseo de ficheros y automatización de Office, por lo que el rendimiento real en producción será mayor.
- Licencia MIT: permite uso comercial, pero al ser un proyecto experimental conviene evaluar su madurez antes de desplegarlo en entornos críticos.
- No hay información sobre sesgos, riesgo de alucinación ni límites de contexto; al ser un clasificador, el riesgo de alucinación generativa no aplica del mismo modo, pero sí el de clasificaciones erróneas en casos límite.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/MicroManager-DOCX
- ZIP de arranque: https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/MicroManager-DOCX.zip?download=true
- Checksums: https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/SHA256SUMS
- Configuración: https://huggingface.co/tablinum/MicroManager-DOCX/blob/main/config.json
- Router.json: https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/Router.json?download=true
- classifier.onnx: https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/classifier.onnx?download=true
- Resultados: https://huggingface.co/tablinum/MicroManager-DOCX/blob/main/Results.json
- Ejemplo: https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/example.json
- Repositorio GitHub: https://github.com/chadstthomas-svg/MicroManager
- Release v0.2.0rc1: https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc1
- Cookbook de Office: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Gráficas: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Benchmark de políticas: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc1/benchmarks/policy_cards.py
- Configuración Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Configuración JSON y ZCode: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
