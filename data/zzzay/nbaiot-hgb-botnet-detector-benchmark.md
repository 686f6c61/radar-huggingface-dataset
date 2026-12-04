# zzzay/nbaiot-hgb-botnet-detector-benchmark

## Resumen

El repositorio `zzzay/nbaiot-hgb-botnet-detector-benchmark` es un banco de pruebas reproducible de aprendizaje automatico para la clasificacion de trafico de botnets en entornos IoT, publicado por el autor zzzay. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un clasificador tabular basado en `HistGradientBoostingClassifier` de scikit-learn, serializado con joblib, que opera sobre las 115 caracteristicas estadisticas de trafico de red Kitsune del dataset UCI N-BaIoT.

El problema que aborda es la deteccion de trafico malicioso procedente de familias de malware IoT conocidas, concretamente Gafgyt y Mirai, frente a trafico benigno, empleando exclusivamente caracteristicas de flujo numericas en lugar de payloads de paquetes. El modelo se evalua en dos tareas: clasificacion binaria (benigno frente a ataque) y clasificacion multiclase (benigno frente a los distintos subtipos de ataque).

Su relevancia es metodologica mas que de rendimiento: el proyecto pone el foco en la prevencion de fuga de datos, el desbalanceo de clases y, sobre todo, la generalizacion entre dispositivos mediante un protocolo de evaluacion con un dispositivo excluido del entrenamiento. El autor declara explicitamente que es un benchmark academico y no un sistema de deteccion de intrusiones listo para produccion. El tamano del repositorio es practicamente nulo (0.0 GB), lo que sugiere que los artefactos publicados son ligeros o que el contenido aun no se ha subido por completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting sobre arboles de decision (`HistGradientBoostingClassifier` de scikit-learn) |
| Parametros totales | no disponible (el numero de arboles, profundidad y hojas no se detalla en la model card) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (formato joblib, no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificacion tabular, sin procesamiento de lenguaje) |
| Licencia | other (sin especificar terminos concretos en la model card) |
| Formato de pesos | joblib (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

La arquitectura es un `HistGradientBoostingClassifier`, la implementacion de gradient boosting de scikit-learn basada en histogramas de caracteristicas, disenada para entrenamiento eficiente sobre datos tabulares de tamano medio. El modelo consume 115 caracteristicas numericas de tipo `float32` derivadas de las Kitsune network traffic features, que describen propiedades estadisticas del trafico y no el contenido de los paquetes.

El pipeline de preparacion incluye la carga del dataset N-BaIoT, la seleccion de las 115 caracteristicas, la construccion de etiquetas y la eliminacion de filas duplicadas exactas para evitar que observaciones identicas se distribuyan entre particiones de entrenamiento y prueba. Se emplean dos protocolos de evaluacion: uno estratificado y otro con un dispositivo completo excluido del entrenamiento (device-held-out), orientado a medir la generalizacion a dispositivos no vistos. La model card no especifica el numero de muestras de entrenamiento, los hiperparametros del clasificador ni si se aplico calibracion o reequilibrio de clases; esos datos figuran como no disponibles.

## Capacidades

- Clasificacion binaria de flujo de red: distingue trafico benigno de trafico de ataque (Gafgyt o Mirai).
- Clasificacion multiclase: identifica el subtipo concreto de ataque frente a trafico benigno.
- Deteccion basada en caracteristicas estadisticas de flujo, sin necesidad de inspeccionar payloads.
- Evaluacion de generalizacion entre dispositivos mediante el protocolo device-held-out.
- Analisis de rendimiento bajo desbalanceo de clases, incluyendo clases minoritarias.
- Inferencia ligera sobre datos tabulares mediante utilidades de inferencia empaquetadas junto al modelo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Investigacion academica en deteccion de botnets IoT: el benchmark sirve como linea base reproducible para comparar clasificadores tabulares sobre las 115 caracteristicas Kitsune, con protocolos de particion documentados.
- Evaluacion de generalizacion entre dispositivos: el protocolo device-held-out permite estudiar si un modelo entrenado con ocho dispositivos detecta trafico de un noveno dispositivo no visto, un escenario critico en despliegues reales heterogeneos.
- Prototipado de pipelines de deteccion en entornos controlados: las utilidades de inferencia empaquetadas permiten integrar el clasificador en un laboratorio de seguridad para experimentar con flujos de red simulados.
- Estudio de desbalanceo de clases: el modelo y las particiones permiten analizar el comportamiento en subtipos de ataque poco representados, util para disenar estrategias de muestreo o ponderacion.
- Docencia en seguridad y machine learning: el repositorio ofrece un ejemplo completo de preparacion de datos, prevencion de fuga de informacion y evaluacion, adecuado para cursos practicos.
- Comparacion de representaciones de trafico: sirve como referencia para contrastar caracteristicas de flujo frente a caracteristicas de paquete o modelos de aprendizaje profundo en el mismo dataset.
- Analisis de viabilidad de modelos ligeros: al ser un clasificador tabular de bajo coste computacional, permite estimar si tecnicas clasicas bastan antes de invertir en arquitecturas mas pesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe las tareas y los protocolos de evaluacion, pero no incluye cifras de exactitud, precision, recall, F1 ni matrices de confusion.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un modelo tabular de scikit-learn que se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: ninguna necesaria. Cualquier GPU seria irrelevante para la inferencia de un `HistGradientBoostingClassifier`.
- Compatibilidad con GPU de consumo: si, en el sentido de que no se necesita GPU; el modelo cabe en cualquier equipo convencional.
- Opciones de despliegue: carga directa con joblib y scikit-learn en Python; integracion en servicios mediante FastAPI o Flask; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en general, la inferencia de gradient boosting sobre 115 caracteristicas es de orden de microsegundos a milisegundos por muestra en CPU, pero no se aportan mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de otros clasificadores sobre el mismo dataset ni referencias a modelos comparables, por lo que no es posible establecer una comparacion cuantitativa con alternativas como Random Forest, XGBoost o redes neuronales sobre N-BaIoT.

## Limitaciones y advertencias

- El propio autor declara que es un benchmark academico y no un sistema de deteccion o prevencion de intrusiones listo para produccion.
- Los resultados no deben interpretarse como evidencia de deteccion de ataques reales no vistos ni de botnets modernas; el dataset N-BaIoT refleja familias de malware concretas (Gafgyt y Mirai) en un conjunto cerrado de nueve dispositivos.
- No se documentan sesgos especificos, pero al entrenarse sobre un conjunto fijo de dispositivos y familias de ataque, el modelo puede no generalizar a otras topologias, dispositivos o variantes de malware.
- Riesgo de sobreajuste a las caracteristicas Kitsune y al entorno de captura del dataset original.
- La licencia es "other" sin terminos explicitos en la model card, por lo que el uso comercial queda sin definir y requiere consulta al autor.
- El repositorio figura con 0.0 GB, lo que plantea dudas sobre la disponibilidad efectiva de los artefactos; conviene verificar los ficheros antes de depender de ellos.
- No se especifican hiperparametros, tamano del conjunto de entrenamiento ni metricas, lo que limita la reproducibilidad declarada.
- No apto para tareas de lenguaje, vision, audio ni generacion de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzay/nbaiot-hgb-botnet-detector-benchmark
- Dataset UCI N-BaIoT: no se proporciona enlace directo en la informacion disponible (referencia: UCI Machine Learning Repository, N-BaIoT).
- Repositorio de codigo, paper o demo: no disponible en la informacion proporcionada.
