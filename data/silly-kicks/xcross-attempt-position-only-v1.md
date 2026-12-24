# silly-kicks/xcross-attempt-position-only-v1

## Resumen

`xcross-attempt-position-only-v1` es un modelo tabular de clasificación binaria publicado por el usuario `silly-kicks` en Hugging Face que estima la probabilidad de que el equipo en posesión intente un centro (cross) en aproximadamente un segundo alrededor de un fotograma de tracking de fútbol. Lo relevante es que está entrenado únicamente con características de posición: las variables derivadas de velocidad se han eliminado del contrato de entrada, no imputado, de modo que puede puntuar fotogramas sin velocidad por jugador, como los freeze-frames de StatsBomb-360.

Forma parte del ecosistema de la librería `silly-kicks` como variante `position_only` (identificador en el Hub `sc_extended_position_only`) del modelo `XCrossAttemptModel`, y se apoya en el marco de propensión a centros anclado en estado de Cao et al. (arXiv:2505.11841), junto con el bloque aislable de confusión por posición del portero. Se entrenó con 115 partidos (7 de IDSSE y 108 de SkillCorner), de los cuales 98 no son redistribuibles, por lo que solo se publican los parámetros aprendidos y no es posible reentrenarlo con datos públicos.

Su interés actual es acotado pero técnico: cubre el caso de uso de analítica deportiva con fuentes de tracking limitadas, con métricas de validación cruzada publicadas, aunque con advertencias explícitas del autor sobre reproducibilidad, sesgo de club y una sonda de sustitución de portero que no supera el umbral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo tabular de clasificación binaria (árboles potenciados tipo xgboost, según la serialización referenciada en la model card); 15 características con coordenadas relativas a portería |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación tabular por fotograma; ventana temporal de ~1 s alrededor del fotograma) |
| Tipos de cuantizacion | No disponible (no es un modelo neuronal con pesos cuantizables) |
| Idiomas soportados | inglés (metadatos y documentación; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | Parámetros aprendidos del modelo junto con `metrics.json` (SHA256SUMS y huella de quiralidad verificadas en carga); no se especifica formato de serialización concreto |

## Arquitectura y entrenamiento

El modelo es un clasificador tabular binario que estima P(el equipo en posesión intenta un centro en ~1 s desde un fotograma de tracking). Se basa en el marco de propensión a centros anclado en estado de Cao et al. (arXiv:2505.11841), incorpora el bloque de confusión por posición del portero y omite por completo los términos de velocidad. El contrato de características `position_only` utiliza 15 variables calculadas mediante un ayudante geométrico compartido que produce coordenadas relativas a la portería.

El filtro de dominio es balón vivo y área amplia, con una tasa base de 4,4 % de positivos. El entrenamiento se hizo sobre 115 partidos (7 de IDSSE y 108 de SkillCorner), de los que 98 no son redistribuibles; solo se publican los parámetros aprendidos y ningún dato bruto de proveedor. La model card indica que las etiquetas de los partidos DFL cambiaron desde la versión 4.160.0 (la hora de una acción DFL proviene ahora del tracking y no del reloj de eventos) y que también cambiaron los fotogramas, por lo que los resultados de versiones anteriores no son directamente comparables.

## Capacidades

- Clasificación binaria por fotograma: estimación de la propensión a intentar un centro por parte del equipo en posesión.
- Funcionamiento con entradas sin velocidad: acepta fotogramas con solo posiciones por jugador (por ejemplo, freeze-frames de StatsBomb-360) y rechaza entradas con características de velocidad rellenas con NaN.
- Integración con la librería `silly-kicks` (versión mínima 4.160.0) mediante `XCrossAttemptModel.from_variant("position_only")` o carga desde el Hub con `from_variant("sc_extended_position_only")`.
- Selección automática de variante: la librería elige esta variante para fotogramas sin velocidad.
- Uso offline cuando se emplea la variante empaquetada en el wheel.
- No es un modelo de generación de texto, de visión general, de código ni de razonamiento conversacional; no tiene soporte de tool calling ni de agentes.
- Multi-idioma: no aplica, al no procesar lenguaje natural.

## Casos de uso

- Scouting con proveedores sin velocidad: al usar fuentes de tracking que solo publican posiciones por jugador, el modelo puntúa la probabilidad de centro sin necesidad de estimar velocidades mediante derivadas ruidosas.
- Análisis de freeze-frames de StatsBomb-360: permite calcular la propensión a centro sobre fotogramas congelados de eventos concretos sin disponer de series de velocidad continuas.
- Filtrado previo de clips de vídeo: servir como puntuador barato para priorizar los fotogramas candidatos a contener un centro y reducir la carga de etiquetado manual.
- Evaluación de decisiones ofensivas: agregar probabilidades por posesión o por jugador para comparar cambios de estilo entre equipos o entre posiciones en el área ancha.
- Investigación metodológica sobre confusión por posición del portero: el bloque de posición del portero permite medir el efecto de la colocación del guardameta en el sesgo del modelo, con la reserva de que la sonda TF-19 no supera el umbral.
- Estudio de reproducibilidad en analítica deportiva: útil como caso documentado de modelo cuyo corpus de entrenamiento no puede redistribuirse, con métricas de reproducibilidad marcadas como restringidas.
- Integración en pipelines de análisis táctico por centro: la salida por fotograma puede agregarse por partido para construir métricas derivadas de propensión a centro en informes automáticos.

## Benchmarks y rendimiento

Validación cruzada fuera de bolsa de 5 pliegues (se advierte que son estimaciones de CV, no del ajuste empaquetado):

| Metrica | Valor | Referencia |
|---|---|---|
| PR-AUC | 0,1256 (± 0,0137) | tasa base 0,0440 |
| Brier | 0,0403 | Brier de tasa base 0,0421 |
| Log loss | 0,1606 | 0,1805 (tasa de los pliegues de entrenamiento) |

Otras cifras publicadas:

| Metrica | Valor |
|---|---|
| Habilidad de Brier en SkillCorner | +0,043 |
| Habilidad de Brier en IDSSE (7 partidos) | +0,045 |
| Coste de eliminar la velocidad (PR-AUC) | 0,133 → 0,126 |
| Brier medio en los 17 partidos públicos | 0,0387 (variante mayor); 0,0389 (posición sola) |
| Filas positivas en SkillCorner | 15.357 (sin cambios) |
| Etiquetas DFL positivas tras el cambio | 2.561 de 44.055 filas (antes 1.680) |

Sonda TF-19 de sustitución de portero (200 fotogramas):

| Metrica | Valor |
|---|---|
| `gk_median_abs_delta` | 0,00189 |
| `nearest_def_median_abs_delta` | 0,00226 |
| Ratio GK / control | 0,84× (necesita ≥ 2,0) |
| Umbral absoluto | 0,00189 < 0,01 |
| `tf19_ready` | false |

## Requisitos de hardware

- Al ser un modelo tabular de clasificación, la inferencia es de CPU y no requiere VRAM.
- GPU: no se especifica ninguna recomendación; el entrenamiento no es reproducible por la restricción de datos de origen.
- Compatibilidad con GPU de consumo: innecesaria.
- Despliegue: a través de la librería `silly-kicks`, instalando `pip install silly-kicks[xcross]` y con versión >= 4.160.0; la carga verifica SHA256SUMS, la huella de quiralidad y una comprobación de `base_score` para la serialización de xgboost 3.x.
- Latencia y rendimiento: no disponibles. Las comprobaciones de integridad al cargar pueden añadir coste puntual, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Caracteristicas | Corpus | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sc_extended_position_only` (este repositorio) | 15, solo posición | 115 partidos (7 IDSSE, 108 SkillCorner) | No aplica | PR-AUC 0,1256; Brier 0,0403 | MIT | Hub + wheel |
| `sc_extended` (`xcross-attempt-v1`) | Incluye velocidad | Mismos 115 partidos | No aplica | PR-AUC 0,133 (con velocidad) | MIT | Hub + wheel |
| Versión anterior del ajuste (4.159.0) | Con velocidad | Mismos partidos | No aplica | PR-AUC 0,121, no comparable por cambio de etiquetas | MIT | Wheel de la versión |

No se han publicado comparaciones con modelos externos de la misma tarea en la información disponible.

## Limitaciones y advertencias

- Reproducibilidad restringida: 98 de los 115 partidos de entrenamiento no son redistribuibles; no se puede reajustar el modelo solo con datos públicos y `metrics.json` marca `reproducibilidad: restricted`.
- No se ejecutó la prueba que un modelo mayor debería superar antes de sustituir al público (ADR-038, ADR-132); la comparación de Brier en los 17 partidos públicos usa pliegues distintos y describe, no contrasta.
- Por construcción es más débil que la variante fiel `sc_extended`, al eliminar la velocidad: debe usarse solo cuando los fotogramas carezcan de velocidad.
- La sonda TF-19 de sustitución de portero no pasa el umbral (`tf19_ready = false`); no se recomienda construir consumidores de TF-19 sobre esta superficie.
- Corpus de entrenamiento de nivel propietario y fuertemente concentrado en un club; la confusión por club y estilo es real y no está cuantificada.
- Las estímaciones publicadas son de validación cruzada, no del ajuste final empaquetado.
- Los resultados con ajustes anteriores no son comparables por el cambio de etiquetado DFL desde la versión 4.160.0 (823 filas positivas extra y distinto número de centros sin fila positiva).
- Riesgo de alucinación: no aplica como modelo generativo, pero sí existe riesgo de sobreinterpretar probabilidades con una tasa base de 4,4 % y PR-AUC de 0,1256.
- Además, la variante `position_only` no imputa velocidad: introduce NaN en esa columna dispara una excepción de contrato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silly-kicks/xcross-attempt-position-only-v1
- Repositorio de la variante con velocidad: https://huggingface.co/silly-kicks/xcross-attempt-v1
- Artículo de referencia: https://arxiv.org/abs/2505.11841
