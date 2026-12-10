# OneScience-Group/NNCAM

## Resumen

NNCAM es una reproducción de ingeniería del modelo descrito en el artículo "Deep learning to represent subgrid processes in climate models" (Rasp, Pritchard y Gentine, GMD 2018), publicado por el grupo OneScience-Group. El modelo aborda un problema clásico de la modelización climática: la representación de procesos de subrejilla (nubes, convección y radiación) que ocurren a escalas menores que la resolución de la malla del modelo climático y que deben parametrizarse. NNCAM aprende una función que mapea un estado de columna atmosférica de 94 dimensiones a 65 salidas de tendencias físicas (calentamiento, humectación), cuatro flujos radiativos y precipitación.

La arquitectura es una red neuronal totalmente conectada (perceptrón multicapa) implementada en PyTorch, no un transformer ni un modelo de lenguaje. El artículo original emplea nueve capas de 256 nodos; la configuración por defecto de este repositorio reduce la red a cuatro capas de 32 nodos para validación de ingeniería. Los datos de entrenamiento del artículo proceden de un año de simulación aquaplanet con SPCAM, con paso temporal de 30 minutos y 30 niveles verticales, lo que supone aproximadamente 140 millones de muestras de columna atmosférica.

La relevancia actual del repositorio es fundamentalmente metodológica y educativa: proporciona un pipeline reproducible de datos sintéticos, entrenamiento (mono y multi-GPU con `torchrun`), inferencia, evaluación con RMSE agrupado y R², y visualización. Es importante subrayar que el repositorio no incluye pesos oficiales preentrenados ni datos reales de SPCAM, por lo que sus resultados no representan el rendimiento del artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) totalmente conectado; el artículo usa 9 capas de 256 nodos, la configuración por defecto del repositorio usa 4 capas de 32 nodos |
| Parametros totales | no disponible (depende de la configuración de capas; no se publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 94 dimensiones por columna atmosférica) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; el checkpoint se guarda en `.pt`) |
| Idiomas soportados | en (la documentación está en inglés y chino; el modelo no procesa lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch `.pt` (checkpoint generado localmente en `result/checkpoints/nncam.pt`); no se incluyen pesos preentrenados |

## Arquitectura y entrenamiento

NNCAM es una red neuronal feedforward que actúa como parametrización aprendida de procesos de subrejilla. La entrada es un vector `[B, 94]` que codifica temperatura, humedad, viento y forzamiento superficial de una columna atmosférica; la salida es un vector `[B, 65]` con tendencias de calentamiento y humectación, cuatro flujos radiativos y precipitación, distribuidos sobre 30 niveles verticales. El artículo original entrena con unos 140 millones de muestras de columna procedentes de un año de simulación aquaplanet con SPCAM, con paso temporal de 30 minutos.

El repositorio no reproduce el entrenamiento a escala del artículo: genera un conjunto de datos sintéticos estructurados mediante `scripts/fake_data.py`, reduce la profundidad y anchura de la red (de nueve capas de 256 nodos a cuatro capas de 32 nodos) y acorta el entrenamiento, manteniendo el protocolo de 94 entradas, 65 salidas y 30 niveles. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, ya que no se trata de un modelo generativo de lenguaje. El entrenamiento distribuido se realiza con `torchrun` sobre 8 procesos por nodo.

## Capacidades

- Predicción de tendencias físicas de subrejilla: calentamiento y humectación por columna atmosférica.
- Predicción de cuatro flujos radiativos y de precipitación a partir del estado de columna.
- Parametrización de procesos de nube, convección y radiación para modelos climáticos data-driven.
- Diagnóstico de relaciones entre calentamiento, humectación, radiación y precipitación sobre 30 niveles verticales.
- Entrenamiento distribuido multi-GPU mediante `torchrun`.
- Evaluación con métricas agrupadas de RMSE y R², y generación de gráficas comparativas de error y precipitación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Parametrización de procesos de subrejilla en investigación climática: el modelo se integra como sustituto aprendido de un esquema físico de nubes y convección, recibiendo el estado de columna de 94 dimensiones y devolviendo las 65 tendencias y flujos que alimentan el modelo climático anfitrión.
- Diagnóstico de columnas atmosféricas: permite validar relaciones entre calentamiento, humectación, radiación y precipitación sobre los 30 niveles verticales, comparando las predicciones con la referencia física en experimentos controlados.
- Validación de ingeniería local: con datos sintéticos estructurados se comprueba el pipeline completo (entrenamiento, inferencia, diagnósticos de conservación y visualización) antes de escalar a datos reales.
- Ejecución en entornos ModelScope/OneCode: validación de datos estructurados, entrenamiento, métricas de parametrización y visualización en entornos gestionados de IA para ciencia.
- Entrenamiento distribuido: el flujo con `torchrun` sobre 8 procesos por nodo permite validar la lógica de entrenamiento multi-GPU y el guardado de checkpoints antes de lanzar experimentos a mayor escala.
- Reproducibilidad docente: sirve como ejemplo mínimo y autocontenido de cómo se construye una parametrización neuronal de un modelo climático, con datos sintéticos y scripts separados para cada etapa.
- Prototipado de sustitutos neuronales en modelos acoplados: la interfaz fija de 94 entradas y 65 salidas facilita sustituir el esquema físico por la red en un ciclo de investigación, siempre que se disponga de datos SPCAM reales para reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio advierte explícitamente que los resultados con datos sintéticos validan únicamente la ingeniería y no representan el rendimiento del artículo ni la distribución real de SPCAM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con la configuración por defecto (cuatro capas de 32 nodos) el modelo es de tamaño muy reducido y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el repositorio recomienda GPU o DCU; no especifica modelos concretos. Para la configuración por defecto, cualquier GPU con soporte CUDA es suficiente; para la escala del artículo (nueve capas de 256 nodos) se recomienda una GPU de datacenter tipo A100 o H100.
- GPU consumer: sí, la configuración por defecto cabe en cualquier GPU consumer moderna; no se documenta el requisito exacto.
- CPU: válida para validación de conectividad con la configuración de muestra pequeña por defecto.
- DCU: requiere DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster).
- Opciones de despliegue: scripts propios de PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) y `torchrun` para multi-GPU; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NNCAM (este repositorio) | no disponible (MLP configurable) | 94 dimensiones de entrada, 65 salidas | Parametrización de subrejilla | apache-2.0 | Pesos no incluidos; checkpoint local |
| Modelo del artículo Rasp et al. 2018 | MLP de 9 capas x 256 nodos | 94 entradas, 65 salidas | Parametrización de subrejilla | no disponible | Pesos oficiales no publicados |
| Otros sustitutos neuronales de parametrización climática | no disponible | variable | variable | variable | variable |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio no incluye pesos oficiales preentrenados; el checkpoint local entrenado con datos sintéticos no debe presentarse como peso oficial.
- Los datos de entrenamiento incluidos son sintéticos y no representan la distribución real de SPCAM ni la escala del artículo; los resultados obtenidos no son extrapolables.
- La configuración por defecto reduce la red de nueve capas de 256 nodos a cuatro capas de 32 nodos, por lo que la capacidad es muy inferior a la del artículo.
- No es un modelo de lenguaje: no admite tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas en el sentido habitual de los modelos generativos; el riesgo principal es el uso indebido de resultados sintéticos como si fueran válidos científicamente.
- La licencia apache-2.0 cubre el código de este repositorio, pero el uso de pesos y datos oficiales queda sujeto a las licencias y términos de sus proyectos respectivos.
- Para experimentos formales se requieren datos reales de SPCAM y la escala de modelo del artículo; sin ellos, el repositorio solo sirve para validación de ingeniería.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/NNCAM
- Artículo: https://gmd.copernicus.org/articles/11/3999/2018/
- Repositorio principal en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio principal en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
