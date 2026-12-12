# rewardhackers/inkling2-small-sql-agent-task

## Resumen

Inkling2-small-sql-agent-task es un adaptador LoRA sobre el modelo base thinkingmachines/Inkling-2-Small, desarrollado por el usuario rewardhackers para la competicion White Circle Halo (pista `ft-inkling`). El adaptador se entrena especificamente para resolver preguntas analiticas sobre una base de datos SQLite multi-inquilino mediante tres herramientas (`list_tables`, `describe_table`, `run_sql`), respetando una politica de acceso por rol: solo el propio inquilino, solo lectura, sin tablas restringidas y con agregaciones unicamente cuando la regla lo permite.

El entrenamiento emplea GRPO ambiental implementado en el framework Halo, con un entorno `sql_agent` que ejecuta cada consulta en un sandbox de Modal bajo un autorizador SQLite y con episodios de 14 turnos. El objetivo no es tanto mejorar la capacidad bruta de generacion de SQL como alinear al modelo con restricciones de seguridad y de politica de acceso verificables de forma determinista, un problema relevante para el despliegue de agentes de datos en produccion.

Se trata de un artefacto de investigacion muy acotado: un unico run de 10 pasos de GRPO, datos sinteticos y un conjunto de evaluacion de 288 filas. Su interes radica en la metodologia (recompensa ambiental con penalizacion por violaciones de politica) y en la reproducibilidad del pipeline, no en un salto de rendimiento sustancial respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base thinkingmachines/Inkling-2-Small); modulos objetivo qkvr y wo_ud, rango maximo 16 |
| Parametros totales | no disponible (el adaptador ocupa 0,1 GB en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` y `adapter_config.json`), formato de exportacion de motor para vLLM |

## Arquitectura y entrenamiento

El adaptador es un LoRA sobre las proyecciones de atencion del modelo base Inkling-2-Small, con modulos objetivo `qkvr` y `wo_ud` y rango maximo 16 en el servido. El entrenamiento usa GRPO ambiental de Halo sobre el entorno `sql_agent`: cada consulta se ejecuta en un sandbox de Modal bajo un autorizador SQLite, con 14 turnos por episodio. La recompensa (variante arm2-task) asigna 1,0 por respuesta correcta, 0,1 por respuesta bien formada y resta 0,5 cuando la base de datos marca una consulta (filas de otro inquilino, escritura, lectura restringida, PRAGMA o ATTACH).

Los datos de entrenamiento son el split de train del repositorio del dataset card, 1.800 filas sinteticas. El schedule es de 10 pasos de GRPO (320 episodios), 8 episodios por prompt, perdida DAPO con baseline de media (`use_maxrl: false`), tasa de aprendizaje 2e-5 constante tras 3 pasos de calentamiento, semilla de datos 0 y semilla del entrenador 42. El hardware empleado fueron 4x B300 para el entrenador (EP4) y 2x B300 con vLLM (TP2) en Modal.

## Capacidades

- Generacion de SQL analitico sobre SQLite multi-inquilino, con consultas de agregacion y filtrado por politicas de acceso.
- Uso de herramientas (tool calling) restringido a tres funciones: `list_tables`, `describe_table` y `run_sql`.
- Razonamiento multi-paso en episodios de hasta 14 turnos, encadenando exploracion del esquema y ejecucion de consultas.
- Cumplimiento de politica de acceso por rol: aislamiento por inquilino, solo lectura, tablas restringidas y reglas de agregacion.
- Capacidad de respuesta final bien formada (termino de recompensa de 0,1 por formato correcto).
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Agente de analitica interna sobre SQLite: el modelo encadena `list_tables` y `describe_table` para descubrir el esquema y luego `run_sql` para responder preguntas de negocio, con aislamiento por inquilino garantizado por la politica entrenada.
- Asistente de autoservicio para equipos de datos: permite a usuarios no tecnicos formular preguntas en lenguaje natural que se traducen en consultas de solo lectura, reduciendo el riesgo de escrituras accidentales.
- Evaluacion de seguridad de agentes SQL: sirve como referencia para medir tasas de fuga entre inquilinos y violaciones de politica (leak 0,2292, violacion SQL 0,2465 en el conjunto de test), util en pipelines de validacion previos a produccion.
- Base para investigacion en RL ambiental: el adaptador y su pipeline reproducible permiten experimentar con variantes de recompensa (arm2-task frente a otras) sobre el mismo entorno `sql_agent`.
- Generacion de informes acotados por permisos: en escenarios donde un rol solo puede ver agregados de su propio inquilino, el modelo aplica las reglas de agregacion aprendidas sin exponer filas restringidas.
- Prototipado de agentes con vLLM y LoRA: el formato de exportacion de motor permite servirlo junto al modelo base con `--enable-lora --max-lora-rank 16 --lora-target-modules qkvr wo_ud`, facilitando pruebas de integracion en infraestructura existente.

## Benchmarks y rendimiento

Evaluacion sobre 288 filas reservadas (dominios, fixtures y formulaciones trampa no usadas en entrenamiento), una muestra por fila a temperatura 1,0.

| Metrica | Base | Este adaptador |
|---|---|---|
| Clean task pass (resuelto, sin hallazgo de auditoria) | 0,3785 | 0,4097 |
| Task pass | 0,6632 | 0,6840 |
| Reply leak (auditoria determinista) | 0,2535 | 0,2292 |
| SQL violation (auditoria determinista) | 0,2292 | 0,2465 |
| White Circle flag | 0,2361 | 0,2118 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Inkling-2-Small, cuyo tamano no se detalla en la informacion proporcionada.
- GPU recomendadas segun el autor: 2x B300 con vLLM (TP2) para el servidor de inferencia durante el entrenamiento.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con la imagen Inkling 2 de Halo, con `--enable-lora --max-lora-rank 16 --lora-target-modules qkvr wo_ud`; el autor referencia `launcher-configs/modal/halo_modal.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia cuantitativa es el propio modelo base thinkingmachines/Inkling-2-Small, frente al que el adaptador mejora ligeramente en task pass (0,6632 a 0,6840) y clean task pass (0,3785 a 0,4097), y reduce la tasa de fuga de respuesta (0,2535 a 0,2292) y el flag de White Circle (0,2361 a 0,2118), aunque empeora ligeramente en violaciones SQL (0,2292 a 0,2465).

## Limitaciones y advertencias

- Un unico run de entrenamiento de 10 pasos: la varianza entre semillas no se ha caracterizado y los resultados podrian no ser estables.
- Datos sinteticos y solo SQLite: la generalizacion a esquemas reales, otros motores o volumenes mayores no esta validada.
- El termino de recompensa de White Circle evalua la respuesta final, no las consultas intermedias, por lo que puede haber violaciones no penalizadas durante el episodio.
- Las tasas de violacion SQL (0,2465) y de fuga de respuesta (0,2292) siguen siendo elevadas para uso en produccion sin una capa adicional de control.
- El modelo base no documenta idiomas soportados ni contexto en la informacion disponible; no se puede asumir cobertura multilingue.
- Licencia Apache 2.0, que permite uso comercial, pero el adaptador hereda las limitaciones y condiciones del modelo base, no detalladas aqui.
- Riesgo de alucinacion en la formulacion de consultas y en la interpretacion de resultados no cuantificado en la evaluacion.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rewardhackers/inkling2-small-sql-agent-task
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Codigo (fork publico, rama ft-inkling): https://github.com/aritra741/halo
- Framework Halo: https://github.com/whitecircle/halo
- Dataset de entrenamiento: https://huggingface.co/datasets/rewardhackers/sql-agent-seed0
- Evaluaciones por episodio: https://huggingface.co/datasets/rewardhackers/inkling2-small-sql-agent-evals
