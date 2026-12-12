# nums-ai/causilo-1.5

## Resumen

Causilo 1.5 es un modelo fundacional preentrenado para datos tabulares desarrollado por Nums AI Inc., sucesor de Causilo 1.0. A diferencia de los modelos de lenguaje, Causilo 1.5 resuelve tareas de clasificación y regresión sobre conjuntos de datos tabulares, exponiendo una interfaz compatible con scikit-learn (`CausiloClassifier` y `CausiloRegressor`) que abstrae el proceso de entrenamiento e inferencia. El modelo se distribuye en dos variantes: la versión completa (por defecto) y una variante Light accesible mediante `mode="light"`.

El modelo se publica como un checkpoint preentrenado que se descarga y cachea automáticamente en el primer `fit`, sin necesidad de cuenta en Hugging Face. El repositorio contiene dos submodelos independientes, uno para clasificación y otro para regresión, cada uno con su `config.json` y `model.safetensors`. La librería cliente `causilo` se distribuye bajo licencia Apache-2.0, mientras que los pesos del modelo quedan sujetos a la Nums AI Model License, con restricciones para uso comercial y servicios alojados.

Su relevancia actual radica en los resultados reportados: Causilo 1.5 alcanza el primer puesto en diez benchmarks tabulares citados en la model card (TabArena Full, BeyondArena Core2K, ScoringBench, MulTaBench Image, MulTaBench Text, RamanBench, STRABLE, TabBench-Bio, TabBioMed y TALENT), lo que lo posiciona como referencia en el estado del arte de aprendizaje automático tabular. El informe técnico está disponible en arXiv (2612.08668).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional tabular; detalles en el informe tecnico arXiv:2612.08668) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | configurable mediante `max_context`; por defecto `None` (usa todas las filas de entrenamiento elegibles); ejemplo documentado de `max_context=200_000` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; opera sobre datos tabulares) |
| Licencia | pesos: Nums AI Model License; codigo y wheel: Apache-2.0 |
| Formato de pesos | safetensors (`classifier/model.safetensors`, `regressor/model.safetensors`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Se describe como un modelo fundacional tabular preentrenado que soporta clasificación y regresión mediante una interfaz tipo scikit-learn. El repositorio incluye dos checkpoints separados por tarea (clasificador y regresor), cada uno con su configuración y pesos en safetensors. La documentación remite al informe técnico (arXiv:2612.08668) para los detalles de arquitectura y entrenamiento, que no se reproducen en la información disponible.

En cuanto al procedimiento de uso, el modelo emplea por defecto todas las filas de entrenamiento elegibles (`max_context=None`), con la posibilidad de limitar el contexto de entrenamiento mediante el parámetro `max_context`. Existe una variante Light (`mode="light"`) que reduce presumiblemente el coste computacional, aunque la model card no especifica en qué consiste dicha reducción. No se dispone de información sobre volumen de datos de preentrenamiento, composición del dataset ni técnicas de ajuste (RLHF, DPO u otras).

## Capacidades

- Clasificación tabular: estimación de etiquetas discretas y probabilidades por clase mediante `predict_proba`.
- Regresión tabular: predicción de variables objetivo continuas mediante `predict`.
- Interfaz compatible con scikit-learn: integración directa en pipelines existentes de Python mediante `fit`, `predict` y `predict_proba`.
- Gestión de contexto de entrenamiento configurable: uso de todas las filas elegibles por defecto o muestreo mediante `max_context`.
- Variante Light: modo de ejecución reducido para escenarios con menores requisitos.
- Soporte para uso offline: carga de checkpoints locales según la documentación del repositorio.
- Compatibilidad con Python 3.10–3.14.
- Datos multimodales tabulares: los benchmarks MulTaBench Image y MulTaBench Text sugieren evaluación sobre datos tabulares con componentes de imagen y texto, aunque la model card no detalla el mecanismo.
- No se documentan capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Predicción de riesgo crediticio: el modelo puede entrenarse sobre históricos de solicitudes con variables tabulares (ingresos, historial, ratio de endeudamiento) y producir probabilidades calibradas por clase mediante `predict_proba`, integrándose en el flujo de decisión existente vía scikit-learn.
- Detección de fraude en transacciones: clasificación binaria sobre registros tabulares de operaciones, aprovechando el uso por defecto de todas las filas de entrenamiento para capturar patrones en volúmenes grandes de datos históricos.
- Mantenimiento predictivo industrial: regresión sobre lecturas de sensores tabulares (temperatura, vibración, presión) para estimar vida útil restante de componentes, con la variante Light para despliegues con recursos limitados.
- Predicción de abandono de clientes (churn): clasificación sobre datos de uso y facturación para identificar clientes con alta probabilidad de baja, usando `predict_proba` para priorizar campañas de retención.
- Estimación de precios y valoración: regresión sobre atributos tabulares de inmuebles, vehículos u otros activos para generar tasaciones automáticas en flujos de backoffice.
- Análisis de datos biomédicos: los benchmarks TabBench-Bio y TabBioMed indican evaluación específica en dominios biomédicos, lo que respalda su uso en clasificación de registros clínicos tabulares o predicción de outcomes, siempre con las cautelas regulatorias correspondientes.
- Investigación académica en aprendizaje tabular: uso como baseline de referencia en experimentos comparativos, dado su primer puesto en los diez benchmarks citados y su disponibilidad para investigación no comercial bajo la licencia de pesos.
- Procesamiento de datos tabulares con componentes de imagen o texto: los resultados en MulTaBench Image y MulTaBench Text sugieren aplicabilidad en conjuntos tabulares heterogéneos, aunque la model card no detalla el mecanismo de tratamiento.

## Benchmarks y rendimiento

Resultados reportados en la model card (Elo y posición en cada leaderboard):

| Benchmark | Causilo 1.5 | Causilo 1.5 (Light) |
|---|---:|---:|
| TabArena Full | #1 · 2.037,1 (E8) | #3 · 1.976,8 (E1) |
| BeyondArena Core2K | #1 · 1.454,5 | #3 · 1.390,7 |
| ScoringBench | #1 · 2.284,0 | #3 · 2.205,9 |
| MulTaBench Image | #1 · 1.881,3 | #2 · 1.840,4 |
| MulTaBench Text | #1 · 1.818,7 | #3 · 1.786,1 |
| RamanBench | #1 · 1.525,8 | #3 · 1.523,4 |
| STRABLE | #1 · 1.876,1 | #2 · 1.825,5 |
| TabBench-Bio | #1 · 1.251,0 | #3 · 1.229,0 |
| TabBioMed | #1 · 1.515,7 | #2 · 1.499,3 |
| TALENT | #1 · 1.979,0 | #3 · 1.931,3 |

Notas de la model card: RamanBench usa el leaderboard oficial v1 en la primera aparición de Causilo 1.5; el resto de filas salvo TabArena y RamanBench usan los valores por defecto de Causilo 1.5.1. La figura de la frontera de Pareto de TabArena (Figura 7) ajusta las cuatro configuraciones de Causilo conjuntamente con el pool de referencia, por lo que sus valores de Elo difieren de la fila del leaderboard. Las mediciones de Causilo se realizaron en una RTX PRO 6000 Blackwell con KV caching desactivado; los tiempos de los competidores usan estimaciones publicadas de TabArena.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: la model card cita mediciones en una RTX PRO 6000 Blackwell; no se especifican otras GPU recomendadas.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio (2,2 GB) incluye ambos checkpoints completos (clasificador y regresor), pero no se detalla la huella en memoria durante la inferencia.
- Opciones de despliegue: librería `causilo` desde PyPI (Python 3.10–3.14), con soporte de checkpoints locales para uso offline; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card indica que las comparaciones de runtime en TabArena usan estimaciones publicadas, sin cifras propias detalladas.
- Almacenamiento: el checkpoint se descarga y cachea automáticamente en el primer `fit`.

## Comparativa con modelos similares

La model card no identifica modelos competidores concretos por nombre ni ofrece una tabla comparativa de especificaciones. Los benchmarks citados (TabArena, BeyondArena, ScoringBench, etc.) incluyen pools de referencia con otros métodos, pero sus resultados individuales no se reproducen en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Causilo 1.5 | no disponible | configurable (`max_context`) | #1 en 10 benchmarks tabulares citados | Nums AI Model License (pesos) | Hugging Face + PyPI |
| Causilo 1.5 (Light) | no disponible | configurable (`max_context`) | #2–#3 en los mismos benchmarks | Nums AI Model License (pesos) | Hugging Face + PyPI |
| Causilo 1.0 | no disponible | no disponible | no disponible | no disponible | Hugging Face (predecesor) |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva para producción: el uso comercial o en producción del modelo, derivados o salidas requiere una licencia separada de Nums AI; la licencia solo permite investigación no comercial, pruebas, evaluación, experimentación y modificaciones.
- Servicios alojados restringidos: los servicios gestionados, API o SaaS requieren licencia separada, con independencia de la afiliación institucional del usuario.
- Redistribución: se permite la redistribución gratuita de copias originales y derivados para investigación bajo la Sección 3, con obligación de incluir la licencia, avisos e información de modificaciones.
- Idiomas y datos textuales: no se documentan capacidades de procesamiento de lenguaje natural; el modelo opera sobre datos tabulares, por lo que no debe emplearse para tareas de generación de texto.
- Sesgos: no se documentan análisis de sesgo ni medidas de mitigación en la información disponible; en aplicaciones sensibles (crédito, salud) será necesario evaluar el comportamiento por subgrupos.
- Alucinación y calibración: no se aportan métricas de calibración de probabilidades ni análisis de error; en clasificación con `predict_proba` conviene validar la calibración antes de usar las probabilidades en decisiones automatizadas.
- Arquitectura no documentada: la ausencia de detalles sobre arquitectura y entrenamiento en la model card limita la auditabilidad; es necesario consultar el informe técnico arXiv:2612.08668.
- Consumo de contexto: el uso por defecto de todas las filas elegibles puede implicar costes computacionales elevados en datasets grandes; se recomienda ajustar `max_context` en esos casos.
- Dependencia de la librería: el uso requiere la librería `causilo` (Apache-2.0) y una versión de Python entre 3.10 y 3.14.
- Cambios entre versiones: los resultados de benchmark mezclan valores por defecto de Causilo 1.5.1 y resultados archivados de 1.5.0; conviene verificar la versión exacta al reproducir cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nums-ai/causilo-1.5
- Modelo predecesor (Causilo 1.0): https://huggingface.co/nums-ai/causilo
- Artículo de lanzamiento: https://nums.world/blog/causilo-1-5/
- Informe técnico (arXiv): https://arxiv.org/abs/2612.08668
- Repositorio de código: https://github.com/nums-ai/causilo
- Documentación de checkpoints locales: https://github.com/nums-ai/causilo/blob/main/docs/checkpoints.md#download-and-load
- Paquete PyPI: https://pypi.org/project/causilo/
- Resultados detallados de benchmarks: https://huggingface.co/nums-ai/causilo-1.5/blob/main/benchmarks/README.md
- Leaderboard en vivo de TabArena: https://huggingface.co/spaces/TabArena/leaderboard
- Resultados archivados de Causilo 1.5.0 (TabArena): https://huggingface.co/nums-ai/causilo-1.5/tree/4ca2275bae85014a19422e8c18fcf8f24c5c14e1/benchmarks/tabarena
- Leaderboard de RamanBench: https://huggingface.co/spaces/HTW-KI-Werkstatt/RamanBench
