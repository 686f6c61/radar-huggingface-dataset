# ruslanmv/sports-trends-models

## Resumen

`sports-trends-models` es un repositorio de modelos de aprendizaje automatico supervisado orientados a la prediccion de resultados de eventos deportivos. Lo desarrolla Ruslan Magana (usuario `ruslanmv`) como componente central de su producto "Sports Intelligence", accesible en ruslanmv.com/sports-trends. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un conjunto de clasificadores tabulares clasicos de scikit-learn, uno por deporte, que estiman probabilidades calibradas de victoria local, empate o victoria visitante (o victoria de cada jugador en deportes individuales).

La relevancia del proyecto reside en su enfoque de ingenieria: pipeline reproducible, proteccion contra fuga de datos (leakage) por construccion, calibracion de probabilidades (isotonic o sigmoid segun el estimador) y publicacion automatica de predicciones con explicaciones en lenguaje natural. Cada deporte utiliza el algoritmo que mejor se adapta a su dinamica: `HistGradientBoostingClassifier` para futbol, `LogisticRegression` para baloncesto, `GradientBoostingClassifier` para tenis, `RandomForestClassifier` para cricket y un modelo Elo especifico para competiciones internacionales como el Mundial.

El repositorio no contiene pesos en el sentido tradicional (safetensors, GGUF), sino artefactos serializados de scikit-learn organizados por deporte bajo rutas `<sport>/latest/`. El tamano del repositorio es de 0.0 GB, coherente con modelos tabulares de dimension reducida. La licencia es MIT y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de clasificadores tabulares de scikit-learn (HistGradientBoosting, GradientBoosting, RandomForest, LogisticRegression) + modelo Elo para torneos |
| Parametros totales | no disponible (modelos tabulares, no redes neuronales) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: entrada tabular de features, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (no aplica a scikit-learn; serializacion estandar joblib/pickle) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | artefactos serializados de scikit-learn (joblib/pickle), organizados por deporte en `<sport>/latest/` |

## Arquitectura y entrenamiento

El sistema no emplea una arquitectura unica sino una seleccion por deporte justificada por la naturaleza del objetivo. En futbol, con tres clases (local, empate, visitante) y fuertes interacciones no lineales entre Elo y forma reciente, se usa `HistGradientBoostingClassifier`. En baloncesto, sin empates y con una senal Elo marcadamente lineal, se opta por `LogisticRegression`. En tenis, con historiales cortos y efectos no lineales de superficie y enfrentamientos directos, se emplea `GradientBoostingClassifier`. En cricket, con resultados ruidosos dependientes del formato, se usa `RandomForestClassifier` por su robustez a varianza y valores atipicos. Para el Mundial y competiciones internacionales se combina un modelo Elo con un modelo de torneo que incorpora ventaja de anfitrion, sede neutral, fuerza de confederacion e importancia de la fase, ademas de una capa separada para determinar quien avanza en prorroga o penaltis.

Las features se calculan exclusivamente con informacion disponible antes del inicio del partido: ratings Elo actualizados tras cada resultado, forma reciente en ventana movil, historial de enfrentamientos directos, dias de descanso y congestion de calendario, ventaja de localia, fuerza de la liga o torneo, importancia de la fase y una senal de interes social usada solo para ranking, no para el resultado. La division de datos es cronologica (entrenamiento, validacion, test), nunca aleatoria, y se aplican aserciones automatizadas de leakage antes de que ningun modelo vea los datos. Las probabilidades se calibran con isotonic regression para los modelos de arboles y sigmoid para la regresion logistica, con fallback al estimador sin calibrar cuando el conjunto es demasiado pequeno. En inferencia, si no existe modelo entrenado para un partido concreto, el sistema degrada a una heuristica Elo transparente.

## Capacidades

- Clasificacion tabular de resultados deportivos con salida de probabilidad por clase.
- Calibracion de probabilidades: las probabilidades publicadas se comportan como frecuencias reales sobre muchas observaciones.
- Cobertura de multiples deportes: futbol (3 clases), baloncesto (2), tenis (2), cricket (2) y torneos internacionales con capa adicional de "quien avanza".
- Integracion de ratings Elo, forma reciente, enfrentamientos directos, descanso, ventaja de localia y fuerza de competicion como features.
- Generacion de explicaciones en lenguaje natural para cada prediccion publicada.
- Pipeline de ingesta desde APIs deportivas gratuitas con feeds de respaldo (Mundial de dominio publico y mock offline determinista).
- Reentrenamiento automatico y publicacion bajo rutas versionadas `<sport>/latest/`.
- No soporta tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso: es un modelo predictivo tabular, no un modelo generativo.

## Casos de uso

- Prediccion de resultados de futbol con tres clases: el modelo `HistGradientBoostingClassifier` estima probabilidades de victoria local, empate y victoria visitante combinando Elo y forma, lo que permite alimentar paneles de cuotas informativas o comparativas frente a mercados de apuestas.
- Analisis de partidos de baloncesto: la regresion logistica calibrada ofrece probabilidades limpias y bien comportadas de victoria local o visitante, adecuadas para integracion en dashboards con series historicas.
- Prediccion de enfrentamientos de tenis: el `GradientBoostingClassifier` captura interacciones de superficie y historial directo en historiales cortos, util para rankings de jugadores o resumenes previos a torneos.
- Simulacion de torneos internacionales: la capa Elo mas modelo de torneo permite estimar probabilidad de avance por fases, incluyendo prorroga y penaltis, para generar cuadros de favoritos antes de un Mundial.
- Generacion de contenido editorial automatizado: cada prediccion incluye una explicacion breve de los factores determinantes, lo que facilita articulos o fichas previas a cada jornada sin intervencion manual.
- Backtesting de estrategias analiticas: el diseno cronologico y las aserciones de leakage permiten reutilizar el pipeline para evaluar modelos propios sobre el mismo dataset de referencia `ruslanmv/sports-trends-dataset`.
- Educacion y prototipado en ciencia de datos deportiva: al usar solo scikit-learn y licencia MIT, sirve como ejemplo reproducible de feature engineering con Elo, calibracion y validacion temporal para cursos o talleres.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Prediccion de resultado de partido (tabular-classification) | ruslanmv/sports-trends-dataset | Accuracy (holdout, dependiente del deporte) | 0.55 |
| Prediccion de resultado de partido (tabular-classification) | ruslanmv/sports-trends-dataset | Log loss (calibrado) | 0.98 |

No se han publicado en la informacion disponible resultados desagregados por deporte ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; los modelos son tabulares de scikit-learn y se ejecutan en CPU.
- GPU recomendadas: no necesarias; el entrenamiento y la inferencia funcionan en CPU convencional.
- Compatibilidad con GPU de consumo: irrelevante para este tipo de modelos.
- Opciones de despliegue: serializacion con joblib o pickle e integracion en servicios Python (FastAPI, Flask), scripts batch o notebooks; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza de los estimadores tabulares, la inferencia por muestra es de orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Deportes | Calibracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sports-trends-models | Ensemble scikit-learn + Elo | Futbol, baloncesto, tenis, cricket, torneos | Si (isotonic/sigmoid) | MIT | Hugging Face |
| Modelos Elo clasicos (p. ej. FiveThirtyEight SPI) | Rating Elo con ajustes | Principalmente futbol y baloncesto | No especificada | Variable, a menudo propietaria | No siempre publicos |
| Modelos de apuestas comerciales (Opta, Bet365) | Propietarios | Multiples | No publica | Propietaria | Solo via API de pago |

No se dispone de datos publicos comparables de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor indica que el uso es informativo y de entretenimiento, no asesoramiento de apuestas.
- Accuracy media declarada de 0.55 en holdout, dependiente del deporte; en futbol con tres clases el azar se situa en 0.33, por lo que la mejora es modesta.
- Los resultados del model-index estan marcados como no verificados; no han sido reproducidos de forma independiente.
- Solo idioma ingles declarado; las explicaciones generadas estan en ingles.
- No es un modelo generativo: no admite prompts, tool calling ni razonamiento en lenguaje natural.
- Dependencia de APIs deportivas gratuitas y de un mock offline; la calidad de las features depende de la cobertura y actualizacion de esas fuentes.
- La calibracion puede degradarse en deportes con pocos datos, aunque el sistema aplica fallback al estimador sin calibrar.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre exactitud ni sobre idoneidad para decisiones economicas.
- Riesgo de sobreajuste a las dinamicas historicas de cada liga; los cambios de reglas, formatos o plantillas pueden reducir la validez de las predicciones sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/sports-trends-models
- Dataset: https://huggingface.co/datasets/ruslanmv/sports-trends-dataset
- Dashboard en vivo: https://ruslanmv.com/sports-trends/
- Repositorio GitHub: https://github.com/ruslanmv/sports-trends
- Licencia en GitHub: https://github.com/ruslanmv/sports-trends/blob/main/LICENSE
