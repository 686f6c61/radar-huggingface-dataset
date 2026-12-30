# silly-kicks/ghost-gk-v1

## Resumen

Ghost-GK v1 es un modelo de estimacion de densidad condicional desarrollado por silly-kicks (equipo vinculado al programa de investigacion GKDV y a la libreria de analitica de futbol `silly-kicks`) que predice donde se situaria un portero medio de una competicion dada el estado actual del juego. A diferencia de las metricas clasicas de evaluacion de porteros (xGOT, porcentaje de paradas, goles evitados), que miden lo que ocurre despues del disparo, este modelo aborda la pregunta previa: donde deberia estar colocado el portero en cada fotograma. El resultado es una distribucion de probabilidad 2D completa sobre la region relativa a la porteria, no una estimacion puntual.

Tecnicamente es un modelo tabular de regresion/estimacion de densidad que combina `HistGradientBoostingRegressor` (dos ensamblados, uno para la coordenada x y otro para la y, con 500 arboles y profundidad maxima 8) con una capa de KDE gaussiana ponderada inspirada en RFCDE (Random Forest Conditional Density Estimation). El artefacto publico tiene un tamano aproximado de 2,3 MB y se entrena sobre 179 partidos (322.682 fotogramas) procedentes de datos de tracking licenciados de Bundesliga (Sportec/DFL), SkillCorner y Gradient Sports. La salida de densidad es una rejilla de 60x64 celdas (3.840 celdas a 0,5 m de resolucion).

Su relevancia practica radica en que habilita metricas descendentes como el GK Deterrent Value (GKDV), que comparan la posicion real del portero con la "fantasma" para cuantificar la colocacion como elemento disuasorio. Es una pieza de investigacion aplicada a analitica deportiva, no un modelo generativo, y su utilidad se explica por la ausencia de alternativas abiertas que estimen densidad posicional de porteros de forma reproducible y sin dependencias de pickle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamble de arboles potenciados (`HistGradientBoostingRegressor`, 500 arboles, profundidad maxima 8) con capa de KDE gaussiana 2D ponderada (RFCDE) |
| Parametros totales | No disponible como conteo de parametros neuronales; el artefacto distribuido pesa aproximadamente 2,3 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de secuencia; inferencia por fotograma con 26 caracteristicas tabulares |
| Tipos de cuantizacion | No aplica (artefacto NumPy/JSON; sin cuantizacion) |
| Idiomas soportados | Ingles (documentacion y metadatos); el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | npz (matrices NumPy) + JSON (metadatos) + fichero SHA-256 de integridad; sin pickle |

## Arquitectura y entrenamiento

La arquitectura sigue la formulacion RFCDE adaptada al dominio de la colocacion de porteros. En primer lugar se extraen 26 caracteristicas relativas a la porteria en cada fotograma: estado del balon (`ball_x`, `ball_y`, `ball_vx`, `ball_vy`, `ball_distance_to_goal`, `ball_to_goal_angle`, `ball_speed`), geometria defensiva (`defensive_line_x`, `defensive_line_depth`, `defensive_line_width`, `defensive_line_speed`, `defenders_behind_ball`, `deepest_defender_x`, `defending_team_compactness`, `defending_centroid_vx`), geometria de ataque (`attackers_in_box`, `nearest_attacker_to_goal_x`, `attacker_centroid_x`, `attacker_centroid_y`, `ball_to_nearest_attacker_dist`) y contexto de partido (`phase`, `team_in_possession`, `score_diff`, `time_seconds`, `period_id`, `ball_in_own_half`). Todas las coordenadas son relativas a la porteria defendida, con la porteria en x=0 y el centro del campo en y=34.

Un primer `HistGradientBoostingRegressor` entrenado sobre la coordenada x del portero asigna un conjunto de hojas a cada fotograma de consulta. La ponderacion por coocurrencia (siguiendo el enfoque de los NFL Ghosts de Dutta et al. 2024) otorga mayor peso a los fotogramas de entrenamiento que comparten asignaciones de hojas con la consulta. Sobre las posiciones (x, y) de esos fotogramas ponderados se aplica una KDE gaussiana ponderada que produce la superficie de densidad y sus estadisticos `mode` y `mean`. La variable `phase` se entrena de forma numerica, no categorica, para que el recorrido de los arboles sin sklearn coincida exactamente con el de sklearn. Un segundo ensamblado entrenado sobre la coordenada y permite servir el estimador puntual `ghost_gk_x/y` como media potenciada exacta reconstruida sin sklearn (`baseline + suma de leaf_value`), lo que reduce dependencias en inferencia.

El entrenamiento se realizo sobre 179 partidos y 322.682 fotogramas procedentes de datos de tracking licenciados: Sportec/DFL (Bundesliga, con identificacion nativa de portero), SkillCorner (varias ligas, con identificacion derivada de portero) y Gradient Sports. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, lo cual es coherente con un modelo tabular. El artefacto publicado es parameters-only: no almacena ni redistribuye datos por muestra de entrenamiento, por lo que la lectura de densidad mediante `predict_density` solo esta disponible en modelos ajustados localmente.

## Capacidades

- Estimacion de densidad condicional 2D: devuelve una rejilla de probabilidad de 60x64 celdas (3.840 celdas a 0,5 m de resolucion) sobre la region relativa a la porteria, capturando distribuciones multimodales (por ejemplo, reparto entre palo corto y zona central cuando el balon esta abierto a banda).
- Estimacion puntual de posicion: expone `ghost_gk_x/y` como media potenciada exacta de los dos ensamblados.
- Inferencia vectorizada sin sklearn: el recorrido de arboles usa operaciones de arrays de NumPy; la prediccion por lotes de 1.000 fotogramas se completa en menos de 1 segundo segun el autor.
- Serializacion sin pickle: formato npz + JSON + fichero SHA-256 de integridad en todo el flujo de carga y guardado.
- Regresion tabular sobre 26 caracteristicas de estado de balon, geometria defensiva, geometria de ataque y contexto de partido.
- No soporta tool calling, ni agentes multi-paso, ni generacion de texto, ni vision, ni audio.

## Casos de uso

- Calculo del GK Deterrent Value (GKDV): comparar la posicion real del portero con la posicion fantasma generada por el modelo en cada fotograma para cuantificar cuanto contribuye la colocacion a la disuasion del disparo, algo que las metricas posteriores al tiro no capturan.
- Scouting de porteros: evaluar sistematicamente la colocacion de candidatos frente a la linea base de liga a lo largo de muchos partidos, aislando el efecto de la colocacion del efecto de las paradas.
- Analisis tactico post-partido: reconstruir el mapa de densidad ideal del portero en situaciones concretas (balon en banda, transicion, defensa adelantada) y contrastarlo con el posicionamiento observado del equipo.
- Modelado de escenarios defensivos: usar la densidad predicha para estudiar como la altura y anchura de la linea defensiva influyen en la posicion optima del portero, mediante barrido de las caracteristicas `defensive_line_depth` y `defensive_line_width`.
- Entrenamiento de porteros y formacion de cuerpo tecnico: generar visualizaciones de la distribucion de posicion esperada en fotogramas representativos para señalizar zonas de colocacion suboptima.
- Integracion en pipelines de investigacion abiertos: al ser sin pickle y vectorizado, permite procesar miles de fotogramas por lotes en notebooks o scripts de analitica sin dependencias de sklearn en inferencia.
- Validacion de metricas de evaluacion: usar la densidad como referencia para calibrar o comparar otras metricas de rendimiento de porteros en articulos y estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es CPU-only y el artefacto pesa aproximadamente 2,3 MB. No requiere GPU.
- GPU recomendadas: no disponible / ninguna necesaria.
- Cabe en consumer GPU: no aplica, cabe en cualquier CPU.
- Opciones de despliegue: la libreria `silly-kicks` (variante `default` incluida en el wheel; variante `full` descargada del repositorio de Hugging Face con `pip install silly-kicks[ghost-gk]`). No aplica despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: el autor documenta que la prediccion por lotes de 1.000 fotogramas se completa en menos de 1 segundo mediante recorrido vectorizado con NumPy.

## Comparativa con modelos similares

No se han encontrado modelos comparables publicados en la informacion disponible. El propio autor menciona dos variantes de su propia familia, relevantes para casos de uso distintos:

| Modelo | Regimen de posicion | Rejilla | Notas |
|---|---|---|---|
| Ghost-GK v1 (este) | Portero en posesion hasta 30 m | x en [0, 30] m, y en [18, 50] m, 60x64 celdas a 0,5 m | Se satura a 30 m; no cubre porteros que suben mas alla |
| ghost-gk-sweeper-v1 | Regimen de rest-defense / portero-libre | Rejilla extendida con x_max = 52,5 m | Modelo separado, TF-60, ADR-083 |
| ghost-gk-sweeper-position-only-v1 | Igual que el anterior, sin velocidad | Rejilla extendida | Variante sin caracteristicas de velocidad |

## Limitaciones y advertencias

- Saturacion a 30 m: las variantes `default` y `full` entrenan sobre una caja fija con x en [0, 30] m relativa a la porteria; no pueden colocar a un portero que haya subido a 30-45 m en posesion. Para ese regimen hay que usar los modelos `ghost-gk-sweeper-v1` o `ghost-gk-sweeper-position-only-v1`.
- La lectura de densidad mediante `predict_density` solo funciona en modelos ajustados localmente, porque requiere las posiciones por muestra de entrenamiento que el artefacto publicado no incluye.
- El modelo aprende una media de liga; puede introducir sesgos derivados de la composicion de competiciones y proveedores de datos de entrenamiento (predominio de Bundesliga via Sportec/DFL y ligas cubiertas por SkillCorner y Gradient Sports).
- Riesgo de alucinacion no aplicable en sentido generativo, pero si existe el riesgo de extrapolacion indebida si las caracteristicas de entrada caen fuera del rango visto en entrenamiento.
- Las predicciones son por fotograma independiente; no modela dependencias temporales entre fotogramas.
- Licencia MIT permisiva; no se documentan restricciones adicionales para uso comercial. Conviene verificar, no obstante, las condiciones de las fuentes de datos de tracking licenciadas si se redistribuyen derivados.
- Artefacto en version v1 y libreria en evolucion activa (referencias a ADR-016, ADR-044, ADR-083 y versiones 4.14.0 y 4.54.0); conviene fijar la version de `silly-kicks` en produccion para reproducibilidad.
- No hay modelos comparables independientes publicados, por lo que no existe validacion externa mas alla de la documentacion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silly-kicks/ghost-gk-v1
- Variante extended-grid: https://huggingface.co/silly-kicks/ghost-gk-sweeper-v1
- Variante extended-grid sin velocidad: https://huggingface.co/silly-kicks/ghost-gk-sweeper-position-only-v1
- Repositorio de la libreria: https://github.com/karsten-s-nielsen/silly-kicks
- Paper RFCDE (Pospisil y Lee 2018), referenciado en los tags: arXiv:1804.05753
- Paper NFL Ghosts (Dutta et al. 2024), referenciado en los tags: arXiv:2406.17220
