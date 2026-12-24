# silly-kicks/ghost-outfield-v1

## Resumen

Ghost-Outfield v1 es un modelo de regresión tabular desarrollado por silly-kicks que predice la posición media de liga de los defensores de campo más retrasados (la "retaguardia" o rest-defense) de un equipo en cada fotograma de tracking. Forma parte de la librería de analítica de fútbol silly-kicks y es el hermano de campo del modelo Ghost-GK v1, centrado en porteros. El objetivo es servir como línea base de comparación ("¿cuánto se aleja la forma real de la retaguardia respecto a la media de la liga?") frente a la que se miden los contrafactuales de rest-defense.

Técnicamente es un `HistGradientBoostingRegressor` (500 árboles, profundidad máxima 8, validación cruzada de 5 pliegues) entrenado a 1 fotograma por segundo sobre 179 partidos y unas 2,56 millones de filas de tracking profesional con licencia (Sportec/DFL Bundesliga, SkillCorner y Gradient Sports del Mundial 2022). Predice un estimador puntual (`ghost_gr_x/y`, relativo a portería) por fotograma, equipo y slot lateral, condicionado a la posesión mediante la variable `team_in_possession`.

Su relevancia radica en que ofrece un artefacto ligero, sin dependencias de scikit-learn en inferencia y con verificación criptográfica de integridad, que permite cuantificar de forma reproducible cuánto se desvía una estructura defensiva real de la media de la liga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion tabular con HistGradientBoostingRegressor (500 arboles, profundidad maxima 8) |
| Parametros totales | No disponible (dos conjuntos de arboles potenciados para x/y; tamano del repo 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de regresion tabular por fotograma) |
| Tipos de cuantizacion | No disponible (formato npz sin cuantizacion) |
| Idiomas soportados | Ingles (metadatos); el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | npz (dos conjuntos potenciados x/y + lineas base) + JSON de metadatos + sumas de verificacion SHA-256 |

## Arquitectura y entrenamiento

El modelo es un regresor de gradient boosting sobre características tabulares (`HistGradientBoostingRegressor`) con 500 árboles, profundidad máxima 8 y validación cruzada de 5 pliegues, entrenado a 1 fotograma por segundo (el tracking a 25 fps está altamente autocorrelacionado y a 1 fps se reduce unas 25 veces el número de filas casi duplicadas sin pérdida de señal apreciable para un modelo de posición media). El vector de características es seguro frente a fugas por construcción: ninguna entrada codifica las coordenadas de la retaguardia del propio equipo modelado. Combina estado del balón, geometría de la amenaza de contraataque del rival, contexto de partido y el rango lateral del slot. La variante por defecto usa 20 características (incluyendo velocidad); existe una variante `position_only` de 16 características para congelados de StatsBomb-360 sin datos de velocidad.

El entrenamiento se realizó sobre 179 partidos y aproximadamente 2,56 millones de filas por (fotograma, equipo, slot) de tracking profesional con licencia (Sportec/DFL Bundesliga, SkillCorner y Gradient Sports del Mundial 2022). Solo se publican los parámetros aprendidos, sin redistribuir datos brutos de los proveedores. Los hiperparámetros indican reentrenamiento en la versión 4.160.0 de la librería silly-kicks (`training_commit=244e1ba`). La inferencia reconstruye la media exacta del HGBR sin pickle (`baseline + Σ árboles leaf_value`) y la carga es fail-closed con verificación SHA-256, huella de quiralidad (rechaza un modelo reflejado en y) y huella de contrato de características.

## Capacidades

- Predicción de la posición media de liga de cada defensor de la retaguardia por fotograma, equipo y slot lateral (`ghost_gr_x/y` relativo a portería).
- Estimación condicionada a la posesión: un único modelo sirve para ambos regímenes mediante la característica `team_in_possession` (retaguardia del equipo con balón y línea defensiva del que defiende).
- Coherencia de línea: las predicciones independientes de los slots se ordenan como una línea defensiva (`ordering_fraction = 1.0`).
- Manejo honesto de datos faltantes: si la región de la retaguardia no está suficientemente observada en un fotograma de StatsBomb-360, devuelve NaN (`ghost_outfield_source="fov_cropped"`) en lugar de inventar posiciones.
- Selección automática de variante según la disponibilidad de velocidad declarada en los fotogramas.
- Sin dependencias de scikit-learn ni pickle en tiempo de inferencia.

## Casos de uso

- Análisis de rest-defense en posesión: medir la distancia de la forma real de la retaguardia de un equipo respecto a la media de liga en cada ataque, para evaluar si un equipo deja demasiado expuesta su espalda en transiciones.
- Evaluación de estructura defensiva sin balón: usar el régimen `team_in_possession = False` para comparar la altura y amplitud de la línea defensiva real frente a la referencia de liga.
- Scouting y comparación de estilos tácticos: cuantificar sistemáticamente cuántos metros se desvía un equipo concreto en cada slot lateral respecto al promedio, con la comparación por slot (5,64–5,78 m de MAE) como margen de fiabilidad.
- Investigación en analítica deportiva: servir como brazo de control de modelos contrafactuales de rest-defense (la diferencia entre el contrafactual y la línea base media de liga).
- Integración en pipelines de tracking con múltiples proveedores: el modelo acepta datos de Sportec, SkillCorner y Gradient Sports (MAE por proveedor de 6,56, 5,54 y 5,94 m respectivamente), facilitando análisis homogéneos entre fuentes.
- Trabajo con congelados de StatsBomb-360: la variante `position_only` permite obtener la línea base de liga incluso cuando no hay velocidades, con devolución de NaN cuando el campo visual es insuficiente.
- Docencia y divulgación: ilustrar el concepto de ghosting (Le et al., 2017, MIT Sloan) mediante una implementación ligera y sin redistribución de datos brutos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAE euclidea en CV retenida | 5,71 m |
| MAE por proveedor: Gradient Sports / SkillCorner / Sportec | 5,94 / 5,54 / 6,56 m |
| MAE por posesion: en posesion / fuera de posesion | 6,63 / 4,70 m |
| MAE por slot (slots 1–4) | 5,64 / 5,78 / 5,75 / 5,66 m |
| Coherencia de ordenacion de slots | `ordering_fraction = 1.0` |
| Paridad de reconstruccion frente a scikit-learn | Exacta (verificada en ida y vuelta) |
| Corpus de entrenamiento | 179 partidos / 2.560.144 filas |

No se han publicado resultados de benchmarks externos adicionales (MMLU, HumanEval, GSM8K, etc.), que no aplican a un modelo de regresión tabular.

## Requisitos de hardware

- Inferencia en CPU: el modelo consiste en dos conjuntos de 500 árboles de profundidad 8 y 20 características; cabe en cualquier máquina de desarrollo sin GPU.
- VRAM estimada: no requiere GPU; huella en memoria de los árboles negligible (régimen de megabytes).
- GPU recomendadas: no aplica; no hay aceleración GPU.
- Despliegue: pensado para la librería `silly-kicks` (Python, versión 4.160.0 o superior para construir las entradas del ajuste), con carga desde `tracking.GhostOutfieldModel.from_variant("default")` y servicio mediante `tracking.serve_ghost_outfield_positions`. No ofrece integración documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Caracteristicas | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ghost-Outfield v1 (`default`) | HGBR tabular, 500 arboles, profundidad 8 | 20 (con velocidad) | Por fotograma, equipo y slot; 4 slots | MIT | Hugging Face (silly-kicks/ghost-outfield-v1) |
| Ghost-Outfield position_only v1 | HGBR tabular | 16 (sin velocidad) | Congelados de StatsBomb-360; 4 slots | MIT | Hugging Face (silly-kicks/ghost-outfield-position-only-v1) |
| Ghost-GK v1 | Modelo hermano para porteros | No disponible | Posicion del portero | MIT (presumible por estar en la misma libreria) | Hugging Face (silly-kicks/ghost-gk-v1) |
| Data-Driven Ghosting (Le et al., 2017) | Estimacion densa (KDE) sobre tracking | No disponible | Distribucion de posiciones | No disponible | Publicacion academica (MIT Sloan) |

Nota: no se conocen modelos públicos directamente comparables de predicción de retaguardia en rest-defense; la tabla incluye las alternativas de la propia librería y el trabajo fundacional del que deriva el concepto.

## Limitaciones y advertencias

- Predice la posición media de liga, no el estilo táctico de un jugador o equipo concreto; sus salidas no deben interpretarse como ajuste personalizado.
- Estimación estática por fotograma: hereda el ruido del sistema de tracking de cada proveedor.
- Requiere normalización LTR (el equipo local ataca hacia la derecha) en los fotogramas de entrada.
- Solo proporciona un estimador puntual; no ofrece distribución de densidad ni incertidumbre más allá de los MAE reportados.
- El campo de regresion tabular no procesa texto; los tags de idioma ("en") se refieren al modelo card y metadatos.
- Sobre datos con campo visual parcial (StatsBomb-360), los fotogramas con región de retaguardia insuficientemente observada devuelven NaN; conviene gestionar esos casos en producción.
- Las métricas se obtienen con validación cruzada de 5 pliegues sobre un corpus de proveedores concretos; el rendimiento puede degradarse con proveedores con convenciones de coordenadas distintas.
- No redistribuye datos brutos de tracking: no sirve como fuente de datos, solo como parámetros entrenados.

## Enlaces

- Hugging Face (variante por defecto): https://huggingface.co/silly-kicks/ghost-outfield-v1
- Hugging Face (variante position_only): https://huggingface.co/silly-kicks/ghost-outfield-position-only-v1
- Modelo hermano Ghost-GK v1: https://huggingface.co/silly-kicks/ghost-gk-v1
- Repositorio GitHub de silly-kicks: https://github.com/karsten-s-nielsen/silly-kicks
- Paquete PyPI: https://pypi.org/project/silly-kicks/
- Licencia MIT: https://opensource.org/licenses/MIT
