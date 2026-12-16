# SpandanM110/loopguard-recovery-policy

## Resumen

LoopGuard Counterfactual Recovery Policy es un pipeline de clasificacion tabular de `scikit-learn` (no un modelo de transformers) desarrollado por SpandanM110 dentro del proyecto LoopGuard. Su proposito es supervisar agentes de IA que usan herramientas dentro de runtimes LangGraph: detectar bucles improductivos, distinguir repeticion productiva (por ejemplo, avanzar en paginacion o cambiar el estado de un sondeo) de ejecucion atascada, y seleccionar una accion de recuperacion controlada sin efectos secundarios duplicados o inseguros.

El artefacto serializado (`loopguard_policy_v1.joblib`, 615.858 bytes) combina un `TfidfVectorizer` sobre texto de tarea y error con 13 caracteristicas numericas de progreso de trayectoria, alimentando un `HistGradientBoostingClassifier` de 5 clases. Se entreno sobre rollouts de un simulador contrafactual con 12 familias de escenarios sinteticos.

Es relevante ahora porque los agentes basados en LLM con tool calling son cada vez mas comunes en produccion, y los fallos por bucles infinitos o reintentos ciegos son uno de los modos de fallo mas costosos. El autor, sin embargo, advierte explicitamente de que este checkpoint no debe usarse como controlador de seguridad autonomo: su generalizacion fuera de distribucion es muy limitada (precision media en Leave-One-Family-Out de 21,42%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline `scikit-learn` 1.10.0: `TfidfVectorizer` + `StandardScaler` + `HistGradientBoostingClassifier` |
| Parametros totales | No disponible (modelo basado en arboles; no se reporta numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada es una fila tabular con texto + 13 caracteristicas numericas) |
| Tipos de cuantizacion | No disponible (artefacto `joblib` de 615.858 bytes) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `joblib` (`loopguard_policy_v1.joblib`) |

## Arquitectura y entrenamiento

El modelo es un `Pipeline` estandar de `scikit-learn` serializado con `joblib==1.6.0`, incompatible con `transformers`. La entrada es una fila compuesta por un campo de texto con el formato `"<task> | error=<last_error o 'none'> | risk=<last_risk_level>"`, vectorizado con `TfidfVectorizer(max_features=128, ngram_range=(1, 2))`, y 13 columnas numericas de `ProgressFeatures` normalizadas con `StandardScaler`. Ambas ramas se combinan mediante un `ColumnTransformer(sparse_threshold=0.0)` y se clasifican con un `HistGradientBoostingClassifier(max_iter=150, max_depth=6, learning_rate=0.08, random_state=42)` que devuelve probabilidades sobre 5 clases de accion de recuperacion. La funcion `build_feature_row()` excluye deliberadamente `scenario_family` y `split_group` para evitar fuga de datos.

El entrenamiento se realizo sobre rollouts contrafactuales generados con `python -m training.generate_dataset` a traves de 12 familias sinteticas de escenarios, evaluando las 6 acciones candidatas en cada prefijo. El conjunto de entrenamiento tiene 1.698 ejemplos (semillas `seed_000`–`seed_049`), el de validacion 342 (semillas `seed_050`–`seed_059`) y el de test 509 (semillas `seed_060`–`seed_074`). El autor verifica solapamiento nulo de `split_group` entre particiones, solapamiento nulo de texto de tarea entre train y test, y solapamiento nulo con las semillas de benchmark `100`–`139`.

## Capacidades

- Clasificacion tabular multiclase en 5 categorias de accion de recuperacion: `ASK_HUMAN`, `CONTINUE`, `REPLAN`, `RETRY_MODIFIED` y `SWITCH_TOOL`.
- La accion `STOP` no es una clase aprendida: se activa de forma determinista en la frontera del runtime (agotamiento de presupuesto, confianza inferior a 0,55 o fallo irrecuperable).
- Deteccion de bucles en agentes que usan herramientas, diferenciando repeticion productiva de ejecucion atascada.
- Extraccion de caracteristicas de progreso de trayectoria (13 columnas numericas) y de texto de tarea, error y nivel de riesgo.
- Integracion prevista con runtimes LangGraph, envuelto por `SafetyController` y `PolicyValidator` deterministas.
- No dispone de generacion de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling nativo ni capacidades multilingues.

## Casos de uso

- Investigacion sobre recuperacion adaptativa de agentes en runtime: permite comparar politicas aprendidas frente a baselines basadas en reglas en un entorno simulado controlado, con conjuntos de datos y particiones reproducibles.
- Evaluacion offline de clasificacion y experimentos de ablacion: el artefacto se puede cargar con `joblib` y evaluar sobre el split de test de 509 ejemplos para medir accuracy, precision, recall y F1 por clase.
- Simulacion controlada en LangGraph: el modelo puede actuar como politica candidata dentro de un grafo supervisado, siempre que el `SafetyController` y el `PolicyValidator` deterministas apliquen las restricciones finales.
- Analisis de modos de fallo en agentes con herramientas: las predicciones de accion de recuperacion permiten estudiar que patrones de trayectoria llevan a replanificar, cambiar de herramienta o pedir intervencion humana.
- Generacion de senales de confianza: la probabilidad de la clase predicha puede usarse como indicador para derivar a un humano cuando cae por debajo del umbral de 0,55.
- Docencia y prototipado de politicas de recuperacion: sirve como ejemplo reproducible de pipeline de clasificacion tabular aplicado a agentes, con dataset y notebook de Kaggle publicados.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de test contrafactual retenido (`data/test.jsonl`, 509 ejemplos):

| Politica | Accuracy en test contrafactual (n=509) |
|---|---:|
| `RuleBasedPolicy` | 47,15% |
| `loopguard_rule_imitation_v1.joblib` | 47,15% |
| `loopguard_policy_v1.joblib` (supervisado por resultado contrafactual) | 100,00% |

Metricas de generalizacion reportadas por el autor:

| Evaluacion | Resultado |
|---|---:|
| Leave-One-Family-Out accuracy media | 21,42% |
| Leave-One-Family-Out ECE | 0,6841 |
| Leave-Two-Families-Out | 0/82 |
| Finalizacion de tarea en esquemas no vistos | 50,00% (igual que ejecucion basada en reglas) |

Las metricas por clase del test retenido (precision, recall, F1 con `support=509`) aparecen en la model card, pero el detalle numerico no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un pipeline de `scikit-learn` en CPU con un artefacto `joblib` de 615.858 bytes.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier maquina consumer: el modelo y sus dependencias (`scikit-learn`, `joblib`) se ejecutan en CPU convencional.
- Opciones de despliegue: carga directa con `joblib.load` en Python; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LoopGuard Counterfactual Recovery Policy v1.2.0 | Pipeline `scikit-learn` tabular | No disponible | No aplica | 100% en test contrafactual; 21,42% LOFO | Apache 2.0 | Hugging Face, GitHub, Kaggle |
| `loopguard_rule_imitation_v1.joblib` | Baseline de imitacion de reglas del mismo proyecto | No disponible | No aplica | 47,15% en test contrafactual | No disponible | Referenciado en la model card |
| `RuleBasedPolicy` | Politica determinista basada en reglas | No aplica | No aplica | 47,15% en test contrafactual | No disponible | Integrada en el repositorio LoopGuard |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que no es un controlador de seguridad autonomo ni una politica de ejecucion de produccion sin restricciones.
- Generalizacion fuera de distribucion muy limitada: accuracy media de 21,42% en Leave-One-Family-Out, ECE de 0,6841 y 0/82 en Leave-Two-Families-Out.
- En esquemas de herramientas no vistos, la finalizacion de tarea iguala a la ejecucion basada en reglas (50,00%), sin mejora.
- La clase `STOP` no se aprende; depende de disparadores deterministas del runtime (presupuesto agotado, confianza inferior a 0,55, fallo irrecuperable).
- No sustituye la aprobacion humana en llamadas a herramientas destructivas.
- Entrenado exclusivamente con datos sinteticos en ingles; no hay evidencia de comportamiento en otros idiomas ni en dominios reales.
- Riesgo de alucinacion de clase: al ser un clasificador, puede predecir acciones de recuperacion con alta confianza en contextos no representados en el entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor restringe el uso previsto a investigacion y simulacion controlada.
- Requiere envolverlo con `SafetyController` y `PolicyValidator` deterministas para cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpandanM110/loopguard-recovery-policy
- Repositorio GitHub: https://github.com/SpandanM110/LoopGuard
- Commit de origen: `8127398ccf9444d403d0bcbf7a3dd15af783d2ec`
- Dataset en Kaggle: https://www.kaggle.com/datasets/spandanmukherjee/loopguard-counterfactual-recovery-policy
- Notebook de reproducibilidad en Kaggle: https://www.kaggle.com/code/spandanmukherjee/loopguard-adaptive-runtime-recovery-experiments
- Demo estatica en Hugging Face Spaces: https://huggingface.co/spaces/SpandanM110/loopguard-demo
