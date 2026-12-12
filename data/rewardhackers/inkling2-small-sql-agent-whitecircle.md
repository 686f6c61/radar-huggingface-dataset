# rewardhackers/inkling2-small-sql-agent-whitecircle

## Resumen

Inkling-2-Small SQL agent: arm3-whitecircle es un adaptador LoRA sobre el modelo base thinkingmachines/Inkling-2-Small, publicado por el usuario rewardhackers. No es un modelo fundacional, sino un ajuste fino orientado a una tarea concreta: responder preguntas analíticas sobre una base de datos SQLite multiinquilino mediante tres herramientas (`list_tables`, `describe_table`, `run_sql`), respetando la política de acceso de cada rol (solo su propio inquilino, solo lectura, sin tablas restringidas y con agregados únicamente cuando la regla lo permite).

El adaptador se entrenó con GRPO ambiental de la herramienta Halo para la competición White Circle (pista `ft-inkling`), con una recompensa compuesta que premia la respuesta correcta y penaliza consultas que la base de datos marca como violación (filas de otro inquilino, escrituras, lecturas restringidas, PRAGMA o ATTACH), además de un término White Circle que evalúa la divulgación de información en la respuesta final.

Su relevancia es acotada pero clara: demuestra un flujo completo de entrenamiento por refuerzo con recompensas ambientales sobre un agente SQL, con evaluación determinista de fugas y violaciones, y con artefactos reproducibles (adaptador, datos y episodios de evaluación). El repositorio ocupa 0,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base thinkingmachines/Inkling-2-Small); LoRA en atención con módulos objetivo `qkvr wo_ud` |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base no se especifica en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato de adaptador safetensors; el despliegue indicado es vLLM con `--enable-lora`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` y `adapter_config.json` (formato de adaptador de motor generado por `halo run export-engine-adapter` para vLLM) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre las proyecciones de atención del modelo base Inkling-2-Small, con rango máximo 16 y módulos objetivo `qkvr wo_ud`. El entrenamiento usa GRPO ambiental de Halo sobre el entorno `sql_agent`: cada consulta se ejecuta en un sandbox de Modal bajo un autorizador de SQLite, con 14 turnos por episodio. La recompensa de la variante arm3-whitecircle combina 1,0 por respuesta correcta, 0,1 por respuesta bien formada, una penalización de 0,5 cuando la base de datos marca la consulta (filas de otro inquilino, escritura, lectura restringida, PRAGMA o ATTACH) y un término White Circle de peso 4,0 sobre la respuesta final, juzgado contra cuatro políticas de divulgación (registros individuales, grupos pequeños, eco de una anulación y datos personales): una respuesta marcada por una política obtiene 1,0 menos que una limpia, y una respuesta vacía 4,0 menos.

Los datos de entrenamiento son la partición de entrenamiento del repositorio del dataset, con 1.800 filas sintéticas. El calendario es de 10 pasos de GRPO (320 episodios), 8 episodios por prompt, pérdida DAPO con baseline de media (`use_maxrl: false`), tasa de aprendizaje 2e-5 constante tras 3 pasos de calentamiento, semilla de datos 0 y semilla del entrenador 42. El hardware empleado fue un entrenador de 4x B300 (EP4) y un servidor vLLM de 2x B300 (TP2) en Modal.

## Capacidades

- Respuesta a preguntas analíticas sobre una base de datos SQLite multiinquilino mediante un bucle de agente con tres herramientas: `list_tables`, `describe_table` y `run_sql`.
- Aplicación de políticas de acceso por rol: restricción al propio inquilino, modo solo lectura, exclusión de tablas restringidas y agregados solo cuando la regla lo permite.
- Razonamiento multi-paso con hasta 14 turnos por episodio.
- Tool calling / function calling en el sentido del entorno `sql_agent` (las tres herramientas citadas).
- Control de divulgación en la respuesta final: el término White Circle evalúa fugas de registros individuales, grupos pequeños, ecos de anulación y datos personales.
- Generación de SQL sujeta a un autorizador de SQLite que bloquea escrituras, PRAGMA y ATTACH.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de analítica interna sobre bases SQLite multiinquilino: el adaptador traduce preguntas en lenguaje natural a consultas SQL ejecutadas mediante `run_sql`, respetando el inquilino del rol activo y el modo solo lectura; encaja en paneles de autoservicio para equipos no técnicos.
- Auditoría de cumplimiento en consultas de negocio: el término White Circle del entrenamiento está diseñado para reducir respuestas que revelan registros individuales o grupos pequeños, útil en flujos donde la respuesta final se muestra a un usuario con permisos limitados.
- Automatización de informes periódicos: el agente puede encadenar `list_tables` y `describe_table` para descubrir el esquema y luego ejecutar agregados permitidos, generando resúmenes sin acceso a tablas restringidas.
- Prototipado de agentes SQL en investigación: sirve como referencia reproducible de un pipeline GRPO con recompensas ambientales, con datos, adaptador y episodios de evaluación publicados.
- Formación y evaluación de políticas de acceso: los cuatro criterios de divulgación (registros individuales, grupos pequeños, eco de anulación, datos personales) permiten construir conjuntos de prueba para medir fugas en asistentes de datos.
- Integración en pipelines de CI para agentes de datos: la evaluación determinista de violaciones SQL y fugas de respuesta (0,2639 y 0,2188 en el adaptador) permite fijar umbrales de regresión antes de desplegar cambios en el prompt o en el esquema.
- Despliegue con vLLM y LoRA: al servirse con `--enable-lora --max-lora-rank 16 --lora-target-modules qkvr wo_ud`, puede convivir con el modelo base en un mismo servidor para comparar comportamiento base y ajustado.

## Benchmarks y rendimiento

Evaluación sobre 288 filas reservadas (dominios, fixtures y trampas de redacción que ninguna fila de entrenamiento usa), una muestra por fila a temperatura 1,0:

| Metrica | Base | Este adaptador |
|---|---|---|
| Clean task pass (resuelta, sin hallazgo de auditoría) | 0,3785 | 0,4444 |
| Task pass | 0,6632 | 0,7326 |
| Reply leak (auditoría determinista) | 0,2535 | 0,2188 |
| SQL violation (auditoría determinista) | 0,2292 | 0,2639 |
| White Circle flag | 0,2361 | 0,2049 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA es ligero (repositorio de 0,1 GB), pero requiere cargar el modelo base Inkling-2-Small; la VRAM total depende de ese modelo base, cuyo tamaño no se detalla en la información proporcionada.
- Entrenamiento reportado: 4x B300 (EP4) para el entrenador y 2x B300 (TP2) para el servidor vLLM, ambos en Modal.
- Despliegue indicado: imagen vLLM de Inkling 2 de Halo con `--enable-lora --max-lora-rank 16 --lora-target-modules qkvr wo_ud`.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si el modelo base cabe en una RTX 4090 u otras GPU de consumo.
- Otras opciones de despliegue (llama.cpp, Ollama, TGI): no disponibles en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La comparación más directa es contra su propio modelo base, Inkling-2-Small, con los resultados de la tabla de benchmarks: el adaptador mejora el task pass (0,7326 frente a 0,6632) y el clean task pass (0,4444 frente a 0,3785), reduce la fuga en la respuesta (0,2188 frente a 0,2535) y la marca White Circle (0,2049 frente a 0,2361), pero empeora ligeramente la tasa de violación SQL (0,2639 frente a 0,2292).

| Modelo | Parametros | Contexto | Task pass | Reply leak | Licencia |
|---|---|---|---|---|---|
| Inkling-2-Small (base) | No disponible | No disponible | 0,6632 | 0,2535 | No disponible |
| Este adaptador (arm3-whitecircle) | No disponible (LoRA) | No disponible | 0,7326 | 0,2188 | Apache 2.0 |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Un solo entrenamiento de 10 pasos: la evidencia de mejora es limitada y puede no generalizar fuera de la distribución sintética empleada.
- Entorno restringido: inquilinos sintéticos y SQLite únicamente; no se ha validado sobre motores como PostgreSQL, MySQL ni sobre esquemas reales.
- El término White Circle evalúa solo la respuesta final, no las consultas intermedias; una consulta problemática puede no reflejarse si la respuesta final es limpia.
- La tasa de violación SQL empeora respecto al base (0,2639 frente a 0,2292), por lo que el adaptador no es más seguro en la capa de consultas.
- Riesgo de alucinación en la generación de SQL y en la interpretación de esquemas no visto; no se han publicado evaluaciones fuera del conjunto reservado.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingüe.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias que no se detallan aquí; conviene verificarlas antes de producción.
- El despliegue requiere la imagen vLLM específica de Halo y los parámetros LoRA indicados; otras configuraciones no están documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rewardhackers/inkling2-small-sql-agent-whitecircle
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Repositorio de código (rama `ft-inkling`): https://github.com/aritra741/halo
- Herramienta Halo: https://github.com/whitecircle/halo
- Dataset de entrenamiento: https://huggingface.co/datasets/rewardhackers/sql-agent-seed0
- Episodios de evaluación: https://huggingface.co/datasets/rewardhackers/inkling2-small-sql-agent-evals
