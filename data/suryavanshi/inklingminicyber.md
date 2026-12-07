# suryavanshi/InklingMiniCyber

## Resumen

InklingMiniCyber es un adaptador LoRA de rango 16 desarrollado por el usuario suryavanshi sobre el modelo base Inkling-2-Mini de Thinking Machines Lab. Su propósito es especializar al modelo en tareas de investigación de alertas de ciberseguridad y respuesta a incidentes, con especial énfasis en la fundamentación de evidencias: el modelo debe emitir un veredicto (por ejemplo, escalar o descartar) y citar los registros concretos que respaldan esa decisión. Se entrenó mediante GRPO sobre la infraestructura Tinker, con un conjunto de 360 incidentes ficticios repartidos en diez familias de escenarios.

La relevancia del adaptador es más metodológica que de rendimiento bruto. En la evaluación ExCyTIn de solo lectura, el checkpoint publicado (investigation-010) obtuvo 110/215 respuestas fundamentadas correctas (51,2%), frente a 109/215 (50,7%) del modelo base sin adaptar bajo la misma interfaz de recuperación y política de reintentos. La propia model card reconoce que la mayor parte de la mejora observada proviene de la interfaz de recuperación y de la política de reintentos, no del adaptador en sí.

Se distribuye como safetensors de tipo LoRA (0,7 GB de repositorio), está orientado únicamente al inglés y no declara licencia en la información disponible. Es un artefacto experimental de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, alpha 32) sobre el transformer Inkling-2-Mini de Thinking Machines Lab |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Inkling-2-Mini, un transformer del que la información disponible no detalla arquitectura interna, número de parámetros ni longitud de contexto. La contribución propia es un LoRA de rango 16 y alpha 32 entrenado con GRPO (Group Relative Policy Optimization) usando ventajas relativas al grupo y la pérdida de importance sampling de Tinker. La política de partida y la referencia KL es el propio Inkling-2-Mini sin adaptar, con un coeficiente KL de 0,05 y semilla 42. El optimizador es AdamW con tasa de aprendizaje 1e-5 y recorte global de gradiente de 1,0.

El conjunto de entrenamiento consta de 360 incidentes generados en diez familias de escenarios ficticios, con variaciones en aprobaciones, identidad, actividad de repositorios y cobertura de telemetría. Los casos benignos y accionables comparten características superficiales (como la severidad del detector) y se incluyen casos de evidencia insuficiente para enseñar al modelo a abstenerse. Cada episodio comienza con una alerta; el modelo puede solicitar historial de revisión, actividad o cobertura mediante una acción acotada `LOOKUP`, que devuelve registros numerados, y después emite un veredicto con referencias (por ejemplo, `FINAL ESCALATE 1,2`). La recompensa favorece veredictos correctos y citas decisivas, limita el crédito cuando la evidencia es incompleta y penaliza citas fabricadas, acciones repetidas o inválidas y alertas accionables no detectadas. Se realizó una época con 15 actualizaciones, 24 casos por actualización y cuatro rollouts por caso; el checkpoint seleccionado fue la actualización 10, elegida sobre 15 casos de validación ficticios separados.

## Capacidades

- Investigación de alertas de seguridad: recibe una alerta y puede solicitar registros adicionales mediante la acción `LOOKUP` antes de emitir un veredicto.
- Fundamentación de evidencias: emite disposiciones acompañadas de referencias numéricas a los registros que las respaldan, con penalización explícita de citas inventadas.
- Abstención ante evidencia insuficiente: entrenado con casos donde los registros no permiten sostener un veredicto, para que difiera la decisión.
- Razonamiento multi-paso acotado: hasta tres consultas `LOOKUP` y una corrección de formato por turno.
- Tool calling restringido: el simulador gestiona las acciones de herramienta; el modelo solo emite acciones del conjunto definido.
- Capacidades generales heredadas del modelo base (generación de texto, razonamiento): no documentadas de forma específica para este adaptador.
- Multilingüe: no; únicamente inglés.
- Visión, audio o modo thinking extendido: no disponible en la información proporcionada.

## Casos de uso

- Triaje de alertas en un SOC: el modelo recibe alertas de un SIEM y emite una disposición (escalar, cerrar o solicitar más evidencia) citando los registros consultados, lo que facilita la revisión humana posterior.
- Automatización de respuesta a incidentes de nivel 1: con un catálogo acotado de consultas, puede resolver casos repetitivos y derivar los ambiguos, reduciendo la carga del analista.
- Generación de informes de incidente con trazabilidad: al exigir citas numéricas a registros concretos, la salida puede auditarse contra las tablas de alertas originales.
- Detección de escaladas benignas: entrenado con casos benignos que comparten superficie con los accionables, ayuda a distinguir falsos positivos con evidencia de identidad y actividad de repositorio.
- Investigación asistida en entornos de laboratorio o simulación: útil para probar pipelines de agentes de seguridad sobre datos ficticios antes de desplegar en producción.
- Evaluación comparativa de harnesses de recuperación: sirve como banco de pruebas para medir cómo la interfaz (ranking de alertas, reintentos selectivos) afecta a la fundamentación, dado que el propio autor documenta esa dependencia.
- Formación y docencia en respuesta a incidentes: los escenarios ficticios permiten reproducir flujos de investigación sin exponer datos reales.

## Benchmarks y rendimiento

Evaluación sobre 215 preguntas de ocho incidentes del conjunto `latest_test_set` de Microsoft (subconjunto personalizado ExCyTIn; no equivale a la evaluación oficial de ACESEvals). Una respuesta se considera fundamentada si coincide con el indicador tras normalización de mayúsculas y cita una alerta que lo contiene.

| Interfaz de evaluacion | Stock Mini | InklingMiniCyber |
|---|---:|---:|
| Harness original de solo lectura | 67/215 (31,2%) | 82/215 (38,1%) |
| Alertas clasificadas con opciones numeradas | 95/215 (44,2%) | 94/215 (43,7%) |
| Alertas clasificadas y reintento selectivo | 109/215 (50,7%) | 110/215 (51,2%) |

Datos adicionales del proceso: en el harness original el adaptador alcanzó registros relevantes en 132 preguntas y emitió 161 acciones inválidas; en la ejecución final alcanzó evidencia relevante en 198 preguntas y registró cero acciones inválidas, con las paradas por límite de generación reducidas de 48 a 19. En la validación sintética de 15 casos, el modelo base fundamentó seis veredictos y el checkpoint seleccionado siete. El adaptador ganó 28 respuestas fundamentadas a lo largo de los tres cambios de interfaz, mientras que el modelo base ganó 42, dejando una diferencia neta de una pregunta en la configuración final.

## Requisitos de hardware

- VRAM estimada: no disponible; depende enteramente del modelo base Inkling-2-Mini, cuyos requisitos no se documentan en la información proporcionada. El adaptador LoRA en sí ocupa 0,7 GB.
- GPU recomendadas: no disponible para el modelo base.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador se entrenó y distribuye con la librería Tinker; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Al ser un LoRA en safetensors, requeriría cargarse junto al modelo base en un stack compatible con adaptadores PEFT.
- Latencia y throughput: no disponibles. La configuración de evaluación usó un límite de 768 tokens de generación por turno (1.536 en el reintento) y un esfuerzo de razonamiento nativo de 0,12 (0,05 en el reintento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ExCyTIn (subset) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InklingMiniCyber (este) | LoRA r16 sobre Inkling-2-Mini | no disponible | 110/215 (51,2%) | no disponible | Hugging Face |
| Inkling-2-Mini (base) | no disponible | no disponible | 109/215 (50,7%) | no disponible | Hugging Face (Thinking Machines Lab) |

No se dispone de información sobre otros adaptadores o modelos especializados en respuesta a incidentes con los que establecer una comparación cuantitativa fiable. El propio autor menciona ramas de entrenamiento separadas (GRPO con datos de Microsoft, Wazuh y SecAlertBench) que quedan fuera del linaje de este checkpoint.

## Limitaciones y advertencias

- Diferencia marginal frente al modelo base: la ventaja neta es de una pregunta sobre 215 en la configuración final, y el autor atribuye la mayor parte de la mejora a la interfaz de recuperación y los reintentos, no al adaptador.
- Una sola ejecución final por política: la variabilidad entre ejecuciones no se midió, por lo que la significación estadística del resultado es limitada.
- Evaluación sobre un subconjunto personalizado: el harness, la interfaz y el scorer difieren de la evaluación oficial de ACESEvals, lo que impide comparaciones directas con resultados publicados del benchmark.
- Datos de entrenamiento y validación sintéticos: las 360 incidencias y los 15 casos de validación son ficticios y comparten arquetipos de generador, lo que limita la generalización a datos reales.
- Riesgo de alucinación de citas: aunque el entrenamiento penaliza citas fabricadas, persiste el riesgo de referencias incorrectas en producción; se recomienda validación automática contra las tablas de alertas.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Licencia no declarada: no hay información sobre condiciones de uso comercial, lo que impide asumir permisos de explotación.
- Dependencia del harness: el rendimiento está fuertemente condicionado por el ranker de alertas, el formato de opciones numeradas y la política de reintentos; desplegarlo sin ese entorno puede degradar los resultados.
- Madurez: cero descargas y cero likes en el momento de la consulta, creado y actualizado el mismo día; es un artefacto experimental sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suryavanshi/InklingMiniCyber
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Benchmark upstream y tareas de respuesta a incidentes: https://github.com/microsoft/ACESEvals#excytin--incident-response
- Archivo de alertas (dataset): https://huggingface.co/datasets/anandmudgerikar/excytin-bench
