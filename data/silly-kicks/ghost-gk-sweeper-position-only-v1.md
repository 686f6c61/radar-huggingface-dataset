# silly-kicks/ghost-gk-sweeper-position-only-v1

## Resumen

Ghost-GK Sweeper (position-only) v1 es un modelo de regresion tabular del proyecto open source silly-kicks, publicado por el usuario silly-kicks en Hugging Face. Estima la posicion esperada del portero (`ghost_gk_x`, `ghost_gk_y`) en coordenadas relativas a la porteria a partir de datos de tracking de futbol, con una rejilla ampliada que llega hasta x = 52,5 m para poder representar a un portero-barrendero alto en posesion (30-45 m), algo que las variantes anteriores del proyecto no podian hacer porque saturaban a 30 m.

Su rasgo diferencial es que prescinde de las cinco caracteristicas de velocidad (21 features en lugar de 26), de modo que es valido sobre freeze-frames sin historial temporal por jugador, como los de StatsBomb-360. El modelo es un `HistGradientBoostingRegressor` con 500 arboles y profundidad maxima 8, entrenado con 1.557.217 filas procedentes de 179 partidos, y se distribuye en formato sin pickle (npz + JSON + SHA-256) con licencia MIT.

Es relevante para analistas de datos deportivos que trabajen con proveedores sin velocidades o con freeze-frames, y para pipelines de analisis de defensa en reposo (rest-defense) que necesiten una referencia de posicionamiento de portero en todo el campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion tabular con `HistGradientBoostingRegressor` (500 arboles, profundidad maxima 8, validacion cruzada de 5 folds) |
| Parametros totales | No disponible (modelo de arboles; no se publica recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular por frame; 21 caracteristicas) |
| Tipos de cuantizacion | No aplica (pesos en npz; sin cuantizacion) |
| Idiomas soportados | Ingles (`en`) en documentacion y etiquetas |
| Licencia | MIT |
| Formato de pesos | npz + JSON + SHA-256, sin pickle |

## Arquitectura y entrenamiento

El modelo es un regresor de gradient boosting sobre histogramas (`HistGradientBoostingRegressor`) que predice dos coordenadas continuas (`ghost_gk_x`, `ghost_gk_y`) en una rejilla con x en [0, 52,5] m, y en [18, 50] m y resolucion de 0,5 m. La entrada consta de 21 caracteristicas: respecto a la variante de 26 se eliminan `ball_vx`, `ball_vy`, `ball_speed`, `defensive_line_speed` y `defending_centroid_vx`, que se descartan explicitamente en lugar de rellenarse con NaN; el contrato de caracteristicas lanza un error ante una entrada no finita. Solo se ofrece estimacion puntual: `predict_density` no esta soportado en la rejilla ampliada y lanza una excepcion (ADR-083).

El entrenamiento usa el mismo corpus con licencia de 179 partidos (Sportec/DFL, SkillCorner y Gradient Sports WC2022), con 1.557.217 filas (una por portero y segundo) y 1.218.877 filas con portero estimado. El error medio absoluto euclideo en validacion cruzada retenida es de 1,372 m (Gradient Sports 1,427 m; SkillCorner 1,209 m; Sportec 1,712 m) y de aproximadamente 1,88 m en el estrato de porteros-barrenderos por encima de 30 m. Los pesos se reajustaron tras corregir el extractor de caracteristicas para aplicar la reflexion completa de 180 grados respecto a la porteria en ambos ejes (ADR-089, commit `4bda048`), y en la version 4.160.0 se reajustaron de nuevo con frames y acciones reparados (ADR-148, commit `244e1ba`). La paridad entre la reconstruccion del modelo boosteado y sklearn es de como maximo 1e-6 m sobre 20.000 filas.

## Capacidades

- Regresion tabular puntual de la posicion del portero (`ghost_gk_x`, `ghost_gk_y`) en coordenadas relativas a la porteria.
- Prediccion valida sobre frames sin velocidad (freeze-frames tipo StatsBomb-360) al no depender de historial temporal por jugador.
- Cobertura de la rejilla ampliada hasta 52,5 m, que permite modelar porteros-barrenderos altos en posesion.
- Seleccion automatica de la variante en el punto de servicio de silly-kicks para peticiones `sweeper` sobre frames declarados sin velocidad.
- Modelo parametros-solo y sin pickle, con huellas SHA-256 y contrato de caracteristicas que falla de forma cerrada.
- No ofrece estimacion de densidad KDE ni capacidad de parada de tiro.

## Casos de uso

- Analisis de defensa en reposo (rest-defense): el modelo proporciona la posicion esperada del portero en cada frame para calcular desviaciones del posicionamiento real en fases de transicion defensiva.
- Evaluacion de porteros-barrenderos en posesion: al cubrir hasta 52,5 m, permite medir cuanto se adelanta un portero en fases de salida de balon frente a la referencia de liga.
- Procesado de freeze-frames sin velocidades: encaja en pipelines que ingieren datos de StatsBomb-360 o proveedores sin historial temporal, donde la variante de 26 caracteristicas no es valida.
- Deteccion de anomalias de tracking: al comparar la posicion observada con la estimada se pueden senalar frames corruptos o mal normalizados, aunque conviene combinarlo con la validacion de clamp de Gradient Sports.
- Generacion de caracteristicas para modelos aguas abajo: `ghost_gk_x/y` puede usarse como feature en clasificadores de eventos, modelos de xG o sistemas de scouting.
- Investigacion academica reproducible: el empaquetado sin pickle y con hash facilita la replicacion de estudios sobre posicionamiento de porteros (Le et al. 2017; Dutta et al. 2024).
- Validacion de proveedores de datos: comparar la posicion del portero entre proveedores frente a una referencia de liga ayuda a detectar diferencias sistematicas o clampings.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAE euclideo en validacion cruzada retenida | 1,372 m |
| MAE por proveedor: Gradient Sports | 1,427 m |
| MAE por proveedor: SkillCorner | 1,209 m |
| MAE por proveedor: Sportec | 1,712 m |
| MAE en estrato de porteros-barrenderos > 30 m | ~1,88 m |
| Paridad con reconstruccion boosteada vs sklearn | <= 1e-6 m sobre 20.000 filas |
| Corpus de entrenamiento | 179 partidos / 1.557.217 frames |
| Frames con portero estimado | 1.218.877 |
| Filas > 30 m en el corpus | Sportec 11,5 %; SkillCorner 3,7 % (0,24 % con portero visto); Gradient Sports 0,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- Inferencia en CPU: al ser un `HistGradientBoostingRegressor` con 500 arboles, no requiere GPU; cabe en cualquier portatil moderno.
- VRAM estimada: 0 GB (no usa GPU por defecto).
- GPU recomendadas: no aplica; no se beneficia de aceleracion GPU en su implementacion de referencia.
- Opciones de despliegue: la libreria `silly-kicks` (v4.160.0 o superior) carga el modelo mediante `GhostGkModel.from_variant`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explicita; el coste por frame es el de evaluar 500 arboles de profundidad 8 sobre 21 caracteristicas.

## Comparativa con modelos similares

| Modelo | Caracteristicas | Rejilla | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ghost-GK Sweeper position-only v1 (este) | 21 (sin velocidades) | x hasta 52,5 m | MIT | Hugging Face y libreria silly-kicks |
| Ghost-GK Sweeper v1 (26 features) | 26 (con velocidades) | x hasta 52,5 m | MIT | Hugging Face y libreria silly-kicks |
| Variantes `default` / `position_only` / `full` de silly-kicks | 26 (segun variante) | x hasta 30 m | MIT | Hugging Face y libreria silly-kicks |
| Modelos alternativos de posicionamiento de portero | No disponible | No disponible | No disponible | No disponible |

La comparativa publicada mas directa es con las variantes del propio proyecto: la clave es que este modelo es el unico valido sobre freeze-frames sin velocidad con rejilla extendida. No se conocen modelos comparables fuera de silly-kicks en la informacion disponible.

## Limitaciones y advertencias

- El modelo representa el posicionamiento medio de liga, no el estilo de un portero concreto, y no modela capacidad de parada de tiro.
- Es estatico por frame y no usa velocidad: para tracking continuo con velocidades conviene usar `ghost-gk-sweeper-v1` (26 features).
- No soporta `predict_density` en la rejilla extendida; cualquier llamada lanza una excepcion.
- Los frames de entrada deben estar normalizados con criterio izquierda-a-derecha (LTR) y en coordenadas relativas a la porteria.
- **Clamp de Gradient Sports**: el proveedor limita la posicion del portero a 27,5 m de la porteria, por lo que cualquier analisis de profundidad de portero con datos GS mas alla de 27,5 m es invalido. El corpus GS aporta 0,0 % de filas por encima de 30 m.
- Los artefactos anteriores a la version 4.111.0 fallan al cargar de forma cerrada debido al cambio en el contrato de caracteristicas y las huellas de quiralidad tras la correccion de la reflexion 180 grados en ambos ejes; los porteros del equipo visitante son los mas afectados.
- Riesgo de extrapolacion en porteros-barrenderos muy altos: solo el 11,5 % de las filas de Sportec y el 3,7 % de SkillCorner superan los 30 m.
- Aunque la licencia MIT permite uso comercial, conviene revisar el `NOTICE` del proyecto por las licencias de los datos de origen (Sportec/DFL, SkillCorner, Gradient Sports), que no se redistribuyen pero si condicionan el uso derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silly-kicks/ghost-gk-sweeper-position-only-v1
- Variante con velocidades: https://huggingface.co/silly-kicks/ghost-gk-sweeper-v1
- Repositorio GitHub de silly-kicks: https://github.com/karsten-s-nielsen/silly-kicks
- Paquete PyPI: https://pypi.org/project/silly-kicks/
- Licencia MIT: https://opensource.org/licenses/MIT
- Dutta et al. 2024: https://arxiv.org/abs/2406.17220
- Pospisil y Lee 2018: https://arxiv.org/abs/1804.05753
