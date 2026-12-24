# silly-kicks/xcross-attempt-v1

## Resumen

xCrossAttempt v1 (`sc_extended`) es un clasificador tabular de gradiente boosting (XGBoost en modo determinista) que estima la probabilidad de que el equipo en posesión intente un centro en aproximadamente un segundo alrededor de un frame de tracking. Lo desarrolla el proyecto silly-kicks como pieza de una línea de investigación sobre análisis causal de fútbol (GKDV, de TF-17 a TF-19) y se distribuye como pesos entrenados, no como datos de partido.

El modelo se apoya en 16 variables derivadas de datos de tracking (coordenadas relativas a portería, velocidades y posición de los jugadores), con un filtro de dominio de balón vivo y área amplia. Se entrenó con 115 partidos (7 de IDSSE y 108 de SkillCorner), de los que 98 no son redistribuibles, y presenta una tasa base del 4,4 % de positivos.

Su interés radica en que incorpora 7 de los 8 factores de confusión identificados en Cao et al. (arXiv:2505.11841) y añade un bloque específico de posición del portero, que en ese trabajo era la laguna principal. Es relevante ahora para quien necesite estimar propensión de centros desde tracking con un modelo ligero, reproducible en carga y con controles de integridad, aunque con la advertencia explícita de que la validación de sustitución del portero (TF-19) falla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost determinista (árboles de decisión con boosting de gradiente), clasificación tabular |
| Parametros totales | no disponible (modelo de árboles; solo se publican umbrales de split, índices de features y valores de hoja) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 16 features por frame; no es un modelo de secuencia) |
| Tipos de cuantizacion | no disponible (no aplica; los pesos son árboles, no tensores) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | no disponible (serialización de XGBoost dentro del repositorio, con SHA256SUMS y huella de quiralidad) |

## Arquitectura y entrenamiento

El modelo es un clasificador XGBoost determinista, con framing anclado en el estado (STATE-anchored), que reformula el tratamiento a nivel de evento del emisor de Cao et al. (arXiv:2505.11841). Usa 16 features con velocidades (`faithful`), coordenadas relativas a portería calculadas mediante el helper compartido `_geometry`, y un filtro de dominio sobre balón vivo en área amplia. La tarea concreta es estimar P(centro del equipo en posesión en ~1 s) sobre frames de tracking.

El entrenamiento se realizó sobre 115 partidos (7 de IDSSE y 108 de SkillCorner), con una tasa base de positivos del 4,4 %. Solo se publican los parámetros aprendidos: no hay datos crudos de proveedor, ni datos por muestra, y `metrics.json` registra el sha256 de la lista de partidos marcando `reproducibilidad` como `restricted`. El modelo aprende la puntuación por periodo (ADR-138). Incluye 7 de los 8 confounders del paper (omite crosser-position, el número 7, por no existir un proxy fiel solo con tracking) y un bloque de posición de portero específicamente aislable, que no supera la puerta de validación.

El repositorio incluye controles de integridad en la carga: verificación de SHA256SUMS antes de parsear, huella de quiralidad sobre un frame de sonda asimétrico en y que falla tanto en discrepancia como en ausencia, y una guarda de `base_score` para la serialización con corchetes de xgboost 3.x que 2.x deja en 0,5.

## Capacidades

- Estimación de propensión de centro (P del intento de centro) por frame de tracking, con salida probabilística calibrada (Brier en CV de 0,0401 frente a 0,0421 de línea base).
- Clasificación tabular sobre features geométricas derivadas del tracking (16 features, con velocidades).
- Tratamiento explícito de confunders de posición del portero y del defensor más cercano.
- Variante `position_only` de 15 features para frames sin velocidad (por ejemplo, freeze frames de StatsBomb-360), seleccionada automáticamente por la librería (ADR-067).
- Ejecución con selección de variante desde el paquete `silly-kicks` (`from_variant("default")` o `from_variant("sc_extended")`) y descarga opcional desde el Hub.
- Sin capacidades de generación de texto, razonamiento lingüístico, código, visión ni tool calling: es un clasificador tabular puro.

## Casos de uso

- Detección de oportunidades de centro en vídeo de partido: sobre secuencias de tracking, el modelo puntúa cada frame y permite localizar ventanas con alta probabilidad de centro para recortar clips o priorizar revisiones de analistas.
- Análisis táctico de intención de juego: al ser un modelo STATE-anchored, permite estimar intención antes de que el evento ocurra en el registro de eventos, útil para estudiar decisiones de atacantes y extremos.
- Investigación causal sobre la influencia de la posición del portero: el bloque GK se puede sustituir en sonda para cuantificar si el factor de confusión afecta al centro, aunque debe evitarse construirse un consumidor TF-19 sobre esta versión por no superar la puerta.
- Evaluación defensiva comparativa: aplicando el mismo modelo a frames de distintos equipos, se puede comparar la propensión a permiso de centros por situación y compararla con métricas defensivas tradicionales.
- Selección y monitoreo de jugadores/porteros: usar la puntuación media como proxy de situación expuesta a centros en ventanas de tracking, con cautela por la baja tasa base.
- Prototipos de analítica de producto: dado que el modelo está incluido en el wheel y funciona offline, es adecuado para pruebas rápidas de librería (`pip install silly-kicks[xcross]`) antes de invertir en datos propietarios.
- Integración en pipelines de análisis: la librería permite cargar la variante offline, aplicar filtros de dominio y guardar las probabilidades por frame para dashboards.

## Benchmarks y rendimiento

Se han publicado resultados de validación cruzada de 5 folds (out-of-fold):

| Metric | Value | Baseline |
|---|---|---|
| PR-AUC | 0.1328 (± 0.0163) | base rate 0.0440 |
| Brier | 0.0401 | base-rate Brier 0.0421 |
| Log loss | 0.1593 | 0.1805 |

Además, la validación de sustitución de portero (TF-19), 200 frames:

| Metric | Value |
|---|---|
| `gk_median_abs_delta` | 0.00253 |
| `nearest_def_median_abs_delta` | 0.00213 |
| Ratio (gk / control) | 1.19× (necesita ≥ 2.0, falla) |
| Suelo absoluto | 0.00253 < 0.01 (falla) |
| `tf19_ready` | false |

Otros datos publicados: el skill de Brier es +0,047 en SkillCorner y +0,051 en IDSSE (7 partidos). No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; es un modelo de árboles XGBoost con 16 features, por lo que la inferencia es posible en CPU sin GPU.
- GPU recomendadas: no aplica de forma estricta; en caso de usarse GPU, cualquier GPU de gama amplia (RTX 3060 o superior, A100/H100 en servidores) sirve para acelerar la inferencia.
- Cabida en GPU de consumo: sí, aunque la inferencia habitual se ejecuta en CPU.
- Opciones de despliegue: librería `silly-kicks[xcross]` (>= 4.160.0), con carga offline (`from_variant("default")`) o desde el Hub (`from_variant("sc_extended")`). No hay despliegues publicados para vLLM, llama.cpp, Ollama o TGI por su naturaleza tabular.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Features / corpus | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xCrossAttempt v1 (`sc_extended`) | XGBoost tabular | 16 features, 115 partidos (7 IDSSE + 108 SkillCorner) | no aplica | MIT | Repo Hugging Face y wheel silly-kicks |
| xCrossAttempt `position_only` | XGBoost tabular | 15 features sin velocidad, mismos 115 partidos | no aplica | MIT (repositorio `silly-kicks/xcross-attempt-position-only-v1`) | Repo Hugging Face y wheel |
| Modelo de Cao et al. (2025, arXiv:2505.11841) | tratamiento de evento a nivel de emisor | 8 confounders, sin bloque GK aislado | no aplica | no disponible | paper, no distribuido como modelo |

No se han identificado otros modelos comparables publicados en la información disponible.

## Limitaciones y advertencias

- No se puede reajustar el modelo a partir de partidos públicos únicamente: 98 de los 108 partidos de SkillCorner no son redistribuibles.
- La prueba de que un modelo mayor debe superar antes de sustituir al público no se ejecutó (ADR-038, ADR-132). En los 17 partidos públicos, el Brier medio es 0,0387 y el modelo pequeño positions-only 0,0389.
- El bloque de portero no mejora el PR-AUC out-of-fold (−0,0021 al eliminarlo) y no supera la puerta TF-19 (ratio 1,19× frente a 2,0×, delta absoluto 0,00253 < 0,01). No construir consumidores TF-19 sobre esta superficie.
- Tasa base baja (4,4 % de positivos): las probabilidades deben interpretarse con cautela; el PR-AUC de 0,1328 es modesto en términos absolutos.
- Las métricas publicadas son de validación cruzada, no del fit enviado.
- No comparar el PR-AUC con el 0,125 del último fit (4.159.0) porque cambiaron las etiquetas DFL: desde 4.160.0 el tiempo de la acción DFL viene del tracking y no del reloj de eventos.
- Dependencia de versión: requiere silly-kicks >= 4.160.0; versiones anteriores cargan los pesos con advertencia y dan otra puntuación.
- Modelo tabular: no es multilingüe, no genera texto ni código, no soporta tool calling ni agentes.
- Riesgo de alucinación: no aplica en el sentido clásico, pero la salida probabilística puede ser confundida con una estimación de certeza; no es un detector causal validado.
- Licencia MIT en el repositorio, pero los datos subyacentes no se publican, lo que limita auditorías de sesgo sobre la composición del corpus.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/silly-kicks/xcross-attempt-v1
- Repositorio de la variante position-only: https://huggingface.co/silly-kicks/xcross-attempt-position-only-v1
- Paper de referencia: https://arxiv.org/abs/2505.11841
- Documentación de la librería y releases: no disponible en la información proporcionada.
