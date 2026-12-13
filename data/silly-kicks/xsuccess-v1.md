# silly-kicks/xsuccess-v1

## Resumen

xSuccess v1 es un modelo de calibración de probabilidad de éxito de acciones de fútbol, desarrollado por el usuario silly-kicks y publicado en Hugging Face. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un clasificador XGBoost calibrado que estima `P(success | pre-action context)` para todos los tipos de acción con balón del formato SPADL (pases, regates, tiros, entradas, despejes, etc.). Su propósito es servir como componente interno del pipeline VAEP (Valuing Actions by Estimating Probabilities) para corregir el sesgo de resultado (outcome bias) en la valoración de acciones.

La innovación central es su diseño "end-blind": las características de entrada se limitan a geometría anclada al punto de inicio, tipo de acción, parte del cuerpo y tiempo, excluyendo deliberadamente la posición final realizada de la acción. La razón es que, en una acción fallida, el final registrado en SPADL coincide con el punto de intercepción o pérdida, por lo que un modelo que usara esa información estaría haciendo una postdicción que reintroduciría exactamente el sesgo que VAEP_adjusted intenta eliminar. El modelo se entrenó sobre 3.961 partidos de StatsBomb Open Data (7.974.436 filas de acciones con balón) y reporta un AUC de 0,895 en validación cruzada agrupada por partido.

El modelo se distribuye como un bundle con booster en formato JSON (sin pickle), metadatos, contrato de características, sonda de quiralidad y envoltorio SHA256, con carga fail-closed. Está pensado para ser consumido programáticamente a través de `silly_kicks.xsuccess.XSuccessModel.bundled()` y no como un modelo generativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (gradient boosting de árboles) con calibración isotónica |
| Parametros totales | no disponible (número de árboles y profundidad no publicados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular por acción; no hay ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (no aplica a modelos de árboles; se sirven en formato booster JSON) |
| Idiomas soportados | no disponible (modelo numérico/categórico, sin interfaz de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | Booster JSON de XGBoost empaquetado en un bundle con metadatos, contrato de características y envoltorio SHA256 (sin pickle) |

## Arquitectura y entrenamiento

El modelo es un XGBoost calibrado. En el ajuste se aplica calibración isotónica junto con XGBoost; en el servicio se usa XGBoost más isotónica implementada en numpy puro, de modo que no hay dependencia de scikit-learn en tiempo de ejecución. La etiqueta se construye como `result_id == success` en SPADL, reteniendo todos los tipos de acción con balón (incluidos los estructuralmente unilaterales, como despejes o malos controles, cuya tasa base aprende el modelo).

El corpus de entrenamiento son 3.961 partidos de StatsBomb Open Data correspondientes a múltiples competiciones y temporadas (competiciones 2, 7, 9, 11, 12, 16, 35, 37, 43, 44, 49, 53, 55, 72, 81, 87, 116, 131, 135, 182, 223, 1238, 1267 y 1470), totalizando 7.974.436 filas de acciones con balón. La validación se realizó con GroupKFold agrupado por partido, obteniendo AUC 0,895 y Brier 0,084 frente a una tasa base de 0,835. El bundle registra el commit de entrenamiento `12e5677e7301a7201c6c5c18160ef6a655bb5f23` y el estado del árbol (limpio para el bundle). Como salvaguarda de corrección, el modelo incluye un test de invariancia a la ubicación final de la acción que verifica el diseño end-blind.

## Capacidades

- Estimación de probabilidad de éxito para todos los tipos de acción con balón en SPADL: pases, conducciones, regates, tiros, entradas, despejes, controles, etc.
- Calibración probabilística por tipo de acción, con métricas de fiabilidad y calibración en la media registradas en `metrics.json`.
- Diseño end-blind verificado por test de invariancia: no utiliza la ubicación final de la acción.
- Política de valores faltantes: una característica no finita produce probabilidad NaN, nunca un valor fabricado.
- Integración con el pipeline VAEP a través de `VAEP.rate_adjusted` para eliminar el sesgo de resultado.
- Carga fail-closed con contrato de características, sonda de quiralidad y envoltorio SHA256.
- Sin dependencia de scikit-learn en tiempo de servicio (isotónica en numpy puro).
- No soporta tool calling, agentes, generación de texto, visión, audio ni capacidades multilingües.

## Casos de uso

- Valoración de acciones en análisis de rendimiento: el modelo proporciona la probabilidad de éxito previa a la acción que VAEP.rate_adjusted necesita para calcular el valor ajustado de cada acción, permitiendo comparar jugadores sin que el resultado observado contamine la evaluación.
- Scouting y comparación de jugadores: al eliminar el sesgo de resultado, las métricas derivadas permiten comparar la calidad de las decisiones de jugadores en contextos de equipo distintos, donde la tasa de éxito bruta favorece a quienes juegan en equipos fuertes.
- Modelado de riesgos en la toma de decisiones: la probabilidad calibrada por tipo de acción permite estimar la dificultad intrínseca de un pase o regate según geometría, parte del cuerpo y tiempo, útil para analizar la agresividad de un jugador.
- Investigación académica sobre sesgo de resultado: sirve como implementación de referencia reproducible del enfoque de Paul/Klemp/Memmert 2025, con procedencia registrada y artefactos verificables.
- Construcción de pipelines de datos de fútbol: al distribuirse como booster JSON sin pickle y con carga fail-closed, se integra en entornos de producción con requisitos de seguridad y reproducibilidad.
- Análisis de tipos de acción unilaterales: el modelo aprende la tasa base de acciones como despejes o malos controles, permitiendo contextualizar su éxito esperado en lugar de tratarlos como errores uniformes.
- Evaluación de modelos de finalización alternativos: el test de invariancia end-blind y las métricas por tipo sirven como referencia para validar que otros modelos no reintroduzcan información del resultado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUC (GroupKFold por partido, out-of-fold) | 0,895 |
| Brier score | 0,084 |
| Tasa base de éxito | 0,835 |
| Partidos de entrenamiento | 3.961 |
| Filas de acciones con balón | 7.974.436 |

No se han publicado resultados comparativos frente a otros modelos de finalización de acciones en la información disponible. Las métricas de fiabilidad por tipo de acción y la calibración en la media se encuentran en `metrics.json`, pero sus valores no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de árboles XGBoost, la inferencia se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: no aplica; no se requiere GPU para servir el modelo.
- Cabe en GPU consumer: no aplica (no usa GPU).
- Opciones de despliegue: carga mediante `silly_kicks.xsuccess.XSuccessModel.bundled()` con el booster JSON y la isotónica en numpy; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El tamaño del booster y el número de árboles no se publican, por lo que no es posible estimar el coste de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Metricas publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xSuccess v1 (silly-kicks) | XGBoost calibrado | End-blind, todos los tipos de acción | AUC 0,895; Brier 0,084 | no disponible | Hugging Face |
| Modelos VAEP originales (Decroos et al.) | Probabilístico / gradient boosting | Basados en SPADL, con posible uso del resultado | no disponible en esta ficha | no disponible | Repositorios académicos |
| Paul/Klemp/Memmert 2025 | Metodología de referencia | Corrección de sesgo de resultado | no disponible en esta ficha | no disponible | Publicación académica |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no admite instrucciones; cualquier uso fuera del pipeline VAEP/SPADL requiere adaptación.
- Depende del esquema SPADL y de StatsBomb Open Data; su validez fuera de esas competiciones y formatos de datos no está demostrada.
- El diseño end-blind es una decisión de corrección, no una limitación, pero implica que el modelo no puede aprovechar información del final de la acción aunque estuviera disponible legítimamente en otros contextos.
- Las probabilidades son NaN ante características no finitas; los pipelines consumidores deben manejar explícitamente ese caso.
- La licencia no está especificada en la información disponible, por lo que no puede confirmarse el uso comercial.
- No se publican el número de árboles, la profundidad ni el tamaño del booster, lo que dificulta estimar coste y latencia.
- El sesgo del modelo está acotado al sesgo presente en StatsBomb Open Data; no se documentan análisis de sesgo por competición, género o región.
- La validación es out-of-fold por partido, pero no se reportan resultados en un conjunto de test externo independiente.
- El autor y el repositorio tienen cero descargas y cero likes, sin historial de mantenimiento verificable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silly-kicks/xsuccess-v1
- Referencia metodológica: Paul/Klemp/Memmert 2025, "Beyond Outcome Bias" (no se proporciona URL en la información disponible)
- XGBoost (Chen & Guestrin 2016): referencia citada en NOTICE, sin URL en la información disponible
- Repositorio `silly_kicks` (paquete Python): no se proporciona URL en la información disponible
