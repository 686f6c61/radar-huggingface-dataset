# silly-kicks/ghost-outfield-v1

## Resumen

Ghost-Outfield v1 es un modelo de regresion tabular desarrollado por el proyecto silly-kicks (autor de la cuenta: silly-kicks) que predice la posicion media de liga de cada defensor de la linea de contencion (rearguard, el bloque que un equipo deja atras mientras ataca) por fotograma de seguimiento, equipo y slot lateral. No es un modelo de lenguaje: es un estimador de posicionamiento tatico que actua como referencia de liga frente a la que se comparan los contrafactuales de rest-defense.

Se sirve como estimacion puntual (`ghost_gr_x`/`ghost_gr_y`, coordenadas relativas a la porteria defendida) calculada como la media exacta de un `HistGradientBoostingRegressor` de 500 arboles con profundidad maxima 8, reconstruido sin pickle (`baseline + suma de leaf_value`), lo que elimina la dependencia de scikit-learn en inferencia. El artefacto se distribuye en npz con metadatos JSON y sumas SHA-256, sin datos crudos de proveedor.

Es relevante para analistica deportiva porque proporciona una linea base reproducible y condicionada a la posesion (un unico modelo cubre tanto la fase con balon como la linea defensiva que encara un ataque) entrenada sobre 179 partidos y unos 2,53 millones de filas a 1 fotograma por segundo. El ETA de prediccion es de 5,71 m de MAE euclideo en validacion cruzada retenida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion tabular con gradient boosting (`HistGradientBoostingRegressor`) |
| Parametros totales | No disponible como recuento de parametros neuronales; 500 arboles, profundidad maxima 8 (dos conjuntos potenciados para x e y mas baselines) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; el modelo recibe una fila por (fotograma, equipo, slot) con 20 caracteristicas (16 en la variante `position_only`) |
| Tipos de cuantizacion | No disponible (artefacto npz de punto flotante; no se publican cuantizaciones) |
| Idiomas soportados | no disponible / no aplica (entrada numerica tabular; la model card declara `language: en` en metadatos) |
| Licencia | MIT |
| Formato de pesos | npz (dos conjuntos potenciados x/y mas baselines) + JSON de metadatos + checksums SHA-256 |

## Arquitectura y entrenamiento

El modelo es un ensamblado de dos regresores de boosting de histogramas (`HistGradientBoostingRegressor`), uno para la coordenada x y otro para la y, ambos relativos a la porteria defendida por el equipo modelado. Cada regresor usa 500 arboles con profundidad maxima 8. La prediccion se reconstruye sin pickle sumando el baseline y los valores de hoja de cada arbol, lo que permite servir el modelo sin scikit-learn y con paridad exacta respecto a la salida original (verificada en ida y vuelta). No hay estimacion de densidad KDE: se devuelve unicamente la media potenciada.

El vector de caracteristicas es seguro frente a fugas por construccion: ninguna entrada codifica las coordenadas del rearguard del propio equipo modelado. Incluye estado del balon, geometria de la amenaza de contragolpe del rival, contexto de partido y el rango del slot lateral (`slot_index`). La variante `default` usa 20 caracteristicas con velocidad; la variante `position_only` usa 16 (descarta las 4 de velocidad) para fotogramas congelados sin velocidad como StatsBomb-360. El servidor selecciona la variante segun la disponibilidad de velocidad declarada en los fotogramas.

El entrenamiento uso 179 partidos y 2.326.002 filas de seguimiento profesional con licencia (Sportec/DFL Bundesliga, SkillCorner y Gradient Sports del Mundial 2022), muestreadas a 1 fotograma por segundo (el seguimiento a 25 fps es altamente autocorrelacionado; 1 fps supone unas 25 veces menos filas casi duplicadas sin perdida de senal relevante para una media de posicionamiento). Se aplico validacion cruzada de 5 pliegues. La carga es fail-closed mediante SHA-256, una huella de quiralidad (rechaza un modelo espejado en y) y una huella de contrato de caracteristicas. En fotogramas StatsBomb-360 con region del rearguard insuficientemente observada se devuelve NaN (`ghost_outfield_source="fov_cropped"`) en lugar de fabricar una posicion a partir de los jugadores visibles mas profundos.

## Capacidades

- Prediccion puntual de posicion media de liga `ghost_gr_x`/`ghost_gr_y` por (fotograma, equipo, slot) para defensores de rest-defense.
- Modelado condicionado a la posesion: un unico modelo sirve tanto la fase de posesion del equipo como la linea defensiva que encara el ataque.
- Ordenacion lateral por `slot_index` de los `n` defensores mas profundos; coherencia de linea con `ordering_fraction = 1.0`.
- Entrada segura frente a fugas y manejo explicito de NaN cuando el campo de vision no cubre la region del rearguard.
- Seleccion automatica de variante segun disponibilidad de velocidad.
- Verificacion de integridad y quiralidad en la carga, independiente de la version de pandas (huella invariante a la version mayor de pandas).
- No es un modelo de lenguaje: no tiene generacion de texto, razonamiento, codigo ni tool calling.

## Casos de uso

- Analisis de rest-defense: comparar la forma real del bloque defensivo de un equipo mientras ataca con la media de liga propuesta por el modelo, cuantificando desviaciones en metros (MAE de referencia de 5,71 m).
- Deteccion de estilo tatico: usar la diferencia entre posicion real y prediccion como indicador de si un entrenador adelanta o retrasa su linea de contencion respecto a la media.
- Evaluacion de contrafactuales por accion: el modelo es la referencia base contra la que se calculan las diferencias de los brazos contrafactuales con otros modelos de la libreria silly-kicks.
- Scouting de defensores: medir cuanto se aleja la posicion de un jugador concreto de la esperada para su slot y contexto de balon, identificando perfiles atipicos.
- Pipeline de tracking con proveedores multiples: unificar la linea base para datos de Sportec, SkillCorner y Gradient Sports, con seleccion automatica de variante cuando no hay velocidad.
- Validacion de datos de StatsBomb-360: emplear los NaN marcados como `fov_cropped` para detectar fotogramas con region del rearguard insuficientemente observada antes de entrenar modelos descendentes.
- Investigacion academica reproducible: partir de una linea base publicada con licencia MIT y entrenamiento limpio para comparar frente a tecnicas de ghosting mas complejas (por ejemplo, las basadas en KDE de Le et al. 2017).

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles son las metricas de la model card (no hay comparacion con otros modelos en benchmarks publicados):

| Metrica | Valor |
|---|---|
| MAE euclideo en validacion cruzada retenida | 5,71 m |
| MAE por proveedor | Gradient Sports 5,94 m / SkillCorner 5,54 m / Sportec 6,57 m |
| MAE por posesion | En posesion 6,64 m / Fuera de posesion 4,70 m |
| MAE por slot (slots 1 a 4) | 5,64 / 5,78 / 5,76 / 5,66 m |
| Corpus de entrenamiento | 179 partidos / 2.326.002 filas |
| Filas excluidas | 31.436 con fase de juego abierta y 2.706 con marcador abierto |
| Coherencia del rearguard (orden de slots) | `ordering_fraction = 1.0` |
| Paridad de reconstruccion sin pickle respecto a scikit-learn | exacta |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el modelo son unos pocos kilobytes de parametros (500 arboles de profundidad 8 en npz) y el requisito de memoria lo determina la carga de los fotogramas tabulares en CPU.
- GPU recomendadas: no son necesarias; el modelo es de regresion tabular arbolada y corre en CPU.
- Caben en GPU consumer: si, de hecho no se necesita GPU.
- Opciones de despliegue: libreria `silly-kicks` (version 4.164.0 o superior construye las entradas de este ajuste; versiones anteriores a 4.150.0 aplican la regla antigua como entrada de marcador con aviso), con `silly_kicks.tracking.GhostOutfieldModel.from_variant("default")` y `serve_ghost_outfield_positions`. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada; se estima baja al tratarse de evaluacion de arboles por fila, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tarea | Caracteristicas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ghost-Outfield v1 (`default`) | Posicion media de liga del rearguard | 20 (con velocidad) | MAE CV 5,71 m | MIT | Hugging Face |
| Ghost-Outfield `position_only` v1 | Igual, sin velocidad | 16 | No disponible en la ficha de Ghost-Outfield | MIT | Hugging Face |
| Ghost-GK v1 | Posicion media de liga del portero | No disponible | No disponible | MIT (inferida del mismo proyecto) | Hugging Face |
| Modelo de ghosting de Le et al. 2017 | Posiciones contrafactuales con estimacion de densidad | No disponible | No disponible | No disponible | Publicacion MIT Sloan (no disponible como modelo distribuido) |

No hay otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Predice posicionamiento medio de liga, no el estilo tactico de un jugador o equipo concreto.
- Estimacion estatica por fotograma; hereda el ruido del sistema de seguimiento.
- Requiere normalizacion LTR (local ataca hacia la derecha) en los fotogramas de entrada.
- Valoracion sin KDE: no expone densidad ni intervalos de incertidumbre, solo la media potenciada.
- La variante `default` asume velocidad presente; con fotogramas sin velocidad y sin la variante `position_only` produce NaN honesto, no una prediccion valida.
- Cobertura limitada a profesionales con datos licenciados (Bundesliga Sportec, SkillCorner, Mundial 2022 Gradient Sports); puede no generalizar a otras ligas o niveles.
- El entrenamiento se hizo a 1 fps mediante submuestreo; no se ha validado a resolucion de 25 fps.
- La licencia MIT permite uso comercial, pero no se redistribuyen datos crudos de proveedor (solo parametros), por lo que no se puede reconstruir el dataset a partir del artefacto.
- La carga fail-closed rechaza modelos con quiralidad alterada; no admite espejados manuales.
- No cercano al modelo de portero, el clamp de Gradient Sports no afecta a este modelo porque los jugadores de campo se rastrean en todo el campo.
- No es un modelo de lenguaje ni multimodal: no admite texto libre ni generacion.

## Enlaces

- Hugging Face: https://huggingface.co/silly-kicks/ghost-outfield-v1
- Variante `position_only`: https://huggingface.co/silly-kicks/ghost-outfield-position-only-v1
- Modelo hermano Ghost-GK v1: https://huggingface.co/silly-kicks/ghost-gk-v1
- Repositorio GitHub: https://github.com/karsten-s-nielsen/silly-kicks
- Paquete PyPI: https://pypi.org/project/silly-kicks/
- Licencia MIT: https://opensource.org/licenses/MIT
