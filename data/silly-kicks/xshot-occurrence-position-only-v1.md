# silly-kicks/xshot-occurrence-position-only-v1

## Resumen

xShotOccurrence v1 (`sc_extended_position_only`) es un modelo tabular de clasificación binaria desarrollado por el proyecto silly-kicks (autor de Hugging Face: `silly-kicks`) que estima la probabilidad de que el equipo en posesión intente un disparo en aproximadamente un segundo a partir de un fotograma de tracking de fútbol. El modelo está diseñado específicamente para fotogramas sin velocidad por jugador, como los freeze-frames de StatsBomb-360: las cinco características derivadas de velocidad se eliminan (no se imputan con NaN), de modo que el modelo puede puntuar instantáneas que no contienen velocidad.

Técnicamente se trata de un booster de XGBoost entrenado sobre 26 características de posición relativa a portería, con un filtro de dominio (balón vivo, tercio de ataque). El corpus de entrenamiento consta de 964.264 filas y 12.884 positivos (tasa positiva del 1,34%), procedente de 115 partidos (7 IDSSE y 108 SkillCorner, 98 de ellos de nivel propietario). Es relevante porque permite aplicar modelos de propensión de disparo a datos de tracking donde la velocidad no está disponible, un escenario habitual en proveedores de datos de eventos y freeze-frames.

Esta variante se distribuye solo en Hugging Face por restricciones de licencia del corpus propietario: únicamente se publican los parámetros aprendidos, no los datos de tracking del proveedor. No está incluida en el paquete `silly-kicks`; para usarla sin acceso propietario existe la variante `position_only` incluida en el wheel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (booster de árboles de decisión potenciados por gradiente) |
| Parametros totales | no disponible (modelo tabular; número de árboles y profundidad en `metadata.json`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación tabular por fotograma; 26 características de entrada) |
| Tipos de cuantizacion | no disponible (no aplica a XGBoost; serialización en `model.json`) |
| Idiomas soportados | inglés (metadatos y documentación; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `model.json` (booster XGBoost sin pickle), `metadata.json`, `metrics.json`, `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un clasificador tabular XGBoost que opera sobre 26 características de posición calculadas con el helper compartido `_geometry`, en coordenadas relativas a la portería. La tarea es estimar P(disparo intentado por el equipo en posesión en ~1 s desde el fotograma). Respecto a la variante fiel `sc_extended`, se eliminan cinco características derivadas de velocidad, lo que permite puntuar fotogramas sin velocidad por jugador. El filtro de dominio restringe la inferencia a balón vivo y tercio de ataque.

El entrenamiento se realizó sobre 964.264 filas con 12.884 positivos (1,34% de tasa positiva), el mismo corpus propietario que la variante `sc_extended`. El artefacto se reajustó el 18 de octubre de 2026 (ADR-126 y ADR-120): el artefacto anterior (`1ce63ef`, 18,9% de positivos, PR-AUC 0,528) era defectuoso porque una guarda de `type_name` omitida contaba cualquier acción como disparo; el reajuste sobre la etiqueta corregida `type_id` (1,34%) y velocidades corregidas redujo el PR-AUC de 0,528 a 0,115 porque la cifra antigua medía la etiqueta equivocada. El artefacto de este repositorio se reajustó en silly-kicks 4.140.0 (ADR-128, launch 7) con `training_commit=a1a3b52`. No se menciona RLHF ni DPO, al no ser un modelo de lenguaje.

## Capacidades

- Clasificación binaria tabular: estima la propensión de disparo (P(disparo en ~1 s)) a partir de 26 características de posición.
- Funciona con fotogramas sin velocidad por jugador (freeze-frames tipo StatsBomb-360), al eliminar las características de velocidad en lugar de imputarlas.
- Coordenadas relativas a portería mediante el helper `_geometry`, con contrato de características y huella de quiralidad (chirality fingerprint).
- Filtro de dominio integrado: balón vivo y tercio de ataque.
- Carga fail-closed: verificación de `SHA256SUMS` y de la huella de quiralidad en `load()`, más una guarda de `base_score` para la serialización de xgboost 3.x.
- No procesa texto, imágenes ni audio; no tiene tool calling, modo de razonamiento ni capacidades de agente.

## Casos de uso

- Análisis de freeze-frames de StatsBomb-360: puntuar instantáneas de partido que carecen de velocidad por jugador, usando la variante sin velocidad para obtener una estimación de propensión de disparo allí donde la variante fiel no puede ejecutarse.
- Detección de ventanas de ataque en pipelines de tracking: filtrar fotogramas del tercio de ataque con alta probabilidad de disparo inminente para priorizar clips y eventos en revisión táctica.
- Enriquecimiento de datos de eventos: añadir una columna de propensión de disparo por fotograma a datasets de tracking con fines de modelado posterior, manteniendo la etiqueta de disparo como referencia.
- Investigación en analítica deportiva: comparar la pérdida de discriminación al eliminar características de velocidad (PR-AUC 0,124 en la variante fiel frente a 0,115 en esta) para cuantificar el valor de la velocidad en la predicción de disparos.
- Validación de proveedores de datos: evaluar la cobertura de velocidad de un proveedor comprobando si sus fotogramas pueden puntuarse con la variante fiel o requieren esta variante sin velocidad.
- Sistemas de alerta en directo sobre datos de tracking sin velocidad: integrar el modelo en un pipeline que reciba fotogramas posicionales y emita una puntuación de propensión de disparo por fotograma, con la latencia propia de un booster XGBoost.
- Auditoría de contratos de datos: usar las guardas fail-closed de `load()` (SHA256SUMS, quiralidad, contrato de características) para verificar la integridad de los artefactos en entornos de producción.

## Benchmarks y rendimiento

Validación cruzada retenida (5 folds, out-of-fold), según la model card:

| Metrica | Valor | Baseline |
|---|---|---|
| PR-AUC | 0,1146 (± 0,0063) | tasa base 0,0134 |
| Brier | 0,01240 | Brier de tasa base 0,01318 |
| Log loss | 0,0555 | no disponible |

Las cuatro puertas de aceptación se superan. Las estimaciones son de validación cruzada, no del ajuste publicado. La variante fiel `sc_extended` obtiene PR-AUC 0,124 frente a 0,115 de esta variante, lo que cuantifica el coste de eliminar la velocidad. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; es un booster XGBoost tabular de 26 características, por lo que la inferencia es ligera y cabe en CPU.
- GPU recomendadas: no disponible; no requiere GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU o incluso solo en CPU, dado el tamaño reducido de un modelo tabular XGBoost.
- Opciones de despliegue: paquete `silly-kicks[xshot]` (>= 4.94.0), con `XShotOccurrenceModel.from_variant("sc_extended_position_only")`; requiere la piso de geometría `>= 4.74.0` (`goal-relative-2`). No se indican opciones de despliegue como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Corpus | Ubicacion | Uso recomendado |
|---|---|---|---|
| `position_only` (incluido en el wheel) | corpus público | incluido en el paquete `silly-kicks` | opción por defecto para fotogramas sin velocidad sin acceso propietario |
| `sc_extended_position_only` (este repositorio) | 115 partidos: 7 IDSSE + 108 SkillCorner (98 propietarios) | solo en Hugging Face | modelo sin velocidad más fuerte si se tiene acceso propietario y se acepta la descarga desde el Hub |
| `sc_extended` (`silly-kicks/xshot-occurrence-v1`, variante fiel) | mismo corpus propietario | variante fiel con velocidad | preferible cuando los fotogramas incluyen velocidad (PR-AUC 0,124 frente a 0,115) |

No se dispone de comparación con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es el modelo incluido en el paquete: la restricción es de redistribución (corpus propietario), no de rendimiento.
- Es más débil que la variante fiel `sc_extended` por construcción, al eliminar la velocidad; debe usarse solo cuando los fotogramas carezcan de velocidad.
- No existe medición de portero (GK) para el brazo xS: la sonda TF-19 xS está bloqueada, por lo que está sin medir, no validada.
- Entrenado con 115 partidos y fuertemente sesgado hacia un club; el confundimiento por club y estilo es real y no está cuantificado.
- Las estimaciones son de validación cruzada, no de un test retenido del ajuste publicado.
- El contrato de características sin velocidad lanza un error si una característica de velocidad llega con valor no finito (rellena con NaN): el modelo espera esas columnas ausentes, no imputadas.
- `from_hub()` no acepta todavía el argumento `revision`; debe tratarse la versión de la librería como el pin.
- Licencia MIT para el artefacto, pero el corpus de entrenamiento propietario limita la redistribución de datos; solo se publican parámetros aprendidos.
- El artefacto anterior (commit `1ce63ef`) era defectuoso por la guarda de `type_name` omitida; no debe usarse ninguna métrica previa al reajuste del 18 de octubre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/silly-kicks/xshot-occurrence-position-only-v1
- Repositorio GitHub: https://github.com/karsten-s-nielsen/silly-kicks
- Variante fiel con velocidad: https://huggingface.co/silly-kicks/xshot-occurrence-v1
- Referencia bibliográfica: arXiv:2512.00203
- Decisiones de diseño citadas: ADR-011, ADR-038, ADR-040, ADR-063, ADR-067, ADR-070, ADR-071, ADR-120, ADR-126, ADR-128 (en el repositorio silly-kicks)
