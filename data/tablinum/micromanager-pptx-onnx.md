# tablinum/MicroManager-PPTX-ONNX

## Resumen

MicroManager-PPTX-ONNX es la variante exportada a ONNX de MicroManager-PPTX, un arbol de decision de 669 bytes (3.882 bytes en formato ONNX) desarrollado por el autor tablinum para la revision de presentaciones de PowerPoint. El modelo no es una red neuronal ni un transformer: es un arbol de decision tabular que, ante cambios en graficos, tablas, imagenes o bloques de texto de una presentacion, recomienda si conservarlos o revisarlos para su reparacion. Se distribuye como modelo de clasificacion tabular con pipeline `tabular-classification`.

El problema que resuelve es el coste de revision de presentaciones en flujos de trabajo con agentes: en lugar de invocar un modelo de lenguaje grande para cada cambio detectado, el arbol filtra y clasifica las observaciones visuales localmente, reduciendo llamadas y consumo de tokens. Segun la model card, en una revision de 128 diapositivas el flujo combinado con una regla de fuentes ahorro 89.447 tokens (un 50,3 % respecto a las 177.946 tokens del flujo original), aunque la model card atribuye todo el ahorro de llamadas a la regla de fuentes y no al arbol.

La relevancia actual del modelo radica en su integracion con el Model Context Protocol (MCP) como servidor local, su ejecucion en CPU sin GPU y su licencia MIT, lo que permite incorporarlo a pipelines de automatizacion de oficina y revisión documental con coste computacional minimo. No dispone de arquitectura neuronal, parametros en el sentido habitual ni ventana de contexto: opera sobre vectores de caracteristicas tabulares definidos en su `config.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arbol de decision tabular (exportado a ONNX) |
| Parametros totales | No aplica (arbol de 669 bytes en JSON; 3.882 bytes en ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible (no procede; el modelo es un arbol exportado a ONNX) |
| Idiomas soportados | No disponible (no procesa texto libre; opera sobre caracteristicas numericas) |
| Licencia | MIT |
| Formato de pesos | ONNX (`MicroManager-PPTX.onnx`) y JSON (`Router.json`) |

## Arquitectura y entrenamiento

El modelo es un arbol de decision tabular de 669 bytes serializado en JSON (`Router.json`) y exportado a ONNX (`MicroManager-PPTX.onnx`, 3.882 bytes). No emplea arquitectura transformer, MoE ni SSM: recibe un vector de caracteristicas tabulares (observaciones medidas por un pipeline visual compatible) y devuelve una recomendacion de conservar o revisar. El orden de las caracteristicas y la configuracion del modelo se documentan en el `config.json` del repositorio.

No se dispone de informacion sobre el conjunto de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de tecnicas como RLHF o DPO, ya que no se trata de un modelo de lenguaje. La model card describe un ejemplo de inferencia con el arbol que devuelve un voto de reparacion con soporte de 0,9985, y senala que el modelo no puede autorizar ediciones por si mismo: solo recomienda. El repositorio incluye ademas un servidor MCP local que realiza comprobaciones estructurales de archivos `.pptx` (conteo de objetos, deteccion de diapositivas ocultas, comparacion de revisiones) de forma independiente al arbol.

## Capacidades

- Clasificacion tabular de observaciones procedentes de cambios en graficos, tablas, imagenes o bloques de texto de presentaciones PowerPoint.
- Recomendacion binaria o categorica de conservar o revisar un elemento modificado.
- Ejecucion local en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integracion como servidor MCP (Model Context Protocol) para agentes y herramientas de automatizacion.
- Comprobaciones estructurales de archivos `.pptx` mediante el MCP local: conteo de objetos, deteccion de diapositivas ocultas y comparacion de dos revisiones.
- Procesamiento por lotes en ONNX Runtime siguiendo el orden de caracteristicas del `config.json`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling generativo ni capacidades multilingues en el sentido de un modelo de lenguaje.

## Casos de uso

- Revision automatizada de presentaciones corporativas: el arbol clasifica las observaciones generadas por un pipeline visual compatible y decide que cambios requieren revision manual, reduciendo el numero de llamadas a modelos de lenguaje en flujos de revision documental.
- Automatizacion de oficina con agentes MCP: el servidor MCP local expone el arbol como herramienta a agentes como Claude Code, Codex u OpenCode, permitiendo que el agente consulte recomendaciones sobre cambios en diapositivas sin salir del entorno local.
- Comparacion de revisiones de un `.pptx`: el MCP local compara dos versiones de una presentacion, cuenta objetos y detecta diapositivas ocultas, y el arbol puntua las observaciones resultantes para priorizar que elementos revisar.
- Control de calidad en pipelines de generacion de presentaciones: cuando un sistema genera o modifica diapositivas automaticamente, el arbol actua como filtro previo que marca elementos sospechosos antes de una revision humana o de una llamada a un modelo mayor.
- Ahorro de tokens en flujos con LLM: segun la model card, en una revision de 128 diapositivas el flujo combinado con una regla de fuentes y el arbol uso 89.447 tokens menos (50,3 %) que el flujo original, lo que lo hace adecuado como capa de pre-filtrado en arquitecturas de agentes con coste por token.
- Despliegue en entornos sin GPU o aislados: al ejecutarse en CPU con ONNX Runtime y ocupar apenas unos kilobytes, puede integrarse en estaciones de trabajo, contenedores ligeros o entornos de escritorio donde no hay acelerador disponible.
- Demostracion interactiva en navegador: la demo publica permite ejecutar el modelo sobre observaciones de ejemplo o comparar dos revisiones de PowerPoint sin instalacion, util para validar el flujo antes de integrarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente reporta una medicion de ahorro de tokens en un caso concreto: sobre 128 diapositivas de cuatro presentaciones, el flujo original realizo nueve llamadas de revision y consumio 177.946 tokens, mientras que el flujo con la regla de fuentes y el arbol realizo cuatro llamadas y consumio 88.499 tokens, un ahorro de 89.447 tokens (50,3 %). La propia model card aclara que la regla de fuentes explico las cinco llamadas evitadas y que el arbol mantuvo el recuento en cuatro llamadas.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer: el modelo ONNX ocupa 3.882 bytes y el JSON 669 bytes, por lo que el requisito de memoria es despreciable frente al del pipeline visual que genera las observaciones.
- Opciones de despliegue: ONNX Runtime (ejecucion por lotes), servidor MCP local distribuido como paquete Python (`micromanager_pptx-0.1.1-py3-none-any.whl`) desde GitHub Releases, y ejecucion mediante `uvx` con el comando de demostracion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un arbol de decision de 669 bytes, la inferencia es practicamente instantanea, pero no se publican cifras medidas.

## Comparativa con modelos similares

No disponible. El modelo no pertenece a la categoria de modelos de lenguaje ni de vision, sino a la de clasificadores tabulares ligeros integrados en flujos MCP; no se han identificado en la informacion proporcionada alternativas comparables de la misma categoria y proposito.

## Limitaciones y advertencias

- El modelo no autoriza ediciones: solo recomienda conservar o revisar; cualquier accion correctiva debe validarse en otra capa del flujo.
- Requiere observaciones medidas por un pipeline visual compatible con el orden de caracteristicas del `config.json`; no procesa directamente archivos `.pptx` ni imagenes.
- Las comprobaciones estructurales de `.pptx` (conteo de objetos, diapositivas ocultas, comparacion de revisiones) las realiza el MCP local de forma independiente al arbol, no el modelo.
- No dispone de capacidades de generacion de texto, razonamiento ni comprension multilingue; no debe emplearse como sustituto de un modelo de lenguaje en tareas de revision semantica.
- El ahorro de tokens reportado (50,3 %) se atribuye principalmente a la regla de fuentes del flujo, no al arbol; no debe extrapolarse sin validacion en otros conjuntos de presentaciones.
- No se publican datos de sesgo, alucinacion ni evaluacion en dominios distintos al de presentaciones PowerPoint.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/MicroManager-PPTX-ONNX
- Modelo padre (JSON): https://huggingface.co/tablinum/MicroManager-PPTX
- Descarga ONNX: https://huggingface.co/tablinum/MicroManager-PPTX-ONNX/resolve/main/MicroManager-PPTX.onnx?download=true
- Descarga Router.json: https://huggingface.co/tablinum/MicroManager-PPTX-ONNX/resolve/main/Router.json?download=true
- Configuracion del modelo: https://huggingface.co/tablinum/MicroManager-PPTX/blob/main/config.json
- Checksums: https://huggingface.co/tablinum/MicroManager-PPTX/resolve/main/SHA256SUMS
- Ejemplo de observacion: https://huggingface.co/tablinum/MicroManager-PPTX/blob/main/example.json
- Resultados en bruto: https://huggingface.co/tablinum/MicroManager-PPTX/blob/main/Results.json
- Demo interactiva: https://chadstthomas-svg.github.io/MicroManager/
- Comprobador de diapositivas: https://chadstthomas-svg.github.io/MicroManager/#check
- Repositorio GitHub: https://github.com/chadstthomas-svg/MicroManager
- Instalacion MCP: https://github.com/chadstthomas-svg/MicroManager#installation
- Configuraciones de cliente: https://github.com/chadstthomas-svg/MicroManager/tree/main/configs
- Skills bajo demanda: https://github.com/chadstthomas-svg/MicroManager#on-demand-skills
- Releases: https://github.com/chadstthomas-svg/MicroManager/releases/latest
- Informe interactivo de ahorro: https://github.com/chadstthomas-svg/MicroManager/releases/download/v0.1.1/MicroManager-savings.html
- Guia de conexion con ChatGPT: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/chatgpt.md
- Configuracion ZCode: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/zcode.json
