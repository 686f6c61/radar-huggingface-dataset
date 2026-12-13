# yrpark/openvtla-gear_assembly-dagger_sel_sense_nodrop_dense-ft5k

## Resumen

`openvtla_gear_assembly_dagger_sel_sense_nodrop_dense` (checkpoint ft5k) es un modelo de politica visomotora y tactil para robotica de manipulacion, desarrollado por el usuario yrpark y publicado bajo el ecosistema openpi / pi0.5 con la libreria openvitac. Resuelve la tarea concreta de ensamblaje de engranajes (gear assembly) a partir de demostraciones recogidas con DAgger, combinando tres modalidades sensoriales: camara superior (top), camara de pinza (gripper) y sensor tactil.

La arquitectura es una mezcla de expertos (MoE) por sentido, con enrutamiento denso: top_k=3, de modo que la accion final se compone de los tres expertos ponderados por la softmax del router, sin dropout de sentidos. Se trata de un fine-tuning del checkpoint top-2 `yrpark/openvtla-gear_assembly-dagger_sel_sense_nodrop-ftbest` (su iteracion 4999) durante 5000 pasos adicionales con un LR coseno reiniciado (2.5e-5 a 2.5e-6) y 200 pasos de warmup, manteniendo los mismos datos y pesos de perdida.

Es relevante porque documenta una linea de investigacion abierta sobre fusion multimodal por sentido en politicas de imitacion tactil, con artefactos de entrenamiento completos (parametros, estadisticas de normalizacion, estado del optimizador, log de entrenamiento y analisis de contribucion por sentido), aunque la evaluacion en simulador esta pendiente segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE por sentido (top camera, gripper camera, touch) con enrutamiento denso top_k=3; base openpi / pi0.5 |
| Parametros totales | no disponible |
| Parametros activos | los tres expertos se activan en cada paso (top_k=3, ponderacion softmax); recuento exacto no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no de lenguaje) |
| Licencia | other (terminos no detallados en la model card) |
| Formato de pesos | no disponible (repo de 9.7 GB con directorio `4999/` que incluye params, norm stats y train_state) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de politica visomotora pi0.5 del stack openpi, adaptado con openvitac para incorporar entrada tactil. La innovacion central es un MoE por sentido: cada modalidad (camara superior, camara de pinza, tactil) alimenta un experto, y un router produce pesos softmax que combinan las salidas. En este checkpoint el enrutamiento es denso (top_k=3), por lo que la accion usa los tres expertos en cada inferencia, a diferencia de la variante top-2 de la que parte. No se aplica sense dropout, lo que obliga al modelo a explotar siempre las tres vias sensoriales.

El entrenamiento parte del checkpoint `4999/` del modelo top-2 `yrpark/openvtla-gear_assembly-dagger_sel_sense_nodrop-ftbest` y continua 5000 pasos con top_k=3, LR coseno 2.5e-5 a 2.5e-6 y warmup de 200 pasos, con los mismos datos (demostraciones DAgger de ensamblaje de engranajes) y pesos de perdida. El repo incluye `train_log.txt`, estadisticas de normalizacion, estado del optimizador y un directorio `contribution/` con el resultado de `scripts/sense_contribution.py` sobre frames de entrenamiento. La evaluacion en simulador figura como pendiente.

## Capacidades

- Generacion de acciones de manipulacion robotica para la tarea de ensamblaje de engranajes.
- Fusion multimodal de tres sentidos: vision superior, vision de pinza y tacto.
- Enrutamiento denso top_k=3 con ponderacion softmax por sentido, lo que permite inspeccionar la contribucion relativa de cada modalidad.
- Aprendizaje por imitacion a partir de datos DAgger (correcciones humanas sobre rollouts del propio modelo).
- Analisis de contribucion por sentido incluido en el repo (`contribution/`).
- No se documentan capacidades de lenguaje, tool calling, agentes, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Ensamblaje de engranajes en linea de montaje: el modelo genera acciones de pinza a partir de las tres entradas sensoriales, adecuado porque fue entrenado especificamente con datos DAgger de esa tarea.
- Investigacion en fusion multimodal tactil: el directorio `contribution/` permite analizar cuanto aporta cada sentido a la accion, util para estudiar el diseno de MoE por modalidad.
- Comparativa de estrategias de enrutamiento: al ser un fine-tuning del modelo top-2 con top_k=3, sirve para aislar el efecto del enrutamiento denso frente al disperso en igualdad de datos.
- Base para fine-tuning en tareas de insercion con tolerancias ajustadas: la combinacion de vision de pinza y tacto es el escenario tipico de ensamblaje con contacto.
- Reproduccion de experimentos en el stack openpi/openvitac: los artefactos de entrenamiento (log, norm stats, optimizer state) permiten reanudar o auditar el proceso.
- Evaluacion de robustez ante perdida de sentidos: al no usar sense dropout, permite medir el comportamiento del modelo cuando falta una modalidad en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 9.7 GB e incluye pesos, estadisticas de normalizacion y estado del optimizador, por lo que el tamano de los pesos puros es menor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del recuento de parametros, que no se detalla.
- Opciones de despliegue: el modelo se enmarca en openpi / openvitac (repositorio `YuriPark0123/tactile_base`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a una politica de accion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enrutamiento | Licencia | Estado |
|---|---|---|---|---|---|
| Este modelo (ft5k) | no disponible | no disponible | MoE por sentido, top_k=3 denso | other | Publicado, evaluacion pendiente |
| `yrpark/openvtla-gear_assembly-dagger_sel_sense_nodrop-ftbest` | no disponible | no disponible | MoE por sentido, top_k=2 | other | Checkpoint base del fine-tuning |
| Otros modelos openpi / pi0.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia de evaluacion: la model card declara la evaluacion en simulador como pendiente, por lo que no hay evidencia publicada de exito en la tarea.
- Especificidad de dominio: entrenado para ensamblaje de engranajes con una configuracion sensorial concreta; no es un modelo general.
- Sin sense dropout: el modelo asume que las tres modalidades estan presentes; su comportamiento con entradas faltantes o ruidosas no esta caracterizado.
- Licencia "other": los terminos no se detallan en la model card, por lo que el uso comercial requiere consultar al autor antes de cualquier despliegue en produccion.
- Riesgo de sobreajuste a la distribucion DAgger: al continuar el entrenamiento sobre los mismos datos, la generalizacion a nuevas posiciones u objetos no esta verificada.
- Sin datos de sesgos, idiomas ni alucinacion aplicables: al ser una politica de accion, los riesgos relevantes son de seguridad fisica en el robot, no de contenido generado.
- Recuento de parametros, contexto y formatos de pesos no documentados, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_sel_sense_nodrop_dense-ft5k
- Modelo base (top-2): https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_sel_sense_nodrop-ftbest
- Repositorio de codigo referenciado: https://github.com/YuriPark0123/tactile_base (commit e7ef530, documentacion en `docs/moe.md`)
