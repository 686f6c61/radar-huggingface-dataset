# tablinum/MicroManager-Office-ONNX

## Resumen

MicroManager-Office-ONNX es la variante de runtime ONNX de MicroManager-Office, un modelo experimental de clasificación tabular desarrollado por Tablinum. No es un modelo generativo de lenguaje: es un clasificador que recibe los estados de un pedido repartidos entre cuatro aplicaciones de Office (Excel, Word, PowerPoint y Outlook) y decide qué copias son incorrectas y deben corregirse, devolviendo la lista exacta de aplicaciones afectadas.

El repositorio sirve únicamente el fichero de pesos `classifier.onnx` junto con `Router.json`, y está pensado para ejecutarse con ONNX Runtime (CPU o DirectML) dentro de un servidor MCP local. La versión es una preview experimental (MicroManager 0.2.0rc2) y el pipeline declarado es `tabular-classification`, con etiquetas que apuntan a automatización de oficina y model-context-protocol.

Su relevancia es de nicho: muestra un patrón de despliegue de clasificadores pequeños verificables localmente, con decisiones deterministas y latencias muy bajas (7,95 ms para un lote de 96 pedidos frente a 187,92 ms en llamadas individuales, según las mediciones del autor), en lugar de recurrir a un LLM para comprobar coherencia documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador tabular; no se detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`classifier.onnx`), con `Router.json` asociado; las etiquetas del repo mencionan tambien gguf y litert |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del clasificador, el numero de parametros ni el proceso de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO). El pipeline declarado es `tabular-classification`, lo que indica que la entrada son caracteristicas estructuradas (los estados Clear/Hold de cada aplicacion) y la salida es una decision de politica: mantener o proponer cambios y que aplicaciones estan afectadas.

El componente tecnico destacable no es la red en si, sino el sistema de enrutado y verificacion: el runtime MCP ejecuta `classifier.onnx` solo cuando reproduce las respuestas de referencia y supera a la busqueda local (lookup). El autor indica que el MCP selecciona el formato mas rapido que cumpla esos requisitos para el hardware disponible, y que existe un arbol empaquetado aparte (`slides.json`, opcionalmente `slides.onnx`) para cambios medidos en diapositivas, activado con `MICROMANAGER_SUITE_SLIDES=1`.

## Capacidades

- Clasificacion tabular de estados de pedido entre Excel, Word, PowerPoint y Outlook.
- Deteccion de copias incorrectas y propuesta de la accion esperada (Keep o proponer cambios), incluyendo la lista exacta de aplicaciones afectadas.
- Evaluacion de reglas de politica: en el conjunto de prueba disenado, cada pedido tenia una regla vigente que exigia Hold.
- Ejecucion local mediante ONNX Runtime en CPU o DirectML.
- Integracion como servidor MCP (model-context-protocol) con la herramienta `review_policy` y el parametro `pack` fijado a `Office`.
- Procesamiento por lotes: una llamada batch para 96 pedidos frente a 96 llamadas individuales.
- No es un modelo de generacion de texto, razonamiento general, codigo ni vision; no hay tool calling generico ni modo thinking.

## Casos de uso

- Revision de coherencia documental en operaciones: dado un pedido con estado Hold en la hoja de calculo pero estado Clear en el documento de despacho, la presentacion y el correo, el clasificador devuelve que copias deben revisarse. Es adecuado porque el problema es de comparacion de estados discretos y el modelo esta disenado exactamente para esa tarea.
- Automatizacion de oficina con MCP: un cliente MCP invoca `review_policy` con `pack: "Office"` y el modelo responde con las propuestas de cambio sin escribir en los ficheros, lo que permite revisar antes de aplicar.
- Validacion previa a cierre de pedidos: en un flujo donde cuatro aplicaciones deben reflejar el mismo estado, el modelo senala las discrepancias antes de que el pedido avance.
- Procesamiento por lotes de auditorias: con 96 pedidos en 7,95 ms en el entorno medido por el autor (Windows ARM64, Python 3.12.16, ruta JSON CPU), es viable revisar lotes completos en un paso intermedio de un pipeline.
- Despliegue offline en entornos restringidos: el ZIP se extrae en un directorio propio, se apunta `MICROMANAGER_HOME` a el y se activa `HF_HUB_OFFLINE=1`, lo que permite operar sin red.
- Control de calidad en flujos de PowerPoint: con el arbol empaquetado y `MICROMANAGER_SUITE_SLIDES=1` se pueden medir cambios en diapositivas, aunque el autor advierte que las comprobaciones de fichero no aportan las senales visuales del arbol.
- Integracion en pipelines de CI o pruebas de politica: el repositorio incluye `benchmarks/policy_cards.py` para reproducir el test de 96 pedidos y verificar que el modelo sigue reproduciendo las respuestas de referencia.

## Benchmarks y rendimiento

El autor publica un test disenado de 16 combinaciones de Clear y Hold en cuatro aplicaciones, repetido seis veces (96 pedidos), todos con regla vigente que exige Hold:

| Escenario | Pedidos | Accion esperada |
|---|---:|---|
| Los cuatro estados correctos | 6 | Keep |
| Un estado incorrecto | 24 | Proponer un cambio |
| Dos estados incorrectos | 36 | Proponer dos cambios |
| Tres estados incorrectos | 24 | Proponer tres cambios |
| Los cuatro estados incorrectos | 6 | Proponer cuatro cambios |

Resultado: 90 pedidos necesitaron al menos una correccion; las propuestas identificaron las 192 copias incorrectas de 384 estados y dejaron intactas las otras 192. El autor advierte que las proporciones de este conjunto disenado no estiman la frecuencia real en un negocio.

Rendimiento de batching medido por el autor en servidor MCP local (Windows ARM64, Python 3.12.16, ruta JSON CPU, llamadas stdio en caliente):

| Metrica | Valor |
|---|---:|
| 96 llamadas individuales (mediana) | 187,92 ms |
| Un lote de 96 pedidos (mediana) | 7,95 ms |
| Ratio | 23,6x |

El cronometro incluye manejo de peticion y respuesta y comprobaciones repetidas de politica; excluye arranque, descargas, parseo de ficheros, llamadas de red y automatizacion de Office. No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM: no disponible; el modelo se ejecuta en CPU o DirectML, no se documentan requisitos de GPU.
- GPU recomendadas: no disponible.
- GPU de consumo: no aplica segun la informacion disponible; el runtime previsto es CPU o DirectML.
- Despliegue: ONNX Runtime (CPU o DirectML) a traves del servidor MCP de MicroManager; el MCP elige el formato mas rapido que reproduzca las respuestas de referencia. Existen etiquetas de litert y gguf en el repositorio, pero no se detalla su uso en esta variante.
- Latencia y throughput: 7,95 ms para un lote de 96 pedidos y 187,92 ms para 96 llamadas individuales en el entorno medido por el autor (Windows ARM64, Python 3.12.16, ruta JSON CPU).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificadores tabulares para coherencia documental en Office). El modelo padre, MicroManager-Office, es la referencia directa, pero no se ofrecen metricas comparativas entre variantes de runtime.

## Limitaciones y advertencias

- Es una preview experimental (0.2.0rc2); el autor la etiqueta como experimental y la release estable solo cubre PowerPoint, sin revision de politica.
- Solo soporta ingles.
- Requiere que se proporcionen los cuatro estados; los estados ausentes exigen inspeccion manual.
- El conjunto de prueba es disenado y sus proporciones no representan la frecuencia real de estos casos en produccion.
- Las comprobaciones de fichero no aportan las senales visuales necesarias para medir cambios en diapositivas; para eso hace falta el arbol empaquetado aparte.
- El modelo no escribe cambios: solo propone; la aplicacion de correcciones queda fuera de su alcance.
- Las cifras de latencia son especificas del entorno del autor y excluyen arranque, descargas, parseo y automatizacion de Office.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero al ser experimental conviene validar el comportamiento en datos propios antes de produccion.
- Las instalaciones dependen de un wheel experimental de GitHub y de la configuracion del MCP; no se documenta un canal de distribucion estable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/MicroManager-Office-ONNX
- Modelo padre: https://huggingface.co/tablinum/MicroManager-Office
- Pesos ONNX: https://huggingface.co/tablinum/MicroManager-Office-ONNX/resolve/main/classifier.onnx?download=true
- Router: https://huggingface.co/tablinum/MicroManager-Office-ONNX/resolve/main/Router.json?download=true
- Ejemplo de peticion: https://huggingface.co/tablinum/MicroManager-Office-ONNX/resolve/main/example.json
- Starter ZIP: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/MicroManager-Office.zip?download=true
- Release MCP: https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc2
- Cookbook: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Graficas: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Mediciones brutas: https://huggingface.co/tablinum/MicroManager-Office/blob/main/Results.json
- Reproduccion del test: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc2/benchmarks/policy_cards.py
- Configuracion Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Configuracion de cliente: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
