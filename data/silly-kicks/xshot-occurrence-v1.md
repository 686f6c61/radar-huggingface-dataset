# silly-kicks/xshot-occurrence-v1

## Resumen

xShotOccurrence v1 (`sc_extended`) es un clasificador tabular basado en XGBoost determinista que estima la probabilidad `P(shot)` de que el equipo en posesión intente un disparo en aproximadamente 1 segundo a partir de un frame de tracking. Lo desarrolla el proyecto `silly-kicks` (autor `silly-kicks`) dentro del arco de investigación GKDV (TF-16), como superficie xS de analítica de fútbol orientada a porteros y predicción de disparos.

El modelo consume 27 características extraídas en coordenadas relativas a la portería mediante el helper compartido `_geometry`: posición radial, ángulo, altura y velocidad del balón, un término de obstrucción de la boca de gol (`openGoal`), distancia y orientación del portero, y los 5 defensores y 5 atacantes más cercanos. Se entrenó sobre 711.265 filas con 19.765 positivos (tasa de positivos del 2,78%), tras un filtro de dominio de balón vivo y tercio de ataque.

Su relevancia actual es metodológica y de licencias: la variante `sc_extended` se distribuye solo en Hugging Face porque se entrenó con datos de tracking de SkillCorner de nivel *owner-tier* restringidos que no pueden redistribuirse dentro del paquete PyPI. El repositorio publica únicamente los parámetros aprendidos (umbrales de partición, índices de características y valores de hoja), sin datos de entrenamiento por muestra. En la versión 4.160.0 del framework el modelo vuelve a estar activo tras haber sido retirado en 4.159.0 por un ajuste peor que la tasa base en Sportec.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost determinista (clasificador tabular de árboles impulsados) |
| Parametros totales | no disponible (los pesos se almacenan como umbrales de partición, índices de características y valores de hoja) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada tabular de 27 características por frame de tracking) |
| Tipos de cuantizacion | no disponible (no se documenta cuantización; el formato es árboles de decisión) |
| Idiomas soportados | en (etiqueta declarada por el autor; la entrada es numérica, no texto) |
| Licencia | MIT |
| Formato de pesos | artefacto propio de la librería `silly-kicks`, cargado con `XShotOccurrenceModel.load(folder)` y `from_variant("sc_extended")`; no disponible en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un clasificador XGBoost determinista con un extractor de 27 características fiel al artículo de referencia (`faithful`, con características de velocidad), calculado en coordenadas relativas a la portería. Las características cubren el balón (r, θ, z, velocidad), un término `openGoal` de obstrucción de la boca de la portería, distancia y rumbo del portero, y los 5 defensores y 5 atacantes más cercanos. El filtro de dominio exige balón vivo y tercio de ataque.

El conjunto de entrenamiento para esta variante es el corpus *owner-tier* `sc_extended` de 115 partidos: 7 de IDSSE y 108 de SkillCorner, de los cuales 98 son *owner-tier*. El entrenamiento usó 711.265 filas y 19.765 positivos (2,78% de tasa positiva). No se documentan RLHF ni DPO, al no tratarse de un modelo de lenguaje. La variante hermana `sc_extended_position_only`, en un repositorio separado, elimina las características de velocidad (26 características) para frames sin velocidad como los freeze frames de StatsBomb-360. Como innovación de trazabilidad, el proyecto mantiene un registro fuera del repositorio con hashes de plan, script y resultados de cada prueba exploratoria, y aplica diez puertas de aceptación (ADR-131, ADR-132) antes de publicar un ajuste.

## Capacidades

- Clasificación binaria tabular: estima la probabilidad de que se intente un disparo en aproximadamente 1 segundo desde un frame de tracking.
- Entrada estructurada de 27 características en coordenadas relativas a la portería, con término de obstrucción de la boca de gol.
- Modelado explícito del contexto: portero y los 5 defensores y 5 atacantes más cercanos.
- Inferencia determinista con XGBoost, reproducible entre ejecuciones.
- Dos variantes de características: `faithful` con velocidad y `position_only` sin velocidad.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (visión, audio) ni de generación de texto.

## Casos de uso

- Valoración de ocasiones en análisis táctico: calcular la probabilidad de disparo por frame en el tercio de ataque para identificar secuencias de alta propensión y comparar patrones entre equipos.
- Evaluación de porteros: usar la probabilidad de disparo junto con la distancia y orientación del portero para estudiar cómo la posición del guardameta modifica la propensión de disparo del rival.
- Scouting y reclutamiento: agregar la propensión de disparo por jugador y contexto para describir la capacidad de generar ocasiones en zonas concretas del campo.
- Detección de eventos en pipelines de tracking: priorizar frames candidatos a disparo antes de un etiquetado manual, reduciendo el coste de anotación en conjuntos con tasa positiva del 2,78%.
- Análisis post-partido automatizado: alimentar informes con la probabilidad de disparo por posesión a partir de datos de tracking de SkillCorner o IDSSE.
- Investigación reproducible en analítica deportiva: usar la variante `default` (incluida en el wheel, 17 partidos redistribuibles) como línea base offline y `sc_extended` como referencia de mayor calidad cuando sea posible descargarla.
- Modelado de frames sin velocidad: emplear `sc_extended_position_only` con freeze frames de StatsBomb-360 donde no hay características de velocidad disponibles.

## Benchmarks y rendimiento

Validación cruzada retenida (5 folds, out-of-fold) de la variante `sc_extended`:

| Metrica | Valor | Linea base |
|---|---|---|
| PR-AUC | 0,3303 (± 0,0090) | tasa positiva 0,0278 |
| Brier | 0,0216 | Brier de tasa base 0,0270 |
| Brier skill | +0,201 | 0 |

Prueba exploratoria del archivo de este repositorio frente al `default` incluido en 4.160.0, sobre 100 partidos de SkillCorner (muestra aleatoria de 779 partidos no vistos por ninguno de los dos modelos y sin el club de la prueba anterior):

| Metrica | xShotOccurrence (`sc_extended`) | `default` 4.160.0 | Diferencia (IC 95%) |
|---|---|---|---|
| Brier skill | 0,212 | 0,164 | +0,047 (+0,040 a +0,054) |

En los 71 partidos donde el modelo no vio a ninguno de los dos equipos en sus partidos de entrenamiento de SkillCorner, la diferencia fue +0,047 (+0,038 a +0,056). En 7 partidos de la DFL: 0,192 frente a 0,175, diferencia +0,017 (+0,002 a +0,032), con la salvedad de que allí se puntuó con sus cinco ajustes retenidos y no con el archivo del repositorio. Una prueba exploratoria anterior sobre 98 partidos de SkillCorner dio +0,054 (+0,047 a +0,061), pero todos eran de un mismo club presente en el entrenamiento del modelo.

Los resultados de PR-AUC no son comparables entre versiones del archivo: el primer archivo (`training_commit 1ce63ef`, tasa positiva 18,9%, PR-AUC 0,585) era defectuoso porque su etiqueta contaba cualquier acción en 1 segundo y no solo disparos (ADR-126); los archivos de 4.138.0 y 4.140.0 tenían la etiqueta corregida (1,34%, PR-AUC 0,124).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un clasificador XGBoost tabular sobre 27 características, el artefacto es de tamaño reducido y puede ejecutarse en CPU.
- GPU recomendadas: no disponible; el proyecto no documenta requisitos de GPU.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU de consumo, dado que la inferencia es de árboles tabulares; no se han publicado mediciones.
- Opciones de despliegue: librería `silly-kicks` (carga con `from_variant("sc_extended")` o `XShotOccurrenceModel.load(folder)`, con `snapshot_download` de `huggingface_hub` para revisiones concretas, por ejemplo la versión de 4.140.0 en el commit `cadd963b759eb70f551bdac27b2af93ba40a66c3`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Variante | Corpus de entrenamiento | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| xshot-occurrence-v1 (`sc_extended`) | Este repositorio | 115 partidos (7 IDSSE + 108 SkillCorner, 98 owner-tier) | 27 características tabulares | PR-AUC 0,3303; Brier skill +0,201 (CV) | MIT | Solo Hugging Face |
| xshot-occurrence-v1 (`default` / `public`) | Incluido en el wheel de `silly-kicks` | 17 partidos (SkillCorner + IDSSE, redistribuibles) | 27 características tabulares | Brier skill 0,164 en la prueba de 100 partidos | MIT | Incluido en el wheel, sin descarga |
| xshot-occurrence-position-only-v1 (`sc_extended_position_only`) | Repositorio separado `silly-kicks/xshot-occurrence-position-only-v1` | Mismos 115 partidos, sin características de velocidad | 26 características tabulares | no disponible | MIT | Solo Hugging Face |
| xCross (modelo hermano del proyecto) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Disponibilidad en producción:** la variante `sc_extended` no se incluye en el wheel de `silly-kicks` por restricciones de licencia de los datos owner-tier de SkillCorner; requiere descarga desde Hugging Face. Para uso offline y reproducible se recomienda el `default` incluido en el wheel.
- **Compatibilidad de versiones:** un `silly-kicks` 4.158.0 o anterior que pida esta variante lee el commit más reciente del repositorio, por lo que obtiene el archivo de 4.160.0; esa carga no está probada. Para el archivo de 4.140.0 hay que fijar la revisión `cadd963b759eb70f551bdac27b2af93ba40a66c3`.
- **Historial de ajustes defectuosos:** el primer archivo (`training_commit 1ce63ef`) usaba una etiqueta errónea que contaba cualquier acción en 1 segundo, no solo disparos. Los PR-AUC entre archivos de distintas versiones no son comparables porque cada uno aprendió de etiquetas distintas. En 4.159.0 el modelo se retiró por un ajuste peor que la tasa base en Sportec.
- **Alcance de la validación:** las pruebas se hicieron solo con datos de SkillCorner y pequeños conjuntos de la DFL (7 partidos). Las pruebas no determinan si la mejora proviene del número de partidos de entrenamiento o de la elección concreta de esos partidos. Una prueba previa sobre 98 partidos estaba sesgada por incluir un club presente en el entrenamiento.
- **Sesgo de liga y proveedor:** el modelo está entrenado con datos de dos proveedores (SkillCorner e IDSSE) y ligas europeas; la generalización a otros proveedores, ligas o categorías no está medida.
- **Ambigüedad de las métricas CV:** los valores de PR-AUC, Brier y Brier skill publicados corresponden a validación cruzada y no al ajuste finalmente distribuido.
- **Estado TF-19:** el brazo de disparo no se ha medido; a diferencia de su hermano xCross, este modelo no incluye sonda de sustitución de portero (el texto de la model card sobre este punto aparece truncado).
- **Idioma y modalidad:** la etiqueta de idioma es `en`, pero la entrada es numérica; el modelo no procesa texto ni imágenes.
- **Licencia:** el código y los parámetros se publican bajo MIT, pero los datos de entrenamiento owner-tier no son redistribuibles, lo que limita la reproducción completa del entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/silly-kicks/xshot-occurrence-v1
- Repositorio de la variante sin velocidad: https://huggingface.co/silly-kicks/xshot-occurrence-position-only-v1
- Artículo referenciado en las etiquetas: arXiv:2512.00203
- Revisión del archivo de 4.140.0 (commit en Hugging Face): `cadd963b759eb70f551bdac27b2af93ba40a66c3`
- Documentación del proyecto (ADR-038, ADR-071, ADR-126, ADR-131, ADR-132, ADR-146, ADR-147, ADR-148): no disponible como enlace público en la información proporcionada
- Demos: no disponible
