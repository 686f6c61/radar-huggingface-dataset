# nvidia/Kumo-Tabular

## Resumen

Kumo Tabular es un modelo fundacional tabular preentrenado por NVIDIA, disenado para tareas de clasificacion y regresion sobre datos estructurados. A diferencia de los modelos de lenguaje, opera directamente sobre tablas: recibe un conjunto de filas etiquetadas como contexto y predice probabilidades de clase (o valores continuos) para filas nuevas, sin necesidad de reentrenar pesos. Se distribuye a traves de la libreria `structured-data-models` (SDM) de NVIDIA y se invoca con un pipeline de `tabular-classification`.

El modelo sigue el paradigma de los foundation models tabulares (aprendizaje en contexto sobre tablas), donde el contexto etiquetado actua como few-shot y el modelo generaliza a la consulta. El repositorio ocupa 2,4 GB, lo que sugiere un modelo de escala moderada apto para inferencia en GPU consumer. Su relevancia actual radica en que NVIDIA lo publica bajo una licencia permisiva (OpenMDW 1.1) con casi 900.000 descargas acumuladas, lo que lo convierte en una alternativa abierta a soluciones propietarias de AutoML para datos tabulares.

No se dispone de datos publicos sobre arquitectura interna, numero de parametros ni longitud de contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional tabular; detalles internos no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el contexto se define por el numero de filas etiquetadas) |
| Tipos de cuantizacion | no disponible (el ejemplo usa autocast float16 en CUDA) |
| Idiomas soportados | no disponible (no aplica: datos tabulares, no texto) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | no disponible (repo de 2,4 GB; cargado via `structured-data-models`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, el numero de tokens o filas de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El unico dato tecnico explicito es que el modelo se usa en modo de aprendizaje en contexto: se pasa `x_context` e `y_context` (filas etiquetadas) y `x_query` (filas a predecir), y el modelo devuelve probabilidades de clase. El parametro `num_estimators=8` en el ejemplo sugiere un mecanismo de ensamblado o multiple pasadas para reducir varianza en la prediccion.

El modelo soporta clasificacion y regresion (aunque el pipeline declarado es `tabular-classification`), infiere tipos de columna mediante `sdm.infer_stypes` con overrides manuales (por ejemplo, forzar `target` a `categorical`), y puede ejecutarse en CPU o CUDA. No hay informacion publicada sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o mecanismos hibridos.

## Capacidades

- Clasificacion tabular: prediccion de probabilidades de clase a partir de un contexto etiquetado.
- Regresion tabular: la model card indica soporte de regresion ademas de clasificacion.
- Aprendizaje en contexto (few-shot) sobre filas etiquetadas, sin reentrenamiento de pesos.
- Inferencia de tipos de columna (stypes) con overrides manuales para variables categoricas o target.
- Ejecucion en CPU y GPU (autocast float16 en CUDA).
- Ensamblado configurable mediante `num_estimators`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto, por su naturaleza tabular.

## Casos de uso

- Scoring de riesgo crediticio: el modelo recibe un lote de solicitudes historicas etiquetadas (impagos si/no) como contexto y predice la probabilidad de impago de solicitudes nuevas, aprovechando su capacidad de clasificacion binaria en contexto sin reentrenar.
- Deteccion de fraude transaccional: se pasa como contexto un conjunto de transacciones etiquetadas como fraudulentas o legitimas y se consultan transacciones nuevas; el ensamblado con `num_estimators` reduce la varianza en clases desbalanceadas.
- Prediccion de abandono de clientes (churn): con un contexto de clientes historicos etiquetados, el modelo estima la probabilidad de baja de clientes activos, integrable en un pipeline de CRM.
- Clasificacion de leads comerciales: a partir de un contexto de leads convertidos y no convertidos, se puntuan leads nuevos para priorizar el esfuerzo de ventas.
- Mantenimiento predictivo: usando lecturas de sensores etiquetadas como fallo o funcionamiento correcto, el modelo predice la probabilidad de fallo de equipos nuevos; su soporte de regresion permite estimar tiempo hasta el fallo.
- Triaje clinico tabular: con registros de pacientes etiquetados, el modelo estima probabilidades de diagnostico para pacientes nuevos, siempre como apoyo y no como sustituto del criterio medico.
- Prediccion de precios o demanda (regresion): con un contexto de observaciones historicas etiquetadas, se estiman valores continuos para nuevas instancias, por ejemplo demanda diaria o precio de inmuebles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 2,4 GB, por lo que los pesos en float16 rondarian el orden de 1,2-2,4 GB, mas memoria para el contexto tabular y las activaciones.
- GPU recomendadas: no especificadas por el autor; el ejemplo usa CUDA con autocast float16 si hay GPU disponible.
- GPU consumer: por el tamano del repositorio, es plausible que quepa en GPU consumer con 8 GB o mas (por ejemplo, RTX 3060/4060 en adelante), aunque no hay confirmacion oficial.
- Opciones de despliegue: la via oficial es la libreria `structured-data-models` de NVIDIA (`pip install structured-data-models`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni resultados de benchmarks de Kumo Tabular o de alternativas como TabPFN, TabICL o AutoGluon). No es posible construir una comparativa rigurosa sin inventar datos.

## Limitaciones y advertencias

- No hay informacion publicada sobre sesgos; al entrenarse sobre datos tabulares, puede heredar sesgos de los datasets de preentrenamiento.
- Riesgo de alucinacion en el sentido de predicciones mal calibradas fuera de la distribucion del contexto; no se han publicado estudios de calibracion.
- La longitud de contexto (numero maximo de filas etiquetadas) no esta documentada, lo que limita planificar escenarios con contextos muy grandes.
- La licencia OpenMDW 1.1 es permisiva, pero conviene revisar sus terminos exactos antes de uso comercial en produccion.
- El pipeline declarado es `tabular-classification`; el soporte de regresion se menciona en la model card pero no se detalla su interfaz.
- No apto para tareas de texto, vision, audio ni agentes; su ambito es exclusivamente datos estructurados.
- No se documentan requisitos minimos de hardware ni latencias, por lo que el dimensionamiento en produccion requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Kumo-Tabular
- Repositorio de inferencia (structured-data-models): https://github.com/NVIDIA/structured-data-models
- Web de NVIDIA: https://www.nvidia.com/
- Wikipedia de NVIDIA: https://en.wikipedia.org/wiki/Nvidia
