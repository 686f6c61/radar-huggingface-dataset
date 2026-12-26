# Torres1980/late-again

## Resumen

Late Again es un modelo de clasificación tabular basado en scikit-learn desarrollado por Torres1980 (Robert Torres, Arc Intelligence). Predice qué planes de 401(k) pequeños declararán un nuevo retraso en el depósito de las aportaciones de los trabajadores al año siguiente, a partir de los formularios públicos 5500-SF del Departamento de Trabajo de EE. UU. (DOL). El problema que aborda es la priorización de riesgos de cumplimiento en planes de jubilación, un dominio donde los datos regulatorios son abundantes pero los recursos de inspección son limitados.

El modelo se entrenó y evaluó una única vez sobre 584.775 planes, comparando una regla simple (haber llegado tarde el año anterior), una regresión logística y un modelo de gradient boosting. La versión de gradient boosting alcanza una precisión del 44,3% en el 1% de planes con mayor riesgo, frente al 4,2% de base aleatoria. Se distribuye con pesos en formato JSON (modelo logístico) y joblib (gradient boosting), e incluye una variante logística portable a cualquier lenguaje.

Es relevante porque demuestra que los datos regulatorios tabulares abiertos permiten construir modelos de priorización interpretables y desplegables sin infraestructura de GPU, pensados para investigación, docencia y asesoramiento, no para acusar a empleadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting y regresion logistica (scikit-learn) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, sin contexto textual) |
| Tipos de cuantizacion | no disponible (no aplica; pesos en JSON y joblib) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | JSON (regresion logistica) y joblib (gradient boosting) |

## Arquitectura y entrenamiento

El modelo emplea dos aproximaciones de clasificación tabular sobre características derivadas de las declaraciones del formulario 5500-SF: una regresión logística cuyos coeficientes se exportan como números planos (intercepto, medias de escalado y coeficientes por característica numérica, más coeficientes de sector y estado), y un modelo de gradient boosting de scikit-learn. Las características capturan el historial de depósitos del plan, sector y estado, entre otras. No se dispone de información sobre el número exacto de árboles, profundidad, hiperparámetros ni proceso de validación interno en la información proporcionada.

El entrenamiento se realizó sobre las declaraciones de 2023 del formulario 5500-SF para predecir nuevos retrasos en 2024, con un conjunto de prueba de 584.775 planes. No se documenta el uso de RLHF, DPO ni datos sintéticos. La innovación práctica destacable es la portabilidad del modelo logístico (ejecutable en cualquier lenguaje con aritmética básica) y la publicación del código de reentrenamiento en un repositorio de GitHub.

## Capacidades

- Clasificación binaria tabular: predice la probabilidad de que un plan de 401(k) pequeño declare un nuevo retraso en el depósito al año siguiente.
- Puntuación de riesgo por plan a partir de características numéricas, de sector y de estado.
- Modelo logístico interpretable con coeficientes exportables a JSON para implementación en cualquier lenguaje.
- Modelo de gradient boosting con mayor precisión en la cola de riesgo (1% y 5% más riesgoso).
- No dispone de capacidades de generación de texto, código, matemáticas avanzadas, visión, audio ni tool calling.
- No es un modelo multilingüe ni conversacional; su salida es una puntuación de probabilidad o una clasificación.

## Casos de uso

- Priorización de auditorías internas: un asesor de planes puede ordenar a sus clientes por probabilidad de nuevo retraso y revisar primero el 1% de mayor riesgo, donde la precisión alcanza el 44,3%.
- Investigación académica en cumplimiento regulatorio: el modelo y el código de reentrenamiento permiten reproducir el análisis sobre datos públicos del DOL y estudiar factores asociados al retraso en depósitos.
- Docencia en machine learning tabular: sirve como ejemplo completo de flujo con scikit-learn, desde características regulatorias hasta métricas de average precision y precisión en la cola.
- Integración en paneles de supervisión: la regresión logística en JSON puede incrustarse en cualquier lenguaje o servicio sin dependencias de Python para puntuar planes en tiempo real.
- Análisis exploratorio de riesgo: la aplicación Plan Health Explorer en Hugging Face Spaces permite consultar la puntuación de planes concretos y entender los factores de riesgo.
- Evaluación comparativa de enfoques: la comparación entre regla simple, regresión logística y gradient boosting permite justificar decisiones de modelado en dominios regulatorios.
- Detección temprana de planes con historial limpio: aunque la precisión es baja (15% en el 1% más riesgoso con 2023 limpio), el modelo puede señalizar casos a revisar manualmente.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de prueba de 584.775 planes (DOL Form 5500-SF, declaraciones de 2023 prediciendo 2024):

| Método | Nuevamente tarde en 2024, 1% más riesgoso | Nuevamente tarde en 2024, 5% más riesgoso | Average precision |
|---|---|---|---|
| Regla simple: tarde el año anterior | 29,6% | 29,6% | 0,150 |
| Regresión logística (`logistic.json`) | 41,2% | 31,9% | 0,222 |
| Gradient boosting | 44,3% | 32,8% | 0,247 |
| Selección aleatoria (base) | 4,2% | 4,2% | no disponible |

Métricas del model-index oficial:

| Métrica | Valor |
|---|---|
| Average precision (gradient boosting) | 0,247 |
| Precisión en el 1% más riesgoso (gradient boosting) | 0,443 |

Ambos resultados figuran como no verificados en el model-index.

## Requisitos de hardware

- VRAM: no aplica; el modelo es tabular y se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier máquina consumer: el modelo logístico en JSON es un conjunto de coeficientes y el gradient boosting es un fichero joblib de scikit-learn.
- Opciones de despliegue: Python con scikit-learn (gradient boosting y regresión logística), o cualquier lenguaje para el modelo logístico en JSON (implementación aritmética directa).
- Latencia y throughput: no disponible en la información proporcionada. La puntuación de un lote de cientos de miles de planes puede ejecutarse en CPU, pero no se reportan tiempos concretos.
- Carga de joblib: los ficheros joblib pueden ejecutar código al abrirse; cargar solo ficheros de confianza o reentrenar con el código del repositorio.

## Comparativa con modelos similares

No se han encontrado modelos comparables de clasificación tabular para predicción de retrasos en planes de 401(k) en la información proporcionada. La comparación interna del propio autor es la siguiente:

| Modelo | Precisión en 1% más riesgoso | Average precision | Licencia |
|---|---|---|---|
| Regla simple (línea base) | 29,6% | 0,150 | no aplica |
| Regresión logística (`logistic.json`) | 41,2% | 0,222 | MIT |
| Gradient boosting (Late Again) | 44,3% | 0,247 | MIT |

No se dispone de comparación con modelos externos de la misma tarea.

## Limitaciones y advertencias

- El modelo predice lo que un empleador declarará, no lo que realmente ocurrió; un plan que nunca admite un problema aparenta estar limpio.
- Incluso en el 1% de mayor riesgo, más de la mitad de los planes no experimentaron un nuevo retraso.
- Los retrasos de primera vez son difíciles de predecir: precisión del 15% en el 1% más riesgoso de planes con 2023 limpio.
- Calibración: el modelo sobreestimó en 2024; en la décima parte más riesgosa esperaba un 29% y solo un 22% fueron efectivamente nuevos retrasos. Debe usarse la ordenación, no el porcentaje.
- Si un plan repite el mismo importe en dólares, se trata como un fallo antiguo arrastrado y no como un retraso nuevo.
- Uso previsto limitado a investigación, docencia y priorización de preguntas; no debe usarse para nombrar o acusar a empleadores ni para ninguna decisión sobre una persona.
- No es asesoramiento legal, fiscal ni de inversión.
- El modelo logístico asume el tratamiento documentado de características numéricas y de sector/estado; cualquier uso fuera de ese esquema requiere reentrenamiento.
- Licencia MIT: uso comercial permitido, pero no se garantiza adecuación para fines regulatorios.
- Características de joblib: los ficheros pueden ejecutar código al abrirse; solo cargar fuentes de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/Torres1980/late-again
- Código y resultados completos: https://github.com/RTorres1980/late-again
- Rama de resultados (modelo gradient boosting): https://github.com/RTorres1980/late-again/tree/results
- Informe asociado (Zenodo): https://doi.org/10.5281/zenodo.25644405
- Demo Plan Health Explorer: https://huggingface.co/spaces/Torres1980/plan-health-explorer
- Arc Intelligence: https://arcintelligence.net/
