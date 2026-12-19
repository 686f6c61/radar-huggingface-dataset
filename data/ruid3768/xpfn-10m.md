# ruid3768/xpfn-10m

## Resumen

XPFN-10M es un modelo preentrenado para regresión tabular desarrollado por el usuario ruid3768, publicado en Hugging Face bajo el identificador `ruid3768/xpfn-10m`. Su propuesta principal es resolver en una única pasada hacia delante dos tareas que habitualmente requieren pipelines separados: predecir el valor objetivo y explicar dicha predicción mediante valores SHAP por característica más un valor base, de modo que la suma de las contribuciones reproduce la predicción. No requiere reentrenamiento ni un explicador externo como KernelSHAP o TreeSHAP.

El modelo se enmarca en la familia de enfoques de aprendizaje en contexto para datos tabulares (in-context learning), donde los ejemplos etiquetados del conjunto de entrenamiento se proporcionan como contexto al modelo en lugar de ajustar sus pesos. El repositorio ocupa 0,0 GB y el archivo de pesos `xpfn-10m.pt` tiene 39.822.336 bytes, lo que sitúa el modelo en el orden de decenas de millones de parámetros (coherente con el sufijo "10m" del nombre, aunque el número exacto de parámetros no está confirmado en la información disponible).

Su relevancia radica en la combinación de predicción y explicabilidad nativa en un solo paso, con licencia Apache-2.0 tanto para código como para pesos, lo que facilita su integración en entornos de producción con requisitos de transparencia. El proyecto es muy reciente (creado en diciembre de 2026) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo preentrenado para regresión tabular con aprendizaje en contexto; detalles internos no especificados) |
| Parametros totales | no disponible (el nombre sugiere ~10M; el archivo de pesos ocupa 39.822.336 bytes) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (en aprendizaje en contexto tabular depende del número de ejemplos etiquetados proporcionados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico/tabular, no lingüístico) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | PyTorch (`xpfn-10m.pt`), SHA256 `21534cdc65c570b5dfddf250c87b38133b792c0688c7e0816e9d32059c2aa524` |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atención, número de capas o dimensiones). Lo que sí se especifica es su paradigma de funcionamiento: aprendizaje en contexto sobre datos tabulares. Dado un conjunto de ejemplos etiquetados de un nuevo dataset, el modelo produce en una sola pasada hacia delante tanto la predicción como un valor SHAP por cada característica y un valor base, cumpliendo la descomposición aditiva estándar de SHAP.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO (poco habituales en modelos tabulares). Tampoco se documentan innovaciones técnicas concretas más allá de la predicción y explicación conjunta en una única pasada. El autor indica que el paper se añadirá cuando esté disponible en arXiv, por lo que la descripción metodológica completa no está publicada.

## Capacidades

- Regresión tabular: predice un valor objetivo continuo a partir de características numéricas y/o categóricas de un dataset tabular.
- Explicabilidad nativa: devuelve un valor SHAP por característica y un valor base en la misma pasada que la predicción, sin necesidad de un explicador separado.
- Aprendizaje en contexto: se adapta a un nuevo dataset proporcionando ejemplos etiquetados como contexto, sin reentrenar los pesos.
- No requiere ajuste fino por dataset: el flujo de uso es `fit(X_train, y_train)` seguido de `explain(X_test)`.
- Soporte de tool calling / function calling: no disponible (no aplica a un modelo de regresión tabular).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingües: no disponibles (modelo numérico/tabular, no procesa lenguaje natural).
- Capacidades especiales: descomposición SHAP aditiva (predicción = valor base + suma de valores SHAP por característica).

## Casos de uso

- Modelado de riesgo crediticio con requisitos regulatorios: el modelo predice la probabilidad o puntuación de impago y, en la misma pasada, genera valores SHAP por variable (ingresos, historial, deuda), lo que facilita justificar cada decisión ante auditorías y cumplir con normativas de explicabilidad.
- Predicción de precios inmobiliarios con transparencia: dado un conjunto de viviendas etiquetadas con su precio, el modelo estima el precio de nuevas viviendas y desglosa cuánto contribuye cada característica (superficie, ubicación, antigüedad) al valor final.
- Diagnóstico de modelos en producción: al obtener valores SHAP nativos sin un explicador externo, se reduce la latencia y la complejidad del pipeline de monitorización de deriva y de atribución de errores en sistemas de scoring.
- Análisis exploratorio de datasets tabulares: investigadores pueden usar `explain(X_test)` para identificar qué variables dominan las predicciones en un dataset nuevo sin entrenar un modelo propio ni configurar TreeSHAP/KernelSHAP.
- Estimación de demanda o ventas: con datos históricos etiquetados, el modelo predice demanda futura y explica la contribución de variables como precio, estacionalidad o promociones, útil para equipos de planificación.
- Evaluación rápida de datasets en competiciones o prototipos: al no requerir reentrenamiento, permite obtener una línea base de regresión y su explicación en minutos sobre datasets pequeños o medianos, útil para validar hipótesis antes de invertir en modelos específicos.
- Sistemas de scoring en sanidad o seguros: la descomposición aditiva por característica permite presentar al usuario final por qué se asignó una puntuación concreta, siempre que el dataset y el caso de uso cumplan los requisitos legales aplicables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los benchmarks, ejemplos y el script de evaluación se encuentran en el repositorio de GitHub, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con un archivo de pesos de 39.822.336 bytes (~38 MB en precisión de almacenamiento), la inferencia en FP32 requeriría del orden de 160 MB de memoria para los pesos, más el espacio para el contexto de ejemplos tabulares; estas cifras son estimaciones a partir del tamaño del archivo, no datos publicados.
- GPU recomendadas: no disponible. Por el tamaño del archivo, el modelo es apto para GPU de consumo e incluso para ejecución en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos cientos de MB de VRAM libres, aunque no hay requisitos oficiales publicados.
- Opciones de despliegue: la librería oficial es el paquete Python `xpfn` (instalable con `pip install -e .` desde el repositorio de GitHub), con API `XPFNRegressor`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo tabular PyTorch de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de XPFN-10M ni de especificaciones detalladas que permitan una comparación cuantitativa rigurosa. A continuación se comparan características estructurales con alternativas del ámbito de la regresión tabular y la explicabilidad:

| Modelo | Enfoque | Explicabilidad nativa | Requiere reentrenamiento | Licencia |
|---|---|---|---|---|
| XPFN-10M | Aprendizaje en contexto tabular | Sí (SHAP en la misma pasada) | No | Apache-2.0 |
| TabPFN | Aprendizaje en contexto tabular | No documentada en la información disponible | No | No disponible en esta ficha |
| XGBoost / LightGBM + TreeSHAP | Árboles de gradiente + explicador externo | No nativa (requiere TreeSHAP) | Sí, por dataset | Apache-2.0 / MIT |
| KernelSHAP sobre cualquier regresor | Explicador post-hoc | No nativa (explicador separado) | Depende del regresor | MIT |

La ventaja diferencial de XPFN-10M frente a XGBoost/LightGBM es evitar el entrenamiento por dataset y el explicador separado; frente a KernelSHAP, elimina el coste computacional del muestreo post-hoc. No obstante, no hay datos públicos que permitan comparar precisión predictiva ni fidelidad de las explicaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser un modelo preentrenado sobre datos no documentados, no se puede evaluar el sesgo de los datasets de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de predicciones poco fiables fuera de la distribución de los datos de preentrenamiento; no se documentan garantías de calibración.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje natural; su "contexto" son ejemplos tabulares etiquetados. No se especifica el número máximo de ejemplos que admite ni el número máximo de características.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay restricciones adicionales documentadas.
- Caveats para producción: el proyecto es muy reciente (creado en diciembre de 2026) y no registra descargas ni likes; no hay paper publicado (el autor indica que se añadirá a arXiv), no hay benchmarks públicos en la información disponible y la arquitectura interna no está documentada. El tamaño del repositorio en Hugging Face aparece como 0,0 GB, por lo que la descarga de pesos debe verificarse contra el SHA256 indicado en la model card.
- Dependencia del repositorio de GitHub: la API de uso (`XPFNRegressor`, método `explain`) proviene del paquete `xpfn` alojado en GitHub, no de la librería `transformers`; la estabilidad y el mantenimiento del paquete no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/ruid3768/xpfn-10m
- Repositorio de código: https://github.com/ruid7181/xpfn
- Paper: no disponible (el autor indica que se añadirá cuando esté en arXiv)
