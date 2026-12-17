# zubairH123/agenttrace-failure-predictor

## Resumen

AgentTrace Failure Predictor es un conjunto de cuatro clasificadores tabulares ligeros (prevalencia constante, regresión logística, naive Bayes por histogramas y stumps potenciados por gradiente) publicados por Zubair Hussain bajo licencia Apache-2.0. El modelo no es una red neuronal ni un transformer: se trata de baselines estadísticos entrenados sobre datos sintéticos de telemetría de agentes, con el objetivo de predecir la probabilidad de fallo en la siguiente llamada (next-call failure) de un agente basado en MCP.

El artefacto principal, la regresión logística, se distribuye en un formato de pesos de texto plano propio, acompañado de una CLI en Rust sin dependencias que implementa generación, entrenamiento, inferencia y puntuación de benchmarks. El modelo consume 12 características numéricas de la vista core del dataset AgentTrace-Bench 2027 y produce una probabilidad de fallo que puede convertirse en clasificación binaria aplicando un umbral de 0,37 seleccionado en validación.

Su relevancia es acotada y experimental: sirve como referencia reproducible para investigar observabilidad de agentes y predicción de fallos, pero el propio autor advierte de que no debe usarse en decisiones de producción sin validación sobre trazas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificadores tabulares estadísticos (regresión logística, naive Bayes por histogramas, stumps potenciados por gradiente, prevalencia constante) |
| Parametros totales | No disponible (modelos lineales/árboles; el número de parámetros no se reporta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 12 características numéricas) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Inglés (según la model card; los datos de entrada son numéricos) |
| Licencia | Apache-2.0 |
| Formato de pesos | Texto plano propio (no Transformers, no PyTorch, no SafeTensors) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de red neuronal. Se compone de cuatro artefactos ajustados sobre un espacio de características tabular de 12 variables numéricas extraídas de la vista core de AgentTrace-Bench 2027: prevalencia constante, regresión logística, naive Bayes por histogramas y stumps de decisión potenciados por gradiente. Los pesos descargables se ajustaron con una implementación de referencia en NumPy; la CLI en Rust reproduce generación, entrenamiento, inferencia y puntuación, y según la model card las comprobaciones de paridad con ficheros golden pasaron en GitHub Actions, aunque las métricas predictivas reportadas siguen siendo las de la referencia NumPy.

El dataset de entrenamiento es sintético (AgentTrace-Bench 2027, configuración core). La model card indica que la versión v2 del dataset (5,54 GB de trazas) es un enriquecimiento sintético de la vista core y no constituye datos de entrenamiento independientes nuevos; los resultados del benchmark no cambian. No se reporta número de tokens, composición detallada del dataset ni uso de RLHF o DPO, ya que no aplica a este tipo de modelo.

## Capacidades

- Clasificación tabular binaria: estima la probabilidad de fallo de la siguiente llamada de un agente a partir de 12 características numéricas.
- Predicción de fallos en flujos agénticos con MCP (Model Context Protocol) sobre datos sintéticos.
- Puntuación de benchmarks y generación de métricas reproducibles mediante la CLI en Rust incluida.
- Entrenamiento e inferencia locales sin dependencias externas (CLI en Rust).
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso; es un componente de observabilidad, no un agente.
- Capacidades multilingües: no aplica (entradas numéricas; la model card declara inglés).

## Casos de uso

- Investigación en observabilidad de agentes: usar el modelo como baseline reproducible para comparar predictores de fallo en trazas sintéticas de agentes MCP, aprovechando su licencia Apache-2.0 y su CLI sin dependencias.
- Evaluación académica de clasificadores tabulares: emplear los cuatro artefactos (constante, logística, naive Bayes, stumps) como referencia para medir mejoras de modelos más complejos sobre el mismo dataset AgentTrace-Bench 2027.
- Prototipado de sistemas de alerta temprana: integrar la probabilidad de fallo como señal experimental en pipelines de telemetría para estudiar umbrales de alerta (el umbral de referencia es 0,37 para la regresión logística).
- Reproducción de experimentos: ejecutar la CLI en Rust para regenerar predicciones y puntuaciones de benchmark en entornos sin GPU ni framework de deep learning.
- Educación en machine learning aplicado: ilustrar el ciclo completo de ajuste, validación y selección de umbral con un caso real de clasificación tabular.
- Comparación de calibración probabilística: usar los stumps potenciados por gradiente (mejor Brier, 0,1457) frente a la regresión logística (mejor ROC-AUC, 0,8546) para estudiar el compromiso entre discriminación y calibración.
- Filtrado previo en entornos de simulación: aplicar el predictor sobre trazas sintéticas para priorizar qué llamadas revisar manualmente antes de validar con datos reales.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de AgentTrace-Bench 2027 Core (configuración core), según el model-index y la model card. Ninguno está marcado como verificado (`verified: false`).

| Modelo | Accuracy | F1 | ROC-AUC | Avg precision | Brier |
|---|---:|---:|---:|---:|---:|
| constant | 0,3430 | 0,5108 | 0,5000 | 0,3430 | 0,2254 |
| logistic | 0,7735 | 0,7042 | 0,8546 | 0,7604 | 0,1563 |
| naive_bayes | 0,7577 | 0,6932 | 0,8450 | 0,7371 | 0,1945 |
| boosted_stumps | 0,7717 | 0,7005 | 0,8512 | 0,7545 | 0,1457 |

La regresión logística obtiene el mayor ROC-AUC (0,8546) y la mayor accuracy (0,7735); los stumps potenciados por gradiente obtienen el mejor Brier (0,1457).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo es tabular y de tamaño reducido (pesos en texto plano).
- GPU recomendadas: no aplica.
- Cabe en cualquier CPU consumer; la CLI en Rust está diseñada para ejecutarse sin dependencias.
- Opciones de despliegue: CLI en Rust incluida en el repositorio (`cargo run --release -- predict models/logistic.txt ...`). No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no se reportan resultados de rendimiento nativo en Rust; la model card indica explícitamente que no se reclaman resultados de rendimiento nativo ni de GPU.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con modelos externos; los únicos puntos de comparación son los cuatro artefactos internos del propio paquete (constante, logística, naive Bayes y stumps potenciados), cuyas métricas figuran en la tabla de benchmarks.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo está destinado a investigación y educación, no a decisiones de producción sin validación sobre trazas reales.
- La predicción es una probabilidad simulada de fallo en la siguiente llamada; no es una puntuación de riesgo calibrada para producción.
- Entrenado exclusivamente con datos sintéticos (AgentTrace-Bench 2027); el sesgo y la distribución de los datos reales pueden diferir sustancialmente.
- La versión v2 del dataset (5,54 GB) es un enriquecimiento sintético de la vista core y no aporta datos independientes nuevos.
- Los pesos usan un formato de texto plano propio, no compatible con Transformers, PyTorch ni SafeTensors; no hay widget de inferencia alojado.
- Las métricas reportadas son de la referencia NumPy y no están verificadas (`verified: false`); la compilación nativa en Rust y los tiempos no se han verificado en el entorno del artefacto.
- Sin soporte de GPU, sin cuantización y sin capacidades de lenguaje natural; no es adecuado para tareas de generación, razonamiento o visión.
- Licencia Apache-2.0: permite uso comercial, pero la advertencia del autor sobre validación previa debe respetarse en cualquier despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zubairH123/agenttrace-failure-predictor
- Dataset AgentTrace-Bench 2027: https://huggingface.co/datasets/zubairH123/agenttrace-bench-2027
- Repositorio y CI en Rust: https://github.com/Zubair-hussain/agenttrace-bench-rs/actions
- Perfil del autor: https://huggingface.co/zubairH123
- DOI: 10.57967/hf/12172
- Esquema de entrada: docs/SCHEMA.md (referenciado en la model card, no enlazado con URL completa)
