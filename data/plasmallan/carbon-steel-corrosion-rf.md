# plasmallan/carbon-steel-corrosion-rf

## Resumen

`plasmallan/carbon-steel-corrosion-rf` es un modelo de regresión tabular basado en un bosque aleatorio de scikit-learn que predice la pérdida por corrosión del acero al carbono durante el primer año de exposición (en µm/año, transformada a log10) a partir de las cuatro variables de entrada de la función dosis-respuesta de la norma ISO 9223:2012: temperatura media anual, humedad relativa media anual, deposición de SO₂ y deposición de cloruros.

Lo desarrolla Allan Josué González Villalobos (Universidad de Costa Rica) como proyecto del curso Costa Rica Big Data School 2026, y su hipótesis de partida era comprobar si un modelo flexible podía superar a la fórmula normalizada de ISO 9223 en emplazamientos no vistos durante el entrenamiento. La conclusión documentada por el autor es que no: el bosque aleatorio obtiene un RMSE de 0,505 (log10) en el conjunto de test independiente frente a 0,469 de la fórmula ISO, por lo que el valor principal del artefacto es metodológico y de trazabilidad, no de mejora predictiva.

El modelo se integra en la demo Corrosion Assistant, donde un LLM pequeño (Qwen3-0.6B) convierte una descripción en lenguaje natural de un emplazamiento en las cuatro variables de entrada y el bosque, exportado a JSON, se ejecuta en el navegador. El repositorio incluye además márgenes de predicción conformal calibrados sobre los datos de test independientes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bosque aleatorio (RandomForestRegressor) sobre pipeline de scikit-learn con imputación previa |
| Parámetros totales | No aplica (modelo de árboles; 300 árboles, profundidad máxima 8, mínimo 3 muestras por hoja) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular, 4 variables de entrada) |
| Tipos de cuantización | No aplica; el artefacto se distribuye en formato joblib y se exporta a JSON para ejecución en navegador |
| Idiomas soportados | Inglés (documentación y nombres de columnas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | joblib (diccionario de Python); exportación a JSON para la demo web |

## Arquitectura y entrenamiento

El modelo es un `RandomForestRegressor` de scikit-learn con 300 árboles, `max_depth=8` y `min_samples_leaf=3`, precedido de un `SimpleImputer` con estrategia de mediana para rellenar valores ausentes. La salida es el log10 de la pérdida de corrosión del primer año en µm/año. El artefacto `corrosion_model.joblib` es un diccionario que contiene el pipeline, la lista ordenada de características, los márgenes conformales para intervalos del 50 %, 80 % y 90 % (tanto para el modelo como para la fórmula ISO), la tabla de cobertura de intervalos calibrados en entrenamiento, los cuantiles 5/50/95 de cada variable de entrada, el registro completo de estaciones medidas, las clases ISO 9223 (C1 a CX) con sus límites superiores y el RMSE del test independiente para el modelo y para la fórmula.

El entrenamiento utiliza 617 exposiciones de un año en 170 emplazamientos procedentes de campañas ICP/UNECE, ISOCORRAG, MICAT (Iberoamérica, incluidos 4 emplazamientos en Costa Rica), Vietnam, Colombia y Hainan, armonizadas con covariables climáticas de ERA5 por T.-T. Nguyen (Mendeley Data, ysr7wy3y7z, CC BY 4.0). La selección de modelo se hizo con validación cruzada de 5 pliegues agrupada por emplazamiento, de modo que ningún emplazamiento aparece a la vez en entrenamiento y test. El test independiente consta de 106 registros de 16 estudios (2008-2025), de los que 83 son de calidad tier A/B y constituyen el resultado principal. No se aplicó RLHF, DPO ni técnicas de ajuste por preferencias: es un modelo supervisado clásico sobre datos tabulares.

## Capacidades

- Regresión tabular: predice la pérdida por corrosión del primer año (log10 de µm/año) a partir de temperatura media anual, humedad relativa media anual, deposición de SO₂ y deposición de cloruros.
- Imputación de valores ausentes: el pipeline rellena entradas faltantes con la mediana del conjunto de entrenamiento.
- Predicción con intervalos conformales: proporciona márgenes calibrados para intervalos del 50 %, 80 % y 90 %, tanto para el modelo como para la fórmula ISO 9223 de referencia.
- Clasificación implícita en categorías ISO 9223: el artefacto incluye las clases C1 a CX y sus límites superiores en µm/año, lo que permite mapear la predicción a una categoría de corrosividad.
- Ejecución en navegador: exportación a JSON para su uso en la demo Corrosion Assistant sin backend Python.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del inglés en la documentación.
- No es un modelo de lenguaje: no genera texto, código ni matemáticas simbólicas.

## Casos de uso

- Cribado preliminar de corrosividad en emplazamientos sin mediciones: dado un emplazamiento con datos ERA5 de temperatura y humedad y estimaciones de deposición de SO₂ y cloruros, el modelo devuelve una primera estimación de la clase ISO 9223 esperada con un intervalo conformal del 90 % (×/÷ 9,0), útil para priorizar campañas de medición real.
- Planificación de mantenimiento de infraestructura metálica: permite estimar la vida útil esperada de estructuras de acero al carbono en distintas ubicaciones y decidir intervalos de inspección o recubrimientos en función de la clase C1-CX prevista.
- Docencia y formación en corrosión atmosférica: el artefacto incluye el registro completo de estaciones, los cuantiles de entrenamiento y las métricas comparadas con la fórmula ISO, lo que lo convierte en material reproducible para enseñar validación agrupada, calibración conformal y comparación con modelos normativos.
- Asistente conversacional en lenguaje natural: integrado en Corrosion Assistant, donde Qwen3-0.6B traduce una descripción textual del emplazamiento a las cuatro variables de entrada y el bosque se ejecuta en el navegador para devolver la predicción y su rango.
- Evaluación de sensibilidad a variables ambientales: al ser un modelo tabular con cuatro entradas, permite explorar cómo cambia la clase ISO esperada al variar temperatura, humedad o deposición de contaminantes, por ejemplo en escenarios de cambio climático o de reducción de emisiones de SO₂.
- Referencia metodológica para modelos de regresión tabular en ciencias ambientales: sirve como caso documentado de comparación entre un modelo flexible y una fórmula normalizada, con test independiente puntuado una sola vez y análisis de cobertura de intervalos por clase ISO.

## Benchmarks y rendimiento

| Método | RMSE CV (log10) | RMSE test independiente, tier A/B (log10) | Factor típico |
|---|---|---|---|
| Fórmula ISO 9223 | 0,247 | 0,469 | ×/÷ 2,9 |
| Gradient boosting, todas las covariables ERA5 | 0,217 | 0,486 | ×/÷ 3,1 |
| Este modelo (random forest, entradas ISO) | 0,227 | 0,505 | ×/÷ 3,2 |
| Mediana de entrenamiento | 0,359 | 0,531 | ×/÷ 3,4 |

Por clase ISO (tier A/B), todos los métodos rinden bien en C3 (RMSE en torno a 0,25), sobreestiman C2 aproximadamente 1,7 veces y subestiman CX (n = 8) entre 7 y 10 veces. Los intervalos calibrados sobre los emplazamientos de entrenamiento (×/÷ 2,3 al 90 %) cubrieron solo el 60-70 % de los registros independientes, y los de la fórmula fallaron de forma similar, lo que apunta a un desplazamiento entre conjuntos de datos más que a sobreajuste. Los márgenes almacenados en el fichero están recalibrados sobre los registros independientes: ×/÷ 1,7 (50 %) y ×/÷ 9,0 (90 %) para este modelo.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un bosque aleatorio de 300 árboles de profundidad 8 que se ejecuta en CPU y ocupa una fracción mínima de memoria (el repositorio declara 0,0 GB).
- GPU: no se requiere GPU; cualquier CPU moderna es suficiente para inferencia interactiva.
- Consumo en GPU de consumo: irrelevante; el modelo cabe en cualquier equipo, incluido un navegador tras la exportación a JSON.
- Despliegue: carga directa con `joblib` en Python usando scikit-learn 1.9.0, NumPy 2.4.6 y pandas 3.0.3 (versiones con las que se guardó el artefacto); exportación a JSON para ejecución en cliente web; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo (300 árboles, 4 variables) la inferencia individual es del orden de milisegundos en CPU, aunque el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Contexto | RMSE test independiente (log10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fórmula ISO 9223:2012 | Fórmula normativa | 4 (T, HR, SO₂, Cl) | No aplica | 0,469 | Norma ISO (no abierta) | Estándar publicado |
| Gradient boosting con covariables ERA5 | Modelo tabular supervisado | Covariables ERA5 completas | No aplica | 0,486 | No disponible | Solo resultados en la model card |
| Este modelo (random forest, entradas ISO) | Bosque aleatorio | 4 (T, HR, SO₂, Cl) | No aplica | 0,505 | CC BY 4.0 | Hugging Face |
| Mediana de entrenamiento | Línea base | 4 | No aplica | 0,531 | No aplica | Incluida en el artefacto |

No se han identificado en la información disponible otros modelos públicos comparables de corrosión atmosférica del acero al carbono con entradas ISO 9223.

## Limitaciones y advertencias

- Uso previsto: cribado y docencia; no sustituye a mediciones en emplazamiento (ISO 9223 e ISO 9225) ni a la fórmula de la norma.
- Rendimiento inferior a la fórmula ISO 9223 en el test independiente (0,505 frente a 0,469 en log10), por lo que no debe presentarse como una mejora sobre el estándar.
- Temperatura y humedad provienen de ERA5 (celdas de unos 28 km), no de instrumentos en el emplazamiento; la deposición de cloruros varía en unos pocos cientos de metros cerca de la costa.
- Solo 26 de los 617 registros de entrenamiento superan la clase C4, por lo que los emplazamientos más corrosivos están poco representados; el modelo subestima CX entre 7 y 10 veces.
- La deposición de cloruros es cero en todos los registros ICP/UNECE (emplazamientos no marinos), lo que sesga la cobertura del rango bajo de cloruros.
- Los intervalos calibrados en entrenamiento cubrieron solo el 60-70 % de los registros independientes, lo que indica un desplazamiento entre conjuntos de datos; deben usarse los márgenes recalibrados incluidos en el fichero.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es obligatorio citar el modelo, el conjunto de datos de Nguyen (Mendeley Data) y los estudios originales de exposición.
- Dependencia de versiones: el artefacto joblib debe cargarse con scikit-learn 1.9.0, NumPy 2.4.6 y pandas 3.0.3; otras versiones pueden romper la deserialización.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de extrapolación fuera del rango de los cuantiles 5-95 de entrenamiento, incluidos en el artefacto para detectarlo.
- No es un modelo de lenguaje: no debe usarse para tareas de generación, razonamiento o código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plasmallan/carbon-steel-corrosion-rf
- Demo Corrosion Assistant: https://huggingface.co/spaces/plasmallan/corrosion-assistant
- Repositorio del proyecto (código, notebooks y datos): https://gitlab.com/plasmallan/carbon-steel-corrosion-assistant
- Conjunto de datos de covariables ERA5 armonizadas (Nguyen, Mendeley Data): https://data.mendeley.com/datasets/ysr7wy3y7z/1
