# tablinum/MicroManager-XLSX-ONNX

## Resumen

MicroManager-XLSX-ONNX es la variante en formato ONNX de MicroManager-XLSX, un clasificador tabular experimental desarrollado por Tablinum dentro del proyecto MicroManager (version 0.2.0rc2). El modelo resuelve un problema muy concreto de automatizacion de oficina: decidir si una factura debe proponerse para retencion ("Hold") o mantenerse como "Clear" en funcion de reglas de negocio aprobadas, como un limite economico combinado con un umbral de retraso en la recepcion.

El repositorio no contiene pesos de un transformer, sino un unico fichero `classifier.onnx` acompanado de `Router.json`, que se ejecuta mediante ONNX Runtime (CPU o DirectML) y se integra en un servidor MCP (Model Context Protocol) para automatizacion de hojas de calculo XLSX. La propuesta es deliberadamente acotada: el modelo solo se ejecuta cuando reproduce las respuestas de referencia y supera a una busqueda local, lo que lo convierte en una pieza de enrutado dentro de un flujo mayor de revision de politicas contables.

Su relevancia radica en el enfoque: en lugar de un LLM generalista, se trata de un clasificador pequeno y determinista orientado a decisiones auditables con precision de centimos, con licencia MIT y ejecucion local sin dependencia de la nube. El proyecto esta marcado como experimental y en fase preview.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador tabular; no se especifica si es red neuronal, arbol o modelo lineal) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre registros estructurados de facturas) |
| Tipos de cuantizacion | No disponible (formato ONNX; el proyecto menciona tambien variantes GGUF y LiteRT) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`classifier.onnx`) + `Router.json`; el proyecto referido tambien publica GGUF y LiteRT |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del clasificador: no se especifica si se trata de una red neuronal, un modelo de arboles o un clasificador lineal, ni el numero de parametros. Lo que si se documenta es el contrato de ejecucion: ONNX Runtime (CPU o DirectML) ejecuta `classifier.onnx`, y el servidor MCP solo lo invoca cuando reproduce las respuestas de referencia y supera a una busqueda local, seleccionando el formato mas rapido disponible para el hardware del usuario.

El conjunto de evaluacion descrito es un test sintetico disenado: 96 ordenes de factura (32 en cada uno de tres importes: 8.820,39 USD, 8.820,40 USD y 8.820,41 USD), todas inicialmente en estado "Clear" y por encima del umbral de retraso. El modelo debe proponer "Hold" para las 64 ordenes iguales o inferiores al limite de 8.820,40 USD y mantener "Clear" para las 32 que lo superan por un centimo. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO, lo que es coherente con un clasificador tabular y no con un modelo generativo.

## Capacidades

- Clasificacion tabular binaria de ordenes de factura: propone "Hold" o mantiene "Clear" segun reglas de politica aprobadas.
- Evaluacion de reglas con precision de centimos (se usan centimos enteros en todo el flujo), incluyendo combinacion de importe y retraso en la recepcion.
- Integracion mediante Model Context Protocol (MCP) con clientes como Codex o ZCode.
- Revision de politicas sobre paquetes XLSX mediante la herramienta `review_policy` con `pack` = `XLSX`.
- Inspeccion de libros XLSX locales con `inspect_office`: cuenta hojas ocultas, formulas y valores en cache ausentes. No recalcula hojas.
- Procesamiento por lotes: 96 ordenes en una sola llamada con decisiones identicas a las llamadas individuales.
- Ejecucion local y offline (con `HF_HUB_OFFLINE=1` tras extraer el ZIP del modelo).
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural, no soporta tool calling generico ni agentes multi-paso mas alla de las herramientas MCP descritas.

## Casos de uso

- Revision de politicas de retencion de facturas: el modelo clasifica cada factura como "Hold" o "Clear" aplicando un limite economico y un umbral de retraso, con precision de centimos, y todas las propuestas de retencion quedan detenidas para revision humana sin modificar celdas de la hoja de calculo.
- Automatizacion de oficina con MCP: un cliente MCP invoca `review_policy` sobre un paquete XLSX y el servidor elige el formato de modelo mas rapido para el hardware (ONNX en CPU o DirectML), integrándose en flujos de trabajo de contabilidad.
- Auditoria previa de libros XLSX: `inspect_office` permite contar hojas ocultas, formulas y valores en cache ausentes antes de procesar datos propios, advirtiendo de que el modelo no recalcula hojas y que los importes y fechas verificados deben suministrarse por separado.
- Procesamiento por lotes en servidores locales: el modo batch reduce el tiempo de 161,61 ms (96 llamadas individuales) a 6,82 ms (una llamada), lo que resulta adecuado para validaciones masivas de ordenes en pipelines internos.
- Despliegue en entornos sin conectividad: al ejecutarse en local con ONNX Runtime y soportar modo offline, encaja en entornos con requisitos de privacidad donde los datos de facturacion no pueden salir de la organizacion.
- Pruebas de regresion de reglas contables: el test sintetico de 96 ordenes (32 por importe) sirve como referencia reproducible para verificar que cambios en reglas o en el modelo no alteran las decisiones en los limites de un centimo.
- Prototipado de asistentes de hojas de calculo: el ejemplo `micromanager --policy-example XLSX` permite validar el flujo completo (dos propuestas de Hold y una que permanece Clear por un centimo) antes de integrarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento documentados son los siguientes:

| Prueba | Resultado | Notas |
|---|---|---|
| Test sintetico de politica (96 ordenes) | 64 propuestas "Hold" (32 a 8.820,39 USD y 32 a 8.820,40 USD) y 32 "Clear" (8.820,41 USD) | Todas las propuestas se detuvieron en revision; ninguna celda modificada |
| Latencia individual (96 llamadas) | 161,61 ms (mediana) | Llamadas stdio locales en caliente, Windows ARM64, Python 3.12.16, ruta JSON CPU |
| Latencia por lotes (1 llamada, 96 ordenes) | 6,82 ms (mediana) | Ratio 23,7x frente a llamadas individuales; decisiones identicas |
| Alcance de la medicion | Gestion de peticion y respuesta, incluida la comprobacion repetida de politicas | Excluye arranque, descargas, parseo de ficheros, llamadas de red y automatizacion de Office |

El autor advierte de que las proporciones del test describen un conjunto disenado y no estiman la frecuencia real de estos casos en un negocio.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ejecuta en ONNX Runtime sobre CPU o DirectML, por lo que no requiere GPU dedicada.
- GPU recomendadas: no disponibles; el backend DirectML permite aceleracion en GPUs compatibles con DirectX, pero no se documentan modelos concretos.
- GPU de consumo: no aplica como requisito; el modelo esta pensado para ejecucion en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o DirectML) a traves del servidor MCP de MicroManager, instalado desde el wheel experimental `micromanager_pptx-0.2.0rc2-py3-none-any.whl` (GitHub Releases) o mediante `uvx`. El proyecto menciona variantes en GGUF y LiteRT, pero esta ficha no documenta su despliegue.
- Latencia y throughput: mediana de 161,61 ms para 96 llamadas individuales y 6,82 ms en una llamada por lotes, en Windows ARM64 con Python 3.12.16 y ruta JSON CPU; el hardware y el cliente afectan al resultado.
- Entorno de referencia medido: Windows ARM64, Python 3.12.16, llamadas stdio locales en caliente.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El proyecto referencia su propia variante principal, MicroManager-XLSX, que mantiene los resultados completos, graficos, grabaciones y el ZIP de inicio, mientras que este repositorio solo sirve `classifier.onnx` y `Router.json`. Como alternativas genericas de clasificacion tabular no se ofrecen datos de parametros, contexto, rendimiento ni licencia en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroManager-XLSX-ONNX | No disponible | No aplica (tabular) | Test sintetico de 96 ordenes; 6,82 ms por lote de 96 | MIT | Hugging Face (repo ONNX) |
| MicroManager-XLSX (variante principal) | No disponible | No aplica (tabular) | Resultados completos en la model card principal | MIT | Hugging Face |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Proyecto experimental en fase preview (0.2.0rc2): el propio autor lo etiqueta como experimental y la version estable solo cubre PowerPoint, sin revision de politicas.
- Ambito muy restringido: clasifica ordenes de factura frente a reglas concretas; no es un modelo de lenguaje ni un asistente general.
- No recalcula hojas de calculo: `inspect_office` solo cuenta hojas ocultas, formulas y valores en cache ausentes; los importes y fechas verificados deben aportarse por separado.
- Dependencia de datos verificados: el modelo asume importes y fechas correctos; errores en esas entradas propagan decisiones incorrectas.
- Riesgo de interpretacion erronea de los resultados del test: las proporciones del conjunto sintetico no estiman la frecuencia real de casos en produccion.
- Idiomas: solo ingles; no se documenta soporte multilingue.
- Licencia MIT: permite uso comercial, pero no se documentan garantias ni soporte; el codigo y el wheel son experimentales.
- Dependencia del ecosistema MCP: la integracion practica requiere un cliente MCP compatible (se mencionan Codex y ZCode) y el servidor MicroManager.
- Sin datos publicados de sesgos, alucinacion o robustez fuera del conjunto sintetico descrito.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere un artefacto muy pequeno y sin adopcion documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/MicroManager-XLSX-ONNX
- Variante principal: https://huggingface.co/tablinum/MicroManager-XLSX
- Descarga de pesos ONNX: https://huggingface.co/tablinum/MicroManager-XLSX-ONNX/resolve/main/classifier.onnx?download=true
- Router: https://huggingface.co/tablinum/MicroManager-XLSX-ONNX/resolve/main/Router.json?download=true
- ZIP de inicio: https://huggingface.co/tablinum/MicroManager-XLSX/resolve/main/MicroManager-XLSX.zip?download=true
- Instalacion del MCP (release v0.2.0rc2): https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc2
- Wheel experimental: https://github.com/chadstthomas-svg/MicroManager/releases/download/v0.2.0rc2/micromanager_pptx-0.2.0rc2-py3-none-any.whl
- Cookbook de Office: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Graficos: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Mediciones brutas: https://huggingface.co/tablinum/MicroManager-XLSX/blob/main/Results.json
- Reproduccion del test: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc2/benchmarks/policy_cards.py
- Configuracion de Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Configuracion de cliente JSON y ZCode: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
- Ejemplo de peticiones: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md#verify-one-app-at-a-time
