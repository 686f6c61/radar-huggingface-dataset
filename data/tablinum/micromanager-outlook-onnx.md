# tablinum/MicroManager-Outlook-ONNX

## Resumen

MicroManager-Outlook-ONNX es la variante ONNX del clasificador MicroManager-Outlook, un modelo pequeno de clasificacion tabular desarrollado por tablinum dentro del sistema MicroManager (version 0.2.0rc3, marcada como experimental). Su tarea concreta es evaluar evidencia de aprobacion de pedidos: distingue si un pedido cuenta con una aprobacion vigente y verificada, o si debe pausarse para inspeccion porque la aprobacion es solo una cita, ha sido retirada o no esta verificada. El problema que resuelve es el de evitar que una aprobacion citada en un correo reenviado prevalezca sobre una retirada posterior.

Este repositorio sirve exclusivamente el fichero de pesos `classifier.onnx` junto con el fichero `Router.json` obligatorio, ejecutables con ONNX Runtime en CPU o DirectML. La tarjeta del modelo padre conserva los resultados completos, graficas, grabaciones y el ZIP de inicio. El MCP solo ejecuta el modelo en los casos en que reproduce las respuestas de referencia y supera a la busqueda local. El modelo se integra en un servidor MCP local orientado a automatizacion de Office.

El tamano del repositorio es de 0.0 GB, el idioma declarado es ingles (en) y la licencia es MIT. Se trata de una vista previa experimental con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador tabular; pesos en ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`classifier.onnx`), con `Router.json` obligatorio; las etiquetas mencionan tambien GGUF y LiteRT como formatos del ecosistema MicroManager |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo en la documentacion disponible. El pipeline declarado es `tabular-classification`, y el repositorio contiene un unico fichero de pesos ONNX mas un fichero `Router.json` que gestiona el enrutado. El modelo se ejecuta con ONNX Runtime en CPU o DirectML y el MCP lo emplea solo cuando reproduce las respuestas de referencia y supera a la busqueda local. La libreria asociada al repositorio es LiteRT.

Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. La tarjeta describe un conjunto de pruebas disenado de 96 pedidos sinteticos, distribuidos en cuatro escenarios de 24 casos cada uno (aprobacion vigente verificada, solo cotizacion, aprobacion seguida de retirada y aprobacion no verificada), pero no indica como se entreno el clasificador ni con que datos.

## Capacidades

- Clasificacion tabular de evidencia de aprobacion de pedidos en cuatro escenarios definidos.
- Decision producer/inspect: solo los registros con aprobacion verificada generan una propuesta (proponer Hold); el resto se pausa para inspeccion.
- Integracion con Model Context Protocol (MCP) mediante la herramienta `review_policy` con el parametro `pack` establecido en Outlook.
- Soporte de procesamiento por lotes: la tarjeta reporta 5.24 ms para un lote de 96 pedidos frente a 186.99 ms en llamadas individuales.
- Herramienta auxiliar `inspect_office` para contar partes de correo, adjuntos y avisos del parser sobre ficheros EML locales.
- Inferencia local en CPU o DirectML mediante ONNX Runtime.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision ni audio.

## Casos de uso

- Revision de politicas de aprobacion en correo: el modelo evalua evidencia de aprobacion en pedidos generados y pausa los casos dudosos para inspeccion, evitando que una cita antigua prevalezca sobre una retirada posterior.
- Automatizacion de flujos de Office con MCP: se integra como herramienta `review_policy` en un cliente MCP para revisar solicitudes de politica sin salir del entorno local.
- Procesamiento por lotes de pedidos: con un lote de 96 pedidos en 5.24 ms, es adecuado para revisar volumenes medios de solicitudes en un servidor local sin escribir cambios.
- Analisis previo de correos EML: mediante `inspect_office` se cuentan partes, adjuntos y avisos del parser antes de decidir si un correo es apto para el flujo.
- Despliegue en hardware modesto: al ejecutarse con ONNX Runtime en CPU o DirectML, puede correr en equipos Windows ARM64 (la medicion se hizo con Python 3.12.16 en esa plataforma).
- Entornos sin conectividad: con el ZIP extraido y `HF_HUB_OFFLINE=1`, el modelo funciona en modo offline tras instalar el MCP.
- Filtrado previo en pipelines de cumplimiento: al pausar el 72 de 96 casos del conjunto de prueba para verificacion, sirve como primera capa de triaje antes de la revision humana.

## Benchmarks y rendimiento

La tarjeta no presenta resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Los datos disponibles son del conjunto de pruebas disenado de 96 pedidos sinteticos:

| Escenario | Pedidos | Accion esperada |
|---|---:|---|
| Aprobacion vigente verificada | 24 | Proponer Hold |
| Solo cotizacion | 24 | Inspeccionar |
| Aprobacion seguida de retirada | 24 | Inspeccionar |
| Aprobacion no verificada | 24 | Inspeccionar |

Resultados de latencia reportados por el autor (llamadas locales stdio en caliente, Windows ARM64, Python 3.12.16, ruta CPU JSON):

| Metodo | Tiempo mediano (96 pedidos) |
|---|---:|
| Llamadas individuales | 186.99 ms |
| Un solo lote | 5.24 ms |

La relacion de 35.7x compara dos formas de llamar al mismo servidor; el arranque, las descargas de modelos, el parseo de ficheros, las llamadas de red y la automatizacion de Office quedan fuera del cronometraje. No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo se ejecuta en CPU o DirectML; el tamano del repositorio es de 0.0 GB).
- GPU recomendadas: no se especifican; DirectML habilita aceleracion en GPU compatibles con Windows.
- Compatibilidad con GPU de consumo: no se detalla, pero al ser un clasificador ONNX de tamano reducido es plausible que quepa en GPU de consumo; el autor no lo confirma.
- Opciones de despliegue: ONNX Runtime (CPU o DirectML) y servidor MCP local; el ecosistema MicroManager menciona tambien LiteRT y GGUF.
- Latencia y throughput estimados: 5.24 ms para un lote de 96 pedidos y 186.99 ms para 96 llamadas individuales en las condiciones de medicion indicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (clasificadores tabulares para revision de politicas de correo) en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroManager-Outlook-ONNX | No disponible | No disponible | 96 casos de prueba, 24 propuestas y 72 inspecciones | MIT | Hugging Face (0 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Version experimental (0.2.0rc3): la propia tarjeta la marca como vista previa experimental.
- Solo maneja ingles y el dominio concreto de revision de politicas de Outlook; no es un modelo de proposito general.
- El conjunto de pruebas es sintetico y disenado; sus proporciones no estiman la frecuencia real de estos casos en una empresa.
- No puede leer un buzon, autenticar remitentes ni decidir si el cuerpo de un mensaje constituye permiso.
- La liberacion estable solo cubre PowerPoint y no ofrece revision de politicas.
- No se han publicado datos de arquitectura, entrenamiento ni sesgos, por lo que no es posible evaluar riesgos de alucinacion o sesgo con la informacion disponible.
- Para uso offline es necesario extraer el ZIP en su propio directorio, apuntar `MICROMANAGER_HOME` a el y fijar `HF_HUB_OFFLINE=1` tras instalar el MCP.
- La licencia MIT permite uso comercial, pero el caracter experimental y la falta de benchmarks publicados desaconsejan su uso en produccion sin validacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/MicroManager-Outlook-ONNX
- Modelo padre: https://huggingface.co/tablinum/MicroManager-Outlook
- Pesos ONNX: https://huggingface.co/tablinum/MicroManager-Outlook-ONNX/resolve/main/classifier.onnx?download=true
- Router: https://huggingface.co/tablinum/MicroManager-Outlook-ONNX/resolve/main/Router.json?download=true
- ZIP de inicio: https://huggingface.co/tablinum/MicroManager-Outlook/resolve/main/MicroManager-Outlook.zip?download=true
- Instalacion del MCP: https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc3
- Cookbook de Office: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Graficas: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Mediciones brutas: https://huggingface.co/tablinum/MicroManager-Outlook/blob/main/Results.json
- Reproduccion del test: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc3/benchmarks/policy_cards.py
- Configuracion de Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- JSON de cliente y ZCode: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
