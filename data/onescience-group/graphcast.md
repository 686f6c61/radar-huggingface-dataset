# OneScience-Group/GraphCast

## Resumen

GraphCast es un modelo de predicción meteorológica global a medio plazo basado en una red neuronal de grafos (GNN), desarrollado originalmente por el equipo Google DeepMind y publicado en la revista *Science*. Esta ficha corresponde a la redistribución empaquetada por OneScience-Group, que incluye código de entrenamiento, ajuste fino, inferencia y evaluación sobre datos ERA5 del ECMWF, junto con scripts para generar ficheros auxiliares y visualizar resultados. El modelo aprende a predecir el estado futuro de la atmósfera a partir de reanálisis históricos, sustituyendo parte del coste computacional de los modelos numéricos tradicionales (NWP) por inferencia neuronal.

La relevancia actual del modelo radica en su capacidad para generar pronósticos a 10 días con resolución de 0,25° y pasos temporales de 6 horas, compitiendo con sistemas deterministas operativos como HRES del ECMWF en métricas de RMSE y ACC. La versión de OneScience está orientada a investigación y experimentación: permite reentrenar el modelo desde cero con datos ERA5 anuales en formato HDF5, validar el pipeline con datos sintéticos y ejecutar entrenamiento multi-GPU mediante `torchrun`. Los pesos entrenados (1979–2017) se anuncian como "próximamente disponibles" en el repositorio.

A diferencia de los modelos de lenguaje, GraphCast no procesa texto: su entrada son campos atmosféricos en rejilla y su salida son predicciones de variables meteorológicas. Los idiomas indicados en la model card (en, zh) se refieren a la documentación, no a capacidades lingüísticas del modelo. La licencia del código es Apache 2.0, mientras que los pesos se restringen a uso no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (GNN) multi-malla (encoder-processor-decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; ventana temporal de pronóstico de hasta 10 días con pasos de 6 h) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh (documentación; el modelo no procesa lenguaje natural) |
| Licencia | Código Apache 2.0; pesos solo para uso no comercial |
| Formato de pesos | `.pth` (PyTorch); datos de entrenamiento en HDF5 |

## Arquitectura y entrenamiento

GraphCast emplea una arquitectura de grafos multi-malla: la atmósfera se representa como un grafo icosaédrico de resolución 0,25° (unos 1,1 millones de nodos), y el modelo aplica un encoder que proyecta las variables de entrada a un grafo latente de menor resolución, un procesador de message passing con múltiples pasos y un decoder que devuelve las predicciones a la rejilla original. El entrenamiento se realizó sobre el reanálisis ERA5 del ECMWF para el periodo 1979–2017, con un objetivo de error cuadrático medio sobre las variables atmosféricas en pasos sucesivos de 6 horas. El modelo se entrena de forma autorregresiva: predice el estado en t+6 h y realimenta esa predicción para generar horizontes de hasta 10 días.

La innovación principal es la sustitución del solver numérico por inferencia neuronal con un coste de segundos por pronóstico de 10 días en una sola GPU, frente a minutos u horas en supercomputación para modelos físicos equivalentes. La versión de OneScience añade un pipeline reproducible: generación de `data.json` y `time_diff_std.npy`, entrenamiento (`scripts/train.py`), ajuste fino (`scripts/finetune.py`), inferencia (`scripts/inference.py`) y evaluación con RMSE, ACC y gráficas comparativas (`scripts/result.py`). No se detalla en la información disponible el número exacto de tokens, la composición del dataset ni si se aplicó RLHF/DPO (no aplicable en este dominio).

## Capacidades

- Predicción meteorológica global a medio plazo (hasta 10 días) con resolución de 0,25° y pasos de 6 horas.
- Predicción de múltiples variables atmosféricas (temperatura, viento, geopotencial, humedad, presión, etc.) en superficie y en niveles de presión.
- Entrenamiento desde cero con datos ERA5 anuales en formato HDF5.
- Ajuste fino sobre un checkpoint previamente entrenado.
- Evaluación con métricas estándar de verificación meteorológica (RMSE, ACC) y visualización de pronósticos.
- Ejecución en GPU, DCU (con DTK 25.04.2 o superior) y CPU para validación de conectividad.
- Entrenamiento distribuido multi-GPU mediante `torchrun`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- No soporta visión, audio ni generación de texto.

## Casos de uso

- Investigación en predicción meteorológica global: reentrenar un modelo estilo GraphCast con datos ERA5 anuales para estudiar el efecto de distintas configuraciones de grafo, resolución o variables de entrada sobre el error de pronóstico.
- Validación rápida del pipeline en local: usar datos sintéticos para comprobar la carga de datos, la generación de ficheros auxiliares, los puntos de entrada de entrenamiento y los scripts de resultados antes de lanzar un entrenamiento completo.
- Experimentación con ajuste fino: partir de `model_bak.pth` y aplicar `finetune.py` para adaptar el modelo a un subconjunto de variables o a un periodo concreto, midiendo la mejora en RMSE y ACC.
- Entrenamiento multi-GPU en clúster: lanzar `torchrun --nproc_per_node=8` para escalar el entrenamiento en nodos con GPU o DCU, aprovechando el soporte nativo de DTK en entornos DCU.
- Evaluación comparativa de pronósticos: generar pronósticos para fechas y variables concretas y compararlos visualmente con reanálisis ERA5 mediante `result.py`, útil para validar hipótesis en artículos o tesis.
- Despliegue en entornos OneCode/ModelScope: descargar el paquete como modelo autónomo, instalar dependencias y ejecutar scripts directamente en el entorno online de OneScience para prototipado rápido sin infraestructura propia.
- Docencia y formación en AI4S: usar el modelo como ejemplo práctico de aplicación de GNN a ciencias de la Tierra, con un pipeline completo de datos, entrenamiento y evaluación reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card cita el paper original (arXiv 2212.12794) como referencia de rendimiento, pero no reproduce tablas de RMSE ni ACC en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo opera sobre grafos de ~1,1 millones de nodos y requiere memoria proporcional al tamaño del grafo latente y al número de variables.
- GPU recomendadas: no especificadas; se recomienda GPU o DCU, sin modelo concreto en la model card.
- DCU: requiere DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster).
- CPU: válida solo para importación y verificación de conectividad a pequeña escala; entrenamiento e inferencia completos serán lentos.
- Opciones de despliegue: scripts PyTorch nativos (`train.py`, `finetune.py`, `inference.py`, `result.py`), `torchrun` para multi-GPU, entorno OneCode y paquete descargable vía `hf download`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Desarrollador | Arquitectura | Resolución | Horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GraphCast (esta ficha) | Google DeepMind / empaquetado OneScience | GNN multi-malla | 0,25° | 10 días | Código Apache 2.0; pesos no comercial | Pesos "próximamente" |
| GraphCast original | Google DeepMind | GNN multi-malla | 0,25° | 10 días | Código Apache 2.0; pesos no comercial | Pesos publicados por DeepMind |
| Pangu-Weather | Huawei | Transformer 3D | 0,25° | 7 días | no disponible en esta ficha | Pesos publicados |
| FourCastNet | NVIDIA | Fourier Neural Operator | 0,25° | 7 días | no disponible en esta ficha | Pesos publicados |

La comparativa se limita a modelos de predicción meteorológica neuronal de referencia; los datos de rendimiento comparado no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Los pesos entrenados (1979–2017) se anuncian como "próximamente disponibles"; el repositorio puede no contenerlos todavía, lo que impide la inferencia directa sin entrenamiento previo.
- La licencia de los pesos restringe su uso a fines no comerciales, aunque el código sea Apache 2.0; verificar antes de cualquier despliegue productivo.
- El modelo está entrenado con ERA5 (1979–2017); su rendimiento fuera de ese periodo o en regímenes climáticos no representados puede degradarse.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y los idiomas indicados se refieren solo a la documentación.
- Riesgo de acumulación de error en pronósticos autorregresivos de largo horizonte (hasta 10 días).
- La resolución de 0,25° implica un coste de memoria y cómputo elevado; no se especifican requisitos mínimos de VRAM.
- El dataset ERA5 incluido en el repositorio es solo una porción del completo por límites de tamaño; el entrenamiento completo requiere descarga adicional.
- No se han publicado en esta ficha métricas de sesgo, robustez o verificación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/GraphCast
- Dataset ERA5 (OneScience): https://huggingface.co/datasets/OneScience-Group/ERA5
- Paper original: https://arxiv.org/abs/2212.12794
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
