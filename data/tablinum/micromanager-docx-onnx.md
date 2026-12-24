# tablinum/MicroManager-DOCX-ONNX

## Resumen

MicroManager-DOCX-ONNX es una variante de ejecucion ONNX del clasificador MicroManager-DOCX publicado por el autor tablinum. Se distribuye como un unico fichero de pesos (`classifier.onnx`) acompanado de un `Router.json`, y esta pensado para ejecutarse en ONNX Runtime (CPU o DirectML) dentro de MicroManager 0.2.0rc3, una herramienta de automatizacion de Office conectada mediante Model Context Protocol (MCP). El modelo resuelve una tarea muy acotada de clasificacion tabular: determinar si el estado de un despacho concuerda con la norma vigente en la fecha del pedido cuando existen revisiones de politica con marcas de cambio.

Es relevante porque representa un caso de uso de IA local extremadamente especializado y verificable: el MCP solo ejecuta `classifier.onnx` cuando reproduce las respuestas de referencia y supera a la busqueda local. El autor publica un conjunto de prueba disenado de 96 pedidos repartidos en cuatro escenarios de revision (borrador mas nuevo, revision aprobada mas nueva, aprobaciones en conflicto y fecha limite exclusiva), de los cuales 48 requieren inspeccion humana.

No hay informacion publica sobre arquitectura, numero de parametros ni longitud de contexto. El repositorio asociado ocupa 0.0 GB y el modelo es una vista previa experimental con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador tabular exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (`classifier.onnx`) + `Router.json` |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del clasificador ni sobre el proceso de entrenamiento (datos, numero de tokens, composicion del dataset, tecnicas de ajuste como RLHF o DPO). El unico dato tecnico explicito en la model card es que se trata de una variante ONNX del modelo MicroManager-DOCX, preparada para ejecutarse con ONNX Runtime en CPU o DirectML, y que el MCP selecciona el formato mas rapido entre los disponibles para el hardware del usuario (la lista de tags incluye tambien litert y gguf, lo que sugiere variantes adicionales en otros formatos).

El autor describe un conjunto de prueba disenado de 96 pedidos generados, repartidos en cuatro historias de revision (24 casos cada una), donde todos los pedidos partian del estado Clear y la misma factura calificaba para Hold bajo la aprobacion original. Los escenarios son: borrador mas nuevo (proponer Hold bajo la aprobacion anterior), revision aprobada mas nueva (mantener Clear), aprobaciones en conflicto en la misma revision (inspeccionar) y pedido en la fecha limite exclusiva (inspeccionar). El autor advierte explicitamente que las proporciones de ese conjunto disenado no estiman la frecuencia real de estos casos en un negocio.

## Capacidades

- Clasificacion tabular binaria/multiclase sobre el estado de un despacho (Clear, Hold, Inspect) en funcion de la revision de politica vigente.
- Resolucion de conflictos entre revisiones de politica: un borrador mas reciente no sustituye a la aprobacion firmada; si dos aprobaciones de la misma revision discrepan, el resultado es Inspect.
- Tratamiento de fechas limite exclusivas como casos que requieren inspeccion.
- Integracion con Model Context Protocol via la herramienta `review_policy` (con `pack` = `DOCX`) y `inspect_office` para contar inserciones controladas, eliminaciones, tablas y anclas de comentarios en un DOCX local.
- Procesamiento por lotes: la model card reporta 6,26 ms para un lote de 96 pedidos frente a 169,99 ms para 96 llamadas individuales, con decisiones identicas.
- Ejecucion local sin red: soporta modo offline apuntando `MICROMANAGER_HOME` al directorio extraido y con `HF_HUB_OFFLINE=1`.
- No se documentan capacidades de generacion de texto libre, razonamiento general, codigo, matematicas ni vision.

## Casos de uso

- Auditoria de documentos Word con control de cambios: usar `inspect_office` sobre un DOCX local para contar inserciones, eliminaciones, tablas y comentarios, y verificar a continuacion con el clasificador si el estado del despacho concuerda con la norma de la fecha del pedido.
- Revision de politicas en gestion de pedidos: procesar un lote de pedidos exportados en formato tabular y marcarlos como Clear, Hold o Inspect segun la revision de politica activa, reduciendo los falsos cambios derivados de borradores no aprobados.
- Control de calidad de un flujo de aprobaciones: detectar aprobaciones conflictivas sobre la misma revision y derivarlas automaticamente a revision humana en lugar de aplicar una decision arbitraria.
- Automatizacion de Office con MCP: integrar el clasificador como herramienta local en un cliente MCP (Codex o ZCode) para revisiones documentales repetitivas dentro del entorno corporativo, sin enviar datos a la red.
- Validacion de datos en pipelines de compliance: ejecutar el modelo en un entorno ONNX Runtime de CPU en un servidor sin GPU, con latencias de milisegundos por lote, para verificar estados contractuales antes de escrituras en sistemas de gestion documental.
- Pruebas de regresion de politicas: reproducir el conjunto de prueba del autor (`benchmarks/policy_cards.py`) en cada nueva revision de la politica para comprobar que el clasificador sigue reproduciendo las respuestas de referencia.

## Benchmarks y rendimiento

La model card no publica metricas clasicas (MMLU, HumanEval, GSM8K ni similares). Los resultados disponibles son de exactitud funcional y latencia sobre el conjunto disenado de 96 pedidos:

| Escenario | Pedidos | Accion esperada |
|---|---:|---|
| Borrador mas nuevo | 24 | Proponer Hold bajo la aprobacion anterior |
| Revision aprobada mas nueva | 24 | Mantener Clear |
| Aprobaciones en conflicto en la misma revision | 24 | Inspeccionar |
| Pedido en la fecha limite exclusiva | 24 | Inspeccionar |

| Metrica de ejecucion | Valor |
|---|---|
| Llamadas individuales (96 pedidos) | 169,99 ms (mediana) |
| Procesamiento en un lote (96 pedidos) | 6,26 ms (mediana) |
| Ratio de mejora | 27,1x |
| Entorno de medida | Windows ARM64, Python 3.12.16, JSON CPU path, MCP local sobre stdio |
| Consistencia | Decisiones, estados objetivo y apps afectadas identicas; sin escrituras |

El autor indica que los tiempos miden gestion de peticion y respuesta, incluyendo comprobaciones repetidas de politica, pero excluyen arranque, descargas del modelo, parseo de ficheros, llamadas de red y la automatizacion de Office. No se publica accuracy agregada.

## Requisitos de hardware

- El modelo se ejecuta sobre ONNX Runtime en CPU o DirectML, sin requisitos de GPU dedicate.
- No se publica VRAM; con un repositorio de 0.0 GB y un unico `classifier.onnx`, cabe en cualquier equipo convencional.
- Las medidas de latencia se realizaron en Windows ARM64 con Python 3.12.16; no hay datos de rendimiento en x86-64 ni en GPU dedicadas.
- Recomendaciones de GPU: no disponibles; el diseno es de inferencia en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o DirectML) y, segun los tags, existen variantes en LiteRT y GGUF; el MCP de MicroManager selecciona el formato mas rapido disponible para el hardware.
- Distribucion: fichero `classifier.onnx` mas `Router.json`; el ZIP de inicio y el MCP se descargan desde el modelo padre y el repositorio GitHub.
- Latencia: 6,26 ms por lote de 96 pedidos en llamada MCP en lote; 169,99 ms en 96 llamadas individuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| MicroManager-DOCX-ONNX | no disponible | no disponible | Clasificacion de estados de despacho bajo politica con revisiones | MIT | Repositorio HF de tablinum |
| MicroManager-DOCX (modelo padre) | no disponible | no disponible | Misma tarea; incluye resultados, graficos, grabaciones y ZIP de inicio | MIT | Repositorio HF de tablinum |
| Variantes LiteRT y GGUF de MicroManager | no disponible | no disponible | Misma tarea con otros runtimes | MIT | Tags del repositorio |
| Otros clasificadores tabulares genericos (no disponibles) | no disponible | no disponible | Clasificacion tabular general | no disponible | no disponible |

No se identifican alternativas publicas directamente comparables para esta tarea concreta de validacion de politicas con revisiones documentales; el autor no publica comparativas frente a otros modelos.

## Limitaciones y advertencias

- Vista previa experimental (MicroManager 0.2.0rc3): no es un lanzamiento estable y carece de descargas y validacion de la comunidad (0 descargas, 0 likes).
- El modelo no puede verificar la autenticidad de una firma: la model card senala que un marcador de cambio no prueba quien lo firmo y que la revision aprobada debe verificarse de forma independiente.
- El conjunto de prueba es disenado y sintetico; sus proporciones no representan la frecuencia real de estos escenarios en produccion.
- Idioma soportado: solo ingles (`en`); el comportamiento en otros idiomas no esta documentado.
- No consta informacion sobre sesgos, alucinacion, contexto ni datos de entrenamiento, lo que impide evaluar riesgos de sesgo o de generalizacion.
- La dependencia del MCP y de la instalacion de MicroManager (rueda GitHub experimental) limita el uso fuera de ese ecosistema; la release estable solo cubre PowerPoint y no ofrece revision de politicas.
- No se documenta soporte de GPU dedicada ni rendimiento fuera de Windows ARM64; los datos de latencia pueden variar en otros clientes y hardware.
- Licencia MIT, sin restricciones conocidas para uso comercial, aunque la responsabilidad sobre las decisiones derivadas recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/MicroManager-DOCX-ONNX
- Modelo padre (model card completo, resultados y graficos): https://huggingface.co/tablinum/MicroManager-DOCX
- Descarga del starter ZIP: https://huggingface.co/tablinum/MicroManager-DOCX/resolve/main/MicroManager-DOCX.zip?download=true
- Instalacion del MCP (release v0.2.0rc3): https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc3
- Cookbook de Office: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Graficos de Office: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Resultados en bruto: https://huggingface.co/tablinum/MicroManager-DOCX/blob/main/Results.json
- Reproduccion de la prueba de politicas: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc3/benchmarks/policy_cards.py
- Ajustes de Codex (preview.toml): https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Configuracion de cliente (preview.json): https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
