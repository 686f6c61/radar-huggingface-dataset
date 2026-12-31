# silly-kicks/xsuccess-v1

## Resumen

xSuccess (`default`, variante TF-61) es un modelo de clasificación binaria supervisada que estima la probabilidad de completar una acción con balón en fútbol, `P(success | contexto previo a la acción)`, para todos los tipos de acción sobre el balón definidos en SPADL. Lo desarrolla el proyecto `silly-kicks` y se publica como artefacto de un pipeline de análisis de fútbol, no como un modelo de lenguaje: es un booster de XGBoost calibrado con isotonic regression que se carga mediante `silly_kicks.xsuccess.XSuccessModel.bundled()`.

Su relevancia radica en el diseño «end-blind»: las características se restringen a geometría anclada al inicio de la acción, tipo, parte del cuerpo y tiempo, y nunca al punto final efectivamente realizado. En acciones fallidas, el punto final de SPADL coincide con el resultado (el punto de intercepción o pérdida), de modo que un modelo que usara el final estaría haciendo una postdicción que reintroduciría el sesgo de resultado que la métrica derivada VAEP ajustado busca eliminar. El modelo se consume desde `VAEP.rate_adjusted` y está guardado como JSON del booster sin pickle, con sobre SHA256 y contrato de características con `load()` fail-closed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosted trees (XGBoost) con calibracion isotonic; tarea de clasificacion binaria de completitud de accion |
| Parametros totales | no disponible (booster XGBoost; numero de arboles y profundidad no publicados en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; features agregadas por accion, no secuencia de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | Booster JSON de XGBoost, sin pickle, con sobre de metadatos y SHA256; carga mediante `silly_kicks.xsuccess.XSuccessModel.bundled()` |

## Arquitectura y entrenamiento

El modelo es un clasificador XGBoost entrenado para predecir `result_id == success` sobre filas de acción SPADL. En el ajuste emplea XGBoost junto con regresión isotonic, y en servicio carga XGBoost más una implementación de isotonic en NumPy puro, sin dependencia de sklearn en tiempo de ejecución. Se conservan todos los tipos de acción sobre el balón, incluidos algunos estructuralmente unilaterales como `clearance` o `bad_touch`, para los que el modelo aprende su tasa base. Las características son solo geometría anclada al inicio de la acción, tipo de acción, parte del cuerpo y tiempo, y se verifica con un test de invariancia a la localización final que no se usan variables del final realizado.

El corpus de entrenamiento comprende 3.961 partidos procedentes de StatsBomb Open Data (varias competiciones y temporadas de `comp 2`, `comp 7`, `comp 9`, `comp 11`, `comp 12`, `comp 16`, `comp 35`, `comp 37`, `comp 43`, `comp 44`, `comp 49`, `comp 53`, `comp 55`, `comp 72`, `comp 81`, `comp 87`, `comp 116`, `comp 131`, `comp 135`, `comp 182`, `comp 223`, `comp 1238`, `comp 1267` y `comp 1470`), con 7.964.268 filas de acción sobre el balón y huella SHA256 del corpus `f0446a673cf837060ea5f282414547411a6869536eb3191974d9aba6e5be8a56`. La evaluación es GroupKFold agrupando por partido. Como políticas de integridad, el artefacto registra `training_commit` (`12df2a92fb1c7fe90bf5ab8d0555cd8670ccc148`) y árbol limpio del bundle; cualquier característica no finita produce una probabilidad NaN en lugar de un valor fabricado; y `load()` falla cerrado. Atribuciones indicadas en el NOTICE: Paul/Klemp/Memmert 2025 y XGBoost (Chen & Guestrin 2016).

## Capacidades

- Estimación de probabilidad calibrada de completitud de acción sobre el balón para todos los tipos de acción SPADL.
- Cálculo end-blind: no utiliza el resultado final realizado ni la localización final de la acción, por lo que no puede filtrar información del resultado en la predicción.
- Salida de métricas de calibración por tipo de acción y calibration-in-the-large en `metrics.json`.
- Integración en pipelines de análisis de fútbol mediante la API `silly_kicks.xsuccess.XSuccessModel.bundled()`.
- Consumo desde `VAEP.rate_adjusted` para la corrección del sesgo de resultado en la valoración de acciones.
- Tratamiento explícito de valores faltantes no finitos devolviendo NaN.
- No dispone de generación de texto, razonamiento general, código, visión ni capacidades multilingües: es un modelo tabular.

## Casos de uso

- Valoración de acciones en análisis de rendimiento: alimentar `VAEP.rate_adjusted` con probabilidades de completitud libres de sesgo de resultado para que la contribución a la valoración no dependa de si la acción acabó completándose.
- Scouting y reclutamiento: comparar jugadores según la probabilidad de completar cada tipo de acción en contextos geométricos similares, normalizando por dificultad del contexto previo.
- Modelado de decisión de jugador: evaluar la acción elegida frente a la probabilidad de éxito estimada a partir de la geometría inicial y del tipo de acción, sin depender del desenlace real.
- Ajuste de modelos de seguimiento: usar las probabilidades por acción como característica de entrada en modelos predictivos de posesión o de eventos, aprovechando el contrato fail-closed y el sobre SHA256 para reproducibilidad.
- Investigación reproducible: validar resultados de trabajos sobre sesgo de resultado con el bundle publicado, dado que se registra el commit de entrenamiento y se verifican las huellas del corpus.
- Control de calidad de datos: detectar acciones con características no finitas dentro de un proveedor SPADL, dado que el modelo expone NaN explícito en estos casos en lugar de imputar.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUC out-of-fold (GroupKFold por partido) | 0,894 |
| Brier out-of-fold | 0,084 |
| Tasa base de éxito | 0,835 |
| Filas de acción sobre el balón | 7.964.268 |
| Partidos en el corpus | 3.961 |

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un booster XGBoost con inferencia tabular, no requiere memoria de GPU dedicada en el flujo indicado por el autor.
- GPU recomendadas: no aplica; el paquete describe carga y servicio del booster mediante JSON y NumPy puro, lo que permite ejecución en CPU.
- Cabe en GPU consumer: no aplica; la dependencia de servicio es NumPy y XGBoost, no un runtime de modelos neuronales.
- Opciones de despliegue: la ruta documentada es `silly_kicks.xsuccess.XSuccessModel.bundled()` con XGBoost y NumPy puro en servicio; no se documentan opciones tipo vLLM, OpenAI-compatible, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| xSuccess `default` (TF-61) | Booster XGBoost calibrado para completitud de acción | no disponible | no aplica | AUC 0,894, Brier 0,084 | no disponible | Bundle JSON con SHA256 en Hugging Face |
| Modelos de completitud con punto final realizado | Clasificadores aprendidos que dependen del resultado final | no disponible | no aplica | no disponible | no disponible | no disponibles en la informacion |
| VAEP original | Framework de valoracion de acciones basado en tasas de completitud | no disponible | no aplica | no disponible | no disponible | Metodo publicado en literatura; no se distribuye en la informacion disponible |

## Limitaciones y advertencias

- El alcance es exclusivamente fútbol sobre el balón con esquema SPADL: no es un modelo de lenguaje ni realizas tareas generales de NLP.
- Los tipos de acción estructuralmente unilaterales (como `clearance` o `bad_touch`) tienen tasas base muy sesgadas; el modelo aprende esas tasas, pero la interpretación de sus probabilidades en esos tipos no equivale a la de acciones abiertas.
- El diseño end-blind impide usar información del desenlace final; si se necesita una probabilidad condicionada al contexto completo del final, este modelo no es adecuado.
- Cualquier característica no finita produce NaN de forma deliberada; en producción, un NaN en la entrada se propaga a la proba y debe tratarse explícitamente aguas abajo.
- La carga falla cerrada ante problemas de integridad del sobre; el sobre y el contrato de características deben estar alineados con la versión del paquete.
- El corpus se limita a estadísticas StarStatsBomb Open Data, con la cobertura, etiquetado y sesgos propios de esa fuente.
- La licencia no está declarada en la información disponible, lo que impide confirmar las condiciones de uso comercial.
- No se publican detalles de hiperparámetros, tamaño del booster ni latencia, lo que dificulta dimensionar el coste de servicio.
- Posible riesgo de atribución: la ficha del modelo cita Paul/Klemp/Memmert 2025 y XGBoost (Chen & Guestrin 2016); las condiciones de reutilización de esos componentes se recogen en el NOTICE, no detallado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silly-kicks/xsuccess-v1
- Dataset fuente (StatsBomb Open Data): https://github.com/statsbomb/open-data
