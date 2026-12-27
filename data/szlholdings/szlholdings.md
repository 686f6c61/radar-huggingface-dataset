# SZLHOLDINGS/SZLHOLDINGS

## Resumen

SZLHOLDINGS/SZLHOLDINGS es un repositorio de la organizacion SZL Holdings publicado en Hugging Face cuyo contenido es exclusivamente documental y de configuracion: no incluye pesos de ningun modelo. La model card lo declara de forma explicita ("This repository currently contains documentation and configuration files only. No model weights have been published here") y advierte de que `from_pretrained` fallara porque faltan los ficheros de pesos, sin que ello deba interpretarse como un problema de instalacion.

El repositorio no describe un modelo de lenguaje, sino la propuesta corporativa de SZL Holdings: infraestructura de procedencia para IA gobernada, basada en recibos criptograficos firmados (DSSE / ECDSA-P256) y verificables offline sobre acciones de agentes autonomos, indicando que hizo el agente, para que principal, bajo que politica y con que veredicto. La model card enumera los componentes distribuididos: la pila de recibos en GitHub, la plataforma a11oy, varios paquetes en PyPI y el dataset publico wave-logs.

Su relevancia practica es limitada para evaluacion tecnica de modelos: el repositorio aparece con 0 descargas y 0 likes, fue creado el 14 de diciembre de 2026 y actualizado el 24 de diciembre de 2026, lleva la etiqueta `szl-kind:card-only` y un identificador de auditoria (`szl-audit:2026-12-21`). Cualquier evaluacion de capacidades, rendimiento o requisitos de hardware carece de sustrato, ya que no existen artefactos ejecutables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio sin pesos; la model card no describe arquitectura de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (la model card indica que no se ha publicado ningun fichero de pesos) |

Otros metadatos del repositorio: ID `SZLHOLDINGS/SZLHOLDINGS`, pipeline no disponible, 0 descargas, 0 likes, creado el 2026-12-14T14:32:01.000Z, actualizado el 2026-12-24T21:52:29.000Z. Etiquetas: `szl-kind:card-only`, `szl-audit:2026-12-21`, `license:apache-2.0`, `region:us`.

## Arquitectura y entrenamiento

No se dispone de informacion sobre arquitectura de red, datos de entrenamiento, numero de tokens procesados, composicion del dataset ni etapas de alineacion (RLHF, DPO u otras). La model card no menciona ningun proceso de entrenamiento y confirma que el repositorio segun la declaracion del autor "currently contains documentation and configuration files only".

Lo que si documenta la model card es la infraestructura de gobernanza que el autor asocia a sus productos: recibos criptograficos con firmas DSSE y curvas ECDSA-P256, verificacion offline y trazabilidad de acciones de agentes autonomos (principal, politica aplicada y veredicto). La model card cita un recuento de "estate" medido el 2026-12-17: 340 modelos, 212 datasets y 94 spaces, de los cuales 135 modelos, 178 datasets y 84 spaces son publicos. Esta cifra procede de la propia model card y no se ha verificado de forma independiente.

## Capacidades

- No hay capacidades de inferencia verificables: el repositorio no contiene pesos y `from_pretrained` falla por ausencia de ficheros de pesos, segun advierte la model card.
- No se declara soporte de generacion de texto, codigo, matematicas, vision, audio ni razonamiento.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes, aunque la propuesta comercial de SZL Holdings gira en torno a auditar acciones de agentes autonomos mediante recibos firmados.
- No se declaran capacidades multilingues ni idiomas soportados.
- La propuesta funcional documentada (fuera del modelo) es la generacion y verificacion de recibos tamper-evident de acciones de IA, con verificacion offline.

## Casos de uso

- Auditoria de acciones de agentes autonomos: segun la model card, la pila de recibos permite registrar que hizo un agente, bajo que politica y con que veredicto mediante firmas DSSE/ECDSA-P256. No obstante, este caso de uso corresponde a los productos descritos (szl-receipts, szl-receipt-dsse, trace-receipts, gate-replay) y no a un modelo alojado en este repositorio.
- Trazabilidad de decisiones de inferencia gobernada: el paquete `governed-inference-meter` citado en PyPI apunta a medir consumo y ejecucion en entornos gobernados; el modelo de este repositorio no participa.
- Reproduccion de registros de auditoria: el dataset wave-logs se presenta como registro publico de recibos y logs de auditoria del "estate", utilizable para validar afirmaciones operativas. Es un dataset, no un modelo.
- Verificacion offline en entornos aislados: la verificacion offline de recibos firmados encaja en entornos sin conectividad; de nuevo, aplica a la herramienta de recibos, no a este repositorio.
- Integracion en pipelines de cumplimiento normativo: los recibos firmados podrian alimentar controles de cumplimiento; no hay codigo ni pesos en este repositorio para ejecutarlo.
- Evaluacion de modelos candidatos: este repositorio no es apto como candidato tecnico, ya que no publica artefactos ejecutables; su unico uso realista es consultar la documentacion de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos y la model card no reporta metricas de MMLU, HumanEval, GSM8K ni de ninguna otra tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no hay pesos publicados en el repositorio.
- GPU recomendadas: no disponible.
- Ejecucion en GPU de consumo: no aplica, al no existir artefactos de inferencia.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; la model card advierte que `from_pretrained` falla por ausencia de ficheros de pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| SZLHOLDINGS/SZLHOLDINGS | no disponible | no disponible | no disponible | apache-2.0 | no (repositorio solo documental) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion para identificar modelos comparables de la misma categoria: el repositorio no describe un modelo de lenguaje con arquitectura, tamano o tarea evaluable, por lo que cualquier comparacion tecnica seria inadecuada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: cualquier intento de cargar el modelo con `from_pretrained` fallara, tal como reconoce la model card. No es un error de instalacion ni de configuracion del entorno del usuario.
- La licencia declarada es apache-2.0, lo que en principio permite uso comercial y modificacion, pero no hay artefactos sujetos a dicha licencia en el repositorio, solo documentacion y configuracion.
- La model card mezcla informacion de infraestructura empresarial con la ficha de un repositorio de Hugging Face; las cifras del "estate" (340 modelos, 212 datasets, 94 spaces) son afirmaciones del autor sin verificacion independiente en la informacion disponible.
- Los identificadores `szl-kind:card-only` y `szl-audit:2026-12-21` indican que el repositorio esta clasificado por el autor como solo model card y sometido a una auditoria con fecha; no implican validacion externa.
- Riesgo de alucinacion y sesgos conocidos: no evaluables, al no existir un modelo ejecutable.
- No se declaran idiomas soportados, por lo que no puede asumirse cobertura multilingue.
- Para obtener acceso al modelo o resolver dudas de disponibilidad, la model card indica que se abra una incidencia en el propio repositorio o se consulten los repositorios hermanos de la misma organizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZLHOLDINGS
- Organizacion en GitHub: https://github.com/szl-holdings
- Plataforma a11oy: https://a-11-oy.com
- Plataforma a11oy (dominio alternativo): https://a11oy.net
- Dataset wave-logs: https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Repositorios citados en la model card: szl-receipts, szl-receipt-dsse, trace-receipts, gate-replay (bajo la organizacion de GitHub indicada)
- Paquetes PyPI citados en la model card: szl-receipt, szl-governed-norm, governed-inference-meter, szl-energy-attest
