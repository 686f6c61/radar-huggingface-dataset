# thrilokkotapati/sms-spam-detector

## Resumen

El modelo `thrilokkotapati/sms-spam-detector` es un clasificador de texto binario orientado a la deteccion de mensajes SMS fraudulentos (spam). Lo desarrolla el usuario de Hugging Face thrilokkotapati y se distribuye con licencia MIT. No se trata de un modelo de lenguaje generativo ni de una red neuronal profunda: es un pipeline clasico de scikit-learn que combina vectorizacion TF-IDF con un clasificador lineal, entrenado sobre el conjunto de datos publico UCI SMS Spam Collection.

El problema que aborda es el filtrado de mensajes no deseados en canales de mensajeria corta, un caso de uso clasico de clasificacion de texto con clases desbalanceadas (spam frente a ham). Su relevancia es fundamentalmente didactica: el autor lo presenta explicitamente como un clasificador de aprendizaje y demostracion, no como un filtro de seguridad listo para produccion.

La informacion disponible es muy limitada: no se especifican parametros, longitud de contexto, idiomas soportados ni resultados de benchmarks. La model card se limita a describir el flujo de entrenamiento (descarga del dataset UCI, particion estratificada, evaluacion con precision/recall/F1 y guardado del pipeline) y una aplicacion de demostracion en Streamlit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: vectorizacion TF-IDF + clasificador lineal |
| Parametros totales | no disponible (modelo no neuronal; el numero de caracteristicas depende del vocabulario TF-IDF ajustado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion a nivel de documento/mensaje, sin ventana definida) |
| Tipos de cuantizacion | no aplica (no hay pesos neuronales que cuantizar) |
| Idiomas soportados | no disponible (el dataset UCI SMS Spam Collection esta mayoritariamente en ingles) |
| Licencia | MIT |
| Formato de pesos | artefacto serializado de scikit-learn (por ejemplo, pickle/joblib); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un clasico "bag of words" con ponderacion TF-IDF seguido de un clasificador lineal. El script `train.py` descarga automaticamente el dataset publico UCI SMS Spam Collection si no existe una copia local, realiza una particion estratificada de retencion (holdout), imprime las metricas de precision, recall y F1 y guarda el pipeline ajustado como artefacto. La aplicacion Streamlit (`app.py`) consume ese artefacto para servir predicciones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de su origen UCI, ni sobre el uso de tecnicas de ajuste fino como RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se detalla el clasificador lineal concreto empleado (regresion logistica, SVM lineal u otro) ni los hiperparametros de vectorizacion.

## Capacidades

- Clasificacion binaria de texto (spam frente a ham) a nivel de mensaje.
- Vectorizacion TF-IDF para representar el texto de entrada.
- Evaluacion con metricas de precision, recall y F1 mediante particion estratificada.
- Servicio de inferencia mediante aplicacion Streamlit.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues no documentadas; el dataset de origen es predominantemente en ingles.

## Casos de uso

- Filtrado de SMS en prototipos: el pipeline puede clasificar mensajes entrantes como spam o ham para validar rapidamente una idea de producto antes de invertir en un modelo mas complejo.
- Demostracion educativa de NLP clasico: sirve para ilustrar el flujo completo de vectorizacion TF-IDF, particion estratificada y evaluacion con precision/recall/F1 en un curso o taller.
- Baseline de referencia: al ser un modelo sencillo y rapido de entrenar, puede usarse como linea base contra la que comparar clasificadores neuronales mas pesados en tareas de deteccion de spam.
- Etiquetado asistido de datos: puede preetiquetar grandes volumenes de mensajes para su posterior revision humana, gracias a su bajo coste computacional.
- Aplicacion de demostracion con Streamlit: el repositorio incluye `app.py`, lo que permite desplegar una interfaz interactiva para probar el clasificador sin infraestructura adicional.
- Experimentacion con datasets UCI: el script descarga el dataset automaticamente, lo que facilita reproducir el entrenamiento en entornos de investigacion o docencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el script de entrenamiento imprime precision, recall y F1, pero no incluye los valores numericos obtenidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un modelo de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier consumer GPU o incluso en equipos sin GPU dedicada.
- Opciones de despliegue: ejecucion directa con Python y scikit-learn, y aplicacion Streamlit (`streamlit run app.py`).
- Latencia y throughput estimados: no disponibles; al ser un clasificador lineal sobre TF-IDF, la inferencia es de orden de milisegundos por mensaje en CPU, aunque no se aportan mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| thrilokkotapati/sms-spam-detector | TF-IDF + clasificador lineal (scikit-learn) | no disponible | MIT | Hugging Face |
| Clasificadores TF-IDF + regresion logistica genericos | TF-IDF + regresion logistica | no disponible | variable | multiples repositorios |
| Modelos transformer de clasificacion (por ejemplo, BERT base ajustado) | Transformer encoder | 512 tokens tipicos | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- El propio autor advierte que es un clasificador de aprendizaje y demostracion y que no debe tratarse como filtro de seguridad sin validacion adicional.
- Riesgo de sesgo derivado del dataset UCI SMS Spam Collection, que no representa necesariamente la distribucion de mensajes de un entorno real.
- Riesgo de alucinacion no aplicable en sentido estricto (no genera texto), pero si de falsos positivos y falsos negativos en la clasificacion.
- Idiomas soportados no documentados; el rendimiento fuera del ingles es incierto.
- No se especifican los hiperparametros ni el clasificador lineal concreto, lo que dificulta la reproducibilidad exacta.
- Uso comercial permitido por la licencia MIT, pero sin garantias de idoneidad para produccion.
- Ausencia de benchmarks publicados que permitan evaluar su calidad de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thrilokkotapati/sms-spam-detector
- Dataset UCI SMS Spam Collection (referenciado en la model card): https://archive.ics.uci.edu/dataset/228/sms+spam+collection
- Documentacion de scikit-learn: https://scikit-learn.org
- Documentacion de Streamlit: https://streamlit.io
