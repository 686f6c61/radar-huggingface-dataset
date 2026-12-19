# tablinum/MicroManager-XLSX-GGUF

## Resumen

MicroManager-XLSX-GGUF es la variante en formato GGUF del clasificador tabular MicroManager-XLSX, desarrollado por Tablinum como una previsualización experimental (version 0.2.0rc2). El modelo resuelve un problema muy concreto de automatizacion de oficina: decidir si una factura debe retenerse (proponer "Hold") o mantenerse en estado "Clear" en funcion de reglas de politica con umbrales monetarios exactos al centimo, como facturas que superan un limite tras un retraso de mas de dos dias.

El modelo tiene un tamano de pesos de 824 parametros segun los metadatos del Hub, por lo que no es un modelo de lenguaje generativo sino un clasificador binario de decisiones tabulares orientado a integraciones mediante Model Context Protocol (MCP). Se distribuye como un unico archivo `classifier.gguf` acompanado de un `Router.json`, y su formato es un tensor personalizado de micromanager escrito para el lector GGUF propio del proyecto, sin plantilla de chat ni compatibilidad con llama.cpp.

Su relevancia actual radica en el enfoque: inferencia local, verificable por hash, integrada en flujos de automatizacion de hojas de calculo (XLSX) con decisiones deterministas al centimo y sin modificar celdas de la hoja. La licencia MIT y el soporte de MCP lo hacen adecuado para prototipos de agentes de oficina, aunque su caracter experimental y su nula adopcion publica (0 descargas, 0 likes) exigen cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador tabular; tensor personalizado de micromanager, no transformer generativo) |
| Parametros totales | 824 (pesos completos segun metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica: clasificador tabular, sin ventana de contexto) |
| Tipos de cuantizacion | GGUF (variante de cuantizacion del proyecto; no se detallan niveles Q4/Q8) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (`classifier.gguf`) + `Router.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo mas alla de indicar que `classifier.gguf` es un tensor personalizado de micromanager escrito para el lector GGUF propio del proyecto. No hay informacion sobre si se trata de una red neuronal pequena, un arbol de decision o un clasificador lineal; los 824 parametros de pesos sugieren un modelo extremadamente compacto orientado a una tarea de clasificacion binaria muy acotada.

Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO. Lo unico que se describe es un conjunto de prueba disenado de 96 ordenes sinteticas (32 por cada valor de 8.820,39, 8.820,40 y 8.820,41 dolares) para verificar que el modelo respeta el umbral al centimo: las 64 ordenes iguales o inferiores al limite proponen Hold y las 32 superiores permanecen Clear. El proyecto incluye un script de reproduccion (`policy_cards.py`) en el repositorio de GitHub.

## Capacidades

- Clasificacion tabular binaria de ordenes o facturas segun reglas de politica con umbrales monetarios exactos al centimo.
- Decision determinista sobre el limite de retencion: 8.820,40 dolares aplica la regla, 8.820,41 no.
- Integracion mediante Model Context Protocol (MCP) con la herramienta `review_policy`.
- Inspeccion de archivos XLSX locales mediante `inspect_office`: cuenta hojas ocultas, formulas y valores en cache ausentes.
- Procesamiento por lotes: una llamada en bloque frente a llamadas individuales.
- Verificacion de integridad por hash antes del uso del modelo.
- Inferencia local en CPU sin llamadas de red.
- No soporta generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling generico ni agentes multi-paso fuera del flujo MCP disenado.

## Casos de uso

- Revision de cuentas a pagar: el modelo evalua cada factura entrante contra una regla de retencion (por ejemplo, retener importes de hasta 8.820,40 dolares con retraso superior a dos dias) y emite una propuesta Hold o Clear que despues revisa una persona.
- Automatizacion de politicas financieras en hojas de calculo: se integra via MCP para leer datos verificados de un XLSX y proponer acciones sin modificar celdas, dejando la aprobacion final al revisor.
- Deteccion de casos limite al centimo: su utilidad principal es distinguir importes separados por un solo centimo alrededor de un umbral, un escenario donde los LLM generativos suelen fallar por imprecision numerica.
- Auditoria previa de libros de trabajo: la herramienta `inspect_office` permite inventariar hojas ocultas, formulas y valores en cache ausentes antes de aplicar cualquier politica.
- Procesamiento por lotes en flujos de oficina: con 96 ordenes, una llamada en bloque tardo 6,82 ms frente a 161,61 ms en llamadas individuales (mediana en Windows ARM64, ruta JSON CPU), lo que lo hace adecuado para revisiones masivas de facturas.
- Prototipos de agentes MCP en entorno local: al ser un modelo de 824 parametros con verificacion por hash e inferencia offline (`HF_HUB_OFFLINE=1`), encaja en entornos con requisitos de privacidad o sin conectividad.
- Pruebas de regresion de reglas de negocio: el script `policy_cards.py` y el conjunto de 96 ordenes permiten validar que cambios en la politica no alteran las decisiones esperadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye mediciones del conjunto de prueba disenado y de latencia del servidor MCP:

| Medicion | Resultado |
|---|---|
| Ordenes de 8.820,39 USD (32) | Proponer Hold (64 propuestas totales detenidas en revision) |
| Ordenes de 8.820,40 USD (32) | Proponer Hold |
| Ordenes de 8.820,41 USD (32) | Mantener Clear |
| Llamadas individuales (96 ordenes) | 161,61 ms (mediana) |
| Llamada en lote (96 ordenes) | 6,82 ms (mediana), ratio 23,7x |

Las mediciones de latencia corresponden a llamadas stdio locales en caliente sobre Windows ARM64 con Python 3.12.16 y la ruta JSON CPU; excluyen arranque, descargas, parseo de archivos, llamadas de red y automatizacion de Office.

## Requisitos de hardware

- VRAM estimada: practicamente nula; con 824 parametros el modelo cabe en memoria RAM convencional y no requiere GPU.
- GPU recomendadas: no aplica; el proyecto esta orientado a inferencia local en CPU.
- Cabe en cualquier equipo consumer, incluidos portatiles y dispositivos ARM (las mediciones se hicieron en Windows ARM64).
- Opciones de despliegue: servidor MCP del proyecto (wheel experimental `micromanager_pptx-0.2.0rc2-py3-none-any.whl`), ejecucion offline con `MICROMANAGER_HOME` y `HF_HUB_OFFLINE=1`. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: 6,82 ms para un lote de 96 ordenes y 161,61 ms para 96 llamadas individuales en el entorno de prueba citado.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (clasificadores tabulares de politica para automatizacion de oficina con MCP).

## Limitaciones y advertencias

- Modelo experimental en previsualizacion (0.2.0rc2); la propia model card lo etiqueta como tal.
- Sin adopcion publica: 0 descargas y 0 likes en el Hub.
- No es un modelo de lenguaje: no tiene plantilla de chat ni compatibilidad con llama.cpp, y no sirve para generacion de texto ni razonamiento general.
- Solo soporta ingles.
- No puede recalcular hojas de calculo; exige suministrar importes y fechas verificados por separado.
- Las proporciones del conjunto de prueba (64 Hold, 32 Clear) son disenadas y no estiman la frecuencia real de estos casos en un negocio.
- La variante estable del proyecto (solo PowerPoint) no ofrece revision de politicas; esta funcionalidad requiere la version experimental.
- Las mediciones de latencia dependen del hardware y del cliente, y excluyen partes del flujo (arranque, descargas, parseo, red, Office).
- La licencia MIT permite uso comercial, pero el caracter experimental y la ausencia de validacion externa desaconsejan su uso en produccion sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/MicroManager-XLSX-GGUF
- Modelo padre (MicroManager-XLSX): https://huggingface.co/tablinum/MicroManager-XLSX
- Archivo de pesos: https://huggingface.co/tablinum/MicroManager-XLSX-GGUF/resolve/main/classifier.gguf?download=true
- Router: https://huggingface.co/tablinum/MicroManager-XLSX-GGUF/resolve/main/Router.json?download=true
- ZIP de inicio: https://huggingface.co/tablinum/MicroManager-XLSX/resolve/main/MicroManager-XLSX.zip?download=true
- Repositorio GitHub: https://github.com/chadstthomas-svg/MicroManager
- Release MCP v0.2.0rc2: https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc2
- Cookbook de Office: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Graficas: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Resultados brutos: https://huggingface.co/tablinum/MicroManager-XLSX/blob/main/Results.json
- Script de reproduccion: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc2/benchmarks/policy_cards.py
- Configuracion Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Configuracion de cliente JSON: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
