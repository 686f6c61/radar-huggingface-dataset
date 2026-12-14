# silly-kicks/xshot-occurrence-v1

## Resumen

xShotOccurrence v1 (`sc_extended`) es un clasificador tabular basado en XGBoost que estima la probabilidad de que el equipo en posesión intente un tiro en aproximadamente un segundo tras un frame de tracking. Lo desarrolla el proyecto `silly-kicks`, orientado a analítica deportiva de fútbol, y forma parte del arco de investigación GKDV (TF-16) como la superficie xS (shot-occurrence propensity). No es un modelo de lenguaje: es un modelo predictivo determinista que consume estados de tracking en coordenadas relativas a portería.

El modelo emplea un extractor de 27 características fiel al paper, con variables de balón (radio, ángulo, altura, velocidad), un término de obstrucción de boca de portería (`openGoal`), distancia y orientación del portero, y los 5 defensores y 5 atacantes más cercanos. Se entrenó sobre 964.264 filas con 12.884 positivos (tasa base del 1,34%) y se reajustó el 18 de octubre de 2026 tras detectar que el artefacto anterior medía una etiqueta defectuosa.

La relevancia actual reside en su publicación como variante de solo pesos en Hugging Face: la versión `sc_extended` no se distribuye en el paquete PyPI por restricciones de licencia de los datos de tracking de origen (SkillCorner owner-tier), de modo que este repositorio es el único canal de acceso. La versión `default` (pública, 17 partidos) sigue siendo la opción reproducible offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (gradient boosting sobre árboles de decisión), clasificador determinista |
| Parametros totales | no disponible (solo se publican umbrales de split, índices de características y valores de hoja) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 27 características por frame) |
| Tipos de cuantizacion | no disponible (no procede para XGBoost; los pesos se serializan en el formato nativo del modelo) |
| Idiomas soportados | en (etiquetas y documentación; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | artefacto XGBoost serializado con SHA256SUMS y huella de quiralidad; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un clasificador XGBoost determinista sobre un vector de 27 características extraído en coordenadas relativas a portería mediante el helper compartido `_geometry`. Las características cubren posición y velocidad del balón (r, θ, z, speed), un término de obstrucción de la boca de portería (`openGoal`), distancia y orientación del portero, y las posiciones relativas de los 5 defensores y 5 atacantes más cercanos. El filtro de dominio se limita a balón vivo en el tercio de ataque, y el conjunto de características es el denominado `faithful` (con velocidad).

El entrenamiento usó 964.264 filas con 12.884 positivos, una tasa base del 1,34%. El artefacto se reajustó el 2026-10-18 (ADR-126 y ADR-120) porque la versión previa (`training_commit 1ce63ef`) presentaba una tasa de positivos del 18,9%, aproximadamente siete veces el máximo físico: un guard de presencia de `type_name` fue bypassado en la tabla de acciones completas, de modo que la etiqueta contaba cualquier acción en la ventana de 1 segundo y no solo tiros. El reajuste corrige la etiqueta a `type_id` y las velocidades de suelo (ADR-120). La caída de PR-AUC de 0,585 a 0,124 refleja la corrección de la etiqueta, no una regresión de calidad. El `training_commit` del artefacto publicado es `4095251`.

Una innovación relevante es la corrección de la transformación geométrica: el artefacto usa `geometry_version: goal-relative-2`, ya que ADR-051 detectó que la transformación anterior era quirál (espejo solo en x en un extremo de la portería, identidad en el otro), lo que hacía que una misma escena física puntuara distinto según el extremo atacado. La carga es fail-closed en dos comprobaciones independientes: verificación de SHA256SUMS antes de parsear y huella de quiralidad (ADR-040).

## Capacidades

- Clasificación binaria tabular: estima P(tiro intentado por el equipo en posesión en ~1 s) a partir de un frame de tracking.
- Extracción de características integrada: 27 características en coordenadas relativas a portería, incluido el término de obstrucción `openGoal`.
- Procesamiento de datos de tracking con velocidad (variante `faithful`); existe una variante hermana de 26 características sin velocidad para frames congelados tipo StatsBomb-360.
- Determinismo: misma entrada, misma salida; adecuado para pipelines de auditoría y reproducción.
- Filtro de dominio incorporado: solo balón vivo en el tercio de ataque.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.
- Capacidades multilingües: no aplica; el modelo no procesa lenguaje natural.

## Casos de uso

- Valoración de ocasiones en directo: alimentar frames de tracking de un partido en curso para obtener la probabilidad de tiro en el siguiente segundo y agregarla como métrica de peligro por posesión, aprovechando el filtro de tercio de ataque para limitar el coste computacional.
- Scouting y análisis de porteros: comparar la probabilidad de tiro concedida por distintos guardametas ante estados de tracking equivalentes, usando la variante `sc_extended` cuando se disponga de acceso owner-tier y la `default` en caso contrario.
- Modelado de xS como componente de un pipeline GKDV: integrar la salida como superficie de shot-occurrence dentro de un motor más amplio que combine xG, xCross y xS.
- Evaluación táctica de bloqueos defensivos: cuantificar cómo varía P(tiro) al recolocar los 5 defensores más cercanos, ya que esas posiciones son características de entrada directas.
- Investigación reproducible en analítica deportiva: usar la variante `default` incluida en el wheel para replicar resultados sin datos restringidos, y la `sc_extended` para estudiar el efecto de un corpus mayor (115 partidos frente a 17).
- Detección de anomalías en datos de tracking: aplicar el modelo a frames históricos y revisar las predicciones extremas como señal de errores de etiquetado o de tracking, dado el determinismo y las comprobaciones de integridad en carga.
- Sistemas de retransmisión aumentada: generar indicadores de peligro en tiempo real a partir de tracking, con latencia de inferencia XGBoost adecuada para flujos por frame.

## Benchmarks y rendimiento

Validación cruzada de 5 folds, estimaciones out-of-fold (no del ajuste publicado):

| Metrica | Valor | Baseline |
|---|---|---|
| PR-AUC | 0,1242 (± 0,0033) | tasa base 0,0134 |
| Brier | 0,01232 | Brier de tasa base 0,01318 |
| Log loss | 0,0541 | uniforme |

Las cuatro puertas de aceptación se superan (`enough_usable_folds`, `pr_auc_gt_base_rate`, `brier_lt_base_rate_brier`, `log_loss_lt_uniform`). El PR-AUC de 0,1242 supone un lift de aproximadamente 9 veces sobre la tasa base del 1,34%. No se han publicado resultados comparativos con otros modelos de shot-occurrence en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; es un modelo XGBoost tabular que se ejecuta en CPU con huella de memoria del orden de megabytes.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente. No se han publicado cifras de latencia ni throughput.
- Cabe en cualquier equipo de consumo: el cuello de botella es el volumen de frames a procesar, no el modelo.
- Opciones de despliegue: la librería `silly-kicks` (>= 4.74.0 para `sc_extended`; >= 4.94.0 para la variante hermana `sc_extended_position_only`), con `pip install silly-kicks[xshot]` y carga vía `XShotOccurrenceModel.from_variant(...)`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- La variante `sc_extended` requiere descarga desde el Hub; la `default` va incluida en el wheel y funciona offline.

## Comparativa con modelos similares

| Modelo | Corpus | Caracteristicas | Distribucion | Licencia |
|---|---|---|---|---|
| `sc_extended` (este repo) | 115 partidos (7 IDSSE + 108 SkillCorner, 98 owner-tier) | 27 (`faithful`, con velocidad) | Solo Hub, requiere acceso owner-tier | MIT |
| `default` (`public`) | 17 partidos (SkillCorner + IDSSE) | 27 (`faithful`, con velocidad) | Incluido en el wheel, offline | MIT |
| `sc_extended_position_only` | 115 partidos (mismo corpus) | 26 (sin velocidad) | Hub, repo separado, requiere >= 4.94.0 | MIT |

No se dispone de comparación con modelos de terceros para la tarea de shot-occurrence en la información proporcionada.

## Limitaciones y advertencias

- El brazo de tiro nunca se ha medido con sonda de sustitución de portero: a diferencia de su hermano xCross, `metrics.json` no incluye `xs_substitution_probe`. Está bloqueado, no ausente, y una especificación TF-19 no debe asumir que el brazo de tiro está sano: está sin medir, no validado.
- Las métricas publicadas son de validación cruzada, no del ajuste final distribuido.
- El modelo anterior estaba defectuoso (etiqueta de 18,9% de positivos frente al 1,34% real); conviene verificar que cualquier resultado heredado provenga del `training_commit 4095251` o posterior.
- La transformación geométrica previa era quirál; pesos antiguos cargados con una versión de librería anterior a 4.74.0 fallan con `IntegrityError`, lo que es intencionado.
- `from_hub()` no acepta argumento `revision`, por lo que la versión de la librería actúa como pin; las revisiones previas solo son direccionables por SHA de commit en el historial git.
- La variante `sc_extended` depende de datos owner-tier no redistribuibles: sin ese acceso, debe usarse `default`. El repositorio publica solo parámetros aprendidos, sin datos de tracking en bruto.
- El modelo solo procesa frames de balón vivo en el tercio de ataque; fuera de ese dominio las predicciones no son válidas.
- No hay evaluación de sesgos publicada. Al operar sobre tracking deportivo, puede heredar sesgos de cobertura del proveedor (competiciones, equipos y árbitros sobrerrepresentados en el corpus).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración: la tasa base del 1,34% implica que umbrales mal elegidos producen muchos falsos positivos.
- Licencia MIT sobre los pesos; el uso comercial de los datos subyacentes queda sujeto a los términos del proveedor owner-tier.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silly-kicks/xshot-occurrence-v1
- Variante hermana sin velocidad: https://huggingface.co/silly-kicks/xshot-occurrence-position-only-v1
- Paper de referencia: arxiv:2512.00203
- Repositorio y documentación de la librería `silly-kicks`: no disponible en la información proporcionada
- Blog o demo del proyecto: no disponible en la información proporcionada
