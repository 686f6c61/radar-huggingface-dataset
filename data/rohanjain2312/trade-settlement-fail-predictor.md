# rohanjain2312/trade-settlement-fail-predictor

## Resumen

Trade Settlement Fail Predictor es un conjunto de modelos de clasificación tabular orientados a predecir fallos de liquidación en operaciones financieras (trade settlement fails). Lo desarrolla rohanjain2312 y se publica bajo licencia MIT en Hugging Face. No es un modelo de lenguaje ni una red neuronal profunda: se trata de una colección de clasificadores clásicos (regresión logística, SVM lineal, SVM con kernel RBF y XGBoost) entrenados sobre un dataset tabular sintético de 20 columnas.

El objetivo es demostrar un flujo de trabajo completo de modelado sobre datos tabulares desbalanceados: generación de datos con verdad plantada, remuestreo seguro frente a fugas de información, evaluación temporal, calibración de probabilidades y explicabilidad mediante SHAP. El repositorio incluye múltiples variantes (sin remuestreo, con pesos de clase y con SMOTENC) y artefactos de métricas, valores SHAP y experimentos con escenarios no vistos.

Es relevante como referencia metodológica, no como herramienta operativa. El propio autor advierte que los datos son sintéticos y que los modelos no están validados sobre operaciones reales, por lo que no deben usarse para decisiones de liquidación reales. El tamaño del repositorio es de aproximadamente 0,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelos clásicos de clasificación tabular: regresión logística L2, SVM lineal, SVM RBF y XGBoost |
| Parámetros totales | no disponible (modelos no neuronales; el número de parámetros depende del clasificador) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 20 columnas) |
| Tipos de cuantización | no aplica; se distribuyen artefactos joblib y JSON nativos |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | joblib (modelos scikit-learn y calibradores), JSON nativo de XGBoost (`xgb_model.json`) |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro familias de clasificadores. La regresión logística L2 actúa como línea base calibrada sobre validación. El SVM lineal incorpora SMOTENC dentro del pipeline de entrenamiento y calibración de Platt. El SVM con kernel RBF se entrena sobre una submuestra estratificada y también se calibra con Platt; se ajustó con cuML en GPU cuando estaba disponible, lo que implica que su recarga requiere cuML. XGBoost se distribuye en formato nativo y con calibración isotónica.

El entrenamiento se realizó sobre el dataset sintético `rohanjain2312/settlement-trades-synthetic`, generado con semilla por un script del repositorio del autor. Cada variante se entrena con tres estrategias de tratamiento del desbalance: sin remuestreo, con pesos de clase y con SMOTENC. La evaluación es temporal (periodo de test distinto del de validación) y se acompaña de un experimento con escenario retenido. El conjunto incluye comprobaciones de la verdad plantada mediante SHAP, con una correlación de rango de 0,96 y con todas las características "Strong" por encima de las "Weak".

## Capacidades

- Clasificación binaria tabular: predice la probabilidad de fallo de liquidación a partir de 20 características.
- Probabilidades calibradas: variantes con calibración de Platt (SVM) e isotónica (XGBoost).
- Explicabilidad: valores SHAP incluidos en el repositorio para interpretar las predicciones.
- Manejo de desbalance: variantes con pesos de clase y SMOTENC.
- Evaluación temporal: métricas separadas por escenario y experimento con escenario retenido.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Estudio metodológico de clasificación desbalanceada: sirve como ejemplo reproducible de pipeline con remuestreo seguro frente a fugas, calibración y evaluación temporal para investigadores que quieran replicar el enfoque con datos propios.
- Prototipado de sistemas de alerta temprana: el modelo XGBoost puede integrarse en un cuaderno de experimentación para ilustrar cómo priorizar operaciones con mayor probabilidad de fallo antes de disponer de datos reales.
- Docencia en riesgo operacional: los artefactos de métricas y SHAP permiten explicar en clase por qué la accuracy no es una métrica útil con una tasa de fallo del 3 %.
- Evaluación de calibración: las variantes calibradas permiten comparar Platt frente a isotónica y analizar el efecto del estrés en el periodo de test sobre las probabilidades.
- Análisis de sensibilidad de remuestreo: las combinaciones de modelo y estrategia de remuestreo permiten estudiar empíricamente cuándo SMOTENC degrada el rendimiento (como ocurre con XGBoost en la tabla publicada).
- Referencia para ingeniería de características: el esquema de 20 columnas con categóricas como categorías de pandas sirve de plantilla para construir pipelines de preprocesamiento reproducibles.

## Benchmarks y rendimiento

Métricas del periodo de test sintético con puntuaciones calibradas, según la model card:

| Modelo | Remuestreo | PR-AUC | Recall en top 2 % | Recall con precisión 0,5 | Brier |
|---|---|---|---|---|---|
| logreg | none | 0,305 | 0,210 | 0,175 | 0,0367 |
| logreg | class_weight | 0,288 | 0,198 | 0,134 | 0,0376 |
| logreg | smote | 0,244 | 0,172 | 0,069 | 0,0396 |
| svm_linear | smote | 0,245 | 0,172 | 0,071 | 0,0396 |
| svm_linear | none | 0,296 | 0,203 | 0,151 | 0,0371 |
| svm_linear | class_weight | 0,290 | 0,199 | 0,139 | 0,0376 |
| svm_rbf | smote | 0,218 | 0,163 | 0,061 | 0,0387 |
| svm_rbf | class_weight | 0,319 | 0,218 | 0,202 | 0,0361 |
| svm_rbf | none | 0,213 | 0,181 | 0,053 | 0,0427 |
| xgb | scale_pos_weight | 0,332 | 0,231 | 0,239 | 0,0350 |
| xgb | none | 0,333 | 0,234 | 0,253 | 0,0350 |
| xgb | smote | 0,189 | 0,146 | 0,015 | 0,0393 |

SHAP frente a la verdad plantada: correlación de rango 0,96 y todas las características "Strong" por encima de las "Weak" (verdadero). La model card señala que la accuracy no es una métrica representativa: con una tasa de fallo del 3 %, predecir siempre "liquida" alcanza aproximadamente el 97 %.

## Requisitos de hardware

- VRAM: no aplica para inferencia; los modelos son de clasificación tabular y se ejecutan en CPU. El SVM RBF se ajustó con cuML en GPU cuando estaba disponible, y recargarlo requiere cuML.
- GPU recomendadas: no se especifican; cualquier GPU compatible con cuML serviría para el SVM RBF, aunque no es necesario para el resto.
- GPU de consumo: los modelos se ejecutan sin problema en CPU; no requieren GPU de consumo.
- Despliegue: carga mediante `joblib` y `xgboost` desde Hugging Face Hub; el repositorio documenta un ejemplo de recarga con `hf_hub_download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede señalar, a modo de referencia interna, que dentro del propio repositorio XGBoost sin remuestreo obtiene la mejor PR-AUC (0,333) y el mejor Brier (0,0350), mientras que SVM RBF con pesos de clase logra el mejor recall con precisión 0,5 (0,202) entre los SVM.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos; no validado sobre operaciones reales y no debe usarse para decisiones de liquidación reales.
- Los datos cubren solo los escenarios definidos en el generador; quedan fuera liquidaciones parciales, buy-ins, mecánicas de penalización regulatorias y caídas de mercado generalizadas.
- El periodo de test es más estresado que el de validación, por lo que las probabilidades calibradas quedan bajas en él; un despliegue real requeriría recalibrar tras deriva.
- SHAP explica este modelo sobre estos datos y coincide con la verdad plantada, algo que los datos reales no pueden confirmar.
- La accuracy es engañosa con una tasa de fallo del 3 %; deben usarse PR-AUC, recall en el top percentil y Brier.
- Licencia MIT: permite uso comercial, pero la falta de validación real hace desaconsejable cualquier uso productivo sin datos y validación propios.
- El SVM RBF requiere cuML para recargarse si se ajustó en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohanjain2312/trade-settlement-fail-predictor
- Dataset sintético: https://huggingface.co/datasets/rohanjain2312/settlement-trades-synthetic
- Repositorio del generador y del proyecto: https://github.com/Rohanjain2312/trade-settlement-fail-predictor
