# teyfikoz/aeronavx-delay-model

## Resumen

AeroNavX Delay Model v2.0.0 es un modelo de predicción de retrasos de vuelos desarrollado por el usuario de Hugging Face teyfikoz y publicado bajo la librería `aeronavx`. No es un modelo de lenguaje, sino un modelo tabular exportado en formato ONNX que estima la probabilidad de retraso de un vuelo a partir de variables como la aerolínea, el aeropuerto de origen y destino, el mes, el día de la semana, la hora de salida y la distancia.

La versión 2.0.0 se entrenó con datos reales de Kaggle/BTS (`divyansh22/flight-delay-prediction`), aproximadamente 1,2 millones de vuelos correspondientes a enero de 2019 y enero de 2020, e incluye 17 aerolíneas y 353 aeropuertos reales. El autor reporta un AUC de 0,7005 para el clasificador, inferior al 0,73 obtenido en la versión 1.0 entrenada con datos sintéticos, lo que refleja la mayor dificultad de predecir sobre datos reales.

El modelo es relevante para proyectos de analítica aeronáutica y prototipado rápido de sistemas de alerta de retrasos, ya que ofrece una API sencilla en Python (`DelayModelLoader.predict`) y un formato ONNX portable. Su alcance es limitado: es un modelo tabular pequeño, sin contexto conversacional ni capacidades generativas, orientado exclusivamente a la tarea de clasificación de retrasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo tabular de clasificacion exportado a ONNX (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | en (ingles; etiquetas y campos en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, número de capas o parámetros). Se trata de un modelo tabular de clasificación binaria o de probabilidad de retraso, exportado a ONNX y consumido mediante la librería `aeronavx`. Las variables de entrada documentadas son `carrier`, `origin`, `dest`, `month`, `day_of_week`, `dep_hour` y `distance_km`.

El entrenamiento se realizó sobre el dataset `divyansh22/flight-delay-prediction` de Kaggle/BTS, con aproximadamente 1,2 millones de vuelos de enero de 2019 y enero de 2020. El conjunto cubre 17 aerolíneas y 353 aeropuertos reales. No se documenta el uso de técnicas de regularización, validación cruzada, balanceo de clases ni ajuste de hiperparámetros. La única métrica reportada es el AUC del clasificador (0,7005), comparada con el 0,73 de la versión 1.0 entrenada con datos sintéticos.

## Capacidades

- Predicción de probabilidad de retraso de vuelos a partir de variables tabulares (aerolínea, origen, destino, mes, día de la semana, hora de salida y distancia).
- Clasificación binaria o probabilística mediante un clasificador con AUC reportado de 0,7005.
- Inferencia portable mediante formato ONNX y la librería `aeronavx`.
- Soporte de 17 aerolíneas y 353 aeropuertos reales.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, modo thinking ni capacidades multilingües.

## Casos de uso

- Sistemas de alerta temprana en paneles de operaciones aeroportuarias: el modelo estima la probabilidad de retraso de un vuelo concreto a partir de su aerolínea, ruta y hora de salida, permitiendo priorizar avisos al personal de tierra.
- Prototipado de aplicaciones de viaje: integración en una API o servicio web que, dado un vuelo candidato, devuelve una probabilidad de retraso para mostrar al usuario una estimación orientativa.
- Análisis exploratorio de rutas: evaluación comparativa de la probabilidad de retraso entre distintos aeropuertos y aerolíneas para identificar rutas con mayor riesgo histórico.
- Investigación académica y docencia: ejemplo reproducible de pipeline tabular con datos reales de BTS y exportación a ONNX para estudiar el flujo completo de entrenamiento y despliegue.
- Integración en pipelines de datos: el formato ONNX permite ejecutar la inferencia en entornos con ONNX Runtime sin dependencias de frameworks de deep learning pesados.
- Filtrado previo en sistemas de gestión de reclamaciones: priorizar expedientes de pasajeros en función de la probabilidad de retraso estimada del vuelo afectado.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| AUC (clasificador) | 0,7005 | Sobre datos reales (v2.0.0) |
| AUC (version anterior) | 0,73 | Sobre datos sinteticos (v1.0) |

No se han publicado resultados de benchmarks adicionales (exactitud, precisión, recall, F1) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo tabular en ONNX de tamaño reducido (el repositorio ocupa 0,0 GB), es previsible que quepa en CPU y en cualquier GPU con muy poca memoria, aunque no se documenta.
- GPU recomendadas: no disponible; no requiere GPU para inferencia típica.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, aunque no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime y la librería `aeronavx` (`DelayModelLoader`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo tabular.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo es un clasificador tabular específico de retrasos de vuelos y no se han identificado alternativas documentadas con las que compararlo.

## Limitaciones y advertencias

- El AUC de 0,7005 indica un poder predictivo moderado; no debe interpretarse como una predicción fiable de retrasos individuales.
- El entrenamiento cubre únicamente enero de 2019 y enero de 2020, lo que limita la generalización a otras épocas del año y a patrones posteriores a la pandemia.
- Solo se documentan 17 aerolíneas y 353 aeropuertos; vuelos con aerolíneas o aeropuertos fuera de ese conjunto pueden no estar soportados o degradar la predicción.
- No se documenta el tratamiento de valores atípicos, clases desbalanceadas ni calibración de probabilidades.
- La licencia MIT permite uso comercial, pero el modelo se distribuye sin garantías y el autor no documenta validación en producción.
- El repositorio no presenta descargas ni likes en el momento de la consulta, lo que sugiere un proyecto incipiente y sin validación comunitaria.
- No es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento ni capacidades conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/teyfikoz/aeronavx-delay-model
- Dataset de entrenamiento: https://huggingface.co/datasets/divyansh22/flight-delay-prediction
