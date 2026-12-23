# rajd9621/gati-form-quality

## Resumen

Gati form quality es un clasificador tabular supervisado, publicado por el usuario rajd9621, que resume una sesion de fisioterapia medida en una etiqueta de calidad de tres bandas (`good`, `minor_faults`, `major_faults`). No es un modelo de lenguaje ni una red neuronal profunda: se trata de un estimador de scikit-learn serializado con joblib que actua como capa de calibracion sobre un motor de medicion (el modulo `app/engine/module_a.py` del proyecto Gati), del que recibe angulos articulares, repeticiones, rango de movimiento, asimetria y errores de forma ya calculados.

El modelo no realiza diagnostico ni decide planes de cuidado; su funcion es agregar las metricas del motor en una banda unica para que el clinico vea una linea antes del detalle. Se entreno con 900 sesiones sinteticas generadas por simulador (`app/ml/simulate.py`), de las que 870 superaron el filtro de calidad y 30 fueron rechazadas, con una particion estratificada de 652 para entrenamiento y 218 para test. Las etiquetas provienen de la puntuacion del motor con ruido gaussiano (sigma 4) para modelar el desacuerdo entre evaluadores.

Su relevancia es acotada pero clara: sirve como ejemplo de integracion de un clasificador tabular ligero en un flujo clinico asistido, con trazabilidad de datos sinteticos, gestion explicita de rechazos y advertencias eticas en la propia model card. No hay datos de validacion externa con clinicos ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estimador de scikit-learn para clasificacion tabular (algoritmo concreto no disponible) |
| Parametros totales | No disponible (no es una red neuronal; el numero de parametros no aplica) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (entrada de 7 caracteristicas tabulares) |
| Tipos de cuantizacion | No aplica; el artefacto se distribuye serializado en joblib |
| Idiomas soportados | Ingles (etiquetas y documentacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | joblib (`form_quality.joblib`) |

Caracteristicas de entrada esperadas por el modelo:

| Feature | Significado |
|---|---|
| `reps` | Repeticiones que alcanzaron el angulo objetivo |
| `best_rom` | Rango de movimiento maximo alcanzado, en grados |
| `percent_of_norm` | Rango como porcentaje del valor normativo citado |
| `error_count` | Numero de reglas de forma incumplidas |
| `asymmetry` | Diferencia entre lados, en grados |
| `confidence` | Derivada de la porcion del cuerpo visible |
| `quality_score` | Puntuacion basada en reglas del motor |

## Arquitectura y entrenamiento

El modelo es un clasificador tabular de scikit-learn que opera sobre un vector de siete caracteristicas numericas y devuelve una de tres clases. La model card no especifica el algoritmo concreto (regresion logistica, arbol, bosque, gradient boosting, etc.), por lo que este dato queda como no disponible. El artefacto se carga con `joblib.load` y expone `predict` y `predict_proba`, lo que indica que el estimador soporta probabilidades por clase.

El entrenamiento se realizo integramente sobre datos sinteticos: 900 sesiones generadas por `app/ml/simulate.py`, que construye secuencias de landmarks capaces de realizar una serie de angulos elegida y las puntua con el motor real. De esas 900, 870 pasaron el filtro de calidad de datos y 30 fueron rechazadas, ejercitando la ruta de rechazo en lugar de evitarla. La particion resultante fue de 652 sesiones para entrenamiento y 218 para test, estratificada. Las etiquetas se derivaron de la puntuacion del motor anadiendo ruido gaussiano con sigma 4 para simular la variabilidad entre evaluadores en los margenes entre bandas. No se menciona uso de RLHF, DPO ni tecnicas de ajuste fino; tampoco hay innovaciones tecnicas destacables mas alla de la propia integracion con el motor de medicion.

## Capacidades

- Clasificacion tabular en tres bandas de calidad de forma: `good`, `minor_faults` y `major_faults`.
- Salida de probabilidades por clase mediante `predict_proba`, util para umbralizar o priorizar revision.
- Agregacion de metricas de sesion de fisioterapia (repeticiones, rango de movimiento, porcentaje de la norma, errores de forma, asimetria, confianza y puntuacion del motor) en una unica etiqueta.
- Integracion directa con el motor de medicion del proyecto Gati, que aporta las caracteristicas de entrada.
- Ejecucion en CPU sin dependencias de GPU ni de frameworks de deep learning.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, function calling ni flujos de agentes multi-paso.
- Capacidad multilingue limitada al ingles en etiquetas y documentacion.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Resumen de sesion para el fisioterapeuta: el modelo recibe las metricas ya calculadas por el motor y devuelve una banda que el clinico ve como primera linea de un informe, antes de revisar los numeros subyacentes. Es adecuado porque reduce el tiempo de lectura sin sustituir la interpretacion clinica.
- Priorizacion de revision en una lista de sesiones: usando `predict_proba`, el sistema puede ordenar las sesiones por probabilidad de `major_faults` para que el profesional revise primero las mas dudosas, dado que la clase `major_faults` tiene bajo recall (0,39) y conviene tratarla como senal de alerta.
- Panel de seguimiento de adherencia y calidad tecnica: agregar las bandas por paciente y semana permite detectar deterioro en el rango de movimiento o aumento de errores de forma, siempre acompanado de las mediciones originales.
- Control de calidad del propio pipeline de medicion: al clasificar sesiones simuladas y reales, las discrepancias entre la banda predicha y la puntuacion del motor pueden senalar fallos en la extraccion de landmarks o en el filtro de confianza.
- Filtrado previo en herramientas de rehabilitacion remota: sesiones con `confidence` baja o bandas inconsistentes pueden marcarse para revision humana antes de generar un informe, evitando conclusiones sobre datos incompletos.
- Prototipado e investigacion: al ser un artefacto ligero en joblib y con licencia Apache 2.0, sirve como linea base reproducible para comparar futuros modelos entrenados con datos reales y validados por clinicos.
- Educacion y demostracion: permite ilustrar en un entorno docente como se descompone una evaluacion de forma en metricas y como se agregan en una etiqueta, con la advertencia explicita de que no es un dispositivo diagnostico.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado (218 sesiones), segun la model card:

| Metrica | Valor |
|---|---|
| Accuracy | 0,881 |
| Macro F1 | 0,769 |
| F1 clase `good` | 0,924 |
| F1 clase `minor_faults` | 0,901 |
| F1 clase `major_faults` | 0,483 |
| Recall clase `major_faults` | 0,39 |
| Soporte clase `major_faults` | 18 |

La importancia de caracteristicas esta dominada por `percent_of_norm` y `quality_score`, lo que es coherente con una capa de agregacion sobre el motor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque el modelo no es un modelo de lenguaje; no hay comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleracion por GPU.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada, dado el tamano del repositorio (0,0 GB reportados) y la naturaleza del artefacto joblib.
- Opciones de despliegue: carga directa con `joblib.load` en Python, integracion en un servicio web o API del proyecto Gati, o inclusion en un pipeline de scikit-learn. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del estimador tabular se espera una latencia muy baja por muestra, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificadores tabulares de calidad de forma en fisioterapia) ni resultados de benchmarks que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Datos de entrenamiento sinteticos: las distribuciones provienen de un simulador, no de personas. No se representan el ruido real de camara, las oclusiones, la ropa holgada ni los movimientos atipicos.
- Clase mas debil: `major_faults` tiene un recall de 0,39 y un F1 de 0,483 con solo 18 casos de soporte. Los falsos negativos en esta clase son el error mas costoso, por lo que la prediccion debe acompanarse siempre de las mediciones subyacentes.
- Sin validacion externa: ningun clinico ha valorado estas sesiones. La propia model card indica que esa es la siguiente etapa antes de cualquier uso real.
- Valores normativos poblacionales: los promedios no tienen en cuenta edad, sexo, historial de lesiones ni linea base del paciente.
- Uso previsto restringido: ranking y resumen de sesiones para un fisioterapeuta que leera los numeros; queda fuera de alcance el diagnostico de cualquier condicion, la decision de un plan de cuidado, el uso en ninos o en poblaciones no representadas en los valores normativos, y cualquier uso sin un clinico en el bucle.
- Riesgo de interpretacion: la banda es un resumen, no un juicio sobre la persona; los informes del proyecto incluyen una linea que aclara que son mediciones, no diagnosticos.
- Privacidad: no se almacena video; los fotogramas se procesan en memoria y se descartan.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; no obstante, las restricciones de uso previsto y la ausencia de validacion clinica desaconsejan cualquier despliegue en produccion sanitaria sin revision profesional.
- Idiomas: solo ingles en etiquetas y documentacion; no hay soporte multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/rajd9621/gati-form-quality
- Repositorio, paper o demo adicionales: no disponibles en la informacion proporcionada.
