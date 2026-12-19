# tablinum/MicroManager-Outlook-GGUF

## Resumen

MicroManager-Outlook-GGUF es la variante de runtime GGUF de MicroManager-Outlook, un clasificador tabular experimental desarrollado por Tablinum dentro del proyecto MicroManager (version 0.2.0rc2). No es un modelo de lenguaje generativo: es un clasificador de politicas que decide, a partir de evidencia de aprobacion extraida de correos de Outlook, si una orden debe proponerse para retencion ("Hold"), inspeccionarse o quedar como "Clear". El modelo se distribuye como un unico fichero de pesos `classifier.gguf` acompanado de un `Router.json`, con 824 parametros declarados en los metadatos del Hub.

Su relevancia es acotada pero concreta: aborda un problema de gobernanza documental en automatizacion de oficina, donde una aprobacion citada en un correo reenviado no debe prevalecer sobre una retirada posterior realizada por un revisor autorizado. El modelo se integra mediante un servidor MCP (Model Context Protocol) que valida el hash de los pesos antes de usarlos y selecciona el formato mas rapido disponible para el hardware local.

La arquitectura es propietaria: los pesos son tensores personalizados "micromanager" escritos para el lector GGUF suministrado por el proyecto, sin plantilla de chat y sin compatibilidad con llama.cpp. La licencia es MIT y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador tabular propietario (tensores "micromanager" personalizados, no transformer generativo) |
| Parametros totales | 824 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; procesa registros de evidencia) |
| Tipos de cuantizacion | No disponible (formato GGUF propietario, sin cuantizaciones estandar publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (clasificador personalizado) y ONNX/LiteRT segun los tags del repositorio |

## Arquitectura y entrenamiento

El modelo es un clasificador de politicas de muy baja complejidad (824 parametros) orientado a la tarea de `tabular-classification`. No se dispone de informacion sobre la arquitectura interna concreta, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los tags del repositorio mencionan ONNX y LiteRT, lo que sugiere que el proyecto mantiene variantes de runtime para distintos backends, siendo GGUF una de ellas.

La innovacion tecnica destacable no esta en la arquitectura sino en el diseno del flujo de decision: el modelo recibe etiquetas de evidencia de aprobacion proporcionadas por el llamador y distingue cuatro escenarios (aprobacion verificada vigente, solo cotizacion, aprobacion seguida de retirada, aprobacion no verificada). Solo la evidencia de aprobacion verificada produce una propuesta de accion; el resto se marca para inspeccion. El runtime MCP valida el hash de `classifier.gguf` antes de cargarlo y elige el formato mas rapido cualificado para el hardware disponible.

## Capacidades

- Clasificacion de politicas sobre evidencia de aprobacion en ordenes generadas a partir de correos de Outlook.
- Decisiones de tres tipos: proponer "Hold", inspeccionar o dejar como "Clear".
- Procesamiento por lotes: el mismo conjunto de 96 ordenes se puede enviar como una unica llamada batch.
- Integracion mediante servidor MCP con la herramienta `review_policy` y el parametro `pack` fijado a "Outlook".
- Herramienta auxiliar `inspect_office` para contar partes de correo, adjuntos y avisos del parser sobre ficheros EML locales.
- Ejecucion completamente local y offline (con `HF_HUB_OFFLINE=1` tras la instalacion).
- No soporta generacion de texto, razonamiento libre, codigo, matematicas ni vision.

## Casos de uso

- Revision de aprobaciones de compra en flujos de oficina: el modelo recibe la evidencia de aprobacion asociada a una orden y decide si procede proponer una retencion, evitando que una cotizacion citada en un correo reenviado prevalezca sobre una retirada posterior de un revisor autorizado.
- Automatizacion de bandejas de entrada de Outlook: integrado como servidor MCP, permite que un cliente MCP consulte el estado de una orden sin salir del entorno local, con validacion de hash de pesos antes de cada uso.
- Auditoria previa a la facturacion: las ordenes que cumplen los umbrales de factura y retraso pero cuya aprobacion no esta verificada se marcan para inspeccion en lugar de proponerse, reduciendo el riesgo de aprobar pagos sobre evidencia obsoleta.
- Procesamiento por lotes en pipelines de back office: el modelo reduce el tiempo de 96 llamadas individuales (186,99 ms de mediana) a una sola llamada batch (5,24 ms de mediana) con decisiones identicas, lo que lo hace adecuado para revisiones periodicas de conjuntos de ordenes.
- Analisis de ficheros EML locales: mediante `inspect_office` se pueden contar partes de correo, adjuntos y avisos del parser antes de decidir si un mensaje es apto para extraccion de evidencia.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con pesos verificados por hash y sin llamadas de red al modelo, encaja en escenarios donde los correos no pueden salir de la organizacion.
- Prototipado de politicas de gobernanza documental: el conjunto de prueba disenado (96 ordenes sinteticas, 24 por escenario) sirve como referencia reproducible para validar reglas antes de llevarlas a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor proporciona unicamente mediciones sobre un conjunto de prueba disenado de 96 ordenes sinteticas:

| Escenario | Ordenes | Accion esperada |
|---|---:|---|
| Aprobacion verificada vigente | 24 | Proponer Hold |
| Solo cotizacion | 24 | Inspeccionar |
| Aprobacion seguida de retirada | 24 | Inspeccionar |
| Aprobacion no verificada | 24 | Inspeccionar |

De las 96 ordenes, 72 quedaron pausadas para comprobacion de fuente y solo las 24 con aprobacion verificada produjeron una propuesta. El autor advierte explicitamente de que las proporciones describen un conjunto de prueba disenado y no estiman la frecuencia real de estos casos en un negocio.

Mediciones de latencia (medianas en llamadas stdio locales en caliente, Windows ARM64, Python 3.12.16, ruta CPU con JSON):

| Modo | Mediana |
|---|---:|
| 96 llamadas individuales | 186,99 ms |
| Una llamada batch | 5,24 ms |
| Ratio | 35,7x |

El tiempo incluye el manejo de peticion y respuesta, con comprobaciones de politica repetidas. Quedan fuera del cronometro el arranque, las descargas de modelo, el parseo de ficheros, las llamadas de red al modelo y la automatizacion de Office.

## Requisitos de hardware

- VRAM estimada: no disponible; con 824 parametros el modelo es compatible con ejecucion en CPU.
- GPU recomendadas: no disponible; el autor reporta mediciones en la ruta CPU con JSON, sin requisitos de GPU.
- Compatibilidad con GPU de consumo: no disponible como requisito; el modelo esta pensado para inferencia local ligera.
- Opciones de despliegue: servidor MCP del proyecto MicroManager (instalacion via `uvx` con el wheel experimental de GitHub); runtime GGUF propio con `Router.json`; variantes ONNX y LiteRT segun los tags del repositorio. No es compatible con llama.cpp ni con servidores de inferencia LLM convencionales como vLLM, TGI u Ollama.
- Latencia y throughput: 5,24 ms de mediana para un lote de 96 ordenes y 186,99 ms para 96 llamadas individuales en Windows ARM64 con Python 3.12.16 y ruta CPU JSON.

## Comparativa con modelos similares

No disponible. El modelo es un clasificador tabular propietario de 824 parametros con un runtime MCP especifico del proyecto MicroManager; no se han identificado alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental en version previa (0.2.0rc2); el autor lo etiqueta como "experimental preview".
- No es un modelo de lenguaje: no tiene plantilla de chat, no genera texto y no es compatible con llama.cpp.
- Los pesos son tensores personalizados que requieren el lector GGUF suministrado por el proyecto; el MCP valida su hash antes de usarlos.
- El pack no puede leer un buzon completo, autenticar remitentes ni decidir si el cuerpo de un mensaje constituye permiso; las etiquetas de evidencia las proporciona el llamador.
- Las proporciones del conjunto de prueba (24/24/24/24) son disenadas y no estiman la frecuencia real de los casos en produccion.
- Solo soporta ingles.
- Las mediciones de latencia corresponden a Windows ARM64 con Python 3.12.16 y ruta CPU JSON; el rendimiento varia con el hardware y la sobrecarga del cliente.
- La release estable solo de PowerPoint no incluye la revision de politicas; esta funcionalidad requiere la version experimental.
- Licencia MIT: permite uso comercial, pero el estado experimental y la dependencia de un runtime propietario desaconsejan su uso en produccion sin validacion propia.

## Enlaces

- Repositorio Hugging Face (esta variante GGUF): https://huggingface.co/tablinum/MicroManager-Outlook-GGUF
- Repositorio Hugging Face del modelo padre: https://huggingface.co/tablinum/MicroManager-Outlook
- Pesos `classifier.gguf`: https://huggingface.co/tablinum/MicroManager-Outlook-GGUF/resolve/main/classifier.gguf?download=true
- `Router.json`: https://huggingface.co/tablinum/MicroManager-Outlook-GGUF/resolve/main/Router.json?download=true
- ZIP de inicio: https://huggingface.co/tablinum/MicroManager-Outlook/resolve/main/MicroManager-Outlook.zip?download=true
- Mediciones en bruto: https://huggingface.co/tablinum/MicroManager-Outlook/blob/main/Results.json
- Repositorio GitHub del proyecto: https://github.com/chadstthomas-svg/MicroManager
- Release v0.2.0rc2: https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc2
- Cookbook de Office: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Script de reproduccion del test: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc2/benchmarks/policy_cards.py
- Graficas de resultados: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Configuracion de Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Configuracion de cliente JSON y ZCode: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
