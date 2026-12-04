# ryiz/predictive-maintenance-ai4i2020

## Resumen

`ryiz/predictive-maintenance-ai4i2020` es un modelo de clasificación tabular orientado a la predicción de fallos de maquinaria industrial (predictive maintenance). Lo publica el usuario `ryiz` en Hugging Face bajo licencia MIT. No se trata de un modelo de lenguaje ni de una red neuronal de gran escala, sino de un artefacto serializado con `joblib` que contiene un clasificador de tipo Gradient Boosting entrenado sobre el conjunto de datos AI4I 2020 Predictive Maintenance.

El modelo resuelve un problema acotado: dada una serie de variables de proceso de una máquina (temperatura del aire, temperatura de proceso, velocidad rotacional, par motor y desgaste de herramienta, además del tipo de producto), estima la probabilidad de que se produzca un fallo. Está pensado para integrarse en flujos de mantenimiento predictivo en planta, donde anticipar una avería permite reducir paradas no planificadas.

La relevancia es práctica y de nicho: el repo es muy pequeño (0.0 GB, cuatro ficheros de artefactos), tiene cero descargas y cero likes en el momento de la consulta, y no incluye pipeline declarado. Es un artefacto de clasificación clásica, no un modelo fundacional, por lo que su evaluación debe hacerse en términos de métricas tabulares y no de capacidades generativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gradient Boosting (clasificador tabular, según la model card) |
| Parámetros totales | no disponible (modelo tabular, no aplica en el sentido de redes neuronales) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 6 características tabulares) |
| Tipos de cuantización | no disponible (artefacto `joblib`, no se documentan cuantizaciones) |
| Idiomas soportados | id (indonesio, según metadatos; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `joblib` (`model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

La model card indica que el mejor modelo es un Gradient Boosting tras un proceso de tuning, si bien no detalla hiperparámetros, número de estimadores, profundidad, función de pérdida ni estrategia de validación. Se acompaña de un `scaler.joblib`, lo que sugiere un preprocesado de normalización o estandarización de las variables numéricas antes de la inferencia, y de `feature_names.joblib` y `metadata.joblib` para preservar el orden y la información de las columnas.

El conjunto de datos de referencia es AI4I 2020 Predictive Maintenance, con seis características de entrada: tipo de producto (Low, Medium, High), temperatura del aire en kelvin, temperatura de proceso en kelvin, velocidad rotacional en rpm, par en Nm y desgaste de herramienta en minutos. No se documentan en la información disponible el número de muestras de entrenamiento, la composición del dataset, el balanceo de clases ni si se aplicaron técnicas de remuestreo para mitigar el fuerte desbalance típico de los problemas de fallo. Tampoco se indica si hubo validación cruzada, búsqueda de hiperparámetros concreta ni calibración de probabilidades.

## Capacidades

- Clasificación binaria de fallo de máquina a partir de seis variables tabulares de proceso.
- Predicción con probabilidad asociada (clasificador Gradient Boosting), útil para umbralizar decisiones de mantenimiento.
- Preprocesado integrado mediante `scaler.joblib`, que debe aplicarse antes de la inferencia.
- Persistencia de nombres de características y metadatos para garantizar consistencia en la entrada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto; el campo de idioma (id) es meramente administrativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Mantenimiento predictivo en línea de producción: el modelo recibe las lecturas de sensores de cada máquina (temperaturas, rpm, par, desgaste) y devuelve una probabilidad de fallo que permite programar una parada preventiva antes de que ocurra la avería.
- Priorización de órdenes de trabajo: integrado en un CMMS, la probabilidad de fallo se usa para ordenar las intervenciones del equipo de mantenimiento según riesgo, optimizando el uso de técnicos y repuestos.
- Monitorización de desgaste de herramienta: al incluir `Tool wear [min]` como variable, el modelo puede señalar cuándo el desgaste acumulado se aproxima a niveles asociados a fallo y disparar el cambio de útil.
- Control de calidad en fabricación: el tipo de producto (Low, Medium, High) modula el riesgo; el modelo permite ajustar los umbrales de alerta por línea o por referencia de producto.
- Detección temprana en turnos nocturnos o fines de semana: con pocos operarios en planta, un sistema automático basado en este clasificador puede alertar de condiciones anómalas sin supervisión humana continua.
- Evaluación de escenarios what-if: simular variaciones de temperatura o velocidad rotacional para estimar cómo cambia la probabilidad de fallo y ajustar parámetros de proceso.
- Prototipado rápido de pipelines de mantenimiento: al ser un artefacto `joblib` ligero, sirve como baseline para comparar con modelos más complejos antes de invertir en infraestructura.

## Benchmarks y rendimiento

Resultados reportados en la model card para el mejor modelo (Gradient Boosting tras tuning):

| Métrica | Valor |
|---|---|
| Accuracy | 98,70 % |
| F1-score | 78,69 % |
| Recall | 70,59 % |
| Precision | 88,89 % |

No se han publicado resultados comparativos con otros modelos ni detalles del conjunto de test en la información disponible. La accuracy elevada debe interpretarse con cautela dado el fuerte desbalance de clases habitual en este tipo de datasets; el F1 y el recall son indicadores más informativos del rendimiento real sobre la clase minoritaria (fallo).

## Requisitos de hardware

- VRAM: no aplica; es un modelo tabular serializado con `joblib`, se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer: basta con CPU y memoria RAM convencional (los artefactos ocupan 0.0 GB según el repo).
- Opciones de despliegue: carga con `joblib.load` en Python, servicio REST con FastAPI o Flask, o integración en pipelines de scikit-learn.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo (Gradient Boosting sobre seis features) se espera latencia de milisegundos en CPU, aunque no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ryiz/predictive-maintenance-ai4i2020` | Gradient Boosting tabular | 6 features | MIT | Hugging Face |
| Alternativas tabulares genéricas (XGBoost, LightGBM, Random Forest) | Clasificadores tabulares | Configurables | MIT/Apache-2.0 | Bibliotecas estándar |
| Modelos de series temporales (p. ej. LSTM, Transformer temporal) | Redes neuronales | Secuencias | Variable | Frameworks DL |

No se dispone de comparativas publicadas con modelos equivalentes de mantenimiento predictivo en la información proporcionada. La comparación natural es frente a otros clasificadores tabulares clásicos entrenados sobre el mismo dataset AI4I 2020, pero no se aportan resultados de esos modelos en este repositorio.

## Limitaciones y advertencias

- El modelo está entrenado sobre un dataset específico (AI4I 2020) y generalizará mal a maquinaria, sensores o condiciones de proceso distintas de las del conjunto original.
- El desbalance de clases es una limitación estructural: con un recall del 70,59 %, aproximadamente tres de cada diez fallos reales podrían no detectarse.
- Riesgo de deriva (data drift): los umbrales de temperatura, par o rpm cambian con el mantenimiento de la máquina y con las estaciones; sin reentrenamiento periódico el rendimiento puede degradarse.
- No se documentan sesgos específicos, pero al no conocerse la composición del dataset no puede descartarse un sesgo hacia el tipo de producto mayoritario.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el artefacto se publica tal cual.
- No hay pipeline declarado en Hugging Face ni demo, y el repo tiene cero descargas, por lo que no existe evidencia de uso en producción.
- La documentación está en indonesio y no detalla hiperparámetros ni proceso de validación, lo que dificulta la reproducibilidad.
- No debe confundirse con un modelo de lenguaje: no procesa texto, no responde preguntas y no admite instrucciones en lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/ryiz/predictive-maintenance-ai4i2020
- Dataset de referencia AI4I 2020 Predictive Maintenance (UCI Machine Learning Repository): no disponible en la información proporcionada
- Paper original del dataset: no disponible en la información proporcionada
- Repositorio o demo del autor: no disponible en la información proporcionada
