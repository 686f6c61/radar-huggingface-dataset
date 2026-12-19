# tablinum/MicroManager-Office-GGUF

## Resumen

MicroManager-Office-GGUF es una variante de empaquetado en formato GGUF del modelo MicroManager-Office, desarrollado por Tablinum (cuenta `tablinum` en Hugging Face) y publicado como vista previa experimental (version 0.2.0rc2). No es un modelo generativo de lenguaje al uso: es un clasificador tabular muy pequeno (824 parametros en los metadatos del Hub) disenado para revisar y proponer correcciones de estado (Clear/Hold) en ordenes que aparecen replicadas en cuatro aplicaciones de Office: Excel, Word, PowerPoint y Outlook.

El problema que resuelve es la incoherencia entre copias de un mismo registro distribuidas en distintos documentos: una hoja de calculo puede estar correcta mientras el documento de envio, la diapositiva y el correo discrepan. El modelo, expuesto a traves de un servidor MCP (Model Context Protocol), identifica que copias son incorrectas y propone los cambios, dejando intactas las correctas. Su relevancia actual es que demuestra un patron de automatizacion local de bajo coste (inferencia en CPU, sin dependencia de APIs en la nube) para tareas de consistencia documental en entornos ofimaticos.

El repositorio solo distribuye el archivo de pesos `classifier.gguf` y el `Router.json` necesario. El peso GGUF es un tensor personalizado de micromanager escrito para el lector GGUF suministrado por el autor; no tiene plantilla de chat ni es compatible con llama.cpp. La tarjeta matriz (MicroManager-Office) contiene los resultados completos, graficas, grabaciones y el ZIP de inicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador tabular personalizado (tensor micromanager), no transformer generativo |
| Parametros totales | 824 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; opera sobre estados estructurados) |
| Tipos de cuantizacion | GGUF (archivo `classifier.gguf`); tambien ONNX y LiteRT en el ecosistema del proyecto |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (personalizado, no compatible con llama.cpp); ONNX y LiteRT disponibles en el proyecto padre |

## Arquitectura y entrenamiento

La informacion disponible no describe una arquitectura de red neuronal convencional. El pipeline declarado en el Hub es `tabular-classification` y el peso distribuido es un tensor propio denominado micromanager, empaquetado en GGUF mediante un lector GGUF propio del autor. El modelo consume estados estructurados (combinaciones de estados Clear/Hold por aplicacion) y produce propuestas de correccion y la lista exacta de aplicaciones afectadas. No hay plantilla de chat, no genera texto libre y no se documenta un proceso de entrenamiento con tokens, composicion de dataset ni tecnicas de RLHF/DPO.

El diseno del sistema se apoya en un servidor MCP que valida el hash del archivo GGUF antes de usarlo y selecciona el formato mas rapido que cumpla los requisitos del hardware entre los disponibles (GGUF, ONNX, LiteRT). El conjunto de pruebas documentado cubre las 16 combinaciones de Clear y Hold en las cuatro aplicaciones, repetidas seis veces (96 ordenes en total), cada una con una regla vigente que exige Hold. No se dispone de mas detalles tecnicos sobre capas, funciones de activacion o proceso de optimizacion.

## Capacidades

- Clasificacion y revision de estados Clear/Hold de ordenes replicadas en Excel, Word, PowerPoint y Outlook.
- Identificacion de la lista exacta de aplicaciones con estado incorrecto frente a una regla vigente.
- Propuesta de cambios (una, dos, tres o cuatro correcciones segun el numero de copias incorrectas) sin modificar las copias correctas.
- Integracion mediante Model Context Protocol (MCP) con clientes compatibles, incluida la operacion `review_policy` con paquete `Office`.
- Procesamiento por lotes: una llamada batch con 96 ordenes frente a llamadas individuales.
- Ejecucion local en CPU (ruta JSON CPU) y seleccion automatica de formato segun hardware.
- No dispone de generacion de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling generico ni capacidades multilingues (solo ingles).

## Casos de uso

- Auditoria de consistencia de ordenes entre aplicaciones de Office: el modelo compara los estados Clear/Hold de una misma orden en Excel, Word, PowerPoint y Outlook frente a una regla vigente y senala que copias deben revisarse, evitando revisiones manuales cruzadas entre documentos.
- Revision de politicas en flujos de aprobacion: integrado via MCP, el modelo recibe los estados de las cuatro aplicaciones y devuelve las acciones propuestas (mantener o corregir), lo que permite automatizar comprobaciones previas a la aprobacion de una orden.
- Automatizacion de envio documental: antes de despachar un pedido, el modelo detecta si el documento de envio o la diapositiva de estado estan desactualizados respecto a la hoja de calculo y propone la correccion.
- Procesamiento por lotes en servidores MCP locales: con 96 ordenes en una sola llamada batch el tiempo mediano fue de 7,95 ms frente a 187,92 ms en llamadas individuales (entorno Windows ARM64, Python 3.12.16, ruta JSON CPU), lo que lo hace adecuado para revisiones masivas en local.
- Verificacion offline en entornos sin red: el modelo y el MCP pueden ejecutarse con `HF_HUB_OFFLINE=1` tras extraer el ZIP y apuntar `MICROMANAGER_HOME`, util para entornos con restricciones de conectividad.
- Revision de datos propios: el usuario puede suministrar los cuatro estados a `review_policy`; los estados ausentes se marcan para inspeccion, lo que permite usar el modelo como filtro previo en flujos con datos incompletos.
- Evaluacion de cambios visuales en diapositivas: mediante el arbol empaquetado con `MICROMANAGER_SUITE_SLIDES=1`, `slides.json` y opcionalmente `slides.onnx`, el sistema puede medir cambios de diapositivas (las comprobaciones de archivo no aportan las senales visuales del arbol).

## Benchmarks y rendimiento

Los resultados publicados en la informacion disponible corresponden al conjunto de pruebas disenado de 96 ordenes (16 combinaciones de Clear/Hold en cuatro aplicaciones, seis repeticiones), no a benchmarks estandar de LLM (MMLU, HumanEval, GSM8K, etc.).

| Escenario | Ordenes | Accion esperada |
|---|---:|---|
| Los cuatro estados correctos | 6 | Mantener |
| Un estado incorrecto | 24 | Proponer un cambio |
| Dos estados incorrectos | 36 | Proponer dos cambios |
| Tres estados incorrectos | 24 | Proponer tres cambios |
| Los cuatro estados incorrectos | 6 | Proponer cuatro cambios |

Resultados clave: 90 ordenes necesitaron al menos una correccion; las propuestas identificaron las 192 copias incorrectas y dejaron intactas las otras 192 (de 384 estados totales), comprobando tambien la lista exacta de aplicaciones afectadas. El autor advierte que las proporciones describen un conjunto de prueba disenado y no estiman la frecuencia real en un negocio.

Rendimiento de batching (servidor MCP local en ejecucion, Windows ARM64, Python 3.12.16, ruta JSON CPU):

| Metrica | Valor |
|---|---:|
| Mediana de 96 llamadas individuales | 187,92 ms |
| Mediana de una llamada batch | 7,95 ms |
| Ratio | 23,6x |

Las decisiones, estados objetivo y aplicaciones afectadas coincidieron en ambos modos. El cronometraje cubre el manejo de peticion y respuesta, incluida la repeticion de comprobaciones de politica; excluye arranque, descargas de modelo, analisis de archivos, llamadas de red y automatizacion de Office.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 824 parametros el modelo es extremadamente pequeno y cabe en CPU, sin necesidad de GPU.
- GPU recomendadas: no aplica; el autor documenta explicitamente la ruta JSON CPU y la ejecucion local en Windows ARM64.
- Cabe en GPU consumer: si, en cualquier GPU consumer (e incluso en CPU), aunque no es el escenario documentado.
- Opciones de despliegue: servidor MCP del proyecto MicroManager (instalacion via wheel experimental con `uvx`), con seleccion automatica del formato mas rapido entre GGUF, ONNX y LiteRT; no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: mediana de 7,95 ms para un lote de 96 ordenes y 187,92 ms para 96 llamadas individuales en el entorno medido (ver seccion de benchmarks).

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible: MicroManager-Office-GGUF es un clasificador tabular especializado de 824 parametros con protocolo MCP propio, no un LLM generativo, por lo que las alternativas habituales de la misma categoria (modelos de lenguaje de 1B a 70B, clasificadores tabulares genericos) no son directamente equiparables en tarea, interfaz ni formato de pesos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MicroManager-Office-GGUF | 824 | No aplica (tabular) | MIT | Hugging Face (preview experimental) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Version experimental (preview 0.2.0rc2): el autor la marca como experimental y la release estable solo cubre PowerPoint sin revision de politicas.
- El archivo `classifier.gguf` es un tensor personalizado para el lector GGUF suministrado; no tiene plantilla de chat ni compatibilidad con llama.cpp, por lo que no puede cargarse en herramientas estandar de inferencia GGUF.
- Requiere el servidor MCP del proyecto MicroManager y la validacion de hash del peso; no es un modelo autonomo.
- Solo ingles (`en`); no hay soporte multilingue.
- Los resultados de 90/96 ordenes corregidas provienen de un conjunto de prueba disenado; el autor advierte que no estiman la prevalencia real de estos casos en un negocio.
- Las comprobaciones de archivo no aportan las senales visuales del arbol de diapositivas; para cambios medidos de diapositivas se requiere el arbol empaquetado con `MICROMANAGER_SUITE_SLIDES=1`.
- Los estados ausentes requieren inspeccion manual; el modelo no infiere estados faltantes.
- Las mediciones de batching excluyen arranque, descargas, analisis de archivos, llamadas de red y automatizacion de Office, por lo que la latencia real en produccion sera mayor.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion incorrecta de estados; el diseno propone cambios sin escribir, lo que mitiga el impacto.
- Licencia MIT: permite uso comercial con atribucion, sin restricciones adicionales conocidas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face (esta variante GGUF): https://huggingface.co/tablinum/MicroManager-Office-GGUF
- Repositorio Hugging Face (modelo padre): https://huggingface.co/tablinum/MicroManager-Office
- Peso `classifier.gguf`: https://huggingface.co/tablinum/MicroManager-Office-GGUF/resolve/main/classifier.gguf?download=true
- `Router.json`: https://huggingface.co/tablinum/MicroManager-Office-GGUF/resolve/main/Router.json?download=true
- ZIP de inicio: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/MicroManager-Office.zip?download=true
- Release MCP v0.2.0rc2: https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc2
- Cookbook de Office: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Graficas del proyecto: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Mediciones brutas (Results.json): https://huggingface.co/tablinum/MicroManager-Office/blob/main/Results.json
- Reproduccion del test: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc2/benchmarks/policy_cards.py
- Configuracion Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Cliente JSON y ZCode: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
- Ejemplos de peticiones: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md#verify-one-app-at-a-time
- Ejemplo de solicitud: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/example.json
- Imagen de portada: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/cover.png
- Grafica de decision (still): https://huggingface.co/tablinum/MicroManager-Office/resolve/main/decision-still.webp
- Grafica de batching (still): https://huggingface.co/tablinum/MicroManager-Office/resolve/main/batch-still.webp
