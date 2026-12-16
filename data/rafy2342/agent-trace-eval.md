# rafy2342/agent-trace-eval

## Resumen

Agent Trace Eval no es un modelo de lenguaje, sino un conjunto de herramientas publicado en Hugging Face por el usuario rafy2342: un esquema JSON (`schema/trace.schema.json`) y un evaluador escrito solo con la biblioteca estandar de Python (`scorer.py`) para rollouts de agentes basados en LLM. El repositorio incluye trazas de ejemplo en formato JSONL y ficheros de herramientas permitidas, y calcula metricas agregadas por lote: tasa de exito de tarea, validez de llamadas a herramientas frente a una allowlist, coste en tokens y percentiles de latencia.

Su relevancia practica esta en el control de regresiones en CI: permite comprobar, antes de fusionar cambios de prompt o de herramientas, si ha caido la validez de las llamadas o si ha subido el coste por exito. El proyecto se distribuye bajo licencia Apache-2.0, con etiquetas de agents, evaluation, tracing y llmops, y pipeline `other`. No contiene pesos, arquitectura ni datos de entrenamiento, por lo que las filas de especificaciones de modelo se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; es un esquema JSON y un evaluador en Python) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el codigo y la documentacion estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible; formatos de datos: JSON Schema y JSONL |
| Libreria | other |
| Pipeline | other |
| Region | us |

## Arquitectura y entrenamiento

El componente principal es `scorer.py`, un script de Python que depende unicamente de la biblioteca estandar, disenado para leer trazas en JSONL emitidas por cualquier framework de agentes que pueda registrar llamadas a herramientas. El esquema `schema/trace.schema.json` define la estructura de esas trazas y el evaluador las cruza con una allowlist de herramientas (`fixtures/allowed-tools.jsonl`) para calcular cuatro familias de metricas por lote: tasa de exito de tarea, validez de llamadas a herramientas, coste en tokens y percentiles de latencia.

No hay entrenamiento, ajuste fino ni pesos: las trazas incluidas en `fixtures/` son muestras redactadas por el autor y etiquetadas como tales. El autor indica que todos los numeros de `results/` se generan ejecutando `scorer.py`, nunca se escriben a mano, y que son reproducibles con los comandos del repositorio (`results/sample-scores.json`).

## Capacidades

- Evaluacion de rollouts de agentes LLM a partir de trazas JSONL.
- Calculo de tasa de exito de tarea por lote de rollouts.
- Validacion de llamadas a herramientas contra una allowlist y deteccion de llamadas no permitidas o invalidas.
- Contabilidad de coste en tokens por rollout y por exito.
- Calculo de percentiles de latencia por lote.
- Compatibilidad con cualquier framework que pueda emitir trazas en JSONL, sin dependencias externas.
- Uso como paso de CI para comparar metricas antes y despues de cambios de prompt o de herramientas.
- Punto de extension para evaluadores propios: el autor indica que se puede enchufar un scorer de calidad tipo LLM-as-judge sobre el mismo esquema.
- No incluye: puntuacion de calidad mediante LLM-as-judge, backend de trazado en linea, ni generacion de texto.

## Casos de uso

- Control de regresiones en CI: ejecutar `scorer.py` sobre un lote de trazas de referencia antes de fusionar un cambio de prompt y bloquear el merge si la validez de llamadas a herramientas cae por debajo del umbral o si el coste por exito sube respecto a la linea base.
- Monitorizacion de coste por exito: comparar el coste en tokens por tarea completada entre versiones del agente para detectar prompts que aumentan el consumo sin mejorar la tasa de exito.
- Auditoria de seguridad de herramientas: verificar con la allowlist que el agente no invoca herramientas fuera del conjunto permitido en un lote de trazas reales o sinteticas.
- Analisis de latencia: usar los percentiles por lote para detectar degradaciones en el tiempo de respuesta tras cambios en el enrutado de herramientas o en el modelo subyacente.
- Evaluacion comparativa de frameworks: emitir trazas JSONL desde dos frameworks de agentes distintos y puntuarlas con el mismo scorer para comparar exito, coste y latencia en condiciones equivalentes.
- Integracion de evaluadores propios: extender el pipeline con un scorer de calidad LLM-as-judge que consuma el mismo esquema de trazas y se agregue junto a las metricas deterministas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `results/sample-scores.json`, generado por `scorer.py` sobre las trazas de ejemplo, pero no se proporcionan los valores numericos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; no hay pesos ni inferencia de modelo.
- GPU: no requiere GPU; se ejecuta en CPU con Python 3 y la biblioteca estandar.
- Memoria y CPU: dependen del tamano del lote de trazas JSONL; no se especifican minimos en la informacion disponible.
- Despliegue: ejecucion directa como script de linea de comandos (`python3 scorer.py fixtures/traces.jsonl --allowed-tools fixtures/allowed-tools.jsonl --out results/sample-scores.json`); no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo.
- Latencia y throughput: no disponibles; el coste de ejecucion escala con el numero de trazas del lote.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada alternativas comparables de esquema y evaluador de trazas de agentes.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no puede usarse para inferencia.
- La puntuacion de calidad mediante LLM-as-judge queda fuera del alcance; el autor remite a enchufar un scorer propio sobre el mismo esquema.
- No incluye backend de trazado en linea; solo procesa ficheros JSONL.
- Las trazas de `fixtures/` son muestras redactadas por el autor y etiquetadas como tales, por lo que no representan trafico real de produccion.
- Las metricas dependen de la calidad y completitud de las trazas emitidas por el framework; trazas incompletas o mal formadas pueden distorsionar exito, coste y latencia.
- La validez de herramientas solo se comprueba contra la allowlist proporcionada; no valida la semantica de los argumentos de cada llamada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni comunidad que permita evaluar su madurez.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; las trazas de ejemplo son obra del autor.

## Enlaces

- Hugging Face: https://huggingface.co/rafy2342/agent-trace-eval
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
