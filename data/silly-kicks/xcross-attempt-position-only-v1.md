# silly-kicks/xcross-attempt-position-only-v1

## Resumen

`xCrossAttemptModel` (variante `sc_extended_position_only`, v1) es un modelo tabular de clasificación binaria desarrollado por el usuario `silly-kicks` dentro del ecosistema de la librería homónima de analítica deportiva. Estima la probabilidad de que el equipo en posesión realice un centro (cross) en una ventana de aproximadamente un segundo tras un frame de tracking de fútbol, empleando exclusivamente características de posición de jugadores. No es un modelo de lenguaje: es un booster XGBoost serializado que se sirve como artefacto de inferencia causal para datos de tracking.

Su relevancia radica en que cubre un hueco operativo concreto: los frames sin velocidad por jugador, como los freeze-frames de StatsBomb-360, que no pueden alimentar la variante completa (con velocidad) del mismo modelo. Para ello elimina las features derivadas de velocidad en lugar de imputarlas con NaN, manteniendo el contrato de 15 características posicionales en coordenadas relativas a portería. La variante se distribuye únicamente a través de Hugging Face por restricciones de licencia del corpus de entrenamiento (owner-tier de SkillCorner), no por motivos de calidad.

El modelo se apoya en el marco de propensión a centros anclado en estado de Cao et al. (arXiv:2505.11841) e incorpora un bloque aislable de confounder de posición del portero. Su indicador `tf19_ready` es verdadero, siendo la única de las cuatro re-especificaciones xShot/xCross que supera las dos condiciones de la puerta congelada TF-19.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (gradient boosted trees) sobre features tabulares; booster serializado en JSON |
| Parametros totales | no disponible (número de árboles y profundidad no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; ventana de predicción ~1 s tras el frame) |
| Tipos de cuantizacion | no disponible (no aplica cuantización de pesos neuronales) |
| Idiomas soportados | en (metadatos y documentación) |
| Licencia | MIT |
| Formato de pesos | `model.json` (booster XGBoost sin pickle), `metadata.json` (features, hiperparámetros, huella de quiralidad, procedencia) |

## Arquitectura y entrenamiento

El modelo es un clasificador tabular basado en XGBoost, no una red neuronal transformer ni un modelo de secuencia. Trabaja sobre 15 features exclusivamente posicionales (`position_only`), calculadas con el helper compartido `_geometry` en coordenadas relativas a portería (esquema `goal-relative-2`). El filtro de dominio aplica a balón vivo y área amplia, con una tasa base del 5,0 % de positivos. Incorpora el encuadre de propensión a centro anclado en estado de Cao et al. y un bloque aislable de confounder de posición del portero; la ablación de dicho bloque reduce el PR-AUC out-of-fold en 0,0023.

El entrenamiento se realizó sobre el corpus owner-tier (IDSSE más SkillCorner, incluyendo 98 partidos owner-tier de SkillCorner), con `training_commit` `4095251`. La validación es de 5 folds con predicciones out-of-fold, no un test reservado del ajuste publicado. El modelo se carga con `load()` en modo fail-closed: verifica SHA256SUMS, la huella de quiralidad (ADR-040) y una guarda de `base_score` para la serialización de xgboost 3.x. El contrato de features posicionales lanza una excepción si aparece una feature de velocidad no finita, ya que espera que esas columnas estén ausentes, no imputadas.

## Capacidades

- Clasificación binaria tabular: estima P(el equipo en posesión centra en ~1 s desde el frame) a partir de posiciones de jugadores.
- Funcionamiento sobre frames sin velocidad: puntúa snapshots velocity-less (por ejemplo, freeze-frames de StatsBomb-360) al eliminar las features derivadas de velocidad.
- Selección de variante mediante API: accesible solo vía `from_variant("sc_extended_position_only")`; la clave `sc_extended` devuelve el modelo fiel con velocidad (ADR-070).
- Auto-selección de variante por velocidad en la librería (ADR-067), que enruta al modelo posicional cuando no hay velocidad disponible.
- Análisis de confounder de portero: bloque aislable de posición de portero evaluado con la sonda congelada de sustitución de portero.
- Verificación de integridad en carga: SHA256SUMS, huella de quiralidad y guardas de serialización.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un estimador estadístico de un único evento.

## Casos de uso

- Scouting y análisis de estilo sin datos de velocidad: permite calcular propensión a centros en ligas o proveedores que solo publican posiciones por frame, sin necesidad de reconstruir velocidades.
- Enriquecimiento de freeze-frames de StatsBomb-360: asignar a cada frame una probabilidad de centro inminente para segmentar secuencias de ataque y priorizar revisiones de vídeo.
- Métricas de creación de ocasiones vía centros: agregar probabilidades por equipo y partido para construir indicadores de volumen esperado de centros a partir de datos posicionales.
- Evaluación de la contribución del portero en la decisión de centrar: usar el bloque de confounder y la sonda de sustitución de portero para analizar cómo la posición del guardameta modula la propensión al centro.
- Investigación causal en analítica deportiva: replicar o extender el marco de Cao et al. sobre preguntas causales de centros con un estimador de propensión listo para producción.
- Filtrado previo en pipelines de vídeo: reducir el número de clips a revisar manualmente seleccionando solo frames con probabilidad alta de centro inminente.
- Comparación de corpus público frente a owner-tier: cuantificar la mejora de usar el corpus extendido (PR-AUC 0,1328 frente a la variante empaquetada, cuyo valor no se publica en la información disponible).

## Benchmarks y rendimiento

Validación cruzada de 5 folds, predicciones out-of-fold (estimaciones de CV, no del ajuste publicado):

| Metrica | Valor | Referencia |
|---|---|---|
| PR-AUC | 0,1328 (± 0,0106) | tasa base 0,0500 |
| Brier | 0,0454 | Brier de tasa base 0,0475 |
| Log loss | 0,1768 | no disponible |
| PR-AUC del modelo fiel con velocidad (`sc_extended`) | 0,189 | — |
| Ablación del bloque de portero (caída de PR-AUC) | 0,0023 | — |

Sonda congelada de sustitución de portero (TF-19, 200 frames):

| Metrica | Valor | Umbral |
|---|---|---|
| `gk_median_abs_delta` | 0,01639 | suelo absoluto ≥ 0,01 (cumple) |
| `nearest_def_median_abs_delta` | 0,00664 | — |
| ratio portero / control | 2,47× | ≥ 2,0 (cumple) |
| `tf19_ready` | true | ambas condiciones |

Las cuatro puertas de aceptación superan el criterio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un booster XGBoost tabular que se ejecuta en CPU con huella de memoria del orden de megabytes (tamaño exacto no disponible).
- GPU recomendadas: no necesarias; la inferencia es viable en CPU. No se documenta soporte GPU específico.
- Cabe en cualquier equipo consumer: sí, sin requisitos de GPU dedicada.
- Opciones de despliegue: librería `silly-kicks` (requiere `pip install silly-kicks[xcross]` y versión >= 4.94.0, con suelo de geometría >= 4.74.0); carga vía `XCrossAttemptModel.from_variant("sc_extended_position_only")`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput estimados: no disponibles. `from_hub()` aún no acepta argumento `revision`, por lo que la versión de la librería actúa como pin.

## Comparativa con modelos similares

| Modelo | Corpus | Features | PR-AUC (CV) | Distribucion | Licencia |
|---|---|---|---|---|---|
| `sc_extended_position_only` (este) | IDSSE + SkillCorner con 98 partidos owner-tier | 15 posicionales | 0,1328 | Solo Hugging Face | MIT |
| `position_only` (empaquetado) | Corpus público | Posicionales | no disponible | Incluido en el wheel | MIT |
| `sc_extended` (fiel, con velocidad) | Owner-tier | Posicionales + velocidad | 0,189 | Hugging Face (`silly-kicks/xcross-attempt-v1`) | MIT |

No se dispone de comparación con modelos de terceros para esta tarea en la información proporcionada.

## Limitaciones y advertencias

- No es el modelo empaquetado: se entrena sobre un corpus restringido y su redistribución está limitada por licencia, no por rendimiento.
- Es más débil que el modelo fiel con velocidad por construcción (PR-AUC 0,130 frente a 0,189); solo debe usarse cuando los frames carezcan genuinamente de velocidad.
- `tf19_ready = true` es una señal de enrutamiento, no una afirmación de validez de constructo; conviene validar antes de construir un consumidor principal de TF-19.
- El corpus owner-tier está fuertemente concentrado en un solo club; el confounding por club y estilo es real y no está cuantificado.
- Las métricas son de validación cruzada, no de un test reservado del ajuste publicado.
- La licencia del modelo es MIT, pero los datos de entrenamiento subyacentes son owner-tier y no redistribuibles; solo se publican parámetros aprendidos, sin datos de tracking crudos del proveedor.
- Idioma y documentación únicamente en inglés.
- No apto para tareas de generación de texto, razonamiento general, código o visión; cualquier uso fuera de la estimación de propensión a centros carece de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silly-kicks/xcross-attempt-position-only-v1
- Variante fiel con velocidad: https://huggingface.co/silly-kicks/xcross-attempt-v1
- Paper de referencia: Cao et al., "Framing Causal Questions in Sports Analytics: A Case Study of Crossing in Soccer", arXiv:2505.11841 (2025) — https://arxiv.org/abs/2505.11841
- Repositorio de la librería y fichero NOTICE con citas bibliográficas: no disponible (URL no incluida en la información proporcionada)
