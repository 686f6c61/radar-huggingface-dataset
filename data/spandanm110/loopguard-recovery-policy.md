# SpandanM110/loopguard-recovery-policy

## Resumen

LoopGuard Counterfactual Recovery Policy es un pipeline de scikit-learn desarrollado por SpandanM110 dentro del proyecto LoopGuard, un sistema de supervision para agentes de IA que utilizan herramientas dentro de runtimes LangGraph. El modelo no es un transformer ni un modelo generativo: es un clasificador tabular que predice la siguiente accion de recuperacion (continuar, reintentar con modificaciones, cambiar de herramienta, replanificar o solicitar intervencion humana) a partir del contexto de la tarea y de caracteristicas de progreso de la trayectoria del agente.

El problema que aborda es el de los bucles improductivos en agentes que ejecutan herramientas de forma iterativa: distinguir repeticion productiva (por ejemplo, avanzar en una paginacion) de ejecucion atascada, y seleccionar una accion de recuperacion sin efectos secundarios duplicados ni inseguros. El artefacto se entrena sobre rollouts de un simulador contrafactual con 12 familias de escenarios sinteticos y se serializa con joblib en un fichero de 615.858 bytes.

Es relevante ahora por el auge de los agentes basados en LangGraph y de los patrones de orquestacion con tool calling, donde la gestion de fallos y bucles es un problema de produccion recurrente. No obstante, el propio autor advierte que se trata de un artefacto de investigacion y no de un controlador de seguridad autonomo: su generalizacion fuera de distribucion es muy limitada (precision media del 21,42% en Leave-One-Family-Out y 0/82 en Leave-Two-Families-Out).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: ColumnTransformer con TfidfVectorizer (max_features=128, ngram_range=(1,2)) sobre texto y StandardScaler sobre 13 features numericas, seguido de HistGradientBoostingClassifier (max_iter=150, max_depth=6, learning_rate=0.08, random_state=42) |
| Parametros totales | no disponible (no es un modelo neuronal; el artefacto joblib ocupa 615.858 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion tabular; la entrada es una fila de texto mas 13 features numericas) |
| Tipos de cuantizacion | no aplica (modelo clasico de scikit-learn, sin pesos cuantizables) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | joblib (`loopguard_policy_v1.joblib`), serializado con joblib 1.6.0 y scikit-learn 1.10.0 |

## Arquitectura y entrenamiento

El modelo es un pipeline clasico de scikit-learn, no compatible con transformers. La entrada es una fila compuesta por un campo de texto con el formato `"<task> | error=<last_error o 'none'> | risk=<last_risk_level>"`, vectorizado con TF-IDF de 128 caracteristicas y n-gramas de 1 a 2, y 13 columnas numericas de progreso (ProgressFeatures) normalizadas con StandardScaler. Ambas ramas se combinan mediante un ColumnTransformer con `sparse_threshold=0.0` y alimentan un HistGradientBoostingClassifier que produce probabilidades sobre cinco clases de accion de recuperacion. La funcion `build_feature_row()` excluye deliberadamente `scenario_family` y `split_group` para evitar fuga de informacion.

El entrenamiento se realizo sobre rollouts de un simulador contrafactual generados con `python -m training.generate_dataset` en 12 familias de escenarios sinteticos, evaluando las 6 acciones candidatas en cada prefijo con un controlador de seguimiento RuleBasedPolicy por defecto (86,67% de acuerdo unanime entre 4 estrategias de seguimiento en 60 prefijos probados). Los conjuntos estan separados por semilla: entrenamiento con seed_000 a seed_049 (1.698 ejemplos), validacion con seed_050 a seed_059 (342 ejemplos) y test con seed_060 a seed_074 (509 ejemplos), con cero solapamiento de `split_group`, cero solapamiento de texto de tarea entre train y test, y cero solapamiento con las semillas de benchmark 100 a 139. Existe ademas una linea base separada de imitacion de reglas para comparacion.

## Capacidades

- Clasificacion de acciones de recuperacion en cinco clases: ASK_HUMAN, CONTINUE, REPLAN, RETRY_MODIFIED y SWITCH_TOOL.
- Deteccion de bucles improductivos frente a repeticion productiva en trayectorias de agentes con herramientas.
- Prediccion de la siguiente accion a partir de contexto de tarea, ultimo error y nivel de riesgo.
- Integracion con runtimes LangGraph como politica de recuperacion supervisada.
- Evaluacion offline de seleccion de acciones contrafactuales y experimentos de ablacion.
- No soporta tool calling ni function calling por si mismo: es un componente de decision dentro de un sistema mayor.
- No dispone de modo de razonamiento extendido, vision, audio ni generacion de texto.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion sobre recuperacion adaptativa en runtimes de agentes: permite comparar politicas de recuperacion aprendidas frente a politicas basadas en reglas en experimentos controlados de LangGraph, con conjuntos de validacion y test bien separados por semilla.
- Deteccion de bucles en pipelines de herramientas: el clasificador puede puntuar cada prefijo de trayectoria para decidir si continuar o intervenir, siempre envuelto por el SafetyController y el PolicyValidator deterministas del proyecto.
- Experimentos de ablacion y evaluacion offline: util para medir el impacto de distintas estrategias de seguimiento (86,67% de acuerdo unanime entre cuatro estrategias) y para reproducir los resultados del repositorio fuente.
- Prototipado de politicas de escalado a humano: la clase ASK_HUMAN permite estudiar cuando un agente deberia solicitar aprobacion humana en llamadas a herramientas destructivas, aunque en produccion debe complementarse con las puertas de aprobacion deterministas.
- Analisis de repeticion productiva en paginacion y polling: el modelo incorpora features de progreso que permiten distinguir avanzar en una paginacion de un reintento bloqueado, un caso frecuente en agentes que consultan APIs paginadas.
- Docencia y divulgacion sobre agentes: sirve como ejemplo compacto y reproducible de pipeline tabular para clasificacion de acciones en sistemas de agentes, con artefacto pequeno (615.858 bytes) y dependencias clasicas de scikit-learn.

## Benchmarks y rendimiento

| Politica | Precision en test contrafactual (n=509) |
|---|---:|
| RuleBasedPolicy | 47,15% |
| loopguard_rule_imitation_v1.joblib | 47,15% |
| Counterfactual Outcome-Supervised (loopguard_policy_v1.joblib) | 100,00% |

Metricas por clase en el test retenido (support=509): ASK_HUMAN con precision, recall y F1 de 1,00 (support=15); CONTINUE con 1,00 (support=202); REPLAN con 1,00 (support=15); RETRY_MODIFIED con 1,00 (support=255); SWITCH_TOOL con 1,00 (support=22).

| Evaluacion de generalizacion | Resultado |
|---|---:|
| Leave-One-Family-Out (precision media) | 21,42% |
| Leave-One-Family-Out (ECE) | 0,6841 |
| Leave-Two-Families-Out | 0/82 |
| Tareas con esquema no visto (frente a ejecucion basada en reglas) | 50,00% |

El resultado del 100% en el test retenido debe interpretarse con cautela: procede de un simulador contrafactual con familias sinteticas, y contrasta radicalmente con el 21,42% en Leave-One-Family-Out, lo que indica una generalizacion muy pobre fuera de las familias de escenarios vistas durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un pipeline de scikit-learn que se ejecuta en CPU y ocupa 615.858 bytes en disco.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier consumer GPU y en cualquier CPU convencional; el cuello de botella es la latencia de scikit-learn, no la memoria.
- Opciones de despliegue: carga directa con joblib en Python (scikit-learn 1.10.0 y joblib 1.6.0), integracion como componente dentro de un runtime LangGraph, o servicio ligero en cualquier framework de serving de Python. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Precision en test contrafactual | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| loopguard_policy_v1.joblib | Pipeline scikit-learn (HistGradientBoosting) | no disponible (615.858 bytes) | no aplica | 100,00% (n=509) | Apache 2.0 | Hugging Face |
| loopguard_rule_imitation_v1.joblib | Pipeline scikit-learn de imitacion de reglas | no disponible | no aplica | 47,15% (n=509) | no disponible | Repositorio fuente |
| RuleBasedPolicy | Politica determinista basada en reglas | no aplica | no aplica | 47,15% (n=509) | no disponible | Repositorio fuente |

No se dispone de comparacion con modelos de otras familias (por ejemplo, clasificadores genericos o politicas neuronales) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un controlador de seguridad autonomo ni una politica de ejecucion de produccion sin restricciones; el autor lo describe explicitamente como artefacto de investigacion.
- Generalizacion fuera de distribucion muy limitada: precision media del 21,42% en Leave-One-Family-Out, 0/82 en Leave-Two-Families-Out y calibracion deficiente (ECE = 0,6841).
- En tareas con esquema de herramientas no visto, el rendimiento iguala a la ejecucion basada en reglas (50,00%), sin ventaja demostrada.
- STOP no es una clase aprendida en este checkpoint: queda como accion determinista del controlador o validador (agotamiento de presupuesto, confianza menor que 0,55 o fallo irrecuperable).
- Entrenado unicamente con datos sinteticos en ingles; no hay evidencia de comportamiento en dominios reales ni en otros idiomas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de sobreconfianza: el 100% en el test retenido no debe extrapolarse a entornos reales.
- Para dominios no vistos, el autor recomienda mantener RuleBasedPolicy por defecto y aplicar SafetyController, PolicyValidator y puertas de aprobacion humana.
- Licencia Apache 2.0: permite uso comercial, pero el autor desaconseja explicitamente su uso como politica de produccion sin supervisar.
- El repositorio fuente y los conjuntos de datos de Kaggle aparecen como pendientes de subida publica en la model card, lo que limita la reproducibilidad inmediata.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpandanM110/loopguard-recovery-policy
- Repositorio fuente LoopGuard: https://github.com/SpandanM110/LoopGuard
- Commit fuente: 8127398ccf9444d403d0bcbf7a3dd15af783d2ec
- Codigo de la politica: https://github.com/SpandanM110/LoopGuard/blob/main/loopguard/policy/model_policy.py
- Dataset de Kaggle: pendiente de subida publica
- Notebook de reproducibilidad en Kaggle: pendiente de subida publica
