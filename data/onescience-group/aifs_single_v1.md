# OneScience-Group/AIFS_Single_v1

## Resumen

AIFS_Single_v1 es una reproducción comunitaria del sistema de predicción meteorológica AIFS Single v1.1 desarrollado por el ECMWF (Centro Europeo de Predicciones Meteorológicas a Plazo Medio). No es un modelo de lenguaje: es un modelo determinista de predicción del tiempo basado en una red neuronal de grafos (GNN) que sustituye parte del pipeline físico tradicional de predicción numérica del tiempo (NWP) por un aprendizaje puramente dirigido por datos. El paquete lo publica el grupo OneScience en Hugging Face bajo licencia Apache 2.0.

El modelo se preentrena sobre datos de reanálisis ERA5 y se ajusta finamente con datos de análisis operativos de NWP. Trabaja sobre una representación en rejilla o grafo de la atmósfera y produce predicciones deterministas por pasos temporales configurables. La relevancia actual reside en que permite a equipos de investigación reproducir y extender un sistema de predicción meteorológica de referencia sin depender del código propietario del ECMWF, y ejecutarlo sobre GPUs o aceleradores DCU.

El repositorio tiene un tamaño declarado de 0.0 GB y, en el momento de redactar esta ficha, los pesos entrenados aún no están publicados: la model card indica que se subirán "en un futuro próximo". Esto limita por ahora su uso a reproducción de entrenamiento y validación con datos sintéticos, no a inferencia operativa inmediata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (GNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; pasos de predicción configurables vía `test_lead_time`, por defecto 24 h) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en (documentación y metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`.ckpt`) y fichero de normalización `.npz`; no disponible en el repo en el momento de la ficha |

## Arquitectura y entrenamiento

AIFS se construye sobre una Graph Neural Network que modela el estado atmosférico como un grafo (nodos en puntos de la rejilla, aristas por vecindad) y aprende a predecir la evolución del estado en pasos temporales. El preentrenamiento se realiza sobre ERA5, el reanálisis global del ECMWF, y posteriormente se ajusta finamente con datos de análisis operativos de NWP para alinear la distribución de entrenamiento con la de producción. El paquete OneScience reproduce el sistema descrito en el artículo arXiv:2406.01465 y proporciona scripts de entrenamiento (`scripts/train.py`), inferencia (`scripts/inference.py`) y evaluación/visualización (`scripts/result.py`).

El entrenamiento consume datos ERA5 en formato HDF5 distribuidos por la comunidad OneScience (el repositorio de datos contiene solo una porción del dataset completo por límites de tamaño). Antes del entrenamiento se calcula un fichero de normalización (`weights/era5_stats.npz`). El número de tokens de entrenamiento no aplica en el sentido de LLM; la model card no especifica el volumen exacto de datos ERA5 utilizado ni detalles sobre RLHF/DPO (no procede en este dominio). No se documentan innovaciones adicionales como decodificación especulativa o atención lineal, por no tratarse de un transformer lingüístico.

## Capacidades

- Predicción meteorológica determinista a partir de estados atmosféricos de entrada, con horizonte controlado por `test_lead_time` (por defecto 24 horas).
- Entrenamiento desde cero sobre datos ERA5 en formato HDF5.
- Validación local con datos sintéticos para comprobar carga de datos, entrenamiento, inferencia y visualización de resultados.
- Cálculo de métricas de evaluación meteorológica: ACC (anomaly correlation coefficient) y RMSE.
- Generación de gráficas de resultados en el directorio `plots/`.
- Ejecución en GPUs y en aceleradores DCU (requiere DTK 25.04.2 o superior).
- Soporte de tool calling / function calling: no aplica.
- Soporte de agentes y multi-step reasoning: no aplica.
- Capacidades multilingües: no aplica (no es un modelo de lenguaje).
- Capacidades especiales (thinking mode, visión, audio): no aplica.

## Casos de uso

- Reproducción de investigación en predicción meteorológica con IA: permite a un grupo de investigación reentrenar AIFS desde cero con ERA5 y comparar sus resultados con la línea base del ECMWF, algo útil para estudiar variantes de arquitectura GNN en el dominio atmosférico.
- Validación rápida de pipelines de datos: con datos sintéticos se puede verificar que la carga HDF5, el cálculo de normalización, el bucle de entrenamiento y la inferencia funcionan antes de lanzar un entrenamiento costoso en GPU.
- Evaluación comparativa de modelos meteorológicos: los scripts de `result.py` calculan ACC y RMSE, lo que permite comparar el modelo con otras aproximaciones (físicas o neuronales) sobre el mismo conjunto de validación.
- Formación y docencia en AI4Science: el paquete incluye entorno reproducible (`onescience[earth-gpu]` o `earth-dcu`) y scripts claros, adecuado para cursos sobre aplicaciones científicas de aprendizaje profundo.
- Prototipado en entornos DCU: es una de las pocas reproducciones documentadas que soporta aceleradores DCU con DTK, útil para equipos que trabajan en infraestructura nacional o institucional no basada en NVIDIA.
- Integración en flujos de experimentación con ModelScope/OneCode: al descargarse como paquete autónomo, se puede ejecutar en entornos en la nube con un solo comando, lo que facilita pruebas de concepto sin montar infraestructura propia.
- Estudio de la transferencia ERA5 → análisis operativo: el ajuste fino con datos NWP permite investigar cómo cambia el rendimiento al pasar de reanálisis a análisis operativos, un tema relevante en la literatura de predicción neuronal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de ACC, RMSE ni comparaciones numéricas con otros sistemas; solo menciona que los scripts de evaluación calculan estas métricas, pero no reporta valores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros ni tamaño del checkpoint).
- GPU recomendadas: la model card recomienda GPU o DCU; no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio (0.0 GB) y la ausencia de pesos impiden estimarlo.
- Aceleradores DCU: soportados con DTK 25.04.2 o superior.
- CPU: válida solo para importación y verificación de conectividad a pequeña escala; el entrenamiento e inferencia completos serán lentos.
- Opciones de despliegue: scripts propios del paquete (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Desarrollador | Arquitectura | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIFS_Single_v1 (esta ficha) | OneScience (reproducción de ECMWF) | GNN | pasos configurables (`test_lead_time`, 24 h por defecto) | Apache 2.0 | Pesos aún no publicados |
| AIFS original (v1.1) | ECMWF | GNN | predicción determinista operativa | no disponible en la información proporcionada | Código y documentación del ECMWF |
| GraphCast | Google DeepMind | GNN | predicción a 10 días | no disponible en la información proporcionada | Pesos públicos |
| Pangu-Weather | Huawei | Transformer 3D | predicción a 7 días | no disponible en la información proporcionada | Pesos públicos |

Nota: los datos de GraphCast y Pangu-Weather no provienen de la información proporcionada en esta búsqueda y se incluyen solo como referencia de categoría; no se dispone de comparación numérica verificada en el material consultado.

## Limitaciones y advertencias

- Pesos no disponibles: la model card indica que los pesos entrenados se subirán "en un futuro próximo"; hasta entonces no es posible la inferencia operativa con parámetros preentrenados.
- Repositorio vacío en tamaño (0.0 GB): el paquete descargable no contiene los artefactos completos, lo que puede romper scripts que esperen checkpoints en `weights/`.
- Dataset ERA5 parcial: el repositorio de datos de OneScience contiene solo una porción del dataset completo por límites de tamaño, por lo que un reentrenamiento fiel requiere descargar ERA5 por otras vías.
- Es una reproducción comunitaria, no el sistema oficial del ECMWF: pueden existir diferencias de implementación, hiperparámetros y resultados respecto al AIFS original.
- No es un modelo de lenguaje: no admite generación de texto, tool calling, agentes ni razonamiento multi-step; cualquier expectativa en ese sentido es un error de categoría.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de predicciones físicamente inconsistentes fuera del dominio de entrenamiento (por ejemplo, regímenes extremos poco representados en ERA5).
- Sesgos de datos: ERA5 tiene cobertura y calidad desigual según región y época; el modelo heredará esas limitaciones, especialmente en latitudes altas y zonas oceánicas con menor densidad de observaciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de ERA5 y de los datos NWP operativos utilizados en el ajuste fino, que pueden tener términos distintos.
- Requisito de infraestructura específica: el soporte DCU exige DTK 25.04.2 o superior, lo que puede limitar el despliegue en entornos con versiones anteriores.
- Idiomas: la documentación está en chino e inglés; no hay versión en castellano de la model card.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/OneScience-Group/AIFS_Single_v1
- Artículo AIFS (arXiv:2406.01465): https://arxiv.org/abs/2406.01465
- Dataset ERA5 de OneScience: https://huggingface.co/datasets/OneScience-Group/ERA5
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode (experiencia online): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
