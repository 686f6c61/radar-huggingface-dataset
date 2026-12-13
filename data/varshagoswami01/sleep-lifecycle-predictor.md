# varshagoswami01/sleep-lifecycle-predictor

## Resumen

Sleep Lifecycle Predictor es un clasificador tabular binario desarrollado por el usuario varshagoswami01 y publicado en Hugging Face. Su objetivo es determinar si una persona mantiene un estilo de vida saludable (clase 1) o no saludable (clase 0) a partir de parametros de sueno, actividad fisica, niveles de estres, constantes vitales y datos demograficos. No es un modelo de lenguaje ni una red neuronal: se trata de un pipeline de scikit-learn basado en un Random Forest Classifier, empaquetado para inferencia directa.

El modelo se entrena sobre el dataset publico Sleep Health and Lifestyle y define la etiqueta objetivo mediante una regla fisiologica explicita: se considera saludable a quien duerme al menos 7 horas, puntua su calidad de sueno con 7 o mas sobre 10, realiza al menos 60 minutos diarios de actividad fisica y declara un nivel de estres de 5 o menos sobre 10. Esta definicion determinista de la etiqueta es relevante para interpretar los resultados, ya que explica en gran medida el rendimiento reportado.

Su relevancia practica es limitada pero concreta: sirve como ejemplo reproducible de pipeline tabular de salud con scikit-learn, con un tamaño de repositorio practicamente nulo (0.0 GB), licencia MIT y dependencias minimas (scikit-learn, pandas, joblib, numpy). No dispone de descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier dentro de un pipeline de scikit-learn |
| Parametros totales | no disponible (no es un modelo neuronal; el numero de arboles y su profundidad no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no aplica (no hay pesos neuronales; el artefacto es un fichero .pkl de joblib) |
| Idiomas soportados | no disponible (la model card declara `en`, pero el modelo no procesa texto libre; las categorias de entrada estan en ingles) |
| Licencia | MIT |
| Formato de pesos | `.pkl` serializado con joblib (pipeline completo) |

## Arquitectura y entrenamiento

La arquitectura es un Random Forest Classifier integrado en un pipeline de scikit-learn que encapsula el preprocesamiento y el estimador. El pipeline acepta variables categoricas en crudo (Gender, Occupation) y numericas (Age, Sleep Duration, Quality of Sleep, Physical Activity Level, Stress Level, Heart Rate, Daily Steps, Systolic_BP, Diastolic_BP). Se excluyen explicitamente Person ID, Sleep Disorder y BMI Category; la presion arterial se descompone en componentes sistolica y diastolica.

El entrenamiento se realizo sobre el Sleep Health and Lifestyle Dataset con una particion estratificada 80/20 (`random_state=42`) y balanceo de clases. El conjunto de test resultante contiene 75 muestras (46 de clase 0 y 29 de clase 1). No se documentan el numero de estimadores, la profundidad maxima, los criterios de impureza ni si hubo busqueda de hiperparametros. Tampoco se describe ningun proceso de validacion cruzada, calibracion probabilistica ni regularizacion adicional. La innovacion tecnica es nula por diseno: se trata de un modelo clasico de aprendizaje supervisado aplicado a un problema tabular pequeno.

## Capacidades

- Clasificacion binaria tabular: asigna la etiqueta Healthy (1) o Unhealthy (0) a un perfil individual.
- Prediccion de probabilidad por clase mediante `predict_proba`, util para umbralizar decisiones.
- Aceptacion de categorias textuales en crudo (genero, ocupacion) gracias al preprocesamiento integrado en el pipeline.
- Manejo de once variables de entrada heterogeneas (numericas enteras, flotantes y categoricas).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene capacidades multilingues: las categorias de entrada estan fijadas en ingles.
- No dispone de modo thinking, vision, audio ni generacion de texto.

## Casos de uso

- Triaje preliminar en aplicaciones de bienestar: el modelo puede etiquetar perfiles de usuarios a partir de datos de wearables (horas de sueno, pasos diarios, frecuencia cardiaca) para segmentar poblaciones en campanas de salud preventiva.
- Prototipado rapido de pipelines tabulares de salud: sirve como referencia reproducible de como empaquetar preprocesamiento y estimador en un unico artefacto joblib desplegable en Hugging Face.
- Docencia y formacion en ciencia de datos: util para ilustrar particiones estratificadas, matrices de confusion y evaluacion con metricas por clase sobre un dataset publico conocido.
- Filtro previo en estudios observacionales: permite preseleccionar cohortes con perfil saludable o no saludable antes de aplicar analisis estadisticos mas costosos.
- Integracion en dashboards de seguimiento: al ser un `.pkl` ligero, puede ejecutarse en el backend de una aplicacion web sin GPU ni infraestructura de inferencia especializada.
- Validacion de reglas de negocio en seguros o programas corporativos de bienestar: el modelo puede contrastar la clasificacion derivada de reglas fisiologicas con la aprendida por el bosque aleatorio para detectar discrepancias.
- Generacion de variables derivadas en feature stores: la probabilidad predicha puede incorporarse como feature adicional en modelos posteriores de riesgo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Metrica | Valor | Verificado |
|---|---|---|
| Accuracy | 1.00 | No |
| F1 Score | 1.00 | No |

Informe de clasificacion sobre el conjunto de test (75 muestras):

| Clase | Precision | Recall | F1-Score | Soporte |
|---|---|---|---|---|
| 0 (Unhealthy) | 1.00 | 1.00 | 1.00 | 46 |
| 1 (Healthy) | 1.00 | 1.00 | 1.00 | 29 |
| Exactitud global | — | — | 1.00 | 75 |
| Media macro | 1.00 | 1.00 | 1.00 | 75 |
| Media ponderada | 1.00 | 1.00 | 1.00 | 75 |

Matriz de confusion reportada: 46 verdaderos negativos, 29 verdaderos positivos, cero falsos positivos y cero falsos negativos.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con un consumo de memoria del orden de decenas de megabytes para el pipeline serializado.
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos portatiles de gama baja y entornos serverless con limites de memoria reducidos.
- Opciones de despliegue: script Python con joblib, API REST con FastAPI o Flask, funcion serverless (AWS Lambda, Cloud Functions), o carga directa desde Hugging Face Hub con `hf_hub_download`.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del modelo (bosque aleatorio sobre 11 features) se espera latencia de milisegundos por muestra en CPU, aunque no se aportan mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, dentro del ecosistema de Hugging Face existen otros clasificadores tabulares de salud basados en scikit-learn o XGBoost, pero no se han facilitado datos de parametros, contexto ni rendimiento que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sleep Lifecycle Predictor | no disponible | no aplica | Accuracy 1.00 (declarado, no verificado) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento perfecto (accuracy y F1 de 1.00) es altamente sospechoso: la etiqueta objetivo se define mediante reglas deterministas sobre las mismas variables que se usan como features, lo que provoca fuga de informacion (label leakage) y explica el ajuste perfecto. No debe interpretarse como capacidad predictiva real sobre poblaciones nuevas.
- El conjunto de test es muy pequeno (75 muestras) y procede de una unica particion, sin validacion cruzada ni conjunto de validacion independiente.
- El dataset de origen es limitado y probablemente poco representativo; no se documenta su procedencia geografica, tamano total ni proceso de recogida.
- Riesgo de sesgo demografico: las variables Gender, Age y Occupation pueden inducir discriminacion por sexo, edad o profesion si el modelo se usa para decisiones reales.
- No debe emplearse como herramienta de diagnostico medico ni para decisiones clinicas; es un clasificador de estilo de vida, no un dispositivo medico.
- Las categorias de entrada estan en ingles y el vocabulario de Occupation esta cerrado al del dataset de entrenamiento; valores no vistos pueden degradar el preprocesamiento.
- La licencia MIT permite uso comercial, pero no exime de responsabilidad sobre el uso de datos personales de salud (RGPD en la UE).
- No hay soporte para texto libre, imagenes ni audio; cualquier caso de uso fuera de la clasificacion tabular queda fuera de su alcance.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/varshagoswami01/sleep-lifecycle-predictor
- Dataset Sleep Health and Lifestyle (referenciado en la model card, sin enlace directo proporcionado): no disponible
- Paper o publicacion tecnica: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
