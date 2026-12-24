# tablinum/MicroManager-Office-ONNX

## Resumen

MicroManager-Office-ONNX es la variante de runtime ONNX de MicroManager-Office, un modelo experimental publicado por Tablinum (repositorio de Hugging Face bajo el identificador `tablinum/MicroManager-Office-ONNX`). Se trata de un clasificador tabular (pipeline `tabular-classification`) integrado en un MCP (Model Context Protocol) que compara el estado de un mismo pedido a través de Excel, Word, PowerPoint y Outlook y propone qué copias deben corregirse cuando las aplicaciones no coinciden.

El caso de uso central es la revisión de políticas: dado un pedido con una regla vigente (por ejemplo, "Hold") y los estados reportados por cada aplicación, el modelo indica qué aplicaciones están incorrectas y qué estado objetivo deben adoptar. En el conjunto de prueba diseñado de 96 pedidos (16 combinaciones de Clear/Hold repetidas seis veces), 90 pedidos requirieron al menos una corrección, con 384 estados totales de los que 192 fueron marcados y 192 quedaron intactos.

Este repositorio sirve únicamente el peso `classifier.onnx` junto con `Router.json`; la tarjeta padre (MicroManager-Office) contiene los resultados completos, gráficos y el ZIP de inicio. La versión corresponde a MicroManager 0.2.0rc3 y está marcada como vista previa experimental, por lo que su uso en producción debe considerarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de clasificacion tabular exportado a ONNX (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada es tabular, no secuencial) |
| Tipos de cuantizacion | No disponible (peso ONNX; se menciona tambien una variante GGUF y un formato LiteRT en los tags) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`classifier.onnx`), acompanado de `Router.json`; los tags indican tambien variantes GGUF y LiteRT |

## Arquitectura y entrenamiento

No se han publicado detalles de la arquitectura interna ni del proceso de entrenamiento en la informacion disponible. La tarjeta describe un modelo de clasificacion tabular (`tabular-classification`) que recibe los estados de cuatro aplicaciones de Office y una regla de politica, y devuelve una propuesta de accion (por ejemplo, mantener o corregir el estado de cada aplicacion afectada). El articulo lo empaqueta como un componente de un servidor MCP; el runtime ONNX (CPU o DirectML) ejecuta `classifier.onnx` y el MCP solo lo usa donde reproduce las respuestas de referencia y supera al lookup local, seleccionando el formato mas rapido para el hardware disponible.

No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF/DPO. El unico dato cuantitativo de validacion es el conjunto de prueba disenado (96 pedidos, 384 estados), con resultados detallados en `Results.json` del repositorio padre.

## Capacidades

- Clasificacion tabular para detectar discrepancias de estado entre aplicaciones de Office (Excel, Word, PowerPoint y Outlook).
- Propuesta de accion: indica que aplicaciones deben cambiarse y a que estado objetivo.
- Revision de politicas mediante la herramienta MCP `review_policy`, con el paquete `Office`.
- Procesamiento por lotes: permite enviar multiples pedidos en una sola llamada (la tarjeta reporta una mediana de 7,95 ms para un lote de 96 pedidos frente a 187,92 ms en llamadas individuales).
- Integracion via MCP (Model Context Protocol) con clientes compatibles.
- Ejecucion local con ONNX Runtime (CPU o DirectML).
- Capacidad limitada en la variante ONNX: la tarjeta indica que las senales visuales de los archivos no son suministradas por las comprobaciones de archivo; para cambios de diapositivas medidas se necesita el arbol `MICROMANAGER_SUITE_SLIDES=1` con `slides.json` y, opcionalmente, `slides.onnx`.
- No se documentan capacidades de generacion libre de texto, razonamiento general, codigo, matematicas, vision ni audio.

## Casos de uso

- Revision de politicas de estado de pedidos entre aplicaciones: dado un pedido con una regla "Hold" y los estados reportados por Excel, Word, PowerPoint y Outlook, el modelo identifica que copias son incorrectas y propone los cambios; es adecuado porque el conjunto de prueba reporta 90 de 96 pedidos con al menos una correccion detectada correctamente.
- Automatizacion de flujos de despacho: antes de liberar un envio, se consulta al modelo via MCP para confirmar que la hoja de calculo, el documento de despacho, la presentacion y el correo coinciden.
- Integracion en agentes basados en MCP: el servidor MCP puede invocar `review_policy` con el paquete `Office` y el ejemplo `example.json`, permitiendo que un asistente revise pedidos sin escribir en las aplicaciones.
- Procesamiento por lotes en pipelines internos: la modalidad de batch reduce la latencia mediana de 187,92 ms a 7,95 ms para 96 pedidos en llamadas stdio locales, adecuada para revisiones periodicas masivas.
- Auditoria de consistencia documental: el modelo senala las aplicaciones afectadas exactas y el estado objetivo, facilitando informes de auditoria sin inventar cambios.
- Inferencia totalmente local y offline: con el ZIP extraido, `MICROMANAGER_HOME` y `HF_HUB_OFFLINE=1`, se puede ejecutar la revision sin salida a red, util en entornos con datos sensibles.
- Despliegue en entornos ligeros con ONNX Runtime en CPU o DirectML, cuando no se dispone de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido de MMLU, HumanEval o GSM8K. La informacion proporcionada incluye resultados de una prueba especifica del autor:

| Escenario | Pedidos | Accion esperada |
|---|---:|---|
| Los cuatro estados correctos | 6 | Mantener |
| Un estado incorrecto | 24 | Proponer un cambio |
| Dos estados incorrectos | 36 | Proponer dos cambios |
| Tres estados incorrectos | 24 | Proponer tres cambios |
| Los cuatro estados incorrectos | 6 | Proponer cuatro cambios |

Sobre 96 pedidos y 384 estados, 192 estados fueron marcados y 192 ya eran correctos; 90 pedidos necesitaron al menos una correccion. El autor advierte que los conteos describen un conjunto de prueba disenado y no estiman la frecuencia real de estos casos en una empresa.

Mediciones de batching (llamadas stdio locales en Windows ARM64, Python 3.12.16, ruta JSON CPU):

| Metodo | Mediana |
|---|---:|
| 96 llamadas individuales | 187,92 ms |
| 1 lote de 96 llamadas | 7,95 ms |

Las decisiones, estados objetivo y aplicaciones afectadas coincidieron entre ambos metodos. Las mediciones no incluyen arranque, descargas de modelo, parseo de archivos, llamadas de red ni automatizacion de Office.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio se reporta como 0,0 GB y el peso principal es `classifier.onnx`.
- GPU recomendadas: no disponibles especificamente; la tarjeta indica ejecucion con ONNX Runtime en CPU o DirectML.
- Compatibilidad con GPU de consumo: no se confirma en la informacion disponible; DirectML permitiria usar GPU compatibles en Windows.
- Opciones de despliegue: ONNX Runtime (CPU/DirectML) mediante el MCP de MicroManager; se mencionan tambien formatos GGUF y LiteRT en los tags, sin detalles de despliegue.
- Latencia y throughput: mediana de 7,95 ms para un lote de 96 pedidos y 187,92 ms para 96 llamadas individuales en llamadas stdio locales (Windows ARM64); no se reportan cifras de throughput sostenido.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroManager-Office-ONNX | Clasificador tabular (ONNX) | No disponible | No aplica | MIT | Hugging Face |
| MicroManager-Office | Variante principal del mismo modelo | No disponible | No aplica | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la informacion disponible modelos comparables de la misma categoria (clasificacion tabular orientada a revision de politicas de Office via MCP). La unica referencia directa es la variante padre MicroManager-Office, que comparte modelo y licencia en otro formato.

## Limitaciones y advertencias

- Version experimental (MicroManager 0.2.0rc3): no se recomienda como componente estable de produccion sin validacion propia.
- El modelo esta orientado a un dominio muy especifico (estados de pedidos entre Excel, Word, PowerPoint y Outlook) y no se documentan capacidades generales.
- Soporte de idioma limitado al ingles.
- Riesgo de alucinacion: no se documenta; el diseno propone cambios solo sobre estados suministrados, pero no hay evaluacion independiente del autor.
- Los resultados del conjunto de prueba (90 de 96 pedidos) provienen de un diseno controlado y no estiman la tasa real de errores en datos empresariales.
- Los estados faltantes requieren inspeccion manual: el modelo necesita los cuatro estados para operar; si falta alguno, no puede proponer.
- Senales visuales no disponibles en la comprobacion de archivos: para cambios de diapositivas medidas se requiere el arbol `MICROMANAGER_SUITE_SLIDES=1` con `slides.json` y opcionalmente `slides.onnx`.
- El MCP solo ejecuta `classifier.onnx` donde reproduce las respuestas de referencia y supera al lookup local; en otros casos podria no usarse el modelo.
- La licencia MIT permite uso comercial, pero la ausencia de documentacion de datos de entrenamiento y sesgos debe tenerse en cuenta en despliegues regulados.
- Las mediciones de latencia provienen de un entorno concreto (Windows ARM64) y no son extrapolables a otros sistemas.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/MicroManager-Office-ONNX
- Tarjeta padre MicroManager-Office: https://huggingface.co/tablinum/MicroManager-Office
- Peso `classifier.onnx`: https://huggingface.co/tablinum/MicroManager-Office-ONNX/resolve/main/classifier.onnx?download=true
- `Router.json`: https://huggingface.co/tablinum/MicroManager-Office-ONNX/resolve/main/Router.json?download=true
- ZIP de inicio: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/MicroManager-Office.zip?download=true
- Ejemplo de peticion: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/example.json
- Mediciones brutas: https://huggingface.co/tablinum/MicroManager-Office/blob/main/Results.json
- Reproduccion del test: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc3/benchmarks/policy_cards.py
- Releases del MCP: https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc3
- Cookbook: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Graficos: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Configuracion de cliente: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
- Configuracion de Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Imagen de portada: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/cover.png
