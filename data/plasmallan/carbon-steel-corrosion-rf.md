# plasmallan/carbon-steel-corrosion-rf

## Resumen

Carbon-steel-corrosion-rf es un modelo de regresión tabular basado en un bosque aleatorio (random forest) de scikit-learn que predice la pérdida por corrosión del acero al carbono durante el primer año de exposición, expresada como log10 de µm/año. Lo desarrolla Allan Josué González Villalobos (Universidad de Costa Rica) en el marco de un proyecto de curso de la Costa Rica Big Data School 2026, y su objetivo declarado es responder a una pregunta concreta: si un modelo flexible puede superar a la fórmula empírica de la norma ISO 9223:2012 en emplazamientos no vistos durante el entrenamiento.

El modelo toma exactamente las cuatro entradas de la función dosis-respuesta de ISO 9223: temperatura media anual, humedad relativa media anual, deposición de SO₂ y deposición de cloruros. Se distribuye como un artefacto joblib que contiene el pipeline completo (imputación por mediana más RandomForestRegressor de 300 árboles, profundidad máxima 8 y mínimo de 3 muestras por hoja), junto con metadatos de calibración de intervalos de predicción conformal, cuantiles de entrenamiento y el conjunto de estaciones medidas.

Su relevancia es metodológica más que de rendimiento: el autor reporta honestamente que el bosque aleatorio no supera a la fórmula ISO en el test independiente (RMSE en log10 de 0,505 frente a 0,469), lo que convierte la ficha en un caso de estudio útil sobre validación por sitio, intervalos de predicción y deriva entre conjuntos de datos. No es un modelo de lenguaje ni una red neuronal: es un regresor tabular de tamaño mínimo (el repositorio ocupa 0,0 GB) pensado para triaje y docencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random forest (scikit-learn) sobre pipeline con SimpleImputer(median) + RandomForestRegressor |
| Parametros totales | 300 arboles, profundidad maxima 8, min_samples_leaf 3 (no aplica recuento de parametros neuronales) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada tabular de 4 variables) |
| Tipos de cuantizacion | no disponible (no aplica; artefacto joblib) |
| Idiomas soportados | en (documentacion y etiquetas) |
| Licencia | cc-by-4.0 |
| Formato de pesos | joblib (corrosion_model.joblib); requiere scikit-learn 1.9.0, NumPy 2.4.6 y pandas 3.0.3 |

## Arquitectura y entrenamiento

El modelo es un bosque aleatorio de regresión con 300 árboles, profundidad máxima 8 y un mínimo de 3 muestras por hoja, encapsulado en un pipeline de scikit-learn que antepone un SimpleImputer con estrategia de mediana para rellenar entradas ausentes. Las cuatro variables de entrada son la temperatura media anual corregida de ERA5 (°C), la humedad relativa media anual de ERA5 (%), la deposición de SO₂ en mg/(m²·d) y la deposición de cloruros en mg/(m²·d). La salida es el log10 de la pérdida del primer año en µm/año.

El entrenamiento usa 617 exposiciones de un año en 170 emplazamientos procedentes de campañas ICP/UNECE, ISOCORRAG, MICAT (Iberoamérica, incluidos 4 sitios en Costa Rica), Viet Nam, Colombia y Hainan, armonizadas con covariables climáticas ERA5 por T.-T. Nguyen (Mendeley Data, CC BY 4.0). La selección de modelo se hizo con validación cruzada de 5 pliegues agrupada por emplazamiento, de modo que ningún sitio aparece a la vez en entrenamiento y test. El test independiente se puntuó una sola vez sobre 106 registros de 16 estudios (2008-2025), con el resultado principal calculado sobre los 83 registros de calidad A/B. El artefacto incluye márgenes de intervalos conformales (50 %, 80 % y 90 %) recalculados sobre los registros independientes, además de la tabla de cobertura probada en los sitios de entrenamiento.

## Capacidades

- Regresión tabular: predice la pérdida por corrosión del primer año (log10 de µm/año) a partir de cuatro variables climáticas y de deposición.
- Imputación integrada: rellena entradas ausentes con la mediana del conjunto de entrenamiento mediante SimpleImputer.
- Predicción con intervalos: proporciona semianchos calibrados para intervalos del 50 %, 80 % y 90 % a nivel de modelo y de fórmula ISO.
- Clasificación implícita en categorías ISO 9223: el artefacto incluye las clases C1 a CX y sus límites superiores en µm/año, lo que permite mapear la predicción a una categoría de corrosividad.
- Metadatos de dominio: incluye cuantiles de entrenamiento (5 %, 50 %, 95 %) por variable y el registro completo de estaciones con coordenadas, fuente y tasa medida.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un estimador estadístico de propósito único.

## Casos de uso

- Triaje de corrosividad en fase de diseño: dado un emplazamiento del que solo se conocen clima ERA5 y deposiciones estimadas, el modelo devuelve una primera estimación de la clase ISO 9223 con un rango honesto (×/÷ 1,7 al 50 % y ×/÷ 9,0 al 90 %), útil para preseleccionar recubrimientos antes de campañas de medida.
- Docencia y formación en ciencia de datos aplicada: sirve como caso completo de validación agrupada por sitio, comparación con un modelo físico-empírico de referencia y calibración conformal de intervalos, con todos los artefactos publicados.
- Asistente conversacional de corrosión: integrado en la aplicación Gradio Corrosion Assistant, donde Qwen3-0.6B traduce una descripción en lenguaje natural de un emplazamiento a las cuatro entradas numéricas y el bosque aleatorio produce la estimación.
- Priorización de inspecciones: para carteras de activos distribuidos, permite ordenar emplazamientos por categoría de corrosividad esperada y concentrar las inspecciones presenciales en los de clase alta.
- Auditoría y reproducibilidad de estudios: al incluir las 617 observaciones con coordenadas y fuente, el artefacto permite recalcular métricas, reentrenar con otros hiperparámetros o comparar contra la fórmula ISO sin volver a las fuentes originales.
- Estimación de vida útil preliminar: combinando la tasa del primer año con modelos de degradación posteriores, se puede alimentar un análisis de vida útil de estructuras de acero al carbono en entornos no marinos.

## Benchmarks y rendimiento

| Metodo | RMSE CV (log10) | RMSE test independiente, tier A/B (log10) | Factor tipico |
|---|---|---|---|
| Formula ISO 9223 | 0,247 | **0,469** | ×/÷ 2,9 |
| Gradient boosting, todas las covariables ERA5 | **0,217** | 0,486 | ×/÷ 3,1 |
| Este modelo (random forest, entradas ISO) | 0,227 | 0,505 | ×/÷ 3,2 |
| Mediana de entrenamiento | 0,359 | 0,531 | ×/÷ 3,4 |

Por clase ISO (tier A/B), todos los métodos rinden bien en C3 (RMSE en torno a 0,25), sobreestiman C2 en aproximadamente 1,7 veces y subestiman CX (n = 8) entre 7 y 10 veces. Los intervalos calibrados sobre los sitios de entrenamiento (×/÷ 2,3 al 90 %) cubrieron solo el 60-70 % de los registros independientes, y la fórmula ISO falló de la misma manera, lo que apunta a un desplazamiento entre conjuntos de datos y no a sobreajuste.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU en milisegundos por predicción.
- GPU recomendadas: no aplica.
- Cabe en cualquier ordenador de consumo: el repositorio ocupa 0,0 GB y el artefacto joblib con 300 árboles de profundidad 8 es de tamaño reducido.
- Opciones de despliegue: Python con scikit-learn 1.9.0, NumPy 2.4.6 y pandas 3.0.3; carga mediante joblib o huggingface_hub.hf_hub_download; integrable en cualquier servicio que ejecute Python (FastAPI, Gradio, scripts por lotes).
- Latencia y throughput: no se publican cifras; por la naturaleza del modelo (bosque de 300 árboles poco profundos) el coste por predicción es despreciable frente a cualquier modelo neuronal.
- Advertencia de compatibilidad: la versión de scikit-learn debe coincidir con la de guardado (1.9.0), ya que joblib no garantiza compatibilidad entre versiones mayores.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (carbon-steel-corrosion-rf) | Random forest, 300 arboles | 4 variables ISO 9223 | no aplica | CC BY 4.0 | Hugging Face, joblib |
| Gradient boosting con covariables ERA5 (referencia interna del autor) | Gradient boosting | Covariables ERA5 completas | no aplica | no disponible | Citado en la model card, sin artefacto publicado |
| Formula ISO 9223:2012 | Modelo empirico dosis-respuesta | 4 variables ISO 9223 | no aplica | Norma de pago | ISO |

No se dispone de otros modelos publicados comparables en la informacion proporcionada. La comparación más informativa es la que el propio autor incluye frente a la fórmula ISO y frente al gradient boosting con covariables ERA5 completas.

## Limitaciones y advertencias

- Uso previsto limitado a triaje y docencia: no sustituye a las mediciones in situ (ISO 9223 e ISO 9225) ni a la fórmula de la norma.
- Temperatura y humedad proceden de ERA5 con celdas de unos 28 km, no de instrumentos del emplazamiento; la deposición de cloruros varía en escalas de cientos de metros cerca de la costa.
- Solo 26 de los 617 registros de entrenamiento superan la clase C4, por lo que los emplazamientos más corrosivos están mal representados y la subestimación en CX es severa (7-10 veces).
- La deposición de cloruros es cero en todos los registros ICP/UNECE (sitios no marinos), lo que limita la calibración en entornos costeros.
- Los intervalos calibrados sobre entrenamiento cubren solo el 60-70 % de los registros independientes frente al 90 % nominal, lo que indica deriva entre conjuntos; los márgenes del artefacto están recalculados sobre el test independiente y son más anchos (×/÷ 9,0 al 90 %).
- Riesgo de extrapolación: fuera del rango de los cuantiles de entrenamiento (5-95 % por variable) la predicción no está respaldada por datos.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar al autor, el dataset de Nguyen (Mendeley Data) y los estudios de exposición originales.
- Dependencia estricta de versiones de scikit-learn, NumPy y pandas; una actualización incompatible puede romper la carga del joblib.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plasmallan/carbon-steel-corrosion-rf
- Repositorio del proyecto (aplicación Gradio, notebooks y datos): https://gitlab.com/plasmallan/carbon-steel-corrosion-assistant
- Dataset de covariables ERA5 armonizadas (Nguyen, Mendeley Data, CC BY 4.0): https://data.mendeley.com/datasets/ysr7wy3y7z/1
