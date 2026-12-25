# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r12

## Resumen

`salad-chaski-frontier-9b-op1-r12` es un repositorio de la organizacion SZLHOLDINGS presentado como un modelo de generacion de texto afinado a partir de Qwen/Qwen3.5-9B, dentro de un programa interno denominado "frontier" y con etiquetas de gobernanza del denominado estate SZL. Sin embargo, la propia model card y la auditoria del repositorio (fechada el 2026-12-06) indican que no contiene archivos de pesos: es un placeholder de solo documentacion.

El repositorio ocupa 0,0 GB, tiene 12 archivos segun la auditoria declarada, 0 descargas y 0 "likes", y su model card advierte explicitamente de que `from_pretrained` fallara porque faltan los ficheros de pesos. Se trata, por tanto, de un artefacto de linaje o de auditoria interna, no de un modelo desplegable.

Su relevancia practica para desarrolladores e investigadores es limitada: sirve como documentacion de una linea de experimentos ("rung ladder") cuya variante operativa incumbente en el momento de la auditoria era otro repositorio hermano, `SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25`. No hay informacion publicada sobre datos de entrenamiento, benchmarks ni evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base declarado: Qwen/Qwen3.5-9B; arquitectura interna del base no detallada en la ficha) |
| Parametros totales | no disponible (el nombre sugiere 9B, no confirmado en la ficha) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ninguno publicado (repositorio sin archivos de pesos; solo documentacion y configuracion) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo afinado ni del base. El unico dato estructural es la declaracion de `base_model: Qwen/Qwen3.5-9B` y el pipeline `text-generation`, lo que situa el artefacto en la categoria de modelos de lenguaje de aproximadamente 9.000 millones de parametros, presumiblemente de tipo transformer decoder-only, aunque la ficha no lo confirma.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF o DPO. La unica referencia metodologica es la etiqueta "abstention-aware frontier program" asociada a la linea `salad-chaski-frontier-9b-op1`, que sugiere un enfoque orientado a la abstencion (no responder cuando el modelo no sabe), pero sin ningun detalle tecnico verificable. No hay innovaciones tecnicas documentadas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto: capacidad declarada por el pipeline `text-generation`, aunque no verificable al no existir pesos.
- Razonamiento y codigo: no disponible (no documentado en la ficha).
- Matematicas: no disponible.
- Vision: no disponible; el pipeline declarado es exclusivamente de texto.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas figura como no disponible.
- Capacidades especiales: la ficha menciona un programa "abstention-aware", es decir, orientado a que el modelo se abstenga de responder en lugar de alucinar, pero no se aporta evidencia ni evaluacion al respecto.

## Casos de uso

- Auditoria y trazabilidad de linaje de modelos: el repositorio funciona como registro documental de una variante concreta ("r12") de una linea de experimentos, util para reconstruir el historial de iteraciones de un equipo interno.
- Referencia de gobernanza de artefactos: las etiquetas `szl-audit:2026-12-21` y `szl-kind:card-only` permiten a un sistema de catalogo distinguir automaticamente entre repositorios con pesos servibles y placeholders documentales.
- Plantilla de model card: el texto puede reutilizarse como ejemplo de ficha que declara explicitamente la ausencia de pesos y evita que terceros intenten desplegar un artefacto inexistente.
- Control de calidad en pipelines de descubrimiento de modelos: un script que recorra Hugging Face puede usar el tamano del repositorio (0,0 GB) y la etiqueta `card-only` para filtrar candidatos antes de intentar descargar pesos.
- Documentacion de politicas internas: la seccion de gobernanza enlaza a un indice del estate y a un repositorio de codigo fuente, lo que sirve como ejemplo de como vincular un artefacto de modelo con su sistema de registro.
- Formacion interna: como caso de estudio sobre por que un repositorio con licencia Apache 2.0 y nombre de modelo no es, por si mismo, un modelo utilizable.

No se recomienda ningun caso de uso de inferencia en produccion, ya que no existen pesos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tablas de MMLU, HumanEval, GSM8K ni ninguna otra metrica, y no hay evaluaciones independientes asociadas al repositorio (0 descargas, 0 "likes"). Las referencias a "eval verdicts" remiten a recibos internos del denominado programa ouroboros, no accesibles ni citados con cifras en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no haber pesos, no procede calculo alguno. A titulo orientativo para un modelo denso de ~9B en el rango de Qwen, serian necesarios del orden de 18-20 GB en FP16 o 5-6 GB en cuantizacion de 4 bits, pero estos valores son estimaciones genericas y no estan respaldados por la ficha.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no verificable sin pesos; en teoria un modelo de ~9B cabria en GPUs de 24 GB (RTX 3090/4090) en cuantizacion de 4-8 bits, pero no hay confirmacion.
- Opciones de despliegue: no disponible. `from_pretrained` fallara segun la propia model card; no hay ficheros GGUF, safetensors ni configuracion de inferencia publicada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Pesos publicados | Estado |
|---|---|---|---|---|---|
| SZLHOLDINGS/salad-chaski-frontier-9b-op1-r12 | no disponible (~9B por nombre) | no disponible | apache-2.0 | No | Placeholder documental |
| SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25 | no disponible | no disponible | no disponible | No indicado en la ficha | Variante incumbente segun auditoria |
| Qwen/Qwen3.5-9B | no disponible en la ficha | no disponible | no disponible en la ficha | Si (repositorio base referenciado) | Modelo base declarado |

La comparativa significativa es con el propio modelo base: este repositorio no aporta artefactos descargables, por lo que cualquier evaluacion practica deberia dirigirse a Qwen/Qwen3.5-9B o a la variante incumbente del estate. No se dispone de datos de rendimiento de ninguna de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: cualquier intento de carga con `from_pretrained` fallara. No es un error de instalacion.
- Es un placeholder de solo documentacion (`szl-kind:card-only`); no debe citarse como modelo ejecutable.
- Ausencia total de datos de entrenamiento, evaluacion y benchmarks: no hay forma de verificar sus capacidades declaradas.
- La afirmacion de ser "abstention-aware" no esta respaldada por ninguna metrica publicada.
- La licencia Apache 2.0 se declara en la ficha, pero al no existir pesos, su aplicabilidad practica a un artefacto inexistente es cuestionable; para uso comercial habria que atenerse a la licencia del modelo base Qwen/Qwen3.5-9B, no detallada aqui.
- Riesgo de confusion en buscadores y catalogos: el nombre y las etiquetas pueden hacer que herramientas automaticas lo traten como un modelo servible.
- Los enlaces de gobernanza apuntan a recursos internos del estate (dataset commander-bridge, organizacion de GitHub) cuya disponibilidad publica no esta garantizada.
- No hay informacion sobre sesgos, idiomas efectivamente soportados ni limites de contexto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r12
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante incumbente citada en la auditoria: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Codigo fuente de la organizacion: https://github.com/szl-holdings
