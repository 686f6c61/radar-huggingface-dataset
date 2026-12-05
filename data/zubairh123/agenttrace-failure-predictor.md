# zubairH123/agenttrace-failure-predictor

## Resumen

AgentTrace Failure Predictor es un conjunto de artefactos de clasificación tabular publicados por Zubair Hussain (usuario zubairH123) que estiman la probabilidad de fallo de la siguiente llamada en un agente basado en MCP (Model Context Protocol). No es un modelo de lenguaje: son cuatro clasificadores clásicos ajustados sobre 12 características numéricas de trazas de agentes, empaquetados con una CLI en Rust sin dependencias externas que cubre generación, entrenamiento, inferencia y evaluación.

El paquete incluye cuatro variantes: una constante de prevalencia (baseline), regresión logística, naive Bayes con histogramas y stumps de decisión con boosting. Según los resultados de referencia, la regresión logística obtiene el mejor ROC-AUC en held-out (0,8546) mientras que los stumps con boosting logran el mejor Brier score (0,1457). Los pesos se distribuyen en un formato de texto plano propio, no en SafeTensors, PyTorch ni Transformers.

Es relevante como ejemplo de "modelo" para observabilidad de agentes: permite puntuar llamadas individuales de un agente y detectar riesgo de fallo antes de ejecutarlas. No obstante, el propio autor advierte que se trata de una probabilidad simulada sobre datos sintéticos y que no debe usarse para decisiones de producción sin validación con trazas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificadores tabulares clásicos: constante, regresión logística, naive Bayes con histogramas, stumps de decisión con boosting |
| Parametros totales | No disponible (cuatro artefactos; el número de coeficientes depende de las 12 características de entrada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de 12 características numéricas) |
| Tipos de cuantizacion | No disponible (no se documentan; los pesos son texto plano) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | Apache-2.0 (propuesta por el autor) |
| Formato de pesos | Formato de texto plano propio (no Transformers, no PyTorch, no SafeTensors) |

## Arquitectura y entrenamiento

El modelo no es una red neuronal ni un transformer. Se compone de cuatro clasificadores binarios ajustados sobre la vista v1 "core" del dataset AgentTrace-Bench 2027, que aporta 12 características numéricas por muestra. Las variantes son: una constante de prevalencia como baseline, una regresión logística, un naive Bayes con histogramas y un ensamble de stumps de decisión con boosting. Los pesos descargables se ajustaron con una implementación de referencia en NumPy.

El dataset v2 de 5,54 GB es un enriquecimiento sintético del core v1, no datos de entrenamiento independientes, y según el autor los resultados del benchmark no cambian. La CLI en Rust incluida implementa generación, entrenamiento, inferencia y puntuación de benchmarks sin dependencias, pero el autor reconoce que la compilación nativa, los tests, la carga de pesos y la paridad numérica no se han verificado en el entorno de publicación. No se documentan RLHF, DPO ni ninguna técnica de alineación.

## Capacidades

- Clasificación binaria tabular: estima la probabilidad de fallo de la siguiente llamada de un agente a partir de 12 características numéricas.
- Predicción con umbral: permite convertir el score en etiqueta aplicando un umbral seleccionado en validación (0,37 para la regresión logística).
- Entrenamiento reproducible: la CLI en Rust permite regenerar y reajustar los cuatro artefactos.
- Evaluación integrada: incluye puntuación de benchmarks (accuracy, F1, ROC-AUC, average precision, Brier).
- Sin dependencias externas: la CLI no requiere crates de terceros ni runtime de ML.
- Compatibilidad con la vista core de AgentTrace-Bench 2027 (12 características numéricas).
- No soporta tool calling, agentes multi-paso, generación de texto, visión, audio ni capacidades multilingües.

## Casos de uso

- Observabilidad de agentes MCP: puntuar cada llamada planificada de un agente y registrar el score para detectar patrones de riesgo antes de ejecutar la acción.
- Enrutado defensivo en pipelines agénticos: usar el score como señal para derivar la llamada a un modo de reintento, a una revisión humana o a un fallback cuando supera el umbral de 0,37.
- Investigación sobre fiabilidad de agentes: comparar la prevalencia base con clasificadores ajustados para estudiar qué características numéricas de la traza predicen mejor el fallo.
- Docencia en ML tabular: ejemplo completo y ligero (regresión logística, naive Bayes, boosting) con CLI propia para ilustrar el ciclo completo de ajuste y evaluación.
- Baseline en experimentos de AgentTrace-Bench: usar la constante de prevalencia o la regresión logística como referencia contra la que medir nuevos modelos.
- Prototipado en Rust: integrar la CLI o el formato de pesos en un servicio Rust existente para experimentar con puntuación de trazas sin añadir un stack de Python.
- Validación de esquemas de trazas: emplear la inferencia para comprobar que las 12 características se extraen correctamente de trazas nuevas antes de entrenar modelos propios.

## Benchmarks y rendimiento

Métricas held-out publicadas por el autor en la model card:

| Modelo | Accuracy | F1 | ROC-AUC | Avg precision | Brier |
|---|---:|---:|---:|---:|---:|
| constant | 0,3430 | 0,5108 | 0,5000 | 0,3430 | 0,2254 |
| logistic | 0,7735 | 0,7042 | 0,8546 | 0,7604 | 0,1563 |
| naive_bayes | 0,7577 | 0,6932 | 0,8450 | 0,7371 | 0,1945 |
| boosted_stumps | 0,7717 | 0,7005 | 0,8512 | 0,7545 | 0,1457 |

No se han publicado resultados de latencia, throughput ni rendimiento nativo en Rust; el autor indica explícitamente que no reclama resultados de GPU ni de rendimiento nativo.

## Requisitos de hardware

- VRAM: no aplica; el modelo es tabular y no requiere GPU.
- GPU recomendadas: ninguna; la inferencia es puramente CPU.
- Cabe en cualquier CPU consumer; el coste dominante es el arranque de la CLI en Rust.
- Despliegue: CLI en Rust incluida (`cargo run --release -- predict models/logistic.txt ...`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; el autor no reporta mediciones y advierte que la compilación nativa y los tiempos no se han verificado en el entorno del artefacto.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (predictores tabulares de fallo de agentes MCP publicados en Hugging Face). Como referencia interna, dentro del propio paquete la regresión logística lidera en ROC-AUC (0,8546) y los stumps con boosting en Brier (0,1457), frente a naive Bayes (0,8450 / 0,1945) y la constante (0,5000 / 0,2254).

## Limitaciones y advertencias

- El score es una probabilidad simulada sobre datos sintéticos, no una probabilidad calibrada de riesgo en producción.
- El autor desaconseja explícitamente su uso para decisiones de producción sin validación con trazas reales.
- El dataset v2 de 5,54 GB es un enriquecimiento sintético del core v1, no datos independientes; los resultados del benchmark no se actualizan con él.
- La compilación nativa en Rust, los tests, la carga de pesos y la paridad numérica no se han verificado en el entorno de publicación.
- El formato de pesos es propio y en texto plano; no es interoperable con Transformers, PyTorch ni SafeTensors.
- No procesa texto ni lenguaje natural: solo 12 características numéricas en un orden fijo documentado en `docs/SCHEMA.md`.
- Licencia Apache-2.0 propuesta, no confirmada de forma definitiva por el autor.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.
- No hay soporte de GPU, tool calling, agentes multi-paso, visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zubairH123/agenttrace-failure-predictor
- Dataset AgentTrace-Bench 2027 (vista core): https://huggingface.co/datasets/zubairH123/agenttrace-bench-2027
- Documentación de esquema y autoría: referenciada en el repositorio como `docs/SCHEMA.md`, `docs/AUTHORSHIP.md` y `docs/COVERAGE_AND_TEST_CASES.md` (no se proporcionan URL directas)
- Resultados de referencia: `benchmarks/reference_results.csv` incluido en el repositorio del modelo
