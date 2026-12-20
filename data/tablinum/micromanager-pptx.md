# tablinum/MicroManager-PPTX

## Resumen

MicroManager-PPTX es un arbol de decision de 669 bytes publicado por tablinum (repositorio de Hugging Face `tablinum/MicroManager-PPTX`) que funciona como clasificador tabular para revision de presentaciones PowerPoint. Dado un conjunto de observaciones medidas sobre un cambio en un grafico, tabla, imagen o bloque de texto de una diapositiva, el arbol recomienda si conviene conservar el elemento o marcarlo para reparacion. No es un modelo de lenguaje: es un clasificador de arbol de decision exportado a JSON y a ONNX (3.882 bytes), pensado para ejecutarse en CPU y en local.

El modelo se integra en un servidor MCP (Model Context Protocol) del proyecto MicroManager, que permite a agentes de codigo y asistentes revisar ficheros `.pptx` sin enviar los documentos a servicios externos. El arbol actua como router de decisiones dentro de un flujo de revision documental: las comprobaciones estructurales del fichero (recuento de objetos, diapositivas ocultas, comparacion de revisiones) se ejecutan de forma independiente, y el arbol puntua cambios nuevos a partir de observaciones procedentes de un pipeline visual compatible.

Su relevancia actual radica en el enfoque: en lugar de un LLM grande para tareas de revision repetitivas, propone un clasificador minimo (menos de 1 KB en JSON) que reduce llamadas a modelos y consumo de tokens en flujos de automatizacion de oficina. El autor reporta una reduccion de 89.447 tokens (50,3 %) en la revision de 128 diapositivas repartidas en cuatro presentaciones, pasando de nueve llamadas de revision a cuatro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arbol de decision (decision tree) exportado a JSON y ONNX |
| Parametros totales | No disponible (arbol de 669 bytes en JSON; 3.882 bytes en ONNX) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (clasificador tabular; no procesa texto libre) |
| Tipos de cuantizacion | No aplica (el artefacto ONNX ya es de tamano minimo) |
| Idiomas soportados | No disponible (el modelo opera sobre caracteristicas numericas, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | JSON (`Router.json`, 669 bytes) y ONNX (`MicroManager-PPTX.onnx`, 3.882 bytes) |

## Arquitectura y entrenamiento

MicroManager-PPTX es un arbol de decision tabular, no una red neuronal ni un transformer. El artefacto principal es `Router.json`, que contiene la estructura completa del arbol con sus divisiones legibles en un editor de texto; existe tambien una exportacion equivalente a ONNX Runtime para ejecutar lotes siguiendo el orden de caracteristicas definido en `config.json`.

El arbol se alimenta de observaciones medidas por un pipeline visual compatible (por ejemplo, cambios detectados en graficos, tablas, imagenes o bloques de texto). A partir de esas caracteristicas, emite una recomendacion binaria orientada a conservar o revisar el elemento. El autor no detalla en la informacion disponible el conjunto de entrenamiento, el numero de muestras ni el proceso de ajuste; la documentacion menciona observaciones sinteticas de diapositivas empleadas en las grabaciones de comparacion. No se reporta RLHF, DPO ni tecnicas de alineacion, dado que no es un modelo generativo.

La innovacion tecnica del proyecto no esta en el clasificador en si, sino en su integracion como herramienta MCP: el servidor local descarga `Router.json`, verifica su integridad y lo cachea, y expone comprobaciones estructurales de `.pptx` (recuento de objetos, diapositivas ocultas, comparacion de revisiones) de forma independiente al arbol. El modelo no puede autorizar ediciones; solo emite una recomendacion de revision.

## Capacidades

- Clasificacion tabular binaria: recomienda conservar o revisar un elemento de diapositiva a partir de observaciones numericas.
- Revision de cambios en graficos, tablas, imagenes y bloques de texto de presentaciones PowerPoint.
- Ejecucion en local sobre CPU, sin GPU ni servicios externos.
- Inferencia por lotes en ONNX Runtime, con un orden de caracteristicas documentado en `config.json`.
- Integracion como servidor MCP para agentes de codigo (Claude Code, Codex, OpenCode, ZCode).
- Comprobaciones estructurales de ficheros `.pptx`: recuento de objetos, deteccion de diapositivas ocultas y comparacion de dos revisiones.
- Soporte de flujos de trabajo con reglas adicionales (por ejemplo, aplazar diapositivas sin fuente aprobada) para reducir llamadas a modelos.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision directa, tool calling generico ni capacidades multilingues.

## Casos de uso

- Revision automatizada de presentaciones corporativas: el arbol puntua cada cambio detectado en una diapositiva y decide si el elemento requiere inspeccion humana, reduciendo el numero de llamadas a un LLM en flujos de revision documental.
- Integracion en agentes MCP: un asistente de codigo conectado al servidor MicroManager puede consultar el arbol para decidir si merece la pena revisar un cambio antes de invocar un modelo mayor, ahorrando tokens en tareas repetitivas.
- Control de calidad en pipelines de generacion de slides: tras generar o actualizar graficos y tablas de forma automatica, el arbol filtra que elementos deben revisarse antes de publicar la presentacion.
- Comparacion de revisiones de un `.pptx`: el servidor local compara dos versiones del fichero y el arbol ayuda a priorizar que cambios visuales revisar primero, sin subir los documentos a la nube.
- Automatizacion de oficina en entornos con requisitos de privacidad: al ejecutarse en CPU y en local, encaja en organizaciones que no pueden enviar presentaciones a servicios externos.
- Filtrado previo en flujos de revision con fuentes aprobadas: combinado con una regla que aplaza diapositivas sin fuente aprobada, el arbol mantiene el numero de llamadas bajo control (el autor reporta cuatro llamadas frente a nueve en 128 diapositivas).
- Docencia y demostraciones de arquitecturas ligeras: el arbol es inspeccionable en un editor de texto y sirve para ilustrar como un clasificador minimo puede sustituir a un LLM en decisiones acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es generativo. El autor reporta mediciones propias de latencia y ahorro de tokens:

| Medicion | Resultado |
|---|---|
| 96 llamadas individuales (servidor CPU local en caliente) | 449,4 ms |
| 96 llamadas en un solo lote | 33,8 ms |
| Coincidencia de decisiones individual vs. lote | 96 de 96 |
| Llamadas MCP ahorradas por el batching | 95 |
| Revision de 128 diapositivas en cuatro presentaciones, flujo original | 9 llamadas, 177.946 tokens |
| Revision con regla de fuente aprobada + arbol | 4 llamadas, 88.499 tokens |
| Ahorro de tokens | 89.447 tokens (50,3 %) |

El autor advierte que estas cifras cubren solo comprobaciones locales; el uso de tokens del modelo y el tiempo extremo a extremo de la aplicacion quedaron fuera de esa medicion. En la demo, el ejemplo devuelve un voto de reparacion con soporte de 0,9985 y ambas senales visuales aconsejan esperar, por lo que el siguiente paso es revision.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (ejecucion por lotes), servidor MCP local del proyecto MicroManager, script de ejemplo `python run_example.py` incluido en el ZIP de inicio, y ejecucion directa del JSON en cualquier lenguaje.
- Latencia y throughput reportados: 449,4 ms para 96 llamadas individuales y 33,8 ms para un lote de 96 en servidor CPU local en caliente.
- Requisitos de entorno: Python con `uv` para el arranque rapido (`uvx ... micromanager-pptx --demo`); no requiere cuenta, instalacion de Office ni hardware especial para la muestra.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (arboles de decision tabulares para revision de presentaciones integrados como servidor MCP). Como referencia de categoria generica, un clasificador tabular de este tipo se situa frente a alternativas como:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MicroManager-PPTX | Arbol de 669 bytes (JSON) / 3.882 bytes (ONNX) | No aplica | MIT | Hugging Face + GitHub Releases |
| LLM generico para revision documental | Miles de millones | Decenas de miles de tokens | Variable | Requiere GPU o API |
| Clasificador tabular generico (XGBoost, scikit-learn) | No disponible | No aplica | Variable | Librerias estandar |

La comparativa con LLM genericos no es directa: MicroManager-PPTX no genera texto ni comprende contenido, solo clasifica observaciones numericas previamente extraidas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no procesa contenido de las diapositivas por si mismo.
- Requiere un pipeline visual compatible que produzca las observaciones de entrada; sin esas caracteristicas el arbol no puede puntuar cambios nuevos.
- El modelo no puede autorizar ediciones; solo emite una recomendacion de conservar o revisar.
- Las comprobaciones estructurales de `.pptx` (recuento de objetos, diapositivas ocultas, comparacion de revisiones) se ejecutan de forma independiente al arbol y no deben confundirse con sus predicciones.
- Las mediciones de ahorro de tokens corresponden a un caso concreto (128 diapositivas en cuatro presentaciones) y a una regla adicional de fuente aprobada; no son extrapolables sin validacion.
- Las cifras de latencia se obtuvieron en servidores CPU locales en caliente con observaciones sinteticas; el rendimiento en otros entornos puede variar.
- No se documenta el conjunto de entrenamiento ni el proceso de ajuste, por lo que no es posible evaluar sesgos del clasificador.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- El proyecto se encuentra en versiones preliminares (v0.1.1 en el servidor MCP y v0.2.0rc3 en las grabaciones), por lo que la interfaz y los artefactos pueden cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/MicroManager-PPTX
- Arbol JSON (`Router.json`): https://huggingface.co/tablinum/MicroManager-PPTX/resolve/main/Router.json
- Exportacion ONNX: https://huggingface.co/tablinum/MicroManager-PPTX/resolve/main/MicroManager-PPTX.onnx
- Configuracion y orden de caracteristicas: https://huggingface.co/tablinum/MicroManager-PPTX/blob/main/config.json
- Ejemplo de observacion: https://huggingface.co/tablinum/MicroManager-PPTX/blob/main/example.json
- Resultados en bruto: https://huggingface.co/tablinum/MicroManager-PPTX/blob/main/Results.json
- Sumas de verificacion: https://huggingface.co/tablinum/MicroManager-PPTX/resolve/main/SHA256SUMS
- Demo en vivo: https://chadstthomas-svg.github.io/MicroManager/
- Comprobacion de diapositivas propias: https://chadstthomas-svg.github.io/MicroManager/#check
- Repositorio GitHub del MCP: https://github.com/chadstthomas-svg/MicroManager
- Instalacion y configuracion de clientes: https://github.com/chadstthomas-svg/MicroManager/tree/main/configs
- Grabaciones de comparacion: https://chadstthomas-svg.github.io/MicroManager/watch.html
- Releases del MCP: https://github.com/chadstthomas-svg/MicroManager/releases/latest
- Informe interactivo de ahorro: https://github.com/chadstthomas-svg/MicroManager/releases/download/v0.1.1/MicroManager-savings.html
