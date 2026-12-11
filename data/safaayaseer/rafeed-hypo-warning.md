# SafaaYaseer/rafeed-hypo-warning

## Resumen

Rafeed es un modelo de clasificación tabular basado en XGBoost que predice si la glucosa de un usuario caerá por debajo de 70 mg/dL en los próximos 30 minutos. Lo desarrolla SafaaYaseer y se publica bajo licencia MIT como prototipo de investigación para el ámbito de la monitorización continua de glucosa (CGM). El modelo utiliza únicamente los últimos 60 minutos de lecturas de CGM, transformadas en 13 características derivadas (nivel actual, cambios a 5/15/30/60 minutos, aceleración, estadísticos de ventana y codificación cíclica de la hora). No es una red neuronal ni un modelo de lenguaje: es un clasificador de gradient boosting sobre datos tabulares, con un repositorio de tamaño prácticamente nulo.

Su relevancia radica en el enfoque operativo: la salida del modelo no es una recomendación terapéutica, sino una alerta de "mide ahora y prepara 15 g de azúcar rápido". El autor documenta explícitamente que, en el umbral de 90 % de recall, se generan entre 10 y 12 alertas por cada hipoglucemia real, lo que justifica ese diseño conservador. Es un ejemplo de modelo sanitario de bajo coste computacional, interpretable mediante SHAP y pensado para integrarse en una aplicación móvil.

La evaluación se realizó con GroupKFold por persona sobre 228 individuos y 109.712 momentos, con una prevalencia de positivos del 1,9 %. El modelo alcanza ROC-AUC de 0,937 y PR-AUC de 0,359, ligeramente por debajo de un random forest en PR-AUC pero con mejor equilibrio global frente a reglas clínicas y regresión logística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles (XGBoost) |
| Parametros totales | no disponible (modelo de árboles; el número de árboles y profundidad no se documenta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 60 minutos de lecturas CGM |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; XGBoost usa su propio formato binario) |
| Idiomas soportados | no disponible (modelo tabular, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | no disponible (librería xgboost; el repositorio no detalla el artefacto exacto) |

## Arquitectura y entrenamiento

El modelo es un clasificador XGBoost entrenado sobre 13 características extraídas de una ventana deslizante de 60 minutos de CGM: glucosa actual, deltas a 5, 15, 30 y 60 minutos, aceleración, media, desviación estándar, mínimo y máximo de la ventana, y codificación cíclica de la hora del día (seno y coseno) junto con un indicador de noche. La lista completa de características está en `rafeed_hypo_features.csv`. No se trata de un transformer ni de un modelo secuencial: toda la información temporal se condensa en estadísticos de ventana antes de entrar al clasificador.

El entrenamiento y la evaluación usan GroupKFold por persona con 5 particiones, lo que evita fuga de información entre momentos del mismo individuo. El conjunto comprende 228 personas y 109.712 momentos con un 1,9 % de positivos. Los intervalos de confianza se obtienen por bootstrap sobre personas, no sobre muestras. El autor documenta análisis de interpretabilidad mediante SHAP (figura `hypo_shap_beeswarm.png`). No se especifican hiperparámetros, número de árboles, profundidad máxima ni estrategia de balanceo de clases más allá del ajuste del umbral para 90 % de recall.

## Capacidades

- Clasificación binaria tabular: predice hipoglucemia (<70 mg/dL) en un horizonte de 30 minutos.
- Procesamiento de series temporales cortas mediante ingeniería de características (deltas, aceleración, estadísticos de ventana).
- Codificación temporal cíclica para capturar patrones horarios y nocturnos.
- Interpretabilidad por SHAP, con figura de beeswarm incluida en el repositorio.
- Salida orientada a alerta accionable ("mide ahora"), no a dosificación de insulina.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No procesa texto, imagen ni audio; su entrada es exclusivamente numérica tabular.

## Casos de uso

- Alerta temprana en aplicación móvil de CGM: el modelo se ejecuta sobre la última hora de lecturas y genera una notificación cuando la probabilidad supera el umbral, indicando al usuario que mida glucosa capilar y prepare 15 g de carbohidrato rápido. Su coste computacional es mínimo y cabe en el propio dispositivo.
- Investigación clínica en predicción de hipoglucemia: sirve como línea base reproducible (GroupKFold por persona, intervalos por bootstrap) para comparar nuevos modelos sobre el mismo esquema de características.
- Sistemas de apoyo a decisiones no terapéuticos: integrado en paneles de monitorización para profesionales, mostrando riesgo a 30 minutos sin sugerir dosis de insulina.
- Filtrado y priorización de alertas: dado el ratio de 10-12 alertas por hipoglucemia real, puede combinarse con reglas de contexto (hora nocturna, tendencia) para reducir falsos positivos antes de notificar.
- Análisis retrospectivo de cohortes: aplicar el modelo a históricos de CGM para identificar patrones de riesgo y validar protocolos de educación diabetológica.
- Módulo de referencia en pipelines de salud digital: por su licencia MIT y su formato tabular, es fácil de embeber en servicios backend o apps sin dependencias de GPU.
- Docencia y reproducción metodológica: ejemplo de evaluación con GroupKFold por paciente y bootstrap por persona en problemas de clase muy desbalanceada (1,9 % positivos).

## Benchmarks y rendimiento

Datos publicados en la model card (GroupKFold por persona, 5 folds; 228 personas, 109.712 momentos, 1,9 % positivos):

| Modelo | ROC-AUC | PR-AUC |
|---|---|---|
| Regla clínica de tendencia | 0,896 | 0,165 |
| Regresión logística | 0,938 | 0,279 |
| Random forest | 0,940 | 0,365 |
| XGBoost (este modelo) | 0,937 | 0,359 |

En el umbral orientado a 90 % de recall se generan aproximadamente 10-12 alertas por cada hipoglucemia real. No se publican métricas de calibración, sensibilidad/especificidad a umbrales concretos ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; XGBoost sobre 13 características puede ejecutarse en CPU.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente. Una GPU solo tendría sentido para entrenamiento a gran escala o para lotes masivos.
- Cabe en GPU de consumo: sí, aunque no es necesario; también cabe en dispositivos móviles y entornos embebidos.
- Opciones de despliegue: librería `xgboost` en Python, exportación a formatos nativos de XGBoost, integración en servicios backend o apps móviles mediante bindings. No aplican vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por la naturaleza del modelo (13 features, árboles poco profundos) se espera latencia de milisegundos en CPU, pero no se documenta.

## Comparativa con modelos similares

| Modelo | Tipo | ROC-AUC | PR-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rafeed (XGBoost) | Gradient boosting tabular | 0,937 | 0,359 | MIT | Hugging Face |
| Random forest (línea base del autor) | Ensemble de árboles | 0,940 | 0,365 | no disponible | Solo como referencia en la model card |
| Regresión logística (línea base del autor) | Modelo lineal | 0,938 | 0,279 | no disponible | Solo como referencia en la model card |
| Regla clínica de tendencia | Regla heurística | 0,896 | 0,165 | no disponible | Solo como referencia en la model card |

No se dispone de comparación con otros modelos públicos de predicción de hipoglucemia en la información proporcionada.

## Limitaciones y advertencias

- Los datos de CGM provienen mayoritariamente de personas sin diabetes; el modelo debe revalidarse en pacientes tratados con insulina antes de cualquier uso real.
- Es un prototipo de investigación, no un dispositivo médico; no está certificado para uso clínico ni para toma de decisiones terapéuticas.
- El ratio de 10-12 alertas por hipoglucemia real implica una carga elevada de falsos positivos; el propio autor lo asume y limita la alerta a "mide ahora".
- El modelo nunca sugiere dosis de insulina; cualquier uso que lo interprete como recomendación de tratamiento es un uso indebido.
- Ventana de entrada fija de 60 minutos: no aprovecha historiales más largos ni información de contexto (comidas, ejercicio, insulina administrada).
- Evaluación con solo 228 personas y 109.712 momentos; los intervalos de confianza por bootstrap sobre personas reflejan esa escala limitada.
- No se documentan sesgos demográficos, calibración probabilística ni comportamiento en subgrupos (edad, tipo de diabetes, dispositivos CGM).
- Licencia MIT permite uso comercial, pero la ausencia de validación clínica hace inviable su uso en producción sanitaria sin estudios adicionales.
- No se especifican los hiperparámetros ni el artefacto exacto de pesos, lo que dificulta la reproducción exacta del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/SafaaYaseer/rafeed-hypo-warning
- Características del modelo: `rafeed_hypo_features.csv` (referenciado en la model card, dentro del repositorio)
- Figura SHAP: `hypo_shap_beeswarm.png` (referenciada en la model card, dentro del repositorio)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
