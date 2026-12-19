# WissalHalimi/archmind-effort

## Resumen

ArchMind Effort es un modelo de regresión supervisada publicado por WissalHalimi que estima el esfuerzo de desarrollo de un proyecto software en horas-persona a partir del recuento de puntos de función extraídos de una arquitectura. No es un modelo de lenguaje: se distribuye como artefacto `joblib` con estimadores de scikit-learn (Random Forest y Ridge sobre `log1p`), por lo que su inferencia es determinista y ligera, sin GPU ni tokenizador. Forma parte del proyecto ArchMind AI, un agente de ayuda al diseño de arquitectura software desarrollado por tres estudiantes de ingeniería (Wissal, Hajar y Samia).

El modelo resuelve un problema clásico de la ingeniería del software: convertir una especificación funcional en una estimación de esfuerzo defendible. Para ello utiliza las cinco categorías estándar de puntos de función (EI, EO, EQ, ILF, EIF) más el total no ajustado en escala logarítmica, y devuelve una horquilla (mínimo, valor central y máximo) derivada de los cuantiles de los residuos, en lugar de una cifra única. La entrada se construye con reglas deterministas, sin intervención de un LLM, lo que elimina el riesgo de cifras inventadas en la fase de extracción.

Su relevancia es metodológica más que de rendimiento: publica métricas de validación cruzada y de validación externa por fuente (LeaveOneGroupOut) sobre el dataset PROMISE armonizado, y acompaña los modelos con un informe reproducible y un conjunto de datos abierto. El alcance es limitado (idioma francés en la documentación, licencia MIT, cero descargas en el momento de la consulta), pero sirve como referencia transparente para estimación de esfuerzo basada en puntos de función.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal: ensemble de scikit-learn (RandomForestRegressor y Ridge sobre `log1p(effort_hours)`) |
| Parametros totales | No disponible (no aplica; modelo tabular con 6 features) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; entrada tabular de 6 variables) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | Francés (`fr`) en documentación y etiquetas; las features son numéricas |
| Licencia | MIT |
| Formato de pesos | `joblib` (pickle de scikit-learn); métricas en JSON y informe en Markdown |

Features de entrada: `fp_ei` (entradas, peso 4), `fp_eo` (salidas, peso 5), `fp_eq` (consultas, peso 4), `fp_ilf` (datos internos, peso 10), `fp_eif` (interfaces externas, peso 7) y `log_ufp` (`log1p` del total no ajustado).

## Arquitectura y entrenamiento

El modelo principal, `effort_model.joblib`, es un `RandomForestRegressor` entrenado sobre los 499 proyectos del dataset China PROMISE con puntos de función detallados. El modelo secundario, `effort_size_model.joblib`, es una regresión Ridge sobre `log(puntos de función)` entrenada con 787 proyectos procedentes de cuatro fuentes armonizadas. La variable objetivo es `log1p(effort_hours)`, transformación logarítmica elegida para estabilizar la varianza de esfuerzos que abarcan de aproximadamente 50 a 50 000 horas-persona.

El pipeline de extracción de features es determinista: los requisitos se clasifican en las cinco categorías de puntos de función mediante reglas, sin LLM intermedio. El entrenamiento usa semilla fija 42 y admite seguimiento opcional con MLflow (runs `effort_detailed_fp` y `effort_size_multisource` en `mlflow.db`). El comando de reproducción es `python -m src.ml.train_effort`, que genera `models/` y `reports/ml/effort_report.md`. El payload serializado incluye el estimador, la lista `feature_names`, los cuantiles de residuos `residual_q10` y `residual_q90` (usados para construir la horquilla) y el número de filas de entrenamiento.

## Capacidades

- Estimación de esfuerzo en horas-persona a partir de puntos de función, con salida en horquilla (mínimo, valor central, máximo).
- Regresión tabular determinista con dos variantes: detallada por componentes de puntos de función y tamaño-solo a partir de `log(puntos de función)`.
- Cálculo de cuantiles de residuos para acompañar la predicción con un intervalo empírico.
- Extracción determinista de features desde requisitos, sin generación de texto ni riesgo de alucinación numérica.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Sin capacidades multilingües: las features son numéricas y la documentación está en francés.

## Casos de uso

- Planificación de proyectos en consultoría: introducir el recuento de puntos de función de una arquitectura propuesta y obtener una horquilla de esfuerzo para presupuestar, usando la variante detallada cuando se dispone de desglose por tipo de punto de función.
- Estimación temprana en fases de requisitos: con solo el tamaño funcional (ILF + EIF + EI + EO + EQ) aplicar `effort_size_model.joblib` para una primera aproximación antes de tener el diseño detallado.
- Priorización de cartera: puntuar decenas de iniciativas con el modelo Ridge y ordenar por esfuerzo estimado para asignar equipos, aprovechando que la inferencia es de milisegundos y no requiere GPU.
- Control de desviaciones en obra: comparar el esfuerzo real acumulado con la horquilla predicha (cuantiles q10-q90) para detectar proyectos que se salen del intervalo esperado.
- Integración en el agente ArchMind AI: el modelo actúa como herramienta determinista que el agente invoca tras generar una arquitectura, de modo que las cifras de esfuerzo no las produce el LLM.
- Docencia e investigación en ingeniería del software: usar el dataset PROMISE armonizado y el informe reproducible para replicar experimentos de estimación basada en puntos de función.
- Auditoría de estimaciones: recalcular estimaciones históricas con el modelo y comparar con las cifras registradas para calibrar sesgos del equipo.

## Benchmarks y rendimiento

Validación cruzada de 5 folds:

| Modelo | Datos | MAE (h) | MAPE | R² | Mediana AE (h) |
|---|---|---:|---:|---:|---:|
| Random Forest | China, FP detallados (499) | 2 527 | 115,3 % | 0,330 | 976 |
| HistGradientBoosting | China, FP detallados (499) | 2 760 | 129,5 % | 0,276 | 1 074 |
| Ridge log | China, FP detallados (499) | 2 695 | 109,5 % | 0,095 | 964 |
| Ridge log | Multi-fuente (787) | 2 431 | 98,4 % | 0,521 | 986 |

Validación externa LeaveOneGroupOut por fuente (modelo tamaño-solo entrenado sin la fuente evaluada):

| Fuente excluida | n | MAE (h) | MAPE | R² |
|---|---:|---:|---:|---:|
| China | 499 | 2 347 | 129,1 % | 0,509 |
| Desharnais | 81 | 3 190 | 57,5 % | -0,188 |
| Kitchenham | 145 | 1 577 | 109,2 % | 0,786 |
| Maxwell | 62 | 4 737 | 43,1 % | 0,208 |

## Requisitos de hardware

- Inferencia en CPU: el modelo es un ensemble tabular de 6 features; no requiere GPU ni VRAM dedicada.
- Memoria: el artefacto `joblib` ocupa una fracción muy pequeña de disco (el repositorio completo figura con 0,0 GB), por lo que cabe en cualquier equipo.
- GPU recomendadas: no aplica; no hay soporte CUDA ni aceleración por hardware específica.
- Despliegue: carga directa con `joblib.load` en Python; dependencias `scikit-learn==1.9.1`, `joblib`, `numpy` y `pandas`. No hay integración con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no se han publicado mediciones; por la naturaleza del estimador (predicción sobre una fila de 6 variables) se espera latencia de milisegundos y throughput alto en CPU, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Datos | R² (CV) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Random Forest (ArchMind) | Ensemble de árboles | China PROMISE, 499 | 0,330 | MIT | Hugging Face |
| HistGradientBoosting (ArchMind) | Boosting de árboles | China PROMISE, 499 | 0,276 | MIT | Incluido en el informe |
| Ridge log (ArchMind, multi-fuente) | Regresión lineal | 787 proyectos, 4 fuentes | 0,521 | MIT | Hugging Face |
| Modelos COCOMO / puntos de función clásicos | Fórmulas paramétricas | Calibraciones históricas | No disponible | Varía | Literatura |

No se dispone de comparativas publicadas frente a otros modelos de estimación de esfuerzo en el material consultado; la única comparación interna es la de los tres estimadores entrenados por el propio autor.

## Limitaciones y advertencias

- Precisión limitada: R² entre 0,33 y 0,52 en validación cruzada; la horquilla de salida es amplia por diseño y la estimación debe tratarse como orden de magnitud, no como compromiso de plazo.
- Generalización no uniforme: en validación externa, la fuente Desharnais obtiene R² negativo (-0,188), lo que indica que el modelo puede degradarse en dominios distintos a los de entrenamiento.
- Sesgo de los datos: los datasets PROMISE son antiguos e industriales; los proyectos pequeños o de estudiantes quedan fuera de su distribución.
- Conversión aproximada: el paso de requisitos a puntos de función se hace con reglas deterministas y puede introducir error sistemático antes de llegar al modelo.
- Alcance lingüístico y de dominio: documentación en francés y entrenamiento sobre proyectos de software; no es aplicable a otros dominios ni a entradas en lenguaje natural sin el preprocesado de features.
- Riesgo de alucinación: no aplica en el modelo (no genera texto), pero sí en el agente que lo envuelva; las cifras deben provenir siempre de este estimador y no del LLM.
- Licencia MIT: permite uso comercial y modificación con atribución; no impone restricciones adicionales, pero el autor no ofrece garantías sobre la idoneidad de las estimaciones.
- Madurez: cero descargas y cero likes en el momento de la consulta, sin pipeline declarado; conviene validar el artefacto antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WissalHalimi/archmind-effort
- Dataset armonizado: https://huggingface.co/datasets/WissalHalimi/archmind-datasets
- Fichero de datos citado: `effort_promesse_harmonise.parquet` (en el dataset anterior)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
