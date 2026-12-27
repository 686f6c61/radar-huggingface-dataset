# silly-kicks/ghost-gk-sweeper-v1

## Resumen

Ghost-GK Sweeper v1 es un modelo de regresión tabular desarrollado por silly-kicks dentro de su librería de analítica de fútbol, orientado a predecir la posición de un portero «medio de liga» en situaciones de defensa de resto (rest-defense). A diferencia de la variante estándar Ghost-GK v1, que trabaja sobre una caja fija relativa a portería de x ∈ [0, 30] m, esta variante amplía el techo de la rejilla hasta x_max = 52,5 m para representar el régimen de portero-barrendero alto (high-sweeper), aquel que se adelanta 30-45 m para frenar contragolpes cuando su equipo tiene la posesión.

El modelo se sirve como un `HistGradientBoostingRegressor` de 500 árboles y profundidad máxima 8, entrenado con 179 partidos de tracking profesional licenciado (7 Sportec/DFL Bundesliga, 108 SkillCorner y 64 Gradient Sports del Mundial de FIFA 2022) que suman 1.527.154 filas. La salida es únicamente un estimador puntual (`ghost_gk_x`/`ghost_gk_y`), reconstruido sin pickle a partir de los árboles y las líneas base.

Su relevancia radica en que las variantes `default`/`position_only`/`full` saturaban de forma dura a 30 m y no podían colocar porteros adelantados; esta variante aditiva, que los consumidores activan con `from_variant("sweeper")`, permite análisis contrafactuales de GKDV (TF-19) y modelos de rest-defense (TF-60) con un error absoluto medio de 1,329 m en validación cruzada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión tabular mediante `HistGradientBoostingRegressor` (500 árboles, profundidad máxima 8, validación cruzada de 5 pliegues) |
| Parámetros totales | No disponible (no se publica el recuento de nodos de los árboles; los pesos son un npz de conjuntos de árboles y líneas base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular; entrada de 26 características por fotograma, salida de 2 coordenadas) |
| Tipos de cuantización | No aplica; pesos en npz (árboles + líneas base), sin cuantización |
| Idiomas soportados | en (documentación y etiquetas en inglés) |
| Licencia | MIT |
| Formato de pesos | npz (conjuntos de árboles + líneas base) con metadatos JSON y sumas de verificación SHA-256; sin pickle |

## Arquitectura y entrenamiento

El modelo es un ensemble de boosting de árboles de gradient sobre 26 características con información de velocidad (fotogramas de tracking continuo: Sportec, SkillCorner, Gradient Sports). El flujo de inferencia es libre de pickle: la media exacta de cada árbol se reconstruye como `baseline + Σ_trees leaf_value`, sin depender de scikit-learn en tiempo de ejecución, y se valida que la paridad con sklearn no supere 1e-6 m sobre 20.000 filas (una diferencia mayor detiene el ajuste).

La rejilla de predicción se define como un `GhostGridSpec` por modelo con x ∈ [0, 52,5] m, y ∈ [18, 50] m y resolución de 0,5 m (105 × 64 celdas). El entrenamiento cubre 179 partidos y 1.527.154 fotogramas (uno por portero y segundo), con 1.195.226 filas que tienen portero estimado; se descartaron 25.333 filas con fase de juego abierta sin tiempo y 2.477 con marcador abierto. Los pesos servidos se reajustaron tras corregir el extractor de características para aplicar una reflexión completa de 180° (ambos ejes) relativa a portería; el artefacto se marcó con `training_commit=4bda048` y los artefactos anteriores a 4.111.0 fallan al cargar. No se redistribuye ningún dato crudo de los proveedores (artefacto solo de parámetros, ADR-044).

## Capacidades

- Predicción de posición de portero mediante regresión tabular: estimación puntual de `ghost_gk_x` y `ghost_gk_y` en coordenadas relativas a portería.
- Representación del régimen de portero-barrendero alto, con celdas de rejilla por encima de 30 m hasta 52,5 m.
- Cálculo del error absoluto medio en la capa > 30 m con un valor de 1,92 m en la estratificación de porteros adelantados.
- Integración en la librería de analítica de fútbol silly-kicks mediante `compute_ghost_gk` y `serve_ghost_gk_positions`.
- Flujo de inferencia sin scikit-learn ni pickle, con metadatos JSON y control de integridad mediante SHA-256.
- Soporte de análisis de defensa de resto (TF-60) y de estadísticas de profundidad de portero (TF-19).
- No soporta lectura de densidad KDE: `predict_density` lanza un error en esta rejilla extendida (ADR-083); el camino de densidad permanece en la rejilla por defecto de 30 m.
- No dispone de funcionalidades de generación de texto, visión, audio, razonamiento simbólico ni agentes; es estrictamente un modelo tabular de regresión.

## Casos de uso

- Análisis de defensa de resto (rest-defense): evaluar la profundidad media del portero en fases de posesión propia para caracterizar la estructura defensiva de un equipo con porteros adelantados hasta 52,5 m.
- Detección de acciones de barrendero (sweeper): cuantificar la frecuencia y la posición de salidas del portero más allá de 30 m para caracterizar el riesgo de contragolpe.
- Contrafactuales de GKDV (TF-19): simular la posición esperada de un portero «medio de liga» frente a diferentes configuraciones de bloque defensivo y medir la desviación del portero real.
- Scouting comparativo de porteros: comparar la agresividad de salida de un portero concreto frente a la posición esperada por la media de la liga en contextos de posesión y marcador abierto.
- Evaluación de modelos de tracking de distintos proveedores: usar las métricas por proveedor (Gradient Sports 1,375 m, SkillCorner 1,157 m, Sportec 1,692 m) para calibrar la fiabilidad de las coordenadas de portero en cada fuente.
- Investigación reproducible sin redistribución de datos: servir las predicciones como artefacto de solo parámetros en pipelines analíticos que no pueden almacenar ni redistribuir tracking crudo.
- Auditoría de calidad de datos de proveedor: detectar limitaciones como el recorte de posición del portero a 27,5 m de Gradient Sports a partir de la discrepancia entre posición observada y esperada.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| MAE euclídeo en validación cruzada held-out | 1,329 m |
| MAE por proveedor (Gradient Sports) | 1,375 m |
| MAE por proveedor (SkillCorner) | 1,157 m |
| MAE por proveedor (Sportec) | 1,692 m |
| Paridad de reconstrucción con sklearn | ≤ 1e-6 m sobre 20.000 filas |
| MAE en el estrato de portero-barrendero > 30 m | 1,92 m |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, no aplicables a un modelo tabular de regresión) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto es un npz de árboles y líneas base sin tensores de red neuronal, por lo que la memoria residente es mínima (unos pocos cientos de MB en CPU, con margen holgado para datasets de inferencia).
- GPU: no requerida. El modelo es un ensemble de árboles que se evalúa en CPU; cualquier CPU moderna sirve.
- No aplica la noción de «cabe en GPU de consumo»: no hay inferencia tensorial sobre GPU. Cualquier equipo portátil con CPU puede servir el modelo.
- Despliegue: mediante la librería silly-kicks (Python) con `GhostGkModel.from_variant("sweeper")`; no se anuncia soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de artefacto.
- Latencia y throughput: no disponibles; se puede esperar bajo por fila al ser una suma de hojas de árboles, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Rejilla de salida | MAE CV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ghost-GK Sweeper v1 (este) | Regresión tabular (HGBR, 500 árboles) | x ∈ [0, 52,5] m; y ∈ [18, 50] m, 0,5 m | 1,329 m | MIT | Hugging Face (silly-kicks/ghost-gk-sweeper-v1) |
| Ghost-GK Sweeper position-only v1 | Regresión tabular (HGBR) | Rejilla extendida (x hasta 52,5 m) | No disponible | MIT | Hugging Face (silly-kicks/ghost-gk-sweeper-position-only-v1) |
| Ghost-GK v1 (`default`/`full`) | Regresión tabular (HGBR) | x ∈ [0, 30] m | No disponible | MIT | Hugging Face (silly-kicks/ghost-gk-v1) |

La diferencia principal con las variantes `position_only` y `default`/`full` es el techo de la rejilla: la rejilla extendida permite representar porteros adelantados hasta 52,5 m, y la variante `position_only` (21 características) elimina las 5 características de velocidad para fotogramas de StatsBomb-360.

## Limitaciones y advertencias

- El modelo estima la posición de un portero «medio de liga», no el estilo de un portero concreto, y no modela la capacidad de parada.
- La lectura de densidad KDE (`predict_density`) no está soportada en la rejilla extendida y lanza un error; se limita a la rejilla por defecto de 30 m (ADR-083).
- Gradient Sports limita la posición del portero a 27,5 m de portería por una limitación del propio proveedor, por lo que no aporta señal de aprendizaje para el régimen de barrendero alto; cualquier análisis de profundidad de portero con datos de Gradient Sports más allá de 27,5 m es inválido. El modelo aprende ese régimen de Sportec y de las posiciones estimadas por SkillCorner.
- Los datos de entrenamiento usan una convención de reflexión 180° completa (ambos ejes) relativa a portería; los artefactos anteriores a silly-kicks 4.111.0 fallan al cargar (ADR-089).
- El distribuidor del modelo es solo de parámetros: no redistribuye los datos crudos de tracking de los proveedores, por lo que la reproducibilidad exacta del entrenamiento depende del acceso por separado a los datos licenciados.
- El campo del idioma declarado es `en`; la terminología está en inglés y no hay vocabulario ni soporte multilingüe.
- El entrenamiento descarta filas con fase de juego abierta sin tiempo (25.333) o con marcador abierto (2.477), sesgando la representatividad hacia contextos con marcador y tiempo conocidos.
- La licencia MIT permite uso comercial e integración sin restricciones de copyleft, pero exige y no declara garantías; no se han publicado evaluaciones de sesgo, y el uso en producción debe asumir riesgo de error de estimación (MAE de 1,329 m) y la limitación de cobertura por proveedor de datos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/silly-kicks/ghost-gk-sweeper-v1
- Variante position-only: https://huggingface.co/silly-kicks/ghost-gk-sweeper-position-only-v1
- Variante estándar Ghost-GK v1: https://huggingface.co/silly-kicks/ghost-gk-v1
- Librería silly-kicks en GitHub: https://github.com/karsten-s-nielsen/silly-kicks
- Referencia TF-60 (rest-defense) y TF-19 (GKDV): mencionadas en la model card sin enlace directo
- Referencia ADR-083, ADR-044 y ADR-089: documentación interna de silly-kicks
- Documentación de la limitación de Gradient Sports: `docs/research/gs_keeper_clamp/` en el repositorio
