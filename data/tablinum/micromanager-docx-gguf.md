# tablinum/MicroManager-DOCX-GGUF

## Resumen

MicroManager-DOCX-GGUF es un artefacto experimental publicado por tablinum que contiene los pesos del clasificador de MicroManager-DOCX en formato GGUF, junto con el fichero Router.json necesario para su carga. No es un modelo de lenguaje generativo: es un clasificador tabular de muy pequeno tamano (824 parametros segun los metadatos del Hub) integrado en un servidor MCP (Model Context Protocol) cuyo proposito es verificar si un estado de despacho (por ejemplo, Hold o Clear) concuerda con la regla de politica vigente en la fecha del pedido, incluyendo revisiones en borrador, aprobaciones y conflictos entre aprobaciones.

El modelo se distribuye como variante de ejecucion de MicroManager-DOCX: el repositorio sirve unicamente classifier.gguf y Router.json, mientras que la model card principal mantiene los resultados completos, graficas y el ZIP de inicio. El GGUF es un tensor propietario escrito para el lector GGUF suministrado por el proyecto, sin plantilla de chat y sin compatibilidad con llama.cpp; el MCP valida su hash antes de usarlo.

Su relevancia es acotada pero concreta: demuestra un patron de automatizacion de oficina local y verificable (clasificacion de politicas sobre documentos DOCX, con inspeccion de inserciones y eliminaciones registradas y anclas de comentarios) ejecutable sin llamadas de red al modelo, con decisiones deterministas y medibles. Esta marcado como vista previa experimental (version 0.2.0rc2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador tabular; tensor GGUF propietario para el lector del proyecto) |
| Parametros totales | 824 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo no tiene plantilla de chat ni contexto conversacional) |
| Tipos de cuantizacion | No disponible (se sirve un unico fichero classifier.gguf) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (classifier.gguf) y Router.json; el proyecto menciona tambien ONNX y LiteRT como formatos alternativos |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del clasificador ni sobre el proceso de entrenamiento (datos, numero de tokens, tecnicas de ajuste). La model card no describe capa alguna, funcion de perdida ni corpus. Lo unico que se explicita es que classifier.gguf es un tensor personalizado escrito para el lector GGUF suministrado, que no tiene plantilla de chat y que no es compatible con llama.cpp; el MCP comprueba su hash antes de utilizarlo. El pipeline declarado en el Hub es tabular-classification.

La evaluacion publicada se realizo sobre un conjunto de prueba disenado de 96 pedidos generados, repartidos en cuatro historiales de revision: 24 con borrador mas reciente (se espera proponer Hold bajo la aprobacion anterior), 24 con revision aprobada mas reciente (se espera mantener Clear), 24 con aprobaciones en conflicto en la misma revision (se espera inspeccion) y 24 con pedido en la fecha de fin exclusiva (se espera inspeccion). El autor advierte explicitamente de que las proporciones de ese conjunto no estiman la frecuencia real de esos casos en un negocio.

## Capacidades

- Clasificacion de estados de despacho frente a la regla de politica vigente en la fecha del pedido.
- Distincion entre borrador no aprobado y revision aprobada, incluyendo el caso de aprobaciones en conflicto en la misma revision.
- Inspeccion de documentos DOCX locales mediante la herramienta inspect_office: recuento de inserciones y eliminaciones registradas, tablas y anclas de comentarios en el cuerpo del documento.
- Ejecucion local mediante servidor MCP, con validacion de hash de los pesos y soporte de modo offline (MICROMANAGER_HOME y HF_HUB_OFFLINE=1).
- Procesamiento por lotes: la misma tanda de 96 pedidos enviada en una sola llamada al servidor MCP.
- No dispone de generacion de texto, razonamiento libre, codigo, matematicas, vision, audio, tool calling generico ni modo de pensamiento.

## Casos de uso

- Verificacion de politicas de despacho en documentos de oficina: el modelo clasifica cada pedido comparando el estado propuesto con la regla aprobada vigente en la fecha del pedido, y devuelve una accion esperada (proponer Hold, mantener Clear o inspeccionar) que el flujo MCP puede aplicar o escalar.
- Revision de borradores frente a politicas firmadas: cuando un borrador sustituye Hold por Clear, el clasificador identifica que la politica firmada sigue siendo la aplicable y propone la accion coherente con la aprobacion anterior.
- Deteccion de conflictos de aprobacion: los casos con dos aprobaciones que no coinciden en la misma revision se marcan como inspeccion, evitando que el sistema elija una regla arbitrariamente.
- Auditoria de documentos DOCX: mediante inspect_office se cuentan inserciones y eliminaciones registradas, tablas y anclas de comentarios para respaldar la revision; el autor recuerda que una marca de cambio no prueba quien la firmo.
- Procesamiento por lotes en pipelines internos: el servidor MCP puede recibir una tanda completa de pedidos en una sola llamada, lo que en la medicion del autor reduce la mediana de 169,99 ms (96 llamadas individuales) a 6,26 ms con decisiones identicas.
- Integracion en clientes MCP y flujos de automatizacion de oficina: la herramienta review_policy acepta un JSON de ejemplo con el parametro pack puesto a DOCX, lo que permite conectar el clasificador a asistentes compatibles con MCP sin escribir codigo de integracion.
- Ejecucion aislada sin red: extrayendo el ZIP en un directorio propio y fijando MICROMANAGER_HOME con HF_HUB_OFFLINE=1, el modelo funciona en entornos sin conectividad, adecuado para documentos internos que no deben salir de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K). Los unicos datos cuantitativos son del conjunto de prueba disenado y de la medicion de latencia del servidor MCP:

| Escenario | Pedidos | Accion esperada |
|---|---:|---|
| Borrador mas reciente | 24 | Proponer Hold bajo la aprobacion anterior |
| Revision aprobada mas reciente | 24 | Mantener Clear |
| Aprobaciones en conflicto en la misma revision | 24 | Inspeccion |
| Pedido en la fecha de fin exclusiva | 24 | Inspeccion |

| Medicion | Valor |
|---|---|
| Mediana de 96 llamadas individuales al MCP local | 169,99 ms |
| Mediana de una llamada en lote con los mismos 96 pedidos | 6,26 ms |
| Ratio lote frente a individual | 27,1x |
| Coincidencia de decisiones, estados objetivo y apps afectadas | Total; sin escrituras |

Las mediciones se tomaron en llamadas stdio locales en caliente sobre Windows ARM64 con Python 3.12.16 y la ruta JSON de CPU. El cronometro incluye el manejo de peticion y respuesta, con comprobaciones de politica repetidas; quedan fuera el arranque, las descargas de modelo, el parseo de ficheros, las llamadas de red al modelo y la automatizacion de Office.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 824 parametros el peso es minimo y no se publican cifras de memoria.
- GPU recomendadas: no se especifican; el proyecto menciona rutas de ejecucion GGUF, ONNX y LiteRT, y el MCP elige el formato cualificado mas rapido para el hardware disponible.
- Cabe en GPU de consumo: si, por el tamano del artefacto, aunque no hay datos publicados de rendimiento por GPU.
- Opciones de despliegue: servidor MCP del proyecto (instalacion desde la release v0.2.0rc2 o via uvx con el wheel experimental), con el ZIP de inicio y el ejemplo example.json; no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: mediana de 6,26 ms para un lote de 96 pedidos y 169,99 ms para 96 llamadas individuales en el entorno medido (Windows ARM64, Python 3.12.16, ruta JSON de CPU).

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (clasificadores tabulares empaquetados como servidor MCP para verificacion de politicas sobre DOCX).

## Limitaciones y advertencias

- Vista previa experimental (0.2.0rc2): la interfaz y los artefactos pueden cambiar sin aviso.
- El fichero classifier.gguf es un tensor propietario para el lector GGUF del proyecto; no funciona con llama.cpp ni con herramientas GGUF genericas, y no tiene plantilla de chat.
- El MCP valida el hash de los pesos antes de usarlos; saltarse esa comprobacion invalida la garantia de integridad.
- Solo ingles (en) y alcance limitado a la tarea de verificacion de politicas de despacho y a la inspeccion de DOCX; no es un modelo generalista.
- Las proporciones del conjunto de prueba de 96 pedidos son disenadas y no estiman la frecuencia real de cada caso en produccion.
- Una marca de cambio en un documento no prueba quien la firmo; la revision aprobada debe verificarse de forma independiente.
- La release estable solo cubre PowerPoint y no ofrece revision de politicas; la funcionalidad DOCX depende de la version candidata.
- Las mediciones de latencia dependen del hardware y del cliente; el cronometro excluye arranque, descargas, parseo de ficheros y automatizacion de Office.
- Licencia MIT: permite uso comercial, pero sin garantias explicitas por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/MicroManager-DOCX-GGUF
- Modelo padre: https://huggingface.co/tablinum/MicroManager-DOCX
- Pesos: https://huggingface.co/tablinum/MicroManager-DOCX-GGUF/resolve/main/classifier.gguf?download=true
- Router: https://huggingface.co/tablinum/MicroManager-DOCX-GGUF/resolve/main/Router.json?download=true
- ZIP de inicio: https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/MicroManager-DOCX.zip?download=true
- Ejemplo de peticion: https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/example.json
- Mediciones brutas: https://huggingface.co/tablinum/MicroManager-DOCX/blob/main/Results.json
- Release del MCP: https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc2
- Repositorio GitHub: https://github.com/chadstthomas-svg/MicroManager
- Cookbook de oficina: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Graficas: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Reproduccion del test: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc2/benchmarks/policy_cards.py
- Configuracion Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Configuracion de cliente JSON: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
