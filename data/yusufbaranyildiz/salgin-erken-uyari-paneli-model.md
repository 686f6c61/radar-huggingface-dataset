# YusufBaranYildiz/salgin-erken-uyari-paneli-model

## Resumen

`salgin-erken-uyari-paneli-model` es un repositorio de artefactos de modelos entrenados por YusufBaranYildiz como parte del proyecto "Salgın Erken Uyarı Paneli" (panel de alerta temprana de brotes), asociado a un Space del mismo autor en Hugging Face. No se trata de un modelo generativo de lenguaje, sino de un paquete de dos modelos de machine learning clásico orientados a salud pública: un clasificador de riesgo regional y un modelo LSTM para tendencias de casos a corto plazo.

El repositorio almacena los ficheros entrenados de un flujo de notebooks (`outbreak_risk_model.pkl` y `outbreak_lstm_model.h5`), pensados para alimentar un panel que calcula indicadores de riesgo a partir de datos sintéticos de demostración y de ficheros CSV subidos por el usuario. Su relevancia es limitada: no hay pesos publicados en formato estándar, el tamaño del repositorio es de 0.0 GB, no tiene descargas ni likes, y la model card es mínima.

No se dispone de información sobre arquitectura interna, hiperparámetros, datos de entrenamiento, métricas ni licencia, por lo que esta ficha documenta únicamente lo que el autor declara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor indica un clasificador de machine learning y un LSTM; no se detalla el algoritmo del clasificador) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el LSTM opera sobre secuencias de series temporales cuya ventana no se especifica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | No disponible |
| Formato de pesos | `.pkl` (clasificador, probablemente scikit-learn) y `.h5` (LSTM, probablemente Keras/TensorFlow) |

## Arquitectura y entrenamiento

El autor describe dos componentes. El primero, `outbreak_risk_model.pkl`, es un modelo de clasificación de riesgo regional entrenado con machine learning; el formato `.pkl` sugiere serialización de Python (típicamente scikit-learn u otra librería compatible con pickle), pero no se especifica el algoritmo, el número de clases, las variables de entrada ni el tamaño del conjunto de entrenamiento.

El segundo, `outbreak_lstm_model.h5`, es una red LSTM para modelar tendencias de casos a corto plazo; el formato `.h5` corresponde a Keras/HDF5. No se documentan capas, unidades, función de pérdida, épocas, tasa de aprendizaje ni procedimiento de validación. Tampoco se indica si el entrenamiento se realizó con datos reales de vigilancia epidemiológica o exclusivamente con los datos sintéticos de demostración que menciona la model card. No hay información sobre técnicas de regularización, aumento de datos ni evaluación fuera de muestra.

## Capacidades

- Clasificación de riesgo regional a partir de datos tabulares o agregados por región (según la descripción del autor).
- Predicción de tendencia de casos a corto plazo mediante una red LSTM sobre series temporales.
- Cálculo de indicadores de riesgo en un panel a partir de datos sintéticos de demostración y de ficheros CSV cargados por el usuario.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica; el proyecto está etiquetado únicamente con el idioma turco.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Panel de vigilancia epidemiológica de demostración: los dos artefactos se cargan en el Space del autor para mostrar indicadores de riesgo por región y tendencias de casos a partir de CSV subidos por el usuario, lo que permite validar el flujo de análisis sin datos reales.
- Prototipado de alertas tempranas en salud pública: el clasificador `.pkl` puede integrarse en un pipeline que asigne un nivel de riesgo a cada región a partir de variables agregadas, siempre que el esquema de entrada coincida con el usado en el entrenamiento.
- Análisis exploratorio de series de casos: el LSTM `.h5` permite generar una proyección a corto plazo de la evolución de casos para alimentar gráficos de tendencia en cuadernos de análisis.
- Docencia y formación en ciencia de datos aplicada a salud: el repositorio sirve como ejemplo reproducible de un flujo notebook-to-artifact con un clasificador y un modelo secuencial.
- Integración en cuadernos de investigación: los ficheros pueden cargarse con `pickle`/`joblib` y `tensorflow.keras.models.load_model` para reproducir los resultados del notebook original.
- Base para reentrenamiento con datos locales: al ser artefactos pequeños y de formato estándar, un equipo puede sustituir los datos sintéticos por datos propios y reentrenar ambos componentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tipo de artefactos (clasificador clásico y LSTM pequeño en `.h5`), la inferencia es viable en CPU.
- GPU recomendadas: no se especifican; no se requiere GPU para el clasificador y el LSTM puede ejecutarse en CPU o en cualquier GPU consumer.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer, aunque no hay datos de tamaño de los ficheros (el repositorio figura con 0.0 GB, lo que sugiere que los pesos podrían no estar realmente subidos o son de tamaño despreciable).
- Opciones de despliegue: carga directa en Python con `pickle`/`joblib` y Keras/TensorFlow; el autor lo despliega dentro de un Hugging Face Space. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de clasificación de riesgo de brotes o predicción LSTM de casos con características documentadas.

## Limitaciones y advertencias

- La model card no documenta licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso en producción.
- No se especifican los datos de entrenamiento ni si son reales o sintéticos; la propia model card menciona "datos sintéticos de demostración", lo que limita la validez de las predicciones fuera del entorno de demo.
- El repositorio figura con tamaño 0.0 GB y sin descargas ni likes; no hay evidencia de que los ficheros `.pkl` y `.h5` estén disponibles o sean reproducibles.
- No hay métricas de evaluación (precisión, recall, AUC, MAE, etc.), por lo que no es posible valorar el rendimiento real de ninguno de los dos modelos.
- El clasificador `.pkl` puede presentar riesgos de seguridad al deserializarse con `pickle`; debe cargarse solo desde fuentes de confianza.
- El LSTM no documenta la ventana de entrada, la frecuencia de muestreo ni el horizonte de predicción, lo que impide su uso fiable sin inspeccionar el código del notebook.
- El proyecto está orientado al idioma turco y a un contexto regional concreto; no hay garantía de generalización a otras poblaciones o sistemas de vigilancia.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling ni razonamiento multi-paso, por lo que no debe evaluarse con los criterios habituales de los LLM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/YusufBaranYildiz/salgin-erken-uyari-paneli-model
- Space del proyecto: https://huggingface.co/spaces/YusufBaranYildiz/salgin-erken-uyari-paneli
