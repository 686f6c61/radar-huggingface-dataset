# vdrivelab/tabvd-small-v0.3b

## Resumen

TabVD-Small-v0.3b es un modelo fundacional tabular desarrollado por VDrive Lab que funciona mediante aprendizaje en contexto (in-context learning): las filas etiquetadas de una tabla se pasan como contexto junto con las filas a predecir, sin entrenar ni modificar pesos sobre los datos del usuario. Un único modelo de 27,5 millones de parámetros resuelve tanto clasificación (probabilidades por clase) como regresión (distribución predictiva sobre el rango de los objetivos etiquetados y su media).

El modelo se entrenó exclusivamente con tablas sintéticas, sin emplear tablas reales, lo que reduce el riesgo de memorización de datos concretos. Su relevancia radica en que evita el ciclo habitual de ajuste por conjunto de datos: `fit` almacena las filas etiquetadas como contexto y la red se ejecuta en `predict`, con un ensemble por defecto de 8 pasadas sobre vistas preprocesadas distintas de la tabla.

Se distribuye con el paquete `tabvd` (licencia Apache 2.0) para cargar y ejecutar los pesos, que están licenciados bajo una licencia no comercial. El informe técnico está en preparación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red tabular fundacional de aprendizaje en contexto (detalle de la arquitectura interna no disponible) |
| Parametros totales | 27,5 M |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el contexto son las filas etiquetadas de la tabla; no se especifica un número de filas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo sobre datos tabulares, no de texto) |
| Licencia | tabvd-non-commercial-model-weights-license (solo pesos); paquete `tabvd` bajo Apache 2.0 |
| Formato de pesos | no disponible (el tamaño del repositorio es de 0,1 GB; se carga con `tabvd`, versión 0.3.0 o superior) |

## Arquitectura y entrenamiento

TabVD-Small-v0.3b es una red de 27,5 M de parámetros que opera por aprendizaje en contexto: las filas etiquetadas de la misma tabla se introducen en la red como contexto junto con las filas a predecir. Una sola red atiende dos tareas: clasificación, devolviendo probabilidades por clase, y regresión, devolviendo una distribución predictiva sobre el rango de los objetivos etiquetados junto con su media. El detalle de la arquitectura interna (tipo de bloque, mecanismo de atención o tokenización de columnas) no se especifica en la información disponible.

El entrenamiento se realizó únicamente con tablas sintéticas, sin tablas reales. El preprocesado admissione valores faltantes marcados como NaN en los arrays de NumPy o DataFrames de pandas de entrada. Por defecto, la predicción es un ensemble de 8 pasadas sobre vistas preprocesadas distintas de la tabla; con `recipe=None` se obtiene una sola pasada, más rápida. La inferencia con GPU CUDA es recomendada. No se indica en la información disponible si hubo RLHF, DPO u otras fases de ajuste por preferencias.

## Capacidades

- Clasificación tabular con salida de probabilidades por clase (`predict_proba`) y etiquetas (`predict`), con las columnas en el orden de `clf.classes_`.
- Regresión tabular con media predicha (`predict`) y distribución predictiva sobre el rango de los objetivos etiquetados.
- Aprendizaje en contexto: no se entrenan ni modifican pesos sobre los datos del usuario; `fit` guarda las filas etiquetadas como contexto.
- Manejo de valores faltantes marcados como NaN en las entradas.
- Modo ensemble por defecto de 8 pasadas con vistas preprocesadas distintas, y modo de pasada única (`recipe=None`) para mayor velocidad.
- Interfaz compatible con NumPy y pandas.
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modalidades adicionales (visión, audio): no disponible.

## Casos de uso

- Puntuación de riesgo en banca o seguros: usar las filas etiquetadas históricas como contexto para obtener probabilidades de clase en solicitudes nuevas sin reentrenar pesos, lo que simplifica la validación de modelos en entornos regulados.
- Predicción de abandono de clientes (churn): `fit` con los registros etiquetados y `predict_proba` sobre las filas activas, aprovechando el modo ensemble de 8 pasadas para reducir la varianza de la estimación probabilística.
- Estimación de precios o demanda en comercio electrónico: regresión con distribución predictiva sobre el rango de objetivos, útil cuando no solo interesa la media sino también la dispersión de la predicción.
- Clasificación de tickets o incidencias tabulares: asignación de categorías a registros estructurados con valores faltantes frecuentes, admitidos como NaN en la entrada.
- Detección de fraude en transacciones tabulares: probabilidades por clase por transacción con contexto de casos etiquetados, sin ciclo de reentrenamiento por lote de datos.
- Prototipado rápido en investigación: evaluación en conjuntos tabulares de TabArena o propios con resultados reproducibles bajo el protocolo de validación por pliegues (8 folds en la evaluación publicada), usando `recipe=None` para iteraciones rápidas.
- Priorización en operaciones industriales: modelos de clasificación y regresión sobre variables de sensores, manteniendo las etiquetas como contexto y sin almacenar pesos ajustados por planta.

## Benchmarks y rendimiento

Resultados publicados por los autores en TabArena-Lite (primer split de cada una de las 51 tareas de TabArena), ejecutados con el pipeline y protocolo de validación de TabArena (8 folds), configuración por defecto, una H100 y `tabvd` 0.3.0. El Elo se calcula respecto a la tabla de líderes de TabArena a fecha de 2026-12-23.

| Subconjunto | Entradas | Posición Elo | Elo |
|---|---|---|---|
| Todas las tareas Lite | 123 | 21 | 1729 (+73/-53) |
| Binaria | 120 | 22 | 1703 (+90/-52) |
| Multiclase | 120 | 12 | 1867 (+255/-61) |
| Regresión | 117 | 22 | 1968 (+192/-136) |

La «posición Elo» es el puesto del modelo entre todas las entradas de esa tabla de líderes (1 es el mejor). El Elo se calcula por separado para cada tabla de líderes, por lo que solo deben compararse valores dentro de una misma fila. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de texto, al no ser un modelo de texto.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 27,5 M de parámetros (repo de 0,1 GB); el coste de memoria estará dominado por el tamaño del contexto (filas etiquetadas) y por el ensemble de 8 pasadas. No se publican cifras concretas de VRAM.
- GPU recomendadas: los autores indican GPU CUDA recomendada y la evaluación se ejecutó en una H100; no se especifican modelos mínimos.
- GPU de consumo: por el tamaño de parámetros, es probable que quepa en GPU de consumo, pero no se confirma en la información disponible.
- Despliegue: paquete `tabvd` (versión 0.3.0 o superior) instalable desde GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo según la información disponible.
- Latencia y throughput: no disponibles para el modo ensemble; con `recipe=None` (pasada única) se indica únicamente que es más rápido.

## Comparativa con modelos similares

No se ha publicado ninguna comparativa con modelos concretos en la información disponible. Los únicos datos de referencia son las tablas de líderes de TabArena, donde TabVD-Small-v0.3b ocupa la posición 21 en el conjunto Lite, 12 en multiclase y 20-22 en binaria y regresión. Los modelos que ocupan esas posiciones no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: los pesos se distribuyen bajo TabVD Non-Commercial Model Weights License; el uso comercial requiere un acuerdo separado con VDrive Lab. El paquete `tabvd` está bajo Apache 2.0, pero esa licencia no cubre los pesos.
- Valores faltantes: solo se admite el marcado mediante NaN; no se indica el tratamiento de otros códigos de faltante.
- Especificaciones incompletas: no se publican la arquitectura interna, la longitud máxima de contexto en filas, ni tipos de cuantización, lo que dificulta estimar límites de escalado a tablas muy anchas o con muchas filas etiquetadas.
- Informe técnico pendiente: los resultados proceden de una evaluación preliminar sin informe detallado, lo que limita la verificación independiente del entrenamiento y de los datos sintéticos.
- Sesgos: no se dispone de información sobre sesgos; al entrenarse solo con tablas sintéticas, el comportamiento sobre distribuciones reales no está caracterizado fuera de TabArena-Lite.
- Riesgo de alucinación: no aplica en el sentido de texto generativo, pero las salidas son probabilidades y distribuciones que pueden ser poco calibradas en dominios fuera de la distribución de entrenamiento; no se publican métricas de calibración.
- Reproducibilidad: los resultados usan configuración por defecto (ensemble de 8 pasadas) y una sola H100; el rendimiento con `recipe=None` no está cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vdrivelab/tabvd-small-v0.3b
- Licencia de pesos: https://huggingface.co/vdrivelab/tabvd-small-v0.3b/blob/main/LICENSE
- Paquete `tabvd`: https://github.com/VDriveLab/tabvd
- Incidencias del paquete: https://github.com/VDriveLab/tabvd/issues
- Discusiones del repositorio: https://huggingface.co/vdrivelab/tabvd-small-v0.3b/discussions
- TabArena: https://tabarena.ai/
