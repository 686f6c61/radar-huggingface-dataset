# tablinum/MicroManager-Outlook-ONNX

## Resumen

MicroManager-Outlook-ONNX es la variante de runtime ONNX de MicroManager-Outlook, un clasificador tabular experimental publicado por tablinum dentro de la suite MicroManager 0.2.0rc2. El modelo resuelve un problema concreto de automatizacion de Office: determinar si una aprobacion citada en un correo reenviado sigue siendo valida o si un revisor autorizado la ha retirado posteriormente, de modo que el sistema no aplique una regla obsoleta a una orden de compra.

El repositorio no contiene un modelo generativo, sino un unico fichero de pesos `classifier.onnx` acompanado de `Router.json`, que se ejecuta con ONNX Runtime (CPU o DirectML) y se integra en un servidor MCP (Model Context Protocol) que decide cuando usar el clasificador frente a una busqueda local. La etiqueta `tabular-classification` y la ausencia de parametros publicados indican que se trata de un modelo pequeno y especializado, orientado a inferencia local y a flujos de automatizacion de correo.

Su relevancia actual es acotada pero clara: muestra un patron de empaquetado de modelos de decision de baja latencia para agentes MCP, con verificacion de evidencia y rechazo explicito de decisiones cuando la aprobacion no esta verificada. Es un preview experimental, sin descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador tabular; pesos en `classifier.onnx`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona una variante GGUF en las etiquetas, sin detalle) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`classifier.onnx`); etiquetas adicionales `litert` y `gguf` |
| Runtime | ONNX Runtime (CPU o DirectML) y LiteRT |
| Tamano del repositorio | 0.0 GB (según metadatos de Hugging Face) |
| Version | MicroManager 0.2.0rc2 (preview experimental) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del clasificador: la model card no describe capas, dimensiones de entrada ni tipo de red. Lo que si se documenta es el contrato de ejecucion: ONNX Runtime ejecuta `classifier.onnx` en CPU o DirectML, y el servidor MCP solo lo invoca cuando reproduce las respuestas de referencia y supera a la busqueda local. El router (`Router.json`) selecciona el formato mas rapido que cumpla esos criterios en el hardware del usuario.

El entrenamiento se evaluo sobre un conjunto disenado de 96 ordenes sinteticas, divididas en cuatro escenarios de 24 casos cada uno: aprobacion verificada vigente, solo cotizacion, aprobacion seguida de retiro y aprobacion sin verificar. Las etiquetas de evidencia las proporciono el llamador. La model card advierte explicitamente de que las proporciones de ese conjunto no estiman la frecuencia real de estos casos en un negocio. No se documentan datos de RLHF, DPO ni composicion del dataset de entrenamiento.

## Capacidades

- Clasificacion tabular de evidencia de aprobacion en correos reenviados (Outlook/EML).
- Distincion entre aprobacion verificada vigente, cotizacion sin aprobacion, aprobacion retirada y aprobacion no verificada.
- Propuesta de accion `Hold` solo cuando existe aprobacion verificada; en el resto de casos devuelve `Inspect` (pausa para revision de la fuente).
- Integracion mediante servidor MCP con la herramienta `review_policy` y el parametro `pack=Outlook`.
- Herramienta auxiliar `inspect_office` para contar partes de correo, adjuntos y avisos del parser en ficheros EML locales.
- Procesamiento por lotes: una llamada batch para 96 ordenes frente a 96 llamadas individuales.
- Ejecucion local sin red (modo offline con `HF_HUB_OFFLINE=1`).
- Sin capacidades de generacion de texto, razonamiento abierto, codigo, vision ni audio.

## Casos de uso

- Revision de ordenes de compra con aprobacion citada: el clasificador recibe la evidencia extraida del correo y decide si procede aplicar una retencion (`Hold`) o pausar para inspeccion (`Inspect`), evitando que una cotizacion antigua se interprete como autorizacion vigente.
- Automatizacion de bandeja de entrada en Outlook: integrado via MCP, el modelo se ejecuta sobre correos reenviados antes de que un agente aplique reglas de negocio, con latencia de milisegundos en CPU.
- Pipelines de compliance y auditoria: el modelo deja constancia de que solo las aprobaciones verificadas generan propuesta de accion, lo que facilita trazas auditables en flujos de aprobacion documental.
- Triaje masivo por lotes: con el modo batch documentado (5,24 ms para 96 ordenes frente a 186,99 ms en llamadas individuales), es adecuado para revisar colas diarias de solicitudes en un servidor local.
- Despliegue en entornos sin conectividad: al ejecutarse con ONNX Runtime y pesos descargados previamente, encaja en estaciones de trabajo aisladas o con restricciones de salida a red.
- Validacion previa de correos propios: la herramienta `inspect_office` permite inspeccionar un EML local (partes, adjuntos, avisos de parser) antes de decidir si el pack es aplicable al caso.
- Prototipado de agentes MCP: sirve como ejemplo de empaquetado de un clasificador pequeno con router de formatos y verificacion de respuestas de referencia frente a busqueda local.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (MMLU, HumanEval, GSM8K u otros). Los unicos datos medidos disponibles son los del conjunto de prueba disenado y la comparativa de latencia por lotes:

| Escenario | Ordenes | Accion esperada |
|---|---:|---|
| Aprobacion verificada vigente | 24 | Propose Hold |
| Solo cotizacion | 24 | Inspect |
| Aprobacion seguida de retiro | 24 | Inspect |
| Aprobacion no verificada | 24 | Inspect |

En total, 72 de 96 decisiones se pausaron para comprobacion de fuente y solo 24 produjeron propuesta de accion.

| Medicion | Valor |
|---|---|
| 96 llamadas individuales (mediana) | 186,99 ms |
| 1 llamada batch de 96 ordenes (mediana) | 5,24 ms |
| Ratio | 35,7x |
| Entorno | Windows ARM64, Python 3.12.16, ruta JSON CPU, stdio local |

Las mediciones cubren manejo de peticion y respuesta, incluida la repeticion de comprobaciones de politica; excluyen arranque, descargas de modelo, parseo de ficheros, llamadas de red y automatizacion de Office. Se alterno el orden de las dos ejecuciones en seis pares medidos. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ejecuta en CPU mediante ONNX Runtime, por lo que no requiere GPU.
- GPU recomendadas: no aplica; se menciona DirectML como backend opcional de aceleracion en Windows.
- GPU de consumo: no es necesario; el clasificador cabe en cualquier equipo con CPU moderna.
- Opciones de despliegue: ONNX Runtime (CPU o DirectML), LiteRT (etiqueta del repositorio) y variante GGUF citada en las etiquetas; integracion mediante servidor MCP instalado desde el repositorio padre.
- Latencia: 5,24 ms medianos para un lote de 96 ordenes y 186,99 ms para 96 llamadas individuales en Windows ARM64 con Python 3.12.16.
- Throughput: no disponible fuera de la comparativa de latencia anterior.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo pertenece a una categoria muy especifica (clasificador tabular de evidencia de aprobacion empaquetado para MCP) y la model card no referencia alternativas ni publica metricas que permitan comparacion directa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MicroManager-Outlook-ONNX | No disponible | No disponible | MIT | Hugging Face (ONNX) |
| MicroManager-Outlook (variante padre) | No disponible | No disponible | MIT | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un preview experimental (version 0.2.0rc2); la model card lo etiqueta como tal y la release estable solo cubre PowerPoint, sin revision de politica.
- No puede leer un buzon de correo, autenticar remitentes ni decidir por si mismo si el cuerpo de un mensaje constituye permiso; esas comprobaciones dependen del llamador.
- Las etiquetas de evidencia del conjunto de prueba las proporciono el llamador, por lo que los resultados no equivalen a una evaluacion independiente.
- Las proporciones del conjunto de 96 casos son disenadas y no estiman la frecuencia real de cada escenario en produccion.
- El soporte linguistico se limita a ingles; no hay evidencia de funcionamiento en castellano u otros idiomas.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si existe riesgo de clasificacion incorrecta si la evidencia extraida del correo es incompleta o el parser emite avisos no revisados.
- El rendimiento medido corresponde a un entorno concreto (Windows ARM64, Python 3.12.16, ruta JSON CPU); el hardware y la sobrecarga del cliente afectan al resultado.
- La licencia MIT permite uso comercial, pero el estado experimental y la ausencia de benchmarks publicos desaconsejan su uso en produccion sin validacion propia.
- Las etiquetas incluyen `gguf` y `litert`, pero la model card solo detalla el fichero ONNX; la disponibilidad y calidad de esos formatos no esta documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/MicroManager-Outlook-ONNX
- Variante padre: https://huggingface.co/tablinum/MicroManager-Outlook
- Pesos ONNX: https://huggingface.co/tablinum/MicroManager-Outlook-ONNX/resolve/main/classifier.onnx?download=true
- Router: https://huggingface.co/tablinum/MicroManager-Outlook-ONNX/resolve/main/Router.json?download=true
- Ejemplo de peticion: https://huggingface.co/tablinum/MicroManager-Outlook/resolve/main/example.json
- Starter ZIP: https://huggingface.co/tablinum/MicroManager-Outlook/resolve/main/MicroManager-Outlook.zip?download=true
- Resultados crudos: https://huggingface.co/tablinum/MicroManager-Outlook/blob/main/Results.json
- Release MCP v0.2.0rc2: https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc2
- Repositorio GitHub: https://github.com/chadstthomas-svg/MicroManager
- Cookbook de Office: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Graficas de Office: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Script de reproduccion del test: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc2/benchmarks/policy_cards.py
- Configuracion Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Configuracion JSON de cliente: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
