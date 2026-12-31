# silly-kicks/xcross-attempt-position-only-v1

## Resumen

`xCrossAttempt` v1 (`sc_extended_position_only`) es un modelo de clasificacion tabular desarrollado por el proyecto silly-kicks que estima la probabilidad de que el equipo en posesion intente un centro al area en aproximadamente un segundo tras un frame de tracking. La particularidad de esta variante es que prescinde por completo de las caracteristicas derivadas de la velocidad: elimina esas columnas en lugar de imputarlas, de modo que puede puntuar snapshots que no contienen velocidad por jugador, como los freeze-frames de StatsBomb-360.

El modelo emplea 15 caracteristicas en coordenadas relativas a porteria y se entrena sobre un corpus de 115 partidos (7 de IDSSE y 108 de SkillCorner), con una tasa base del 4,4 % de positivos. Sigue el enfoque de propension al centro al estilo STATE de Cao et al. (arXiv:2505.11841) e incorpora el bloque aislable de confusor de posicion del portero, aunque sin los terminos de velocidad.

Es relevante para analistas de datos deportivos y desarrolladores de pipelines de tracking que necesitan evaluar frames sin velocidad y no pueden aplicar el modelo `default` (que exige speed). Se publica bajo licencia MIT, pero solo se distribuyen los pesos aprendidos: 98 de los 115 partidos no son redistribuibles, por lo que el reentrenamiento desde datos publicos no es posible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de clasificacion tabular (boosting de arboles, serializacion compatible con xgboost 3.x segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada tabular de 15 caracteristicas; un frame por inferencia) |
| Tipos de cuantizacion | no disponible (no se publican artefactos cuantizados) |
| Idiomas soportados | no aplica (modelo tabular; la model card declara `en` como idioma de metadatos) |
| Licencia | MIT |
| Formato de pesos | parametros aprendidos del modelo serializado, con verificacion por `SHA256SUMS` en tiempo de carga; no se indican safetensors ni GGUF |

Otros datos de la ficha tecnica: pipeline `tabular-classification`, libreria `silly-kicks`, variante `sc_extended_position_only`, 15 caracteristicas (`position_only`), filtro de dominio "alive-ball" y "wide-area", tasa base 4,4 % de positivos, 407.058 filas y 17.918 positivos en el entrenamiento.

## Arquitectura y entrenamiento

El modelo `XCrossAttemptModel` en su variante position-only resuelve un problema de clasificacion binaria tabular: estimar P(que el equipo en posesion intente un centro en ~1 s desde un frame de tracking). No procesa secuencias ni texto: consume 15 caracteristicas con coordenadas relativas a porteria calculadas mediante el helper compartido `_geometry`. Las caracteristicas derivadas de velocidad se descartan explicitamente, y el contrato de caracteristicas lanza un error si llega una columna de velocidad no finita (NaN), porque el modelo espera que esas columnas esten ausentes y no imputadas.

El entrenamiento se realizo sobre 115 partidos (7 de IDSSE y 108 de SkillCorner), con 407.058 filas y 17.918 positivos. El framing sigue la propuesta de Cao et al. (arXiv:2505.11841) sobre propension al centro anclada en el estado del juego, e incluye un bloque de confusor de posicion del portero que puede aislarse. La model card indica que la version 4.160.0 cambio las etiquetas de los 7 partidos DFL (se incorporan 3 goles de penalti) y que el score DFL guarda el score por periodo. La carga es fail-closed: verifica `SHA256SUMS`, una huella de quiralidad y una guarda de `base_score` para la serializacion de xgboost 3.x. No se menciona RLHF, DPO ni datos textuales.

## Capacidades

- Clasificacion binaria tabular de propension al centro a partir de 15 caracteristicas de posicion.
- Funciona sobre frames sin velocidad por jugador (snapshots velocity-less como StatsBomb-360), donde el modelo `default` no es aplicable.
- Compatibilidad con el bloque aislable de posicion del portero (usado en la sonda de sustitucion de portero TF-19).
- Integracion con la libreria silly-kicks (>= 4.164.0) mediante `XCrossAttemptModel.from_variant("position_only")` o `from_variant("sc_extended_position_only")`.
- Seleccion automatica de variante por la libreria para frames sin velocidad (ADR-067, ADR-146) desde silly-kicks 4.159.0.
- Guards de integridad en carga (`SHA256SUMS`, huella de quiralidad, `base_score`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes; es un modelo estadistico de una sola tarea.

## Casos de uso

- Analisis post-partido con freeze-frames de StatsBomb-360: puntuar la propension al centro en frames sin velocidad, escenario para el que esta variante es el valor por defecto.
- Construccion de features de xG/xT en pipelines de analitica: usar la probabilidad estimada como covariable de contexto en modelos posteriores de valor de accion o de finalizacion.
- Segmentacion automatica de secuencias de ataque: detectar frames con alta propension de centro para filtrar candidatos a revisar por analistas humanos.
- Investigacion en inferencia causal aplicada al futbol: el modelo implementa el framing de Cao et al. (arXiv:2505.11841) con el confusor de portero aislable, útil para estudiar sesgos de posicion.
- Evaluacion comparativa de proveedores de tracking: puntuar el mismo partido con datos de distintos proveedores y comparar la distribucion de propension al centro.
- Monitorizacion y control de calidad de datos de tracking: comparar las predicciones position-only con las del modelo `default` (con velocidad) para detectar frames con velocidad corrupta o ausente.
- Prototipado dentro de la libreria silly-kicks: usar `from_variant("position_only")` sin descarga (bundleado en la wheel) para pipelines offline.

## Benchmarks y rendimiento

| Metrica | Valor (CV 5 folds, out-of-fold) | Baseline |
|---|---|---|
| PR-AUC | 0,1261 (± 0,0133) | tasa base 0,0440 |
| Brier | 0,0403 | Brier de tasa base 0,0421 |
| Log loss | 0,1606 | 0,1805 |
| Brier skill (SkillCorner) | +0,043 | no aplica |
| Brier skill (IDSSE) | +0,045 | no aplica |

Sonda TF-19 de sustitucion de portero (200 frames):

| Metrica | Valor |
|---|---|
| `gk_median_abs_delta` | 0,00203 |
| `nearest_def_median_abs_delta` | 0,00254 |
| Ratio (portero / control) | 0,80× (umbral exigido >= 2,0; no supera) |
| Suelo absoluto | 0,00203 < 0,01 (no supera) |
| `tf19_ready` | false |

Notas de la model card: las cifras son de validacion cruzada, no del ajuste publicado; la variante sin velocidad reduce poco el rendimiento (PR-AUC 0,132 -> 0,126); sin el bloque de portero el PR-AUC held-out cae 0,0006; el ajuste de 4.160.0 obtuvo PR-AUC 0,1256 (± 0,0137) y Brier skill +0,044; no debe compararse el PR-AUC con el 0,121 de 4.159.0 por el cambio de etiquetas DFL; en los 17 partidos publicos, el ajuste de 4.159.0 tuvo Brier medio 0,0387 y el modelo pequeno position-only 0,0389.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; se trata de un modelo tabular pequeno con 15 caracteristicas, por lo que cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se indican; el modelo se ejecuta en CPU sin problemas, y cualquier GPU (A100, H100, RTX 4090 o inferiores) seria sobredimensionada.
- Cabe en GPU consumer: si, en todas.
- Opciones de despliegue: libreria Python `silly-kicks[xcross]` >= 4.164.0; despliegue offline con los pesos bundleados en la wheel (`position_only`) o descarga desde el Hub (`sc_extended_position_only`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo indica que la carga es fail-closed y verifica integridad.

## Comparativa con modelos similares

| Modelo | Velocidad | Corpus | PR-AUC CV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sc_extended_position_only` (este repo) | No | IDSSE + SkillCorner, 115 partidos | 0,1261 (± 0,0133) | MIT | Hub (silly-kicks/xcross-attempt-position-only-v1) y wheel |
| `position_only` (bundleado en wheel) | No | IDSSE + SkillCorner, 115 partidos | no disponible en la ficha | MIT | Wheel de silly-kicks >= 4.159.0 |
| `default` / `sc_extended` (silly-kicks/xcross-attempt-v1) | Si | IDSSE + SkillCorner, 115 partidos | 0,132 (apparente: PR-AUC 0,132 -> 0,126 al quitar velocidad) | no indicado en la informacion disponible | Hub (silly-kicks/xcross-attempt-v1) y wheel |
| Modelo pequeno positions-only frente al ajuste de 4.159.0 | No | 17 partidos publicos | no disponible (Brier 0,0389 vs 0,0387) | no indicado | Interno, no publico |

No se han publicado otros modelos comparables en la informacion disponible; a diferencia de los LLM, aqui no hay MMLU ni HumanEval que comparar, solo metricas de clasificacion tabular.

## Limitaciones y advertencias

- Muchas posiciones son estimadas por el proveedor (portero, jugadores de campo y balon): pueden ser estimaciones o medidas directas, y el modelo consume lo que el proveedor entrega.
- No se puede reentrenar el modelo solo con partidos publicos: 98 de los 115 partidos de SkillCorner no son redistribuibles; `metrics.json` marca `reproducibility: restricted`.
- La prueba que un modelo mayor debe superar antes de sustituir al publico no se ejecuto (ADR-038, ADR-132); los resultados en 17 partidos publicos son descriptivos y no una prueba.
- El ajuste de este repo no se puntuo en esos 17 partidos.
- Es peor que la variante fiel `sc_extended` con velocidad por construccion: usarlo solo cuando los frames carezcan de velocidad.
- `tf19_ready = false`: no construir consumidores TF-19 sobre esta superficie; el bloque de portero aporta poco (cae 0,0006 de PR-AUC al quitarlo).
- El entrenamiento proviene de un corpus de nivel propietario fuertemente concentrado en un club; los estilos de otros clubes no estan representados de forma equilibrada.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de sobreconfianza en la propension estimada en contextos fuera de distribucion.
- Requiere silly-kicks >= 4.164.0 para construir correctamente las entradas de este ajuste; versiones anteriores a 4.159.0 cargan los pesos con aviso y aplican otro score.
- El score se aprende por periodo (ADR-138): no equipararlo con versiones previas sin ajustar la comparacion.
- Versiones con repositorio fijado (ADR-149) leen el commit probado; `main` puede cambiar a partir de 4.159.0.
- Licencia MIT sobre los pesos, pero los datos subyacentes no se distribuyen; no implica derecho de redistribucion de los datos de proveedor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silly-kicks/xcross-attempt-position-only-v1
- Variante con velocidad: https://huggingface.co/silly-kicks/xcross-attempt-v1
- Paper de referencia: arXiv:2505.11841 (Cao et al., propension al centro anclada en el estado)
