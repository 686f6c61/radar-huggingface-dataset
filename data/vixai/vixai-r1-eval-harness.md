# Vixai/Vixai-R1-Eval-Harness

## Resumen

Vixai-R1-Eval-Harness es un repositorio de configuracion y codigo de evaluacion publicado por Vixai, no un modelo de lenguaje en si mismo. Su proposito es proporcionar una configuracion reproducible de evaluacion (muestreo, semilla y presupuesto de tokens) junto con un runner ligero (`run_eval.py`) que calcula metricas pass@1 y percentiles de latencia (p50, p95) contra endpoints compatibles con la API de OpenAI.

El repositorio esta disenado para evaluar dos artefactos del mismo autor: `Vixai/vixai-reasoning-smoke` y `Vixai/vixai-toolcall-checks`. Al tratarse de un harness de evaluacion, no contiene pesos, arquitectura ni capacidades generativas propias; su relevancia radica en estandarizar la medicion de modelos de razonamiento y tool calling de forma reproducible.

La licencia es Apache 2.0 y el repositorio tiene un uso muy limitado en el momento de la consulta (0 descargas, 1 like), lo que sugiere un proyecto incipiente o de uso interno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (harness de evaluacion, no es un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no contiene pesos; incluye `eval_config.json` y `run_eval.py`) |

## Arquitectura y entrenamiento

No aplica: Vixai-R1-Eval-Harness no es un modelo entrenado, sino un conjunto de herramientas de evaluacion. El repositorio contiene dos ficheros principales: `eval_config.json`, que define los ajustes canonicos de muestreo, semilla y presupuesto de tokens, y `run_eval.py`, un evaluador minimo para endpoints compatibles con OpenAI que soporta pass@1 y percentiles de latencia (p50 y p95).

No se dispone de informacion sobre datos de entrenamiento, tecnicas de optimizacion ni innovaciones algoritmicas, ya que el artefacto no implica entrenamiento alguno. Su funcion es servir de infraestructura de medicion para los modelos referenciados `Vixai/vixai-reasoning-smoke` y `Vixai/vixai-toolcall-checks`.

## Capacidades

- Ejecucion de evaluaciones reproducibles contra endpoints compatibles con la API de OpenAI.
- Calculo de la metrica pass@1 sobre conjuntos de tareas de razonamiento y tool calling.
- Medicion de latencia con percentiles p50 y p95.
- Configuracion canonica de muestreo, semilla y presupuesto de tokens mediante `eval_config.json`.
- No incluye generacion de texto, vision, audio ni otras capacidades de modelo.
- No soporta tool calling ni agentes por si mismo; evalua modelos que si lo hacen.

## Casos de uso

- Evaluacion reproducible de modelos de razonamiento: el harness fija semilla y parametros de muestreo en `eval_config.json` para que los resultados de pass@1 sean comparables entre ejecuciones y entre modelos como `Vixai/vixai-reasoning-smoke`.
- Validacion de tool calling en CI: `run_eval.py` puede invocarse en pipelines de integracion continua contra un endpoint compatible con OpenAI para detectar regresiones en `Vixai/vixai-toolcall-checks` antes de desplegar.
- Monitorizacion de latencia en produccion: los percentiles p50 y p95 permiten establecer umbrales de rendimiento y alertar cuando un endpoint supera el presupuesto de latencia acordado.
- Comparativa de proveedores o despliegues: al ser compatible con la API de OpenAI, el mismo harness puede apuntar a distintos backends (vLLM, TGI, servidores propios) y comparar pass@1 y latencia bajo condiciones identicas.
- Auditoria de presupuesto de tokens: la configuracion de token budget permite medir el impacto del limite de generacion en la precision de las respuestas, util para ajustar costes en inferencia.
- Reproduccion de resultados en investigacion: investigadores que necesiten replicar cifras de pass@1 de los modelos Vixai pueden reutilizar la configuracion canonica sin reimplementar el pipeline de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio es el propio harness de evaluacion, no un modelo con metricas propias.

## Requisitos de hardware

- No requiere GPU: es un script Python ligero que realiza peticiones HTTP a un endpoint compatible con OpenAI.
- El hardware necesario depende del modelo evaluado, no del harness.
- Puede ejecutarse en cualquier maquina con Python y conectividad de red al endpoint objetivo.
- No se especifican dependencias ni version de Python en la informacion disponible.
- Latencia y throughput medidos corresponden al endpoint evaluado (p50 y p95), no al harness.
- Opciones de despliegue del harness: ejecucion directa como script Python; el endpoint evaluado puede servirse con vLLM, TGI, Ollama u otro servidor compatible con OpenAI.

## Comparativa con modelos similares

| Herramienta | Tipo | Metricas | Licencia | Compatibilidad |
|---|---|---|---|---|
| Vixai-R1-Eval-Harness | Harness de evaluacion | pass@1, p50, p95 | Apache 2.0 | API OpenAI |
| lm-evaluation-harness (EleutherAI) | Harness de evaluacion | Multiples (MMLU, GSM8K, etc.) | MIT | Multiples backends |
| OpenAI Evals | Framework de evaluacion | Personalizables | MIT | API OpenAI |
| lighteval (Hugging Face) | Harness de evaluacion | Multiples | Apache 2.0 | Multiples backends |

Vixai-R1-Eval-Harness es mas minimalista que las alternativas: se centra en pass@1 y latencia para dos modelos concretos, mientras que lm-evaluation-harness y lighteval cubren decenas de benchmarks y backends. No se dispone de datos de rendimiento comparativo del harness.

## Limitaciones y advertencias

- No es un modelo: no debe esperarse generacion de texto ni capacidades cognitivas del repositorio.
- Documentacion muy escasa: la model card solo describe dos ficheros y no detalla dependencias, formato de los datasets de evaluacion ni esquema de salida.
- Sin datos de benchmarks propios ni de los modelos que evalua en la informacion disponible.
- Uso muy limitado (0 descargas, 1 like) y fecha de creacion futura (diciembre de 2026), lo que sugiere un proyecto experimental o de nicho.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de tests y documentacion incrementa el riesgo en produccion.
- Depende de un endpoint compatible con OpenAI; no incluye servidor de inferencia.
- No se especifican idiomas ni cobertura multilingue de los conjuntos de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/Vixai/Vixai-R1-Eval-Harness
- Modelo evaluado (referenciado): `Vixai/vixai-reasoning-smoke` (sin URL directa en la informacion disponible)
- Modelo evaluado (referenciado): `Vixai/vixai-toolcall-checks` (sin URL directa en la informacion disponible)
