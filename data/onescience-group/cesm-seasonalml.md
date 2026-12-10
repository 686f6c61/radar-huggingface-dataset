# OneScience-Group/CESM-SeasonalML

## Resumen

CESM-SeasonalML es un repositorio de investigación que reproduce y empaqueta el método presentado en el artículo "Training machine learning models on climate model output yields skillful interpretable seasonal precipitation forecasts" (Communications Earth & Environment, 2021). El trabajo original fue desarrollado por equipos del Center for Western Weather and Water Extremes (Scripps Institution of Oceanography, UC San Diego) y del Jet Propulsion Laboratory de la NASA (Caltech). No es un modelo de lenguaje: es un conjunto de modelos de aprendizaje automático (random forest, XGBoost, redes neuronales y LSTM) entrenados sobre el gran ensemble climático CESM-LENS para predecir cuatro patrones a gran escala de anomalías estandarizadas de precipitación estacional en el oeste de Estados Unidos, de forma separada para las temporadas NDJ (noviembre-enero) y JFM (enero-marzo).

El repositorio de Hugging Face, publicado por OneScience-Group, es una implementación de ingeniería que incluye generación de datos sintéticos, entrenamiento (mono-GPU y multi-GPU con `torchrun`), inferencia, evaluación y visualización. Es relevante para la comunidad de ciencias de la Tierra porque combina predicción estacional con interpretabilidad (importancia por permutación, profundidad mínima media y frecuencia de raíz en los árboles) sobre predictores oceánicos y atmosféricos clave.

Es importante subrayar que el repositorio no incluye los pesos del artículo original ni datos reales preprocesados: los datos sintéticos y el grid de 20×24 son supuestos de ingeniería para validar el flujo de trabajo, no resultados científicos reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de modelos ML tabulares y secuenciales: Random Forest, XGBoost, red neuronal (NN) y LSTM |
| Parametros totales | No disponible (depende de la configuración; el repositorio entrena con conteos de árboles y épocas reducidos por defecto) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; las entradas son vectores de 103, 416 y 28 dimensiones para RF/XGB, NN y LSTM respectivamente) |
| Tipos de cuantizacion | No disponible (no se contempla cuantización; el checkpoint local se guarda en `result/checkpoints/cesm_seasonal_ml.pt`) |
| Idiomas soportados | Inglés (documentación y etiquetas del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch (`.pt`) generado localmente; no se distribuyen pesos oficiales |
| Framework | PyTorch |
| Tarea | Clasificación estacional en cuatro clases de patrones de precipitación (NDJ y JFM) |
| Dominio | Ciencias de la Tierra / predicción estacional de precipitación en el oeste de EE. UU. |

## Arquitectura y entrenamiento

El método original entrena modelos de machine learning interpretables sobre el ensemble CESM-LENS (Large Ensemble) y los evalúa con datos observacionales ERSSTv5, ERA5 y el análisis CPC Unified Gauge-Based. La construcción del objetivo combina KMeans para agrupar campos estandarizados de precipitación estacional en cuatro clases estables, que luego se usan como etiquetas de entrenamiento. Sobre esas etiquetas se ajustan random forests y XGBoost (con 103 dimensiones de entrada), una red neuronal (416 dimensiones) y una LSTM (28 dimensiones), cada uno prediciendo las cuatro clases de patrón para NDJ y JFM por separado.

La interpretabilidad se aborda mediante importancia por permutación, profundidad mínima media y frecuencia de raíz en los árboles, lo que permite identificar qué predictores oceánicos y atmosféricos contribuyen a cada patrón. El repositorio de OneScience reproduce este pipeline con datos sintéticos estructurados y un grid de 20×24 como supuestos de ingeniería, ya que el artículo no publica un manifiesto completo de features ni las dimensiones finales del grid preprocesado. El entrenamiento distribuido se valida con `torchrun` (por ejemplo, `--nproc_per_node=8`), y los artefactos se guardan en `result/checkpoints/cesm_seasonal_ml.pt` y `result/training/metrics.json`. No se documenta el uso de RLHF ni de DPO, algo esperable al no tratarse de un modelo generativo.

## Capacidades

- Clasificación estacional: predice cuatro patrones a gran escala de anomalías de precipitación en el oeste de EE. UU., de forma separada para NDJ y JFM.
- Construcción de objetivos con KMeans: agrupa campos estandarizados de precipitación estacional en cuatro clases estables para el entrenamiento.
- Interpretabilidad de predictores: análisis mediante importancia por permutación, profundidad mínima media y frecuencia de raíz en los modelos de árboles.
- Modelos múltiples: Random Forest, XGBoost, red neuronal y LSTM sobre el mismo objetivo de clasificación.
- Validación de flujo de trabajo local: generación de datos sintéticos, entrenamiento, inferencia, evaluación y visualización.
- Ejecución en entornos ModelScope/OneCode: validación de datos estructurados, entrenamiento, métricas de clasificación estacional y visualización.
- Entrenamiento multi-GPU: validación de entrenamiento distribuido y del flujo de checkpoints mediante `torchrun`.
- Soporte de hardware GPU y DCU (con DTK 25.04.2 o superior recomendado).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Predicción estacional de precipitación en el oeste de EE. UU.: el modelo clasifica el patrón dominante esperado para NDJ y JFM a partir de predictores oceánicos y atmosféricos, útil para planificación hídrica y agrícola con horizontes de uno a tres meses.
- Investigación en interpretabilidad climática: permite analizar qué predictores (por ejemplo, índices oceánicos) dominan cada patrón mediante importancia por permutación y frecuencia de raíz, apoyando la atribución física en estudios de variabilidad estacional.
- Prototipado y validación de pipelines AI4S: el repositorio incluye datos sintéticos y un flujo completo (generación, entrenamiento, inferencia, evaluación, visualización) que sirve para validar infraestructura antes de escalar a datos reales CESM-LENS.
- Docencia y formación en ciencias de datos aplicadas al clima: el código permite reproducir paso a paso la construcción de objetivos con KMeans, el entrenamiento de varios modelos y la comparación de métricas de clasificación estacional.
- Benchmarking de infraestructura distribuida: el script de entrenamiento con `torchrun` y el checkpoint unificado permiten probar configuraciones multi-GPU o multi-nodo en clústeres con GPU o DCU.
- Integración en entornos OneCode/ModelScope: ejecución en un entorno online de programación AI4S para experimentar con el flujo sin montar infraestructura local.
- Evaluación comparativa de algoritmos tabulares: al entrenar RF, XGBoost, NN y LSTM sobre el mismo objetivo, se puede comparar su comportamiento en una tarea climática de clasificación con clases desbalanceadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio indica explícitamente que los resultados con datos sintéticos son solo para validación de ingeniería y no representan el rendimiento del artículo. El artículo original (DOI 10.1038/s43247-021-00225-4) reporta resultados científicos, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. Al tratarse de modelos tabulares y una LSTM pequeña, el consumo de memoria es muy inferior al de un transformer; el repositorio recomienda GPU o DCU para el entrenamiento con redes neuronales.
- GPU recomendadas: no se especifican modelos concretos. Cualquier GPU con soporte PyTorch es suficiente para el flujo de ingeniería; para entrenamiento a escala del artículo se recomienda una GPU de datacenter.
- GPU de consumo: el flujo por defecto (árboles reducidos, pocas épocas) y la generación de datos sintéticos pueden ejecutarse en CPU; una GPU de consumo es suficiente para la NN y la LSTM.
- Aceleradores DCU: soportados con DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster).
- Opciones de despliegue: scripts propios (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`), `torchrun` para multi-GPU y entornos OneCode/ModelScope. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Salida | Licencia | Pesos públicos |
|---|---|---|---|---|---|
| CESM-SeasonalML | Ensemble RF/XGB/NN/LSTM | 103 / 416 / 28 dimensiones | 4 clases de patrón (NDJ y JFM) | Apache 2.0 | No (solo checkpoint de ingeniería) |
| Método original del artículo (Scripps/JPL) | RF y modelos ML interpretables | No especificado en la información | 4 clases de patrón (NDJ y JFM) | No disponible | Código a petición del autor correspondiente |
| Modelos de predicción estacional operativos (p. ej., CFSv2, ECMWF SEAS5) | Modelos dinámicos acoplados | Estado inicial del sistema Tierra | Campos de precipitación y temperatura | No disponible | No disponible |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes, visión ni audio; cualquier uso en esos contextos es inadecuado.
- Los datos sintéticos y el grid de 20×24 son supuestos de ingeniería; no representan la distribución real, la escala del dataset ni el rendimiento del artículo.
- El repositorio no incluye los pesos del artículo original y no hay checkpoint oficial público confirmado; el código original puede solicitarse al autor correspondiente.
- Los resultados obtenidos con la configuración por defecto no deben presentarse como resultados científicos del artículo.
- La predicción estacional tiene incertidumbre intrínseca y depende de la calidad de los predictores; no debe usarse como única fuente para decisiones críticas.
- El ámbito geográfico se limita al oeste de Estados Unidos y a las temporadas NDJ y JFM.
- La documentación y las etiquetas están en inglés; no hay soporte multilingüe declarado más allá de eso.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución; conviene revisar la licencia del artículo y de los datos originales (CESM-LENS, ERSSTv5, ERA5, CPC) antes de un uso comercial.
- Riesgo de sobreajuste al objetivo KMeans si las clases no son estables entre temporadas o configuraciones del ensemble.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/CESM-SeasonalML
- Artículo: https://doi.org/10.1038/s43247-021-00225-4
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
