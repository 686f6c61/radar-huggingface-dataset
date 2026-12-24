# silly-kicks/ghost-outfield-position-only-v1

## Resumen

Ghost-Outfield Position-Only v1 es un modelo de regresion tabular desarrollado por el proyecto silly-kicks (autor de Hugging Face: silly-kicks) que estima la posicion media de una linea defensiva (rearguard) en futbol profesional a partir de datos de tracking. Concretamente, predice una posicion agregada a nivel de liga para cada frame de tracking, equipo y slot lateral, expresada en coordenadas relativas a la porteria defendida (`ghost_gr_x` y `ghost_gr_y`). Es la variante "velocity-less" del modelo Ghost-Outfield v1: utiliza un vector de 16 caracteristicas en el que se han eliminado las 4 caracteristicas de velocidad presentes en la variante `default` (20 caracteristicas).

La relevancia de esta variante radica en que los freeze-frames de StatsBomb-360 no incluyen velocidad por jugador ni historial temporal, de modo que la variante `default` no es valida sobre esa entrada. Este modelo se entrenó sin las caracteristicas de velocidad para ser valido en entradas sin velocidad; el sistema de serving lo selecciona automaticamente cuando los frames declaran ausencia de velocidad, y si no esta incluido devuelve NaN honesto en lugar de aplicar el modelo con velocidad, que seria invalido.

El modelo se apoya en `HistGradientBoostingRegressor` (scikit-learn) con 500 arboles y profundidad maxima 8, entrenado sobre 179 partidos y aproximadamente 2,56 millones de filas (frame, equipo, slot) a 1 fotograma por segundo. Forma parte de la biblioteca silly-kicks (linea TF-60 rest-defense, ADR-087) y se publica bajo licencia MIT como artefacto solo de parametros (npz + JSON + checksums SHA-256), sin redistribuir datos de tracking de proveedores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion tabular con gradient boosting (`HistGradientBoostingRegressor`, 500 arboles, profundidad maxima 8) |
| Parametros totales | No disponible (modelo basado en arboles; no se publica numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 16 caracteristicas por fila; sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (artefacto de parametros en npz; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (etiqueta `en` del repo; el modelo opera sobre datos numericos de tracking) |
| Licencia | MIT |
| Formato de pesos | npz + metadatos JSON + checksums SHA-256 (carga sin pickle) |

## Arquitectura y entrenamiento

El modelo es un regresor de gradient boosting tabular (`HistGradientBoostingRegressor`) con 500 arboles, profundidad maxima 8 y validacion cruzada de 5 folds, entrenado a 1 fotograma por segundo. Cada fila de entrada corresponde a un vector de 16 caracteristicas asociado a un frame de tracking, un equipo y un slot lateral; respecto a la variante `default` (20 caracteristicas) se han eliminado las 4 caracteristicas de velocidad situacional: componentes de velocidad del balon, velocidad del balon y velocidad del centroide del delantero rival. La salida es un unico punto estimado (`ghost_gr_x`/`ghost_gr_y`, relativo a la porteria) servido como la media exacta del HGBR, reconstruida sin pickle (`baseline + suma de leaf_value de los arboles`, sin sklearn en inferencia). No hay estimacion de densidad KDE.

El entrenamiento usa 179 partidos (aproximadamente 2.562.622 filas a 1 fps) de tracking profesional con licencia: Sportec/DFL Bundesliga, SkillCorner y Gradient Sports (Copa del Mundo FIFA 2022). El modelo esta condicionado por posesion y es libre de fuga: un solo modelo sirve tanto para la linea defensiva en posesion como para la linea defendiendo, mediante una caracteristica activa `team_in_possession`, y ninguna entrada codifica las coordenadas del propio rearguard modelado (el objetivo). La carga es fail-closed con verificacion SHA-256, quiralidad conductual y contrato de caracteristicas. En StatsBomb-360 se aplica un NaN honesto por FOV cuando la region del rearguard esta insuficientemente observada (`ghost_outfield_source="fov_cropped"`). La ultima reentrenamiento (silly-kicks 4.160.0, ADR-148, `training_commit=244e1ba`) corrige frames y acciones del bridge; las etiquetas solo cuentan donde el proveedor vio al jugador. Se cita como referencia el trabajo de Le et al. 2017 (Data-Driven Ghosting, MIT Sloan), adaptado aqui como variante de estimacion puntual por media potenciada sin estimacion de densidad.

## Capacidades

- Prediccion de posicion media de rearguard (linea defensiva) por frame, equipo y slot lateral, en coordenadas relativas a la porteria defendida.
- Condicionamiento por posesion: soporta contexto en posesion (rest-defense) y fuera de posesion (linea defendiendo) con un mismo modelo.
- Entrada tabular de 16 caracteristicas, disenada para freeze-frames sin velocidad (StatsBomb-360).
- Coherencia de ordenacion de slots: `ordering_fraction = 1.0` (los slots se ordenan de forma coherente).
- Manejo honesto de regiones insuficientemente observadas: devuelve NaN con etiqueta `fov_cropped` en lugar de fabricar una posicion.
- Carga determinista y fail-closed con checksums SHA-256 y verificacion de quiralidad.
- Integracion con la biblioteca silly-kicks mediante `tracking.GhostOutfieldModel.from_variant("position_only")` y `tracking.serve_ghost_outfield_positions(...)`, con seleccion automatica sobre frames sin velocidad.
- No soporta generacion de texto, vision, audio, tool calling ni razonamiento multi-paso: es un regresor tabular especializado.

## Casos de uso

- Analisis de defensa estatico sobre StatsBomb-360: al no disponer de velocidad en los freeze-frames, este modelo permite estimar la posicion de la linea defensiva media por frame sin recurrir a la variante con velocidad, integrandolo en pipelines de analisis de partidos.
- Evaluacion de rest-defense en posesion: con la caracteristica `team_in_possession`, se puede comparar la altura de la linea defensiva del equipo en fases con balon frente a fases sin balon a lo largo del partido.
- Scouting y analisis tactico comparativo: al ofrecer una referencia media de liga, permite medir desviaciones de un equipo respecto a la media en coordenadas relativas a porteria, sin construir un modelo por equipo.
- Control de calidad de datos de tracking: el NaN honesto por FOV y la verificacion de quiralidad permiten detectar frames con cobertura insuficiente o normalizacion LTR incorrecta antes de alimentar modelos aguas abajo.
- Enriquecimiento de datasets tabulares de eventos: al operar a 1 fps y solo con parametros, se puede ejecutar en lote sobre miles de frames para anadir columnas derivadas de posicion defensiva sin depender de sklearn en produccion.
- Integracion en la biblioteca silly-kicks: el seam de serving selecciona automaticamente esta variante cuando los frames declaran ausencia de velocidad, evitando el uso invalido del modelo `default` en entradas sin velocidad.
- Estudio academico de ghosting: como variante de estimacion puntual de la idea de Data-Driven Ghosting (Le et al. 2017), sirve de linea base reproducible y auditable para comparar con estimadores de densidad.

## Benchmarks y rendimiento

Metricas publicadas en la model card (validacion cruzada held-out; error euclideo en metros):

| Metrica | Valor |
|---|---|
| MAE euclideo CV held-out | 5.77 m |
| MAE por proveedor: Gradient Sports | 6.00 m (4.159.0: 5.998 m; 4.160.0: 6.000 m) |
| MAE por proveedor: SkillCorner | 5.61 m (4.159.0: 5.604 m; 4.160.0: 5.605 m) |
| MAE por proveedor: Sportec | 6.63 m (4.159.0: 6.625 m; 4.160.0: 6.627 m) |
| MAE por posesion: en posesion | 6.69 m |
| MAE por posesion: fuera de posesion | 4.77 m |
| MAE por slot (slots 1-4) | 5.71 / 5.84 / 5.82 / 5.73 m |
| Coherencia de ordenacion de slots | `ordering_fraction = 1.0` |
| Paridad de reconstruccion potenciada vs sklearn | exacta (round-trip verificado) |
| Corpus de entrenamiento | 179 partidos / 2.562.622 filas |

Nota de la model card: la comparacion con el error de 6.07 m de la version 4.150.0 (4.170.920 filas) no es valida porque hasta 4.158.0 tambien se contaban como etiquetas posiciones estimadas. La propia model card indica que este MAE es ligeramente superior al de la variante `default`, como es esperable al eliminar las caracteristicas de velocidad. No se han publicado comparativas con otros modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un modelo de arboles con 500 arboles de profundidad 8 y formato npz, el artefacto de parametros es ligero (el tamano del repo figura como 0.0 GB) y la inferencia es principalmente CPU.
- GPU recomendadas: no disponibles ni necesarias para este tipo de modelo tabular; no se documentan requisitos de GPU.
- Cabe en consumer GPU: si, aunque no es necesario; el modelo esta pensado para ejecucion en CPU.
- Opciones de despliegue: biblioteca silly-kicks (`silly_kicks.tracking`), con carga sin pickle desde npz + JSON + SHA-256. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un regresor tabular de arboles.
- Latencia y throughput estimados: no disponibles; depende del numero de frames y slots procesados en lote.

## Comparativa con modelos similares

| Modelo | Caracteristicas | Entrada | MAE CV held-out | Licencia | Uso previsto |
|---|---|---|---|---|---|
| Ghost-Outfield Position-Only v1 (este repo) | 16 (sin velocidad) | Frames sin velocidad (StatsBomb-360) | 5.77 m | MIT | Tracking sin velocidad |
| Ghost-Outfield v1 (`default`) | 20 (con 4 features de velocidad) | Tracking continuo (Sportec, SkillCorner, Gradient Sports) | Ligeramente inferior al de `position_only` (no se da cifra exacta en la informacion disponible) | MIT | Tracking con velocidad |
| Otros modelos de ghosting (p. ej. enfoques de densidad de Le et al. 2017) | No disponible | Tracking con historial | No disponible | No disponible | Estimacion de densidad de posiciones |

La model card no ofrece comparativas con modelos de terceros; la unica alternativa comparable documentada es la variante `default` del mismo proyecto.

## Limitaciones y advertencias

- Posicion media de liga: el modelo no captura el estilo de un jugador o equipo concreto, solo la referencia agregada de la liga.
- Sin caracteristicas de velocidad: no debe usarse en entradas con velocidad disponible donde la variante `default` es preferible; su MAE es ligeramente superior.
- Normalizacion obligatoria: los frames deben estar normalizados LTR (el equipo local ataca hacia la derecha); todas las coordenadas son relativas a la porteria defendida por el equipo modelado.
- Estimacion estatica por frame: no modela trayectorias ni dinamica temporal.
- Solo punto estimado: no hay salida de densidad ni intervalos de incertidumbre.
- Riesgo de NaN: en regiones insuficientemente observadas (StatsBomb-360) devuelve NaN con etiqueta `fov_cropped`; los consumidores deben gestionar estos valores.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de predicciones poco fiables en contextos fuera de la distribucion de entrenamiento (tres proveedores y 179 partidos).
- Versionado de dependencias: la model card indica que silly-kicks v4.160.0+ construye las entradas de este ajuste; versiones anteriores a 4.150.0 emiten un aviso con el score de entrada de la regla antigua.
- Sesgos conocidos: no documentados de forma explicita; al estar entrenado con datos de competiciones profesionales europeas y del Mundial 2022, la generalizacion a otras ligas o categorias no esta validada.
- Licencia MIT: permite uso comercial, pero la model card recuerda que no se redistribuyen datos crudos de los proveedores de tracking.

## Enlaces

- Hugging Face: https://huggingface.co/silly-kicks/ghost-outfield-position-only-v1
- Variante `default`: https://huggingface.co/silly-kicks/ghost-outfield-v1
- Repositorio GitHub de silly-kicks: https://github.com/karsten-s-nielsen/silly-kicks
- Paquete PyPI: https://pypi.org/project/silly-kicks/
- Licencia MIT: https://opensource.org/licenses/MIT
- Referencia citada en la model card: Le et al. 2017, Data-Driven Ghosting, MIT Sloan (sin enlace directo en la informacion disponible)
- Resultado de busqueda web sin relacion con el modelo (Lidl.fr): https://www.lidl.fr/c/supermarches-et-horaires/s10019824
