# tablinum/MicroManager-DOCX-ONNX

## Resumen

MicroManager-DOCX-ONNX es un clasificador tabular experimental publicado por tablinum, distribuido como un unico archivo `classifier.onnx` acompanado de un `Router.json`. Su tarea concreta es decidir si un estado de despacho (por ejemplo, Hold o Clear) es coherente con la regla de politica vigente en la fecha del pedido, resolviendo casos con revisiones en borrador, aprobaciones firmadas y conflictos entre aprobaciones. Forma parte de MicroManager 0.2.0rc2, un servidor MCP (Model Context Protocol) orientado a la automatizacion de documentos de Office, y se presenta como variante ONNX Runtime del modelo MicroManager-DOCX.

El modelo no es un LLM generativo: es un clasificador de tablas con salida de accion esperada (proponer Hold, mantener Clear o inspeccionar). Su relevancia radica en que permite ejecutar la verificacion de politicas de forma completamente local en CPU o DirectML, sin llamadas de red, integrándose en flujos MCP y en pipelines de revision documental. El repo tiene un tamano de 0.0 GB y registra 0 descargas y 0 likes en el momento de la consulta, lo que confirma su caracter de vista previa experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador tabular; no se detalla la topologia interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato ONNX; la model card menciona tambien variantes GGUF y LiteRT en el ecosistema MicroManager) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | ONNX (`classifier.onnx`), acompanado de `Router.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del clasificador ni el procedimiento de entrenamiento. Lo que si se documenta es el entorno de ejecucion: `classifier.onnx` se ejecuta con ONNX Runtime en CPU o DirectML, y el servidor MCP solo lo utiliza cuando reproduce las respuestas de referencia y supera a la busqueda local (lookup). El repositorio hermano MicroManager-DOCX conserva los resultados completos, graficas, grabaciones y el ZIP de inicio.

El conjunto de evaluacion descrito consta de 96 pedidos generados sinteticamente, repartidos en cuatro historiales de revision: 24 con borrador mas nuevo (debe proponerse Hold bajo la aprobacion anterior), 24 con revision aprobada mas nueva (mantener Clear), 24 con aprobaciones conflictivas en la misma revision (inspeccionar) y 24 con pedido en la fecha limite exclusiva (inspeccionar). La propia model card advierte de que se trata de un conjunto de prueba disenado y que sus proporciones no estiman la frecuencia real de esos casos en un negocio. No se indican volumen de datos de entrenamiento, composicion del dataset ni tecnicas de ajuste (RLHF, DPO u otras).

## Capacidades

- Clasificacion tabular de estado de despacho frente a la regla de politica vigente en la fecha del pedido.
- Distincion entre propuesta de cambio (Hold), mantenimiento de estado (Clear) e inspeccion obligatoria ante conflicto o caso limite.
- Gestion de revisiones documentales: borradores, revisiones aprobadas y aprobaciones conflictivas en una misma revision.
- Integracion como servidor MCP mediante la herramienta `review_policy`, con el parametro `pack` fijado a `DOCX`.
- Procesamiento por lotes: la model card reporta 6,26 ms para un lote de 96 pedidos frente a 169,99 ms en llamadas individuales.
- Ejecucion local sin red (soporte de `HF_HUB_OFFLINE=1`) en CPU o DirectML.
- Inspeccion de documentos DOCX locales mediante `inspect_office`, contando inserciones y eliminaciones registradas, tablas y anclas de comentarios en el cuerpo del documento.
- Capacidad multilingue limitada al ingles (`en`).
- No se documentan capacidades de generacion de texto, razonamiento libre, codigo, matematicas, vision ni audio.

## Casos de uso

- Revision de politicas de despacho en DOCX: el modelo decide si el estado actual de un pedido concuerda con la regla firmada vigente en la fecha del pedido, usando `review_policy` con `pack=DOCX` en un cliente MCP.
- Deteccion de borradores no aprobados: cuando existe una revision mas nueva pero en borrador, el clasificador propone Hold en lugar de aplicar el cambio, evitando que un documento no firmado modifique el estado operativo.
- Resolucion de aprobaciones conflictivas: ante dos aprobaciones que se contradicen en la misma revision, el modelo devuelve la accion Inspect y deriva el caso a revision humana.
- Control de fechas limite exclusivas: los pedidos que caen exactamente en la fecha de fin exclusiva se marcan para inspeccion, cubriendo un caso limite habitual en reglas de vigencia.
- Auditoria de documentos Office locales: `inspect_office` cuenta inserciones y eliminaciones registradas, tablas y anclas de comentarios en un DOCX local sin enviar el documento a la nube.
- Procesamiento por lotes en pipelines internos: con 6,26 ms para 96 pedidos en llamadas locales por stdio, el modelo es apto para validar lotes de ordenes en un servidor MCP interno antes de cualquier escritura.
- Ejecucion aislada en entornos sin conectividad: gracias a `HF_HUB_OFFLINE=1` y al peso ONNX unico, puede desplegarse en maquinas sin acceso a Internet para verificacion documental.
- Integracion en flujos de agentes basados en MCP: el clasificador actua como herramienta determinista que un agente invoca para decidir si una accion sobre un documento Office es admisible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de latencia del servidor MCP, no metricas de calidad del clasificador:

| Medicion | Valor |
|---|---|
| Llamadas individuales (96 pedidos, mediana) | 169,99 ms |
| Lote unico (96 pedidos, mediana) | 6,26 ms |
| Ratio lote frente a individual | 27,1x |
| Entorno de medida | Windows ARM64, Python 3.12.16, ruta JSON en CPU, stdio local en caliente |
| Exclusiones del cronometro | arranque, descargas de modelo, parseo de ficheros, llamadas de red y automatizacion de Office |

Las decisiones, estados objetivo y aplicaciones afectadas coincidieron entre ambos modos y no se produjeron escrituras. Se alterno el orden de las dos ejecuciones en seis pares medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en CPU o DirectML mediante ONNX Runtime, sin requisito de GPU documentado.
- GPU recomendadas: no disponible; la model card solo menciona ejecucion en CPU o DirectML.
- Cabe en GPU de consumo: no disponible como dato explicito, aunque el soporte de DirectML sugiere ejecucion en equipos Windows con GPU integrada o discreta.
- Opciones de despliegue: ONNX Runtime (CPU o DirectML) a traves del servidor MCP de MicroManager; el ecosistema MicroManager menciona tambien formatos GGUF y LiteRT, y el MCP selecciona el formato cualificado mas rapido para el hardware disponible.
- Latencia y throughput: 6,26 ms por lote de 96 pedidos y 169,99 ms en 96 llamadas individuales, en Windows ARM64 con Python 3.12.16 y ruta JSON en CPU; el arranque, las descargas y el parseo de ficheros quedan fuera de la medicion.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo pertenece a una categoria muy especifica (clasificador tabular de coherencia de politicas documentales empaquetado como herramienta MCP) y la model card no ofrece referencias a alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroManager-DOCX-ONNX | no disponible | no disponible | latencia de lote 6,26 ms (96 pedidos) | MIT | Hugging Face, 0 descargas |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Vista previa experimental (MicroManager 0.2.0rc2): la propia model card la etiqueta como experimental y no garantiza estabilidad de API ni de resultados.
- Conjunto de evaluacion sintetico: los 96 pedidos fueron generados y disenados; sus proporciones no estiman la frecuencia real de los casos en produccion.
- Idioma: solo ingles (`en`); no se documenta soporte para otros idiomas.
- Alcance de la tarea: el clasificador decide sobre coherencia de politicas de despacho en DOCX; no es un modelo generativo ni cubre otras tareas de Office.
- Verificacion de firmas: la model card advierte de que una marca de cambio no prueba quien la firmo; la revision aprobada debe verificarse de forma independiente.
- Riesgo de alucinacion: no aplica en el sentido de generacion libre, pero el modelo puede clasificar incorrectamente casos limite; la accion Inspect existe precisamente para derivar los ambiguos.
- Dependencia del entorno MCP: el uso offline requiere extraer el ZIP en su propio directorio, apuntar `MICROMANAGER_HOME` a el y fijar `HF_HUB_OFFLINE=1` tras instalar el MCP.
- La release estable de MicroManager solo cubre PowerPoint y no ofrece revision de politicas.
- Cero descargas y cero likes en el repositorio: no hay evidencia publica de adopcion ni de validacion por terceros.
- Licencia MIT: permite uso comercial, pero al ser una vista previa experimental conviene evaluar su idoneidad en produccion antes de integrarla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/MicroManager-DOCX-ONNX
- Modelo padre (MicroManager-DOCX): https://huggingface.co/tablinum/MicroManager-DOCX
- Peso ONNX: https://huggingface.co/tablinum/MicroManager-DOCX-ONNX/resolve/main/classifier.onnx?download=true
- Router.json: https://huggingface.co/tablinum/MicroManager-DOCX-ONNX/resolve/main/Router.json?download=true
- ZIP de inicio: https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/MicroManager-DOCX.zip?download=true
- Ejemplo de peticion: https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/example.json
- Resultados brutos: https://huggingface.co/tablinum/MicroManager-DOCX/blob/main/Results.json
- Release MCP v0.2.0rc2: https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc2
- Cookbook de Office: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Graficas de Office: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Reproduccion del test: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc2/benchmarks/policy_cards.py
- Configuracion de Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- JSON de cliente y ZCode: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
- Ejemplos de peticiones: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md#verify-one-app-at-a-time
- Grafica de decision (imagen): https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/decision-still.webp
- Grafica de batching (imagen): https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/batch-still.webp
