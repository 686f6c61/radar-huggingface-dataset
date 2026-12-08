# OneScience-Group/WeatherBench2

## Resumen

WeatherBench2 no es un modelo de lenguaje ni un modelo meteorológico entrenado, sino un *benchmark* de evaluación para modelos globales de predicción meteorológica basados en datos. Lo proponen equipos de Google Research, Google DeepMind y ECMWF, y se describe en el artículo arXiv:2308.15560. El repositorio de Hugging Face `OneScience-Group/WeatherBench2` es una reproducción de ingeniería independiente de las especificaciones públicas del benchmark, empaquetada con scripts de datos sintéticos, entrenamiento, inferencia, evaluación y visualización para poder validar el pipeline completo.

El benchmark evalúa pronósticos globales de uno a catorce días sobre una rejilla común de 1,5 grados, empleando pronósticos de 2020 procedentes de ERA5, IFS y varios sistemas data-driven. Cubre cuatro familias de diagnóstico: determinista (RMSE, ACC, sesgo, SEEPS), probabilístico de conjunto (CRPS y ratio spread-skill), diagnóstico de sesgo y diagnóstico espectral por escalas espaciales.

Su relevancia actual es que estandariza la comparación entre modelos meteorológicos neuronales y los sistemas físicos operativos del ECMWF, algo imprescindible para que la comunidad pueda medir avances de forma reproducible. El repositorio no incluye pesos preentrenados: es un benchmark, no un modelo único, y por tanto no existe un artefacto oficial de pesos unificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (benchmark de evaluación; el repositorio incluye un baseline compacto entrenable, sin arquitectura especificada) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | en (documentación y model card) |
| Licencia | Apache 2.0 (repositorio); los datos ERA5, IFS y de los sistemas participantes quedan sujetos a sus propias licencias y términos de uso |
| Formato de pesos | No disponible; no se incluyen pesos en `weight/`. Los checkpoints de entrenamiento se guardan como `.pt` (PyTorch) y las predicciones como `.npz` |

## Arquitectura y entrenamiento

El repositorio no documenta una arquitectura de red concreta. Se trata de una reproducción de ingeniería del benchmark WeatherBench2, con un baseline compacto que puede entrenarse mediante `scripts/train.py` en modo monoproceso o con `torchrun --standalone --nproc_per_node=2` en modo multiproceso. El framework declarado es PyTorch. Los resultados de entrenamiento se escriben en `result/checkpoints/weatherbench2.pt` y `result/training/metrics.json`.

Los datos de evaluación son pronósticos globales de 2020 de ERA5, IFS y varios sistemas data-driven, remuestreados a una rejilla común de 1,5 grados. Para validación rápida, el repositorio genera datos sintéticos con `scripts/fake_data.py`, que conservan las ocho variables principales y la dimensión de conjunto, reduciendo el número de pasos temporales y el tamaño de la rejilla. La inferencia produce un conjunto con forma `[8,8,8,24,48]`, guardado en `result/output/predictions.npz`. No se especifican en la información disponible el volumen de tokens, la composición detallada del dataset ni si hubo RLHF o DPO, algo que no aplica a un benchmark de este tipo.

## Capacidades

- Evaluación determinista de pronósticos globales: RMSE, ACC, sesgo y SEEPS.
- Evaluación probabilística de conjuntos: CRPS y ratio spread-skill.
- Diagnóstico de conjuntos: comparación de medias de conjunto, dispersión y habilidad predictiva.
- Diagnóstico de sesgo por variable y región.
- Diagnóstico espectral para evaluar la calidad del pronóstico según la escala espacial.
- Evaluación de horizontes de pronóstico de uno a catorce días.
- Generación de mapas espaciales de error y gráficos comparativos (`result/evaluation/comparison.png`).
- Ejecución validada en el ecosistema ModelScope/OneCode para datos, entrenamiento, inferencia, evaluación y visualización.
- Entrenamiento multi-GPU mediante `torchrun` para validar el baseline.
- Soporte de GPU y de aceleradores DCU (requiere DTK 25.04.2 o versión compatible).
- No incluye tool calling, agentes, capacidades multimodales ni modo de razonamiento; no es un modelo generativo de propósito general.

## Casos de uso

- Evaluación determinista de un modelo meteorológico neuronal: se calculan RMSE, ACC, sesgo y SEEPS sobre la rejilla de 1,5 grados y se comparan con IFS y ERA5 para horizontes de 1 a 14 días, lo que permite situar el modelo frente a la referencia operativa.
- Evaluación probabilística de pronósticos de conjunto: el cálculo de CRPS y del ratio spread-skill permite detectar si un ensemble está infra o sobredisperso, un diagnóstico clave antes de desplegar un sistema probabilístico.
- Diagnóstico espectral de modelos data-driven: el análisis por escalas espaciales revela si el modelo suaviza en exceso las estructuras de mesoescala, un problema habitual en modelos neuronales entrenados con pérdidas MSE.
- Validación de pipelines de investigación: los scripts de datos sintéticos, entrenamiento, inferencia y evaluación permiten verificar de extremo a extremo una implementación antes de lanzar experimentos costosos con datos reales.
- Reproducción de resultados publicados: al ser una reproducción de las especificaciones públicas, sirve para contrastar implementaciones propias contra una referencia reproducible con licencia Apache 2.0.
- Formación y docencia en ciencias de la Tierra computacionales: el baseline compacto y la configuración de muestra pequeña permiten ejecutar el ciclo completo en CPU para validación de conectividad y en GPU/DCU para experimentos reales.
- Integración en entornos con aceleradores nacionales: la variante `onescience[earth-dcu]` facilita desplegar la evaluación en clústeres DCU con DTK 25.04.2, habituales en ciertos centros de cálculo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio genera sus propias métricas de evaluación (RMSE, CRPS y ratio spread-skill) en `result/evaluation/metrics.json`, pero no se proporcionan valores numéricos de referencia en la model card.

## Requisitos de hardware

- GPU o DCU recomendadas para entrenamiento e inferencia; la CPU solo se contempla para validación de conectividad con la configuración de muestra pequeña por defecto.
- VRAM estimada: no disponible. Depende del tamaño de la rejilla, del número de variables y de la profundidad del baseline, parámetros que no se detallan.
- GPU recomendadas: no disponible. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible.
- Aceleradores DCU: requieren DTK 25.04.2 o una versión compatible recomendada por OneScience.
- Despliegue: scripts propios de PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`), con soporte de `torchrun` para multi-GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de carga.
- Latencia y throughput: no disponibles.
- Entorno: Python 3.11 vía Conda; en GPU se recomienda instalar `libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12` y `gxx_linux-64=12`.

## Comparativa con modelos similares

| Benchmark | Entidad proponente | Cobertura | Rejilla | Licencia del repositorio | Pesos incluidos |
|---|---|---|---|---|---|
| WeatherBench2 (este repositorio) | Reproducción de OneScience-Group sobre especificación de Google Research, Google DeepMind y ECMWF | Determinista, probabilística, sesgo y espectral; 1 a 14 días | 1,5 grados | Apache 2.0 | No |
| WeatherBench (versión original) | Comunidad académica | Principalmente determinista | Resoluciones varias | No disponible en la información | No |
| Evaluaciones ad hoc de modelos data-driven | Cada grupo publicador | Variable según el artículo | Variable | Variable | Depende del modelo |

No se dispone de datos comparativos de rendimiento numérico entre benchmarks en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo predictivo listo para usar: no incluye pesos en `weight/` ni un artefacto oficial unificado, por lo que no puede desplegarse como sistema de pronóstico sin entrenar o aportar un modelo propio.
- Los datos ERA5, IFS y de los sistemas participantes están sujetos a sus propias licencias y términos de uso, que pueden restringir la redistribución y el uso comercial aunque el código del repositorio sea Apache 2.0.
- La rejilla de evaluación de 1,5 grados limita la resolución espacial analizable; fenómenos de escala fina no quedan bien representados.
- El rango de evaluación documentado cubre de 1 a 14 días y pronósticos de 2020; no se garantiza su validez para otras ventanas temporales o regímenes climáticos.
- Los datos sintéticos de `scripts/fake_data.py` solo sirven para validación de pipeline: conservan ocho variables y la dimensión de conjunto, pero reducen tiempos y rejilla, por lo que sus métricas no son comparables con las de datos reales.
- La documentación está mayoritariamente en inglés y chino; el soporte declarado de idiomas es únicamente `en`.
- El repositorio es una reproducción independiente, no la implementación oficial de Google Research, Google DeepMind o ECMWF; pueden existir divergencias con la especificación original.
- No se documentan sesgos, tasas de alucinación ni comportamiento generativo, ya que no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OneScience-Group/WeatherBench2
- Artículo WeatherBench 2: https://arxiv.org/abs/2308.15560
- Repositorio principal en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio principal en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
