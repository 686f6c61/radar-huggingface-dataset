# parvin-r/terravex-satellite-ai

## Resumen

TERRAVEX AI es un clasificador de imagenes satelitales RGB desarrollado por el usuario parvin-r y publicado en Hugging Face bajo licencia MIT. A diferencia de los modelos de vision basados en redes neuronales profundas, emplea un enfoque clasico de aprendizaje automatico: extraccion de caracteristicas hechas a mano (histogramas RGB y estadisticas espaciales de color) combinada con una maquina de vectores soporte (SVM) con kernel RBF implementada en scikit-learn.

El modelo clasifica imagenes de 64 x 64 pixeles en 10 categorias de cobertura del suelo (bosque, rio, autopista, cultivo anual, mar o lago, vegetacion herbacea, industrial, residencial, cultivo permanente y pasto). Se entreno y evaluo sobre el dataset EuroSAT RGB, con 27.000 imagenes en total. Su relevancia es limitada pero clara como referencia educativa: demuestra un pipeline completo de clasificacion satelital con dependencias minimas y un modelo de peso reducido, sin necesidad de GPU.

El repositorio se publico en diciembre de 2026, no registra descargas ni likes, y el tamano del repo es de 0,0 GB, lo que sugiere que los artefactos del modelo (serializados con joblib) son muy pequenos o no estan incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SVM con kernel RBF sobre caracteristicas hechas a mano (histogramas RGB y estadisticas espaciales de color) |
| Parametros totales | No disponible (no es una red neuronal; el modelo es un clasificador SVM serializado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes de 64 x 64 pixeles) |
| Tipos de cuantizacion | No disponible (no aplica a modelos scikit-learn) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | joblib (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

El modelo no utiliza una red neuronal profunda. El pipeline consiste en tres etapas: extraccion de caracteristicas de la imagen (histogramas RGB y estadisticas espaciales de color), estandarizacion de las caracteristicas con StandardScaler y clasificacion mediante una SVM de kernel RBF. Toda la implementacion se realiza en Python con scikit-learn.

El entrenamiento se llevo a cabo sobre el dataset EuroSAT RGB, compuesto por 27.000 imagenes de 64 x 64 pixeles en tres canales RGB, repartidas en 21.600 imagenes de entrenamiento, 2.700 de validacion y 2.700 de test, con 10 clases balanceadas. No se documenta el numero de caracteristicas extraidas, la seleccion de hiperparametros de la SVM ni si se aplico validacion cruzada. Tampoco se menciona ningun tipo de ajuste fino posterior ni tecnicas de aumento de datos.

## Capacidades

- Clasificacion de imagenes satelitales RGB de 64 x 64 pixeles en 10 categorias de cobertura del suelo.
- Prediccion de una unica etiqueta por imagen (clasificacion multiclase, no multietiqueta).
- Aplicacion de escritorio de demostracion en Python Tkinter que permite seleccionar una imagen, previsualizarla, ejecutar la clasificacion y ver la categoria predicha.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No realiza deteccion de objetos ni deteccion de cambios entre imagenes.

## Casos de uso

- Docencia y aprendizaje de aprendizaje automatico: el pipeline completo (extraccion de caracteristicas, escalado y SVM) es un ejemplo didactico reproducible para introducir clasificacion de imagenes con scikit-learn sin requerir GPU ni frameworks profundos.
- Prototipado rapido de clasificacion de cobertura del suelo: investigadores pueden usar el modelo como linea base para comparar contra enfoques de deep learning sobre EuroSAT antes de invertir en entrenamiento con GPU.
- Clasificacion offline en entornos con recursos limitados: al ser un modelo joblib pequeno y no requerir GPU, puede ejecutarse en portatiles o equipos modestos para tareas exploratorias con imagenes de 64 x 64 pixeles.
- Analisis preliminar de imagenes europeas: para conjuntos de datos que sigan la distribucion de EuroSAT (condiciones geograficas europeas), el modelo ofrece una clasificacion rapida con una precision reportada del 81,81%.
- Integracion en aplicaciones de escritorio educativas: la demo Tkinter incluida sirve como plantilla para construir interfaces de analisis de imagenes satelitales con Python.
- Generacion de etiquetas iniciales para curación de datasets: las predicciones pueden usarse como preetiquetado de baja confianza en pipelines de anotacion, siempre con revision humana posterior dado el riesgo de error.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test reservado de EuroSAT RGB (2.700 imagenes):

| Metrica | Resultado |
|---|---:|
| Accuracy | 81,81% |
| Macro F1-score | 0,8102 |

Prueba manual de demostracion con 9 imagenes de test seleccionadas:

| Metrica | Resultado |
|---|---:|
| Predicciones correctas | 6 |
| Predicciones incorrectas | 3 |
| Accuracy observada | 66,67% |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo no requiere GPU.
- GPU recomendadas: no aplica; la inferencia se ejecuta en CPU.
- Cabe en cualquier consumer GPU y tambien en CPU, incluso en equipos de gama baja, dado el tamano reducido del clasificador SVM y de las caracteristicas extraidas.
- Opciones de despliegue: ejecucion directa con Python y scikit-learn cargando el artefacto joblib; la aplicacion de escritorio Tkinter incluida (`python scripts/terravex_app.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto / entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| TERRAVEX AI | SVM con caracteristicas hechas a mano | No es red neuronal | Imagen 64 x 64 RGB | Accuracy 81,81% en EuroSAT test | MIT |
| CNN entrenada en EuroSAT (referencia tipica de la literatura) | Red neuronal convolucional | No disponible en esta ficha | Imagen 64 x 64 RGB | No disponible en esta ficha | No disponible |
| ResNet-50 preentrenada con ajuste fino en EuroSAT | CNN profunda | ~25 M | Imagen 64 x 64 RGB | No disponible en esta ficha | No disponible |

No se dispone de datos verificados de modelos comparables en la informacion proporcionada; la comparativa anterior es solo orientativa por categoria de tarea y no incluye cifras de rendimiento de los alternativas.

## Limitaciones y advertencias

- El modelo se evaluo unicamente sobre EuroSAT, que refleja condiciones geograficas europeas; su rendimiento en imagenes de India o Tamil Nadu no ha sido validado.
- Clasifica imagenes individuales; no realiza deteccion de objetos ni deteccion de cambios.
- Las predicciones deben considerarse informacion de apoyo a la decision, no evaluaciones autoritativas de uso del suelo.
- Riesgo de confusion entre clases visualmente proximas (por ejemplo, cultivo anual frente a cultivo permanente, o vegetacion herbacea frente a pasto), coherente con una accuracy del 81,81% y una macro F1 de 0,8102.
- La prueba manual con 9 imagenes obtuvo un 66,67% de acierto, lo que sugiere variabilidad en casos concretos y refuerza la necesidad de revision humana.
- No se documentan sesgos especificos ni analisis por clase.
- La licencia MIT permite uso comercial sin restricciones, pero no hay garantia de idoneidad para aplicaciones criticas.
- El repositorio tiene 0,0 GB y no registra descargas; conviene verificar que los artefactos joblib entrenados esten efectivamente disponibles antes de integrarlo en produccion.
- No se especifica la version de scikit-learn ni de Python empleadas, lo que puede afectar la reproducibilidad al cargar el artefacto joblib.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parvin-r/terravex-satellite-ai
- Informe de prueba de la demo (referenciado en la model card): DEMO_TEST_REPORT.md (en el repositorio del modelo)
- Script de la aplicacion de escritorio: `scripts/terravex_app.py` (en el repositorio del modelo)
- Dataset EuroSAT RGB: no se proporciona enlace en la informacion disponible.
