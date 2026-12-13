# silly-kicks/ghost-gk-v1

## Resumen

Ghost-GK v1 es un modelo de estimación de densidad condicional orientado a la posición de porteros en fútbol profesional. Lo desarrolla el autor `silly-kicks` como parte de la biblioteca de analítica deportiva del mismo nombre, dentro del programa de investigación GKDV (Goalkeeper Deterrent Value) y en la capa 2 de su arquitectura (TF-18). No es un modelo de lenguaje: es un artefacto de regresión tabular que predice dónde se situaría un portero medio de la liga dado el estado del juego en un fotograma concreto.

El problema que aborda es distinto al de las métricas clásicas de portero (xGOT, porcentaje de paradas, goles evitados), que miden lo que ocurre después del disparo. Ghost-GK ataca la pregunta previa: dado el estado actual, ¿dónde debería estar colocado el portero? Para ello aprende una densidad posicional media de la liga a partir de miles de fotogramas de datos de tracking y devuelve una distribución de probabilidad 2D completa sobre la región relativa a la portería, no solo una estimación puntual.

Técnicamente implementa una adaptación de RFCDE (Random Forest Conditional Density Estimation) sobre asignaciones de hoja de un `HistGradientBoostingRegressor`, combinada con estimación de densidad por kernel gaussiano 2D ponderada. El modelo es muy ligero (entre 1,0 y 2,4 MB según variante) y está serializado sin pickle, en npz más JSON con sidecar de integridad SHA-256. Su relevancia actual reside en que permite construir métricas de colocación defensiva comparables entre porteros, algo que hasta ahora requería modelado ad hoc por club.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RFCDE adaptado: `HistGradientBoostingRegressor` (500 arboles, profundidad maxima 8) sobre asignaciones de hoja + KDE gaussiano 2D ponderado |
| Parametros totales | no disponible (artefacto de arboles, tamano de fichero 1,0 MB variante `default` y 2,4 MB variante `full`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular por fotograma; 26 caracteristicas de entrada) |
| Tipos de cuantizacion | no aplica (arboles de decision serializados en npz; no hay cuantizacion de pesos) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | npz (arrays NumPy) + JSON (metadatos) + sidecar de integridad SHA-256; sin pickle |

## Arquitectura y entrenamiento

El modelo sigue la estela de RFCDE (Pospisil y Lee, 2018) adaptada al dominio del portero. El pipeline tiene cinco etapas: extraccion de 26 caracteristicas relativas a la porteria por fotograma (estado del balon, geometria defensiva, geometria atacante y contexto de juego); asignacion de hojas mediante un `HistGradientBoostingRegressor` de 500 arboles y profundidad 8 entrenado sobre la coordenada x del portero; ponderacion por co-ocurrencia de hojas siguiendo el enfoque de Dutta et al. 2024 (NFL Ghosts); KDE gaussiano 2D ponderado sobre las posiciones (x, y) de los fotogramas ponderados, que produce la superficie de densidad con `mode` y `mean`; y una estimacion puntual servida por un segundo `HistGradientBoostingRegressor` entrenado sobre la coordenada y, reconstruido sin sklearn en inferencia como `baseline + suma de leaf_value` de los arboles.

Una decision tecnica destacable es el tratamiento numerico (no categorico) de la variable `phase`, lo que permite que el recorrido de arboles sin pickle coincida exactamente con sklearn. La serializacion evita cualquier uso de pickle en carga y guardado, lo que reduce superficie de ataque en produccion. La inferencia esta vectorizada con operaciones de arrays NumPy: el recorrido de arboles no requiere sklearn en tiempo de ejecucion y el model card declara que la prediccion por lotes de 1.000 fotogramas se completa en menos de un segundo.

El entrenamiento usa datos de tracking con licencia de partidos profesionales de multiples proveedores; el model card cita Sportec (DFL) y Bundesliga, aunque la tabla de proveedores aparece truncada en la informacion disponible. La variante `default` se entrena sobre una submuestra de 36.000 fotogramas y la variante `full` sobre 179 partidos, aproximadamente 1,04 millones de fotogramas. No se menciona RLHF, DPO ni ajuste por preferencias, algo esperable en un modelo de regresion tabular.

## Capacidades

- Estimacion de densidad condicional 2D: devuelve una rejilla de probabilidad de 60x64 celdas (3.840 celdas a 0,5 m de resolucion) sobre la region x en [0, 30] m desde la linea de gol e y en [18, 50] m a lo ancho del campo.
- Captura de multimodalidad posicional: al modelar la densidad completa, representa situaciones en las que la posicion optima se reparte entre primer palo y zona central cuando el balon esta abierto.
- Estimacion puntual servida: `ghost_gk_x` y `ghost_gk_y` proporcionan la media potenciada exacta de ambos ensembles de arboles, reconstruida sin sklearn.
- Extraccion de caracteristicas incorporada: 26 caracteristicas agrupadas en estado del balon, geometria defensiva, geometria atacante y contexto de juego.
- Inferencia por lotes vectorizada: 1.000 fotogramas en menos de un segundo segun el model card.
- Serializacion segura: npz mas JSON con sidecar SHA-256, sin pickle en la ruta de carga ni de guardado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; es un modelo tabular de regresion.
- Capacidad multilingue: no aplica; el unico idioma declarado es en y las entradas son numericas.

## Casos de uso

- Evaluacion de porteros mediante GKDV: comparar la posicion real del portero con la posicion fantasma del modelo en cada fotograma permite cuantificar la colocacion como elemento disuasorio, agregando la diferencia a lo largo de una temporada para comparar porteros de la misma liga con un criterio comun.
- Analisis de scouting y fichajes: generar un perfil de colocacion por portero (distribucion de desviaciones respecto al fantasma en distintos contextos) que complemente metricas clasicas como paradas o goles evitados, util para departamentos de reclutamiento.
- Previsualizacion tactica de bloque bajo: dado un estado defensivo concreto (linea defensiva, compacidad, numero de atacantes en el area), consultar la densidad fantasma para discutir donde deberia situarse el portero y como varia al mover la linea.
- Deteccion de anomalias en el tracking: fotogramas en los que la posicion real del portero cae en zonas de probabilidad muy baja del fantasma pueden senalar errores de etiquetado del proveedor de datos o situaciones tacticas atipicas que merecen revision manual.
- Analisis post-partido automatizado: integrar el modelo en un pipeline que procese los fotogramas de un partido y genere un informe de colocacion del portero con mapas de calor de densidad y desviaciones por fase, sin coste de GPU.
- Investigacion academica en analitica deportiva: el modelo es reproducible, ligero y de licencia MIT, lo que facilita replicar el enfoque RFCDE en otros dominios (posicionamiento de defensas, presion de bloque) o comparar variantes de caracteristicas.
- Integracion en bibliotecas y notebooks: al distribuirse como paquete pip con variante `default` incluida en la wheel y variante `full` descargable del Hub, encaja en entornos docentes o de analisis exploratorio donde no se quiere gestionar infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card no incluye tablas comparativas con MMLU, HumanEval, GSM8K ni metricas equivalentes de regresion o densidad (log-likelihood, error medio de posicion, calibracion de la rejilla), por lo que no se pueden presentar cifras sin inventarlas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo corre en CPU. El artefacto ocupa 1,0 MB (`default`) o 2,4 MB (`full`) y la inferencia se ejecuta con NumPy, sin necesidad de GPU.
- GPU recomendadas: ninguna. Cualquier CPU moderna sirve; la vectorizacion con NumPy permite procesar lotes de 1.000 fotogramas en menos de un segundo segun el model card.
- Compatibilidad con GPU de consumo: irrelevante, no requiere acelerador grafico.
- Opciones de despliegue: paquete Python `silly-kicks` (variante `default` incluida en la wheel; variante `full` mediante `pip install silly-kicks[ghost-gk]`). No se contemplan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: menos de 1 segundo por lote de 1.000 fotogramas en la variante vectorizada; el resto de cifras de latencia no estan disponibles.
- Almacenamiento: despreciable frente a cualquier modelo neuronal; el repositorio del Hub figura con 0,0 GB.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ghost-GK v1 (`default`) | RFCDE sobre HGB + KDE 2D | no disponible (1,0 MB) | no aplica (26 features) | Rejilla 60x64 + punto | MIT | pip, incluido en wheel |
| Ghost-GK v1 (`full`) | RFCDE sobre HGB + KDE 2D | no disponible (2,4 MB) | no aplica (26 features) | Rejilla 60x64 + punto | MIT | Hub, `pip install silly-kicks[ghost-gk]` |
| ghost-gk-sweeper-v1 | Rejilla extendida x_max = 52,5 m | no disponible | no aplica | Rejilla extendida | no disponible | Hub |
| ghost-gk-sweeper-position-only-v1 | Variante sin velocidad, rejilla extendida | no disponible | no aplica | Rejilla extendida | no disponible | Hub |

Las alternativas directas son las variantes del propio autor para el regimen de portero adelantado (hasta 30-45 m), que cubren un rango que la variante `default`/`full` no puede representar porque satura a 30 m. No se dispone de informacion sobre modelos de terceros comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Saturacion del rango: las variantes `default` y `full` se entrenan en una caja fija x en [0, 30] m relativa a la porteria y saturan a 30 m; no pueden colocar a un portero en posesion que haya subido a 30-45 m. Para ese regimen hay que usar `ghost-gk-sweeper-v1` o su variante sin velocidad.
- La lectura de densidad KDE (`predict_density`) solo esta disponible en un modelo ajustado localmente; el artefacto distribuido es solo de parametros y no incluye las posiciones por muestra necesarias para el KDE. En produccion con el artefacto del Hub solo se obtiene la estimacion puntual.
- Dependencia de la calidad del tracking: las 26 caracteristicas provienen de datos de tracking de proveedores concretos (Sportec/DFL, Bundesliga); diferencias de calibracion entre proveedores pueden degradar la estimacion sin aviso.
- Sesgo de liga: el modelo aprende una densidad media de liga a partir de un corpus limitado de competiciones; extrapolar a otras ligas, categorias o futbol femenino no esta validado en la informacion disponible.
- Riesgo de interpretacion: la posicion fantasma es una referencia estadistica, no una recomendacion tactica; desviaciones grandes pueden reflejar instrucciones del entrenador o contextos no capturados por las caracteristicas, no necesariamente errores del portero.
- Cobertura de contexto: el modelo es por fotograma e ignora la historia de la jugada mas alla de las variables incluidas; no modela intencion, comunicacion con la defensa ni condiciones meteorologicas.
- Restricciones de licencia: MIT permite uso comercial, pero los datos de entrenamiento subyacentes tienen licencia de los proveedores; el artefacto distribuido es solo de parametros y no redistribuye datos por muestra, lo que mitiga pero no elimina la necesidad de revisar los terminos de los proveedores si se reentrena.
- Idioma: solo se declara `en`; la documentacion y los nombres de caracteristicas estan en ingles.
- Madurez: el repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y la version es v1; no hay evidencia publica de validacion externa ni de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silly-kicks/ghost-gk-v1
- Variante para portero adelantado: https://huggingface.co/silly-kicks/ghost-gk-sweeper-v1
- Variante sin velocidad: https://huggingface.co/silly-kicks/ghost-gk-sweeper-position-only-v1
- Repositorio de la biblioteca silly-kicks: https://github.com/karsten-s-nielsen/silly-kicks
- Paper RFCDE (Pospisil y Lee, 2018): https://arxiv.org/abs/1804.05753
- Paper de referencia NFL Ghosts (Dutta et al., 2024): https://arxiv.org/abs/2406.17220
