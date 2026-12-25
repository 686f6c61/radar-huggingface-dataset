# SafaaYaseer/diabetes-risk-model

## Resumen

El modelo `SafaaYaseer/diabetes-risk-model` es un pequeño Transformer de clasificación tabular binaria desarrollado por el usuario SafaaYaseer para estimar el riesgo de diabetes a partir de seis variables clínicas del conjunto de datos Pima Indians Diabetes. Con apenas 1.918 parámetros, emplea auto-atención multi-cabeza (2 cabezas) sobre representaciones vectoriales de 16 dimensiones por variable, seguido de capas densas con conexiones residuales y normalización de capa.

El problema que aborda es la predicción de diabetes tipo 2 en población concreta (mujeres de ascendencia Pima, mayores de 21 años) usando únicamente mediciones tabulares: embarazos, glucosa, presión arterial, IMC, función de pedigrí diabético y edad. Es relevante como ejemplo didáctico de aplicación de mecanismos de atención a datos tabulares en Keras/TensorFlow, con un pipeline de limpieza documentado y una demo interactiva en Hugging Face Spaces.

El modelo se distribuye en formato nativo de Keras (`model.keras`) y como `model.json` para inferencia en navegador, con licencia MIT. No es un modelo de propósito general: es un clasificador específico de un único conjunto de datos clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tabular con auto-atención multi-cabeza (2 cabezas), feed-forward denso (2 capas de 16), conexiones residuales y layer normalization |
| Parámetros totales | 1.918 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 6 características fijas) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (etiqueta `en` en metadatos; sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | `model.keras` (Keras nativo), `model.json` (para demo web) |

## Arquitectura y entrenamiento

El modelo transforma cada una de las seis variables de entrada en un vector de 16 dimensiones (tokens tabulares), aplica auto-atención multi-cabeza con dos cabezas para que cada variable atienda a las demás, y pasa el resultado por un bloque feed-forward con dos capas densas de 16 neuronas, con conexiones residuales y layer normalization en ambos bloques. Finalmente promedia los seis vectores y aplica una sigmoide para obtener la puntuación de riesgo.

El entrenamiento usa el optimizador Adam y pérdida de entropía cruzada binaria con pesos de clase (el 35 % de las filas son positivas), con early stopping sobre la pérdida de validación. El pipeline de datos incluye: eliminación de duplicados, tratamiento de ceros en Glucose, BloodPressure y BMI como valores faltantes, descarte de Insulin y SkinThickness (con 49 % y 30 % de valores ausentes respectivamente), partición estratificada train/validación/test, imputación con medianas del conjunto de entrenamiento, recorte de valores atípicos a límites de 1,5 IQR y escalado a media 0 y desviación estándar 1 dentro de la red. El autor indica que el recorte de atípicos no mejoró el ROC-AUC en 12 particiones aleatorias.

## Capacidades

- Clasificación binaria tabular de riesgo de diabetes a partir de seis variables clínicas.
- Auto-atención sobre variables de entrada (mecanismo interpretable de atención entre características).
- Inferencia en navegador mediante `model.json`.
- Soporte de tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: demo interactiva en Hugging Face Spaces; sin modo de razonamiento, visión ni audio.

## Casos de uso

- **Triaje exploratorio en entornos clínicos de investigación:** el modelo puede puntuar pacientes con las seis variables disponibles (glucosa, presión arterial, IMC, etc.) para priorizar cribados en estudios epidemiológicos con población comparable a la del dataset Pima.
- **Educación y docencia en machine learning aplicado a salud:** sirve como ejemplo reproducible de Transformer tabular con auto-atención, con notebook en Colab, pipeline de limpieza documentado y código de entrenamiento (`train.py`) apto para cursos de deep learning.
- **Prototipado de aplicaciones web de salud:** la demo en Spaces y el `model.json` permiten integrar el modelo en un frontend de comprobación rápida de riesgo sin servidor backend, útil para demostraciones y validaciones de concepto.
- **Comparación de arquitecturas en datos tabulares pequeños:** con 1.918 parámetros y resultados comparados frente a una red densa simple, es útil como referencia para evaluar si la auto-atención aporta ventajas frente a modelos densos en datasets tabulares reducidos.
- **Investigación sobre calibración y métricas clínicas:** el modelo documenta recall (0,815) y puntuaciones ponderadas por clase no calibradas, lo que lo convierte en un caso de estudio para discutir calibración de probabilidades en modelos de cribado.
- **Base para pipelines de reentrenamiento en datos propios:** el código de limpieza y entrenamiento permite adaptarlo a otros conjuntos de datos tabulares binarios manteniendo la misma arquitectura, como cribado de otras patologías con variables numéricas.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false`) sobre el split de test (n=154) del dataset Pima Diabetes (cleaned):

| Métrica | Transformer | Red densa simple |
|---|---|---|
| ROC-AUC | 0,826 | 0,803 |
| Accuracy | 0,779 | 0,766 |
| Recall | 0,815 | 0,778 |
| F1 | 0,721 | 0,700 |

El autor advierte que el conjunto de test es pequeño (154 muestras), por lo que diferencias de esta magnitud pueden variar con otra partición.

## Requisitos de hardware

- **VRAM estimada:** despreciable (menos de 1 MB para los pesos, 1.918 parámetros) para inferencia; consumo mínimo en CPU.
- **GPU recomendadas:** no se requiere GPU; cualquier CPU moderna ejecuta la inferencia en milisegundos.
- **¿Cabe en GPU consumer?** Sí, con enorme margen, en cualquier GPU, integrada o dedicada, e incluso en CPU.
- **Opciones de despliegue:** Keras/TensorFlow (`model.keras`), ejecución en navegador con `model.json`, y Hugging Face Spaces; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput estimados:** no disponibles en la información proporcionada, aunque dado el tamaño (1.918 parámetros) la inferencia por muestra es prácticamente instantánea en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SafaaYaseer/diabetes-risk-model | 1.918 | 6 variables tabulares | ROC-AUC 0,826, Accuracy 0,779 (test n=154) | MIT | Hugging Face |
| Red densa simple del mismo autor | No disponible | 6 variables tabulares | ROC-AUC 0,803, Accuracy 0,766 (test n=154) | MIT (mismo repo) | Hugging Face |
| Alternativas sobre Pima Indians Diabetes | No disponibles en la información proporcionada | — | — | — | — |

No se dispone en la información proporcionada de otros modelos comparables publicados en Hugging Face con arquitectura Transformer tabular sobre Pima Indians Diabetes; la única comparación empírica documentada es frente a la red densa simple del propio autor.

## Limitaciones y advertencias

- **Población restringida:** los datos cubren exclusivamente mujeres de ascendencia Pima mayores de 21 años; el modelo no debe aplicarse a otras poblaciones sin reentrenamiento y validación.
- **Probabilidad no calibrada:** la puntuación usa pesos de clase, por lo que no debe interpretarse como una probabilidad calibrada.
- **No apto para diagnóstico:** el autor indica explícitamente "Not for diagnosis".
- **Tamaño de muestra reducido:** el conjunto de test tiene 154 muestras; las métricas tienen alta incertidumbre y pueden variar con otras particiones.
- **Variables descartadas:** Insulin y SkinThickness se excluyen por valores ausentes del 49 % y 30 %, lo que limita la información disponible.
- **Sesgo de clase y desbalance:** el 35 % de filas positivas, mitigado con pesos de clase, que sesgan la salida hacia el recall (0,815) frente al F1 (0,721).
- **Sin idiomas ni uso conversacional:** no es un modelo de lenguaje; no soporta generación de texto, tool calling ni agentes.
- **Licencia MIT:** permite uso comercial y modificación con atribución y aviso de licencia, pero la limitación clínica y poblacional persiste independientemente de los términos legales.
- **Reproducibilidad:** no se indican semillas ni versiones exactas de TensorFlow/Keras para reproducir los resultados numéricos.

## Enlaces

- [Hugging Face: SafaaYaseer/diabetes-risk-model](https://huggingface.co/SafaaYaseer/diabetes-risk-model)
- [Demo interactiva en Hugging Face Spaces](https://huggingface.co/spaces/SafaaYaseer/Diabetes-Risk-Check)
- [Dataset limpio: SafaaYaseer/pima-diabetes-clean](https://huggingface.co/datasets/SafaaYaseer/pima-diabetes-clean)
- [Dataset original: khoaguin/pima-indians-diabetes-database](https://huggingface.co/datasets/khoaguin/pima-indians-diabetes-database)
- [Notebook de entrenamiento en Colab](https://colab.research.google.com/#fileId=https%3A//huggingface.co/SafaaYaseer/diabetes-risk-model/blob/main/notebook.ipynb)
- Código de entrenamiento y limpieza: `train.py` y `notebook.ipynb` en el repositorio del modelo
