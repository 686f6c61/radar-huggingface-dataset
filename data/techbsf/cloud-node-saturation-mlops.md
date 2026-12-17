# TechBsf/cloud-node-saturation-mlops

## Resumen

Cloud Node Saturation Risk Model es un modelo de regresión tabular desarrollado por TechBsf que estima una puntuación acotada de saturación de nodos cloud a partir de seis métricas de telemetría de infraestructura (uso de CPU, uso de memoria, tasa de peticiones, latencia p99, profundidad de cola y tiempo de actividad). Se trata de un prototipo orientado a la práctica de MLOps, no de un sistema de planificación de capacidad para producción.

El modelo es un `LinearRegression` de scikit-learn entrenado sobre 1.500 ejemplos sintéticos generados con semilla 42 y divididos en 70% entrenamiento, 15% validación y 15% prueba. La salida es una puntuación de regresión en el intervalo [0, 1], que no está calibrada como probabilidad. El artefacto se distribuye en formato `skops` (recomendado, sin pickle) y `joblib` (empleado por la API FastAPI), e incluye un servicio desplegado en Cloud Run y una demo interactiva en Hugging Face Spaces.

Su relevancia radica en que sirve como ejemplo completo de ciclo de vida MLOps: entrenamiento reproducible, selección de modelo con puerta de mejora frente a una alternativa XGBoost, empaquetado seguro con `skops`, API con validación de rangos de entrada y endpoints de diagnóstico (`/metrics`, `/drift`), todo con licencia MIT y código fuente público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión lineal (scikit-learn `LinearRegression`) sobre 6 características tabulares |
| Parametros totales | No disponible (modelo lineal; el número exacto de coeficientes no se declara, pero corresponde a 6 pesos más intercepto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `skops` (`model/model.skops`, recomendado) y `joblib` (`model/model.joblib`, usado por la API) |

## Arquitectura y entrenamiento

El modelo es una regresión lineal múltiple implementada con `LinearRegression` de scikit-learn (versión 1.7.2 indicada en el ejemplo de carga). Recibe seis características numéricas en un orden fijo: `cpu_utilization_pct` (0–100%), `memory_utilization_pct` (0–100%), `request_rate_rps` (0–10.000 peticiones/s), `p99_latency_ms` (0–5.000 ms), `queue_depth` (0–1.000) y `uptime_hours` (0–200.000 horas). La predicción se recorta al intervalo [0, 1] mediante `np.clip`.

El entrenamiento se realizó sobre 1.500 filas sintéticas del dataset `TechBsf/cloud-node-saturation-telemetry`, con semilla 42 y partición 70/15/15. Se evaluó también un candidato `XGBRegressor`, que solo se habría promovido si mejoraba el RMSE de validación cruzada de cinco pliegues del baseline lineal en al menos un 1%. No lo consiguió (RMSE medio de 0,030329 frente a 0,028475 del lineal), por lo que se seleccionó la regresión lineal. No se documenta uso de RLHF, DPO ni técnicas de aumento de datos más allá de la generación sintética.

## Capacidades

- Regresión tabular: estima una puntuación continua de saturación en [0, 1] a partir de seis métricas de infraestructura.
- Inferencia determinista y ligera: el artefacto es un estimador lineal de scikit-learn, con coste de cómputo mínimo.
- Carga segura de artefactos: soporte de `skops` para evitar el unpickling arbitrario de `joblib`.
- Servicio HTTP con validación: la API FastAPI acepta campos con nombre y valida sus límites; expone también `/metrics` y `/drift`.
- Explicabilidad básica: la demo en Spaces muestra la contribución de cada característica al resultado.
- No soporta generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Monitorización de saturación en clústeres cloud: el modelo consume métricas de CPU, memoria, latencia y cola para producir una puntuación acotada que puede alimentar paneles de observabilidad y alertas tempranas de degradación.
- Práctica de MLOps de extremo a extremo: el repositorio incluye pipeline de entrenamiento, pruebas, empaquetado con `skops`, API FastAPI y despliegue en Cloud Run, lo que lo convierte en un caso de estudio reproducible para formación de equipos.
- Evaluación de estrategias de selección de modelo: la puerta de promoción frente a XGBoost (mejora mínima del 1% en RMSE de validación cruzada) sirve como plantilla para decidir entre un baseline simple y un modelo más complejo.
- Detección de deriva en producción: los endpoints `/metrics` y `/drift` permiten experimentar con diagnósticos de deriva de características, aunque su almacenamiento es local al proceso.
- Integración en pipelines de CI/CD como smoke test: al ser un modelo lineal con artefacto pequeño y carga rápida, puede usarse para validar el flujo completo de empaquetado, despliegue y consumo de una API de inferencia.
- Docencia y demostración interactiva: la demo en Hugging Face Spaces calcula la puntuación en el navegador a partir de los parámetros exportados y visualiza la contribución de cada característica, útil para explicar modelos lineales en contextos de infraestructura.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card (no verificados):

| Metrica | Valor | Conjunto |
|---|---:|---|
| Test RMSE | 0,0285 | Split de prueba sintético (`compute_capacity.csv`) |
| Test MAE | 0,0222 | Split de prueba sintético |
| Test R² | 0,8898 | Split de prueba sintético |

Comparación interna de selección de modelo (RMSE medio de validación cruzada de cinco pliegues):

| Modelo | RMSE CV medio | Decisión |
|---|---:|---|
| LinearRegression | 0,028475 | Seleccionado |
| XGBRegressor | 0,030329 | Rechazado |

Estas métricas describen únicamente el rendimiento sobre el split sintético de prueba y no deben interpretarse como evidencia de rendimiento en datos reales.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un estimador lineal de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier equipo: el repositorio ocupa 0,0 GB y el artefacto es de tamaño reducido, por lo que puede ejecutarse en portátiles, contenedores pequeños o funciones serverless.
- Opciones de despliegue: la model card documenta una API FastAPI desplegada en Google Cloud Run; también puede servirse con cualquier framework Python que cargue el artefacto `skops` o `joblib`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Al ser una regresión lineal, la latencia de inferencia es del orden de microsegundos a milisegundos en CPU, pero no se publican mediciones.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de terceros en la información disponible. La única comparación documentada es interna, frente a un `XGBRegressor` candidato del mismo autor (ver sección de benchmarks), donde la regresión lineal obtuvo un RMSE de validación cruzada ligeramente inferior.

## Limitaciones y advertencias

- Los datos de entrenamiento y evaluación son sintéticos; el rendimiento en telemetría real de nodos cloud no está validado.
- La puntuación se recorta a [0, 1] y no está calibrada como probabilidad, por lo que no debe interpretarse como riesgo probabilístico.
- El modelo está pensado para demostración y práctica de MLOps, no para planificación de capacidad ni decisiones operativas en producción.
- La API de Cloud Run escala a cero y puede generar costes de uso o de almacenamiento de artefactos fuera de las cuotas gratuitas de Google Cloud.
- La monitorización es demostrativa: `/metrics` y `/drift` son locales al proceso y se reinician cuando la instancia de Cloud Run se detiene o reinicia; no hay almacén duradero de métricas ni alertas.
- La carga de `model.joblib` implica unpickling, que puede ejecutar código; la model card recomienda usar `model.skops` y revisar los tipos no confiables antes de cargar.
- Licencia MIT: permite uso comercial, pero la ausencia de validación con datos reales desaconseja su empleo directo en producción sin reentrenamiento y evaluación adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TechBsf/cloud-node-saturation-mlops
- Dataset de entrenamiento: https://huggingface.co/datasets/TechBsf/cloud-node-saturation-telemetry
- Demo interactiva en Spaces: https://huggingface.co/spaces/TechBsf/cloud-node-saturation-mlops-demo
- API FastAPI en Cloud Run (Swagger UI): https://node-saturation-api-fp6clzw5ga-od.a.run.app/docs
- Código fuente en GitHub: https://github.com/TechBsf/cloud-node-saturation-mlops
- Artefacto `skops`: https://huggingface.co/TechBsf/cloud-node-saturation-mlops/resolve/main/model/model.skops
- Artefacto `joblib`: https://huggingface.co/TechBsf/cloud-node-saturation-mlops/resolve/main/model/model.joblib
