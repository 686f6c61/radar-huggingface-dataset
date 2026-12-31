# silly-kicks/ghost-outfield-position-only-v1

## Resumen

Ghost-Outfield Position-Only v1 es un modelo de regresión tabular desarrollado por silly-kicks, autor de la librería de analítica de fútbol del mismo nombre. Predice, para cada fotograma de tracking, equipo y slot lateral, la posición media de la línea defensiva de jugadores de campo (rearguard) de la liga, expresada en coordenadas relativas a la portería defendida (`ghost_gr_x/y`). Es la variante sin velocidad del Ghost-Outfield v1 original: elimina las cuatro variables de velocidad de un vector de 20 características y trabaja con 16, de modo que puede aplicarse a freeze-frames de StatsBomb-360, que carecen de historial temporal y, por tanto, de velocidad por jugador.

El modelo emplea un `HistGradientBoostingRegressor` de 500 árboles y profundidad máxima 8, entrenado a 1 fotograma por segundo sobre 179 partidos profesionales (Sportec/DFL Bundesliga, SkillCorner y Gradient Sports del Mundial 2022) que suman aproximadamente 2,53 millones de filas. Su interés práctico radica en que permite estimar la colocación defensiva esperada en datos sin velocidad de forma verificable: los pesos se publican sin pickle (npz + JSON + checksums SHA-256), la carga falla de forma cerrada ante discrepancias de contrato y el error euclídeo medio en validación cruzada es de 5,77 m.

La relevancia de esta variante es acotada pero concreta: el segmento de servicio selecciona automáticamente el modelo según la disponibilidad de velocidad declarada en los fotogramas, y prefiere devolver NaN honesto antes que aplicar el modelo `default`, inválido sobre entradas sin velocidad. Se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor de boosting de histogramas (`HistGradientBoostingRegressor`), 500 arboles, profundidad maxima 8 |
| Parametros totales | No disponible (artefacto de arboles en npz + JSON; tamano del repo 0,0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (regresion tabular por fotograma, sin ventana contextual) |
| Tipos de cuantizacion | No disponible (arboles serializados en npz; sin cuantizacion de pesos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | npz + metadatos JSON + checksums SHA-256, sin pickle |
| Entrada | Vector de 16 caracteristicas tabulares |
| Salida | Estimacion puntual `ghost_gr_x` y `ghost_gr_y` (intervalo de goles, relativo a la porteria defendida) |
| Libreria | silly-kicks (v4.166.0+) |
| Tarea (pipeline) | `tabular-regression` |

## Arquitectura y entrenamiento

El modelo es un `HistGradientBoostingRegressor` de scikit-learn reconvertido a artefacto sin dependencia de sklearn en inferencia: la reconstruccion es exacta mediante `baseline + suma de leaf_value de los arboles`, con paridad de ida y vuelta verificada frente a sklearn. El entrenamiento usa validacion cruzada de 5 pliegues sobre 179 partidos y 2.528.602 filas de tuplas (fotograma, equipo, slot), muestreadas a 1 fotograma por segundo. Se descartan 31.321 filas con fase de juego abierta sin marca temporal y 2.699 con marcador sin resolver.

Las 16 caracteristicas incluyen una variable viva `team_in_possession`, de modo que un unico modelo cubre tanto la linea defensiva en posesion como la de defensa, y ninguna caracteristica codifica las coordenadas del propio rearguard modelado (el objetivo), lo que evita fuga de informacion. Respecto al Ghost-Outfield v1 `default` (20 caracteristicas), se eliminan los dos componentes de velocidad del balon, la velocidad del balon y la velocidad del centroide del atacante rival. El modelo solo devuelve estimacion puntual (media del boosting), sin estimacion de densidad (KDE). La carga es fail-closed: comprueba SHA-256, quiralidad de comportamiento y contrato de caracteristicas, y la region de rearguard con observacion insuficiente devuelve NaN (`ghost_outfield_source="fov_cropped"`) en lugar de fabricar una posicion con los `n` jugadores visibles mas profundos.

## Capacidades

- Prediccion de posicion media de la linea defensiva de jugadores de campo (rearguard) por fotograma, equipo y slot lateral (slots 1 a 4).
- Estimacion conjunta para fases con posesion y sin posesion mediante la caracteristica `team_in_possession`.
- Funcionamiento valido sobre entradas sin velocidad (freeze-frames de StatsBomb-360) gracias a la eliminacion de las cuatro caracteristicas de velocidad.
- Coherencia de orden de slots garantizada: `ordering_fraction = 1.0` en la comprobacion de ordenacion del rearguard.
- Salida honesta ante regiones poco observadas: NaN declarado en lugar de una estimacion inventada.
- Reconstruccion de inferencia sin sklearn y sin pickle; verificabilidad mediante checksums SHA-256.
- Normalizacion LTR exigida en la entrada (equipo local ataca hacia la derecha).
- No soporta generacion de texto, codigo, vision, audio, tool calling ni comportamiento de agente; es un regresor numerico especializado.

## Casos de uso

- Analisis de defensa en reposo con datos sin velocidad: evaluar la colocacion de la linea defensiva en freeze-frames de StatsBomb-360, donde no existe historial temporal, usando la variante `position_only` sin incurrir en el error de aplicar el modelo `default`.
- Comparacion entre la posicion real y la esperada de la linea defensiva: el modelo da una referencia de liga por fotograma, equipo y slot, de modo que la diferencia entre observado y estimado sirve para medir desviaciones tacticas en defensa en reposo.
- Enrutamiento automatico en pipelines de analitica: el segmento de servicio selecciona la variante en funcion de la disponibilidad de velocidad declarada en los fotogramas, y devuelve NaN cuando no se puede aplicar ninguno, protegiendo la validez del resultado en produccion.
- Control de calidad de proveedores de tracking: el error por proveedor (Gradient Sports 5,998 m; SkillCorner 5,603 m; Sportec 6,631 m) permite calibrar la calidad de las coordenadas y detectar anomalias de posicion estimada.
- Estudios comparativos de competiciones y ligas: al ser una estimacion de media de liga, la diferencia sistematica entre las posiciones reales de un equipo y la estimacion sirve para clasificar estilos defensivos en cohortes amplias de partidos.
- Auditoria de sesgos de cobertura del campo (FOV): las filas que devuelven NaN con `ghost_outfield_source="fov_cropped"` identifican fotogramas en los que la region defensiva esta insuficientemente observada, lo que permite excluirlos de agregados o reportar su proporcion en un estudio.
- Regresiones y verificacion de integridad del modelo: la paridad exacta entre la reconstruccion de arboles y sklearn, junto con los checksums SHA-256, permite incluir comprobaciones de integridad en CI antes de desplegar o recalcular analisis.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAE euclideo en CV retenida | 5,77 m |
| MAE por proveedor | Gradient Sports 6,00 m / SkillCorner 5,60 m / Sportec 6,63 m |
| MAE por posesion | en posesion 6,69 m / sin posesion 4,77 m |
| MAE por slot (1 a 4) | 5,71 / 5,84 / 5,82 / 5,73 m |
| Corpus de entrenamiento | 179 partidos / 2.528.602 filas |
| Filas descartadas | 31.321 con fase abierta sin tiempo; 2.699 con marcador abierto |
| Coherencia del rearguard | `ordering_fraction = 1.0` |
| Paridad reconstruccion vs sklearn | Exacta (verificada en ida y vuelta) |
| MAE en re-fit 4.166.0 (global) | 5,773 m (frente a 5,774 m en 4.165.0) |
| MAE en re-fit 4.166.0 (Gradient Sports) | 5,998 m (frente a 6,000 m) |
| MAE en re-fit 4.166.0 (SkillCorner) | 5,603 m (frente a 5,603 m) |
| MAE en re-fit 4.166.0 (Sportec) | 6,631 m (dato de la tabla truncada en el README) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia sobre arboles tabulares: el coste es de microsegundos a milisegundos por fotograma en CPU; no se dispone de cifras de VRAM ni de latencia publicadas.
- No requiere GPU para inferencia; el artefacto es de tamano despreciable (0,0 GB en el repo) y la evaluacion de 500 arboles de profundidad 8 sobre un vector de 16 caracteristicas cabe en memoria de sistema y CPU de escritorio, portatil o incluso servidor compartido.
- GPU dedicadas como A100, H100 o RTX 4090: no aplica, no se espera aceleracion relevante.
- Despliegue: mediante la libreria silly-kicks (`tracking.GhostOutfieldModel.from_variant("position_only")` y `tracking.serve_ghost_outfield_positions(...)`), invocable desde Python (v4.166.0+). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Throughput estimado en el entrenamiento: un fotograma por segundo como frecuencia de muestreo de los datos; no se publica throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Caracteristicas | Uso previsto | MAE en CV | Licencia / disponibilidad |
|---|---|---|---|---|
| Ghost-Outfield Position-Only v1 (este) | 16 (sin 4 de velocidad) | Freeze-frames sin velocidad (StatsBomb-360) | 5,77 m | MIT; Hugging Face, silly-kicks v4.166.0+ |
| Ghost-Outfield v1 (`default`) | 20 (con 4 de velocidad) | Tracking continuo con velocidad (Sportec, SkillCorner, Gradient Sports) | No disponible en la informacion proporcionada; el README indica que es ligeramente inferior a la variante sin velocidad | MIT; Hugging Face, silly-kicks v4.166.0+ |
| Data-Driven Ghosting (Le et al. 2017) | Basado en trayectorias de jugadores | Estimacion de densidad de posiciones fantasma | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

El modelo `default` es la alternativa mas directa dentro de la misma familia y debe preferirse siempre que existan rasgos de velocidad; la variante `position_only` solo es valida cuando estos no existen. Frente a Data-Driven Ghosting, este modelo limita su salida a una estimacion puntual (media del boosting) y no produce distribuciones de densidad.

## Limitaciones y advertencias

- Velocidad eliminada: al prescindir de las cuatro caracteristicas de velocidad, el MAE es ligeramente superior al de la variante `default`; usarlo sobre datos con velocidad disponible desaprovecha informacion.
- Posiciones estimadas por el proveedor: el portero no se lee; los jugadores de campo se leen como caracteristica, pero se descarta toda fila cuyo objetivo sea una estimacion del proveedor; el balon se usa tal como lo entrega el proveedor, sea estimado o no.
- Estimacion de media de liga, no del estilo de un jugador o equipo concreto: no debe interpretarse como expectativa individualizada.
- Estimacion estatica por fotograma: no modela la evolucion temporal ni la trayectoria.
- Normalizacion LTR obligatoria (equipo local ataca hacia la derecha); coordenadas siempre relativas a la porteria defendida por el equipo modelado.
- Regiones poco observadas devuelven NaN (`ghost_outfield_source="fov_cropped"`) y deben tratarse explicitamente en agregados y pipelines.
- Datos de entrenamiento de tracking profesional licenciado: los parametros son publicos, pero no se redistribuyen los datos brutos del proveedor; la reproducibilidad completa del entrenamiento depende del acceso a esas licencias.
- Dependencia de version: los inputs de este ajuste se construyen con silly-kicks 4.166.0+; versiones anteriores a 4.150.0 aplican una regla antigua para el input de puntuacion y emiten un aviso.
- Licencia MIT: permisiva, sin restricciones de uso comercial conocidas, pero sin garantias sobre rendimiento o generalizacion a ligas y competiciones no representadas en el corpus (Bundesliga, SkillCorner y Mundial 2022).
- Alcance funcional muy limitado: no genera texto, no admite tool calling ni agentes, solo predice coordenadas por fotograma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silly-kicks/ghost-outfield-position-only-v1
- Variante `default` (Ghost-Outfield v1): https://huggingface.co/silly-kicks/ghost-outfield-v1
- Repositorio GitHub de la libreria: https://github.com/karsten-s-nielsen/silly-kicks
- Paquete PyPI: https://pypi.org/project/silly-kicks/
- Licencia MIT: https://opensource.org/licenses/MIT
- Referencia citada: Le et al. 2017, Data-Driven Ghosting (MIT Sloan); consultar el fichero `NOTICE` del repositorio para la cita completa.
